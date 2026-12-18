"""Parse frozen HTML ranges into evidence-preserving, token-bounded chunks."""
from dataclasses import dataclass, field
from hashlib import sha256
from html.parser import HTMLParser
import re
from urllib.parse import urlparse


@dataclass
class Node:
    tag: str
    attrs: dict = field(default_factory=dict)
    children: list = field(default_factory=list)


class TreeParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node('root')
        self.stack = [self.root]

    def handle_starttag(self, tag, attrs):
        node = Node(tag, dict(attrs))
        self.stack[-1].children.append(node)
        if tag not in {'area','base','br','col','embed','hr','img','input','link','meta','param','source','track','wbr'}:
            self.stack.append(node)

    def handle_endtag(self, tag):
        for i in range(len(self.stack)-1, 0, -1):
            if self.stack[i].tag == tag:
                del self.stack[i:]
                return

    def handle_data(self, data):
        self.stack[-1].children.append(data)


def text_of(node, inline=True):
    if isinstance(node, str):
        return node
    if node.tag in {'script','style','noscript','svg'} or 'edit-link' in node.attrs.get('class','').split():
        return ''
    value = ''.join(text_of(c, inline) for c in node.children)
    if node.tag in {'p', 'div', 'li', 'tr'}:
        value = ' ' + value + ' '
    if node.tag == 'br':
        return '\n'
    if inline and node.tag in {'code','kbd'} and value.strip():
        return '`' + value.strip() + '`'
    return value


def compact(text):
    return ' '.join(text.split())


def descendants(node, tag):
    for child in node.children:
        if isinstance(child, Node):
            if child.tag == tag:
                yield child
            yield from descendants(child, tag)


def table_lines(table):
    """Expand rowspans and colspans; preserve nested tables inside their cell."""
    rows = []
    def collect(node):
        for child in node.children:
            if isinstance(child, Node):
                if child.tag == 'table':
                    continue
                if child.tag == 'tr':
                    rows.append(child)
                else:
                    collect(child)
    collect(table)
    spans = {}
    headers = []
    output = []
    for row in rows:
        cells = [c for c in row.children if isinstance(c, Node) and c.tag in {'th','td'}]
        if not cells:
            continue
        values, column, has_header = [], 0, all(cell.tag == 'th' for cell in cells)
        def carry():
            nonlocal column
            while column in spans:
                value, remaining = spans[column]
                values.append(value)
                if remaining == 1:
                    del spans[column]
                else:
                    spans[column] = (value, remaining-1)
                column += 1
        for cell in cells:
            carry()
            val = compact(text_of(cell))
            width = max(1, int(cell.attrs.get('colspan','1') or 1))
            height = max(1, int(cell.attrs.get('rowspan','1') or 1))
            for _ in range(width):
                values.append(val)
                if height > 1:
                    spans[column] = (val, height-1)
                column += 1
        carry()
        if has_header:
            headers = values
        else:
            if headers:
                output.append(' | '.join(headers) + '\n' + ' | '.join(values))
            else:
                output.append(' | '.join(values))
    return output


def _events(node):
    if isinstance(node,str):
        return
    if node.tag in {'script','style','noscript','svg','nav','footer'} or 'edit-link' in node.attrs.get('class','').split():
        return
    if re.fullmatch(r'h[1-6]',node.tag):
        yield ('heading', (int(node.tag[1]), node.attrs.get('id'), compact(text_of(node,False))))
        return
    if node.tag == 'table':
        yield ('table', node)
        return
    if node.tag == 'pre':
        value = text_of(node,False).strip('\r\n')
        if value:
            yield ('text', value)
        return
    if node.tag == 'li':
        inline = [c for c in node.children if isinstance(c, str) or (isinstance(c, Node) and c.tag not in {'p','pre','ul','ol','table','div','section'})]
        value = compact(''.join(text_of(c) for c in inline))
        if value:
            yield ('text', value)
        for child in node.children:
            if isinstance(child, Node) and child.tag in {'p','pre','ul','ol','table','div','section'}:
                yield from _events(child)
        return
    if node.tag == 'p':
        value = compact(text_of(node))
        if value:
            yield ('text', value)
        return
    for child in node.children:
        yield from _events(child)


def _count(tokenizer, text):
    encoded = tokenizer.encode(text)
    return len(encoded.ids if hasattr(encoded, 'ids') else encoded)


def slug(value):
    value = re.sub(r'[^a-z0-9]+','-',value.lower()).strip('-')
    return value or 'section'


def parse_and_chunk(html, page, tokenizer, target=275, limit=512):
    parser = TreeParser(); parser.feed(html)
    content = next((n for n in descendants(parser.root,'section') if n.attrs.get('id')=='content'),None)
    if content is None:
        raise ValueError('Missing documentation content section')
    events = list(_events(content)); headings=[]; paths={}
    for index,(kind,value) in enumerate(events):
        if kind=='heading':
            level, ident, title=value
            headings=[x for x in headings if x[0]<level]+[(level,title)]
            paths[index]=[x[1] for x in headings]
    selected=[]
    for region in page['included_heading_ranges']:
        first=region['expected_headings'][0]
        starts=[i for i,(k,v) in enumerate(events) if k=='heading' and v==(first['level'],first['id'],first['text'])]
        if len(starts)!=1:
            raise ValueError('Missing or ambiguous heading: '+first['text'])
        a=starts[0];stop=len(events);boundary=region['end_boundary']
        for i in range(a+1,len(events)):
            kind,value=events[i]
            if kind!='heading':continue
            level,_,title=value
            if title=='On this page' or (boundary=='before next level-2 heading, or end of article' and level<=2) or (boundary.startswith('before ') and boundary!='before next level-2 heading, or end of article' and title==boundary[7:]):
                stop=i;break
        selected.extend(range(a,stop))
    if len(set(selected))!=len(selected):raise ValueError('Overlapping selected ranges')
    chunks=[];exceptions=[];tables=0;span_tables=0;nested_tables=0;path=[page['title']];pending=[];seq={}
    page_slug=slug(urlparse(page['url']).path.rsplit('/',1)[-1].removesuffix('.html'))
    def prefix():return ' > '.join(path)
    def flush():
        if not pending:return
        body='\n\n'.join(pending);full=prefix()+'\n\n'+body
        key=slug('-'.join(path[1:])) if len(path)>1 else 'introduction';seq[key]=seq.get(key,0)+1
        chunks.append({'chunk_id':f'{page_slug}:{key}:{seq[key]:03d}','text':full,'content_hash':sha256(full.encode('utf-8')).hexdigest(),'heading_path':list(path),'url':page['url'],'doc':page['title']})
        pending.clear()
    def add(unit):
        if not unit.strip():return
        candidate=prefix()+'\n\n'+'\n\n'.join(pending+[unit])
        if pending and _count(tokenizer,candidate)>target:flush()
        if _count(tokenizer,prefix()+'\n\n'+unit)<=limit:
            if _count(tokenizer,prefix()+'\n\n'+unit)>target:exceptions.append({'type':'over_target','heading':prefix()})
            pending.append(unit);return
        flush();exceptions.append({'type':'split_over_limit','heading':prefix()})
        parts=unit.splitlines(keepends=True);current=''
        for line in parts:
            if _count(tokenizer,prefix()+'\n\n'+current+line)<=limit:
                current+=line
                continue
            if current:
                pending.append(current.rstrip('\r\n'));flush();current=''
            if _count(tokenizer,prefix()+'\n\n'+line)<=limit:
                current=line
                continue
            # A single line exceeds the model limit: split on whitespace, then characters.
            for word in re.findall(r'\s+|\S+',line):
                if _count(tokenizer,prefix()+'\n\n'+current+word)>limit and current:
                    pending.append(current.rstrip('\r\n'));flush();current=''
                if _count(tokenizer,prefix()+'\n\n'+word)>limit:
                    for char in word:
                        if _count(tokenizer,prefix()+'\n\n'+current+char)>limit and current:
                            pending.append(current.rstrip('\r\n'));flush();current=''
                        current+=char
                else:
                    current+=word
        if current.strip():pending.append(current.rstrip('\r\n'))
    for i in selected:
        kind,value=events[i]
        if kind=='heading':
            flush();path=paths[i]
        elif kind=='table':
            tables+=1
            span_tables+=int(any('rowspan' in n.attrs or 'colspan' in n.attrs for t in ('td','th') for n in descendants(value,t)))
            nested_tables+=int(any(True for _ in descendants(value,'table')))
            for line in table_lines(value):
                if '\n' in line and _count(tokenizer, prefix()+'\n\n'+line)>limit:
                    header, row = line.split('\n',1)
                    flush(); exceptions.append({'type':'split_table_row_over_limit','heading':prefix()})
                    if _count(tokenizer,prefix()+'\n\n'+header)>=limit:
                        raise ValueError('Table header exceeds model input limit: '+prefix())
                    piece=''
                    for word in re.findall(r'\S+\s*',row):
                        if _count(tokenizer,prefix()+'\n\n'+header+'\n'+piece+word)>limit and piece:
                            pending.append(header+'\n'+piece.rstrip());flush();piece=''
                        if _count(tokenizer,prefix()+'\n\n'+header+'\n'+word)>limit:
                            for char in word:
                                if _count(tokenizer,prefix()+'\n\n'+header+'\n'+piece+char)>limit and piece:
                                    pending.append(header+'\n'+piece.rstrip());flush();piece=''
                                piece+=char
                        else:piece+=word
                    if piece.strip():pending.append(header+'\n'+piece.rstrip());flush()
                else:add(line)
        else:add(value)
    flush()
    return {'chunks':chunks,'tables':tables,'span_tables':span_tables,'nested_tables':nested_tables,'exceptions':exceptions}

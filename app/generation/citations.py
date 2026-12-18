"""Parse and validate citations against the request's retrieved chunks."""
import re

_NUMERIC=re.compile(r'[1-9][0-9]*\Z')
_CHUNK_ID=re.compile(r'[a-z0-9-]+:[a-z0-9-]+:[0-9]{3,}\Z')


def parse_citations(answer):
    """Parse bracketed numeric groups or chunk IDs; never resolve source references."""
    tokens=[];issues=[];i=0
    def malformed():
        if 'malformed_citation' not in issues:issues.append('malformed_citation')
    while i<len(answer):
        if answer[i]==']':
            malformed();tokens.append({'start':i,'end':i+1,'references':[]});i+=1;continue
        if answer[i]!='[':
            i+=1;continue
        end=answer.find(']',i+1)
        if end<0:
            malformed();tokens.append({'start':i,'end':len(answer),'references':[]});break
        body=answer[i+1:end];parts=[item.strip() for item in body.split(',')]
        if '[' in body or not parts or any(not (_NUMERIC.fullmatch(p) or _CHUNK_ID.fullmatch(p)) for p in parts):
            malformed();parts=[]
        tokens.append({'start':i,'end':end+1,'references':parts});i=end+1
    return tokens,issues


def validate_citations(answer,chunks,outcome):
    """Canonicalize valid groups and map markers to retrieved metadata; flag all errors."""
    tokens,issues=parse_citations(answer);sources={};pieces=[];cursor=0
    def flag(name):
        if name not in issues:issues.append(name)
    ids=[c.get('chunk_id') for c in chunks]
    if len(set(x for x in ids if isinstance(x,str) and x))!=len([x for x in ids if isinstance(x,str) and x]):
        flag('ambiguous_retrieval_context')
    for token in tokens:
        pieces.append(answer[cursor:token['start']]);cursor=token['end'];indices=[]
        for reference in token['references']:
            if _NUMERIC.fullmatch(reference):
                if len(reference)>len(str(len(chunks))):flag('unretrieved_citation');continue
                number=int(reference)
                if number>len(chunks):flag('unretrieved_citation');continue
            else:
                if reference not in ids:flag('unretrieved_citation');continue
                number=ids.index(reference)+1
            chunk=chunks[number-1]
            if not isinstance(chunk.get('chunk_id'),str) or not chunk['chunk_id']:
                flag('unretrieved_citation');continue
            if (not isinstance(chunk.get('doc'),str) or not chunk['doc'] or
                not isinstance(chunk.get('url'),str) or not chunk['url'] or
                not isinstance(chunk.get('heading_path'),list) or not chunk['heading_path'] or
                any(not isinstance(part,str) or not part for part in chunk['heading_path'])):
                flag('missing_source_metadata');continue
            if number not in indices:indices.append(number)
            sources[number]={'marker':f'[{number}]','chunk_id':chunk['chunk_id'],'doc':chunk.get('doc'),
                             'url':chunk.get('url'),'heading_path':chunk.get('heading_path',[])}
        pieces.append(''.join(f'[{number}]' for number in indices))
    pieces.append(answer[cursor:]);clean=''.join(pieces)
    clean=re.sub(r'(\[[1-9][0-9]*\])(?:\s*\1)+',r'\1',clean)
    if outcome in ('answer','partial') and not sources:flag('missing_citation')
    return {'answer':clean,'citations':[sources[n] for n in sorted(sources)],'issues':issues}

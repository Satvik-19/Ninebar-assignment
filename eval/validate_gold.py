"""Validate human-owned gold against parsed chunks without modifying either."""
import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
import re

from app.evaluation.normalization import normalize_evidence

CHUNK_HEADER=re.compile(r'^## ([a-z0-9-]+:[a-z0-9-]+:\d{3,})\s*$',re.MULTILINE)


def load_gold(directory):
    """Read all JSON batches; no gold file is created or modified."""
    files=sorted(Path(directory).glob('*.json'))
    if not files:
        raise ValueError('No gold JSON files found')
    rows=[]
    for path in files:
        data=json.loads(path.read_text(encoding='utf-8-sig'))
        if not isinstance(data,list):
            raise ValueError(f'{path}: expected a JSON array')
        rows.extend(data)
    return rows


def load_chunks(directory):
    """Read chunk delimiters and text from the committed parsed Markdown."""
    chunks=[]
    for path in sorted(Path(directory).glob('*.md')):
        text=path.read_text(encoding='utf-8');markers=list(CHUNK_HEADER.finditer(text))
        for i,match in enumerate(markers):
            end=markers[i+1].start() if i+1<len(markers) else len(text)
            chunks.append({'id':match.group(1),'page':path.stem,'text':text[match.end():end].strip()})
    if not chunks:
        raise ValueError('No parsed chunks found')
    return chunks


def _schema(row,errors):
    if not isinstance(row,dict):
        errors.append('Question must be an object');return False
    qid=str(row.get('question_id','<missing>'));before=len(errors)
    for field in ('question_id','conversation_id','question'):
        if not isinstance(row.get(field),str) or not row[field].strip():errors.append(f'{qid}: invalid {field}')
    if type(row.get('turn')) is not int or row['turn']<1:errors.append(f'{qid}: invalid turn')
    if row.get('split') not in ('dev','test'):errors.append(f'{qid}: invalid split')
    if type(row.get('answerable')) is not bool:errors.append(f'{qid}: invalid answerable')
    tags=row.get('tags');snippets=row.get('evidence_snippets');facts=row.get('expected_facts');history=row.get('gold_history')
    if not isinstance(tags,list) or not tags or any(not isinstance(x,str) or not x.strip() for x in tags):errors.append(f'{qid}: invalid tags')
    if not isinstance(snippets,list) or any(not isinstance(x,str) or not x.strip() for x in snippets):errors.append(f'{qid}: invalid evidence_snippets')
    if row.get('answerable') is True and isinstance(snippets,list) and not snippets:errors.append(f'{qid}: answerable question has no snippets')
    if not isinstance(facts,list) or any(not isinstance(group,list) or not group or any(not isinstance(x,str) or not x.strip() for x in group) for group in facts):errors.append(f'{qid}: invalid expected_facts')
    if not isinstance(history,list) or any(not isinstance(item,dict) or not isinstance(item.get('q'),str) or not isinstance(item.get('a'),str) for item in history):errors.append(f'{qid}: invalid gold_history')
    elif type(row.get('turn')) is int and row['turn']>1 and not history:errors.append(f'{qid}: follow-up missing gold_history')
    if not isinstance(row.get('notes'),str):errors.append(f'{qid}: invalid notes')
    probes=row.get('absent_probes',[])
    if not isinstance(probes,list) or any(not isinstance(x,str) or not x.strip() for x in probes):errors.append(f'{qid}: invalid absent_probes')
    return before==len(errors)


def validate_questions(rows,chunks):
    """Return errors, human-review warnings, evidence matches, probes and counts."""
    result={'errors':[],'warnings':[],'snippets':[],'probes':[],'summary':{}}
    errors=result['errors'];warnings=result['warnings'];seen=set();by_page=defaultdict(list)
    for chunk in chunks:by_page[chunk['page']].append(chunk)
    normalized=[normalize_evidence(chunk['text']) for chunk in chunks]
    page_text={page:normalize_evidence(' '.join((c['text'].split('\n\n',1)[-1] if '\n\n' in c['text'] else c['text']) for c in group)) for page,group in by_page.items()}
    evidence_pages=Counter();tags=Counter();splits=Counter();valid=[]
    for row in rows:
        ok=_schema(row,errors)
        if not isinstance(row,dict):continue
        qid=row.get('question_id')
        if isinstance(qid,str):
            if qid in seen:errors.append(f'{qid}: duplicate question_id')
            seen.add(qid)
        if not ok:continue
        valid.append(row);tags.update(row['tags']);splits[row['split']]+=1
        for snippet in row['evidence_snippets']:
            query=normalize_evidence(snippet);matches=[chunks[i] for i,t in enumerate(normalized) if query in t]
            pages=sorted({c['page'] for c in matches})
            for page in pages:evidence_pages[page]+=1
            spans=not matches and any(query in text for text in page_text.values())
            result['snippets'].append({'question_id':qid,'snippet':snippet,'matches':len(matches),'pages':pages,'spans_boundary':spans})
            if not matches:errors.append(f'{qid}: snippet has zero matching chunks'+(' and spans a chunk boundary' if spans else ''))
            if len(matches)>=4:warnings.append(f'{qid}: snippet matches {len(matches)} chunks; human review')
        if not row['answerable']:
            for probe in row.get('absent_probes',[]):
                query=normalize_evidence(probe);matches=[c for i,c in enumerate(chunks) if query in normalized[i]]
                locations=[{'page':c['page'],'chunk_id':c['id']} for c in matches]
                crossing=[page for page,text in page_text.items() if query in text and not any(c['page']==page for c in matches)]
                locations.extend({'page':page,'chunk_id':None,'crosses_boundary':True} for page in crossing)
                result['probes'].append({'question_id':qid,'probe':probe,'matches':len(matches),'locations':locations})
                if locations:warnings.append(f'{qid}: absent probe has {len(matches)} chunk hits and {len(crossing)} cross-boundary page hits; human review')
    result['summary']={'total':len(rows),'valid':len(valid),'follow_up_turns':sum(r['turn']>1 for r in valid),
                       'unanswerable':sum(not r['answerable'] for r in valid),'tags':dict(sorted(tags.items())),
                       'splits':dict(sorted(splits.items())),'evidence_per_page':dict(sorted(evidence_pages.items()))}
    return result


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--gold-dir',default='eval/gold');parser.add_argument('--parsed-dir',default='data/parsed')
    args=parser.parse_args()
    try:result=validate_questions(load_gold(args.gold_dir),load_chunks(args.parsed_dir))
    except (OSError,ValueError,json.JSONDecodeError) as exc:
        print('Validation error:',exc);return 1
    print(json.dumps(result,indent=2,ensure_ascii=True))
    return int(bool(result['errors']))


if __name__=='__main__':
    raise SystemExit(main())

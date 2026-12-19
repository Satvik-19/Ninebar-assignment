"""Prepare a hash manifest; implementation commit must be supplied after review."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sqlite3
import subprocess

from app.conversation.rewrite import PROMPT_V2,PARAMS
from app.generation.answer import build_grounded_prompt_v3


def sha(data):return hashlib.sha256(data).hexdigest()


def content(path,commit):
    return path.read_bytes() if commit=='PENDING' else subprocess.check_output(['git','show',commit+':'+path.as_posix()])


def digest_files(paths,commit):
    entries=[(p.as_posix(),sha(content(p,commit))) for p in sorted(paths)]
    return sha(json.dumps(entries,ensure_ascii=False,separators=(',',':')).encode()),entries


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--implementation-commit',default='PENDING')
    p.add_argument('--output',default='eval/results/FREEZE.md')
    args=p.parse_args()
    if args.implementation_commit!='PENDING':
        if not re.fullmatch('[0-9a-f]{40}',args.implementation_commit):p.error('Use the full implementation commit hash')
        subprocess.run(['git','cat-file','-e',args.implementation_commit+'^{commit}'],check=True)
        if subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip()!=args.implementation_commit:
            p.error('Implementation commit must be the current HEAD before the separate freeze commit')
        for path in ('app','eval','data','Makefile','requirements.txt'):
            dirty=subprocess.check_output(['git','status','--porcelain','--',path],text=True).splitlines()
            if any(not line.endswith('eval/results/FREEZE.md') for line in dirty):
                p.error('Commit implementation changes before freezing; uncommitted path: '+path)
    raw,rawlist=digest_files(Path('data/raw').glob('*.html'),args.implementation_commit)
    parsed,parsedlist=digest_files(Path('data/parsed').glob('*.md'),args.implementation_commit)
    gold,goldlist=digest_files(Path('eval/gold').glob('*.json'),args.implementation_commit)
    rows=[q for f in Path('eval/gold').glob('*.json') for q in json.loads(f.read_text(encoding='utf-8-sig'))]
    splits={s:sha(json.dumps(sorted((q for q in rows if q['split']==s),key=lambda q:q['question_id']),ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()) for s in ('dev','test')}
    manifest=sha(content(Path('data/manifest.json'),args.implementation_commit));chunker=sha(content(Path('app/ingestion/chunker.py'),args.implementation_commit))
    meta=json.loads(Path('.qdrant/meta.json').read_text(encoding='utf8'))['collections']['raspberry_pi']['vectors']
    if meta['distance'].lower()!='cosine' or meta['size']!=384:raise ValueError('Unexpected vector index configuration')
    index=sqlite3.connect('file:.qdrant/collection/raspberry_pi/storage.sqlite?mode=ro',uri=True)
    try:count=index.execute('select count(*) from points').fetchone()[0]
    finally:index.close()
    lines=['# Evaluation freeze manifest','',f'Implementation commit: {args.implementation_commit}',
        'Freeze commit: recorded separately in final evaluation metadata; this file does not reference itself.',
        'Status: '+('PREPARATORY — commit the implementation and regenerate before the freeze commit.' if args.implementation_commit=='PENDING' else 'Ready for human review and a separate freeze commit.'),
        '', 'Model: gemini-3.5-flash-lite (human configured).',
        'Rewrite settings: '+json.dumps(PARAMS,sort_keys=True),
        'Answer settings: '+json.dumps({'temperature':0,'maxOutputTokens':512,'responseMimeType':'application/json'},sort_keys=True),
        'Seed: omitted; the current Gemini transport does not accept a seed parameter.',
        'V2 rewrite prompt SHA-256: '+sha(PROMPT_V2.encode()),
        'V3 answer prompt template SHA-256 (question sentinel and no evidence/history): '+sha(build_grounded_prompt_v3('__QUESTION__',[],[]).encode()),
        'V3 answer implementation source SHA-256: '+sha(content(Path('app/generation/answer.py'),args.implementation_commit)),
        'Frozen rewrite source SHA-256: '+sha(content(Path('app/conversation/rewrite.py'),args.implementation_commit)),
        'Row B retrieval composition SHA-256: '+sha(content(Path('app/conversation/row_b.py'),args.implementation_commit)),
        'Dense retrieval source SHA-256: '+sha(content(Path('app/retrieval/dense.py'),args.implementation_commit)),
        'Vector store source SHA-256: '+sha(content(Path('app/retrieval/vector_store.py'),args.implementation_commit)),
        'Model configuration source SHA-256: '+sha(content(Path('app/generation/config.py'),args.implementation_commit)),
        'LLM cache identity source SHA-256: '+sha(content(Path('app/generation/cache.py'),args.implementation_commit)),
        'Abstention safeguard source SHA-256: '+sha(content(Path('app/generation/abstention.py'),args.implementation_commit)),
        'Regression gate source SHA-256: '+sha(content(Path('eval/dev_gate.py'),args.implementation_commit)),
        'Citation validator source SHA-256: '+sha(content(Path('app/generation/citations.py'),args.implementation_commit)),
        'Extraction fallback source SHA-256: '+sha(content(Path('app/generation/extractive.py'),args.implementation_commit)),
        'Score threshold: 0.60 (strictly below top cosine score).',
        'Row A dev Recall@5 gate: 0.80.',
        'Corpus manifest SHA-256: '+manifest,'Chunker source SHA-256: '+chunker,
        'Frozen Row A result SHA-256: '+sha(content(Path('eval/results/row_a.json'),args.implementation_commit)),
        'Official runner source SHA-256: '+sha(content(Path('eval/official.py'),args.implementation_commit)),
        'Shared evaluation source SHA-256: '+sha(content(Path('eval/integrated_dev.py'),args.implementation_commit)),
        'Makefile SHA-256: '+sha(content(Path('Makefile'),args.implementation_commit)),
        'Raw files aggregate SHA-256: '+raw,'Parsed files aggregate SHA-256: '+parsed,
        'Gold files aggregate SHA-256: '+gold,'Dev split canonical SHA-256: '+splits['dev'],'Test split canonical SHA-256: '+splits['test'],
        'Aggregate hashes encode sorted [path, SHA-256] pairs as compact UTF-8 JSON; committed freezes hash Git blob bytes.',
        'Retrieval: local BAAI/bge-small-en-v1.5, dense top-5, existing DenseRetriever; B uses V2, B-offline uses the frozen rule helper.',
        'Index: embedded Qdrant, cosine, dimension '+str(meta['size'])+', uuid5(chunk_id); observed points: '+str(count)+'. Re-ingestion and snapshot verification must pass.',
        'Evaluation: separate dev/test, prior four teacher-forced turns, V3 common answer generator, 1,000 question-level bootstrap samples, seed 0.',
        'Model weights revision recorded in D-004; runtime machine/index timings are not byte-reproducible.',
        '', '## File hashes','']
    for title,entries in [('Raw',rawlist),('Parsed',parsedlist),('Gold',goldlist)]:
        lines+=['### '+title,'']+[f'- `{name}`: `{value}`' for name,value in entries]+['']
    Path(args.output).write_text('\n'.join(lines)+'\n',encoding='utf8',newline='\n')
    print('Freeze manifest prepared:',args.output,'implementation:',args.implementation_commit)


if __name__=='__main__':main()

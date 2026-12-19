"""Run a retrieval row and write relevance, latency and failure reports."""
import argparse
import json
import math
import os
import platform
from pathlib import Path
import re
from time import perf_counter

from app.evaluation.normalization import normalize_evidence
from eval.metrics import score_question, summarize

DEFAULT_MIN_RECALL_AT_5 = 0.80


def percentile(values,p):
    if not values:return None
    values=sorted(values);pos=(len(values)-1)*p;lo=math.floor(pos);hi=math.ceil(pos)
    return values[lo]+(values[hi]-values[lo])*(pos-lo)


def machine_specs():
    result={'os':platform.platform(),'architecture':platform.machine(),
            'cpu':platform.processor() or os.environ.get('PROCESSOR_IDENTIFIER','unknown'),
            'logical_cpus':os.cpu_count(),'python':platform.python_version()}
    try:
        if os.name=='nt':
            import ctypes
            class MemoryStatus(ctypes.Structure):
                _fields_=[('length',ctypes.c_ulong),('load',ctypes.c_ulong),('total',ctypes.c_ulonglong),
                          ('available',ctypes.c_ulonglong),('total_page',ctypes.c_ulonglong),('available_page',ctypes.c_ulonglong),
                          ('total_virtual',ctypes.c_ulonglong),('available_virtual',ctypes.c_ulonglong),('available_extended',ctypes.c_ulonglong)]
            status=MemoryStatus();status.length=ctypes.sizeof(status)
            if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(status)):result['ram_bytes']=status.total
        elif hasattr(os,'sysconf'):
            result['ram_bytes']=os.sysconf('SC_PAGE_SIZE')*os.sysconf('SC_PHYS_PAGES')
    except (OSError,ValueError,AttributeError):pass
    return result


def failure_report(questions,details,corpus_chunks):
    by_id={q['question_id']:q for q in questions}
    misses=[d for d in details if d['metrics'] is not None and (d['metrics']['recall@5']<1 or d['metrics']['hit@1']<1)]
    def pick(followup,count):
        candidates=[d for d in misses if ('follow-up' in by_id[d['question_id']]['tags'])==followup]
        return sorted(candidates,key=lambda d:(d['metrics']['recall@5'],d['metrics']['mrr'],d['question_id']))[:count]
    lines=['# Row A: raw retrieval misses','','Misses include incomplete Recall@5 or no Hit@1; ordered by Recall@5, then MRR, then question ID. No interpretation.','']
    for title,selected in [('Follow-up misses',pick(True,5)),('Standalone misses',pick(False,2))]:
        lines.extend(['## '+title,''])
        if not selected:lines.extend(['No misses in this category.',''])
        for detail in selected:
            question=by_id[detail['question_id']]
            lines.extend(['### '+detail['question_id'],'',f"Query: {question['question']}",'','Top 3 retrieved chunks:'])
            for chunk in detail['retrieved'][:3]:
                lines.append('- '+chunk['chunk_id']+' | '+' > '.join(chunk.get('heading_path',[])))
            lines.extend(['','Gold snippet locations:'])
            for snippet in question['evidence_snippets']:
                needle=normalize_evidence(snippet)
                matches=[c for c in corpus_chunks if needle in normalize_evidence(c['text'])]
                lines.append('- Snippet: '+snippet.replace('\n',' '))
                for chunk in matches:
                    heading=chunk['text'].split('\n\n',1)[0].replace('\n',' ')
                    lines.append('  - '+chunk['id']+' | '+heading)
            lines.append('')
    return '\n'.join(lines)+'\n'


def run_row(questions, retrieve, row_name, output_dir, k=5, bootstrap_samples=1000, seed=0, metadata=None, corpus_chunks=None):
    """Evaluate a retrieval callable; only raw questions and k are sent to it."""
    if not re.fullmatch(r'[A-Za-z0-9_-]+',row_name):raise ValueError('Invalid row name')
    if k<5:raise ValueError('k must be at least 5 for Recall@5')
    evaluated=[];details=[]
    for question in questions:
        if not question['answerable']:continue
        started=perf_counter();response=retrieve(question['question'],k);elapsed=(perf_counter()-started)*1000
        chunks=response['chunks'];texts=[c['text'] for c in chunks];evaluated.append((question,texts))
        latency={**response['latency_ms'],'total':elapsed}
        details.append({'question_id':question['question_id'],'question':question['question'],'turn':question['turn'],
                        'split':question['split'],'tags':question['tags'],'retrieved_chunk_ids':[c['chunk_id'] for c in chunks],
                        'retrieved':[{'chunk_id':c['chunk_id'],'heading_path':c.get('heading_path',[]),'score':c.get('score')} for c in chunks],
                        'latency_ms':latency,'metrics':score_question(question,texts)})
    latencies={stage:{'p50':percentile([d['latency_ms'][stage] for d in details],.5),
                      'p95':percentile([d['latency_ms'][stage] for d in details],.95)} for stage in ('embed','search','total')}
    result={'row':row_name,'n_questions':len(questions),'n_answerable':len(details),'machine':metadata or {},
            'latency_ms':latencies,'bootstrap':{'samples':bootstrap_samples,'seed':seed,'confidence':0.95},
            'summary':summarize(evaluated,bootstrap_samples=bootstrap_samples,seed=seed),'questions':details}
    output_dir=Path(output_dir);output_dir.mkdir(parents=True,exist_ok=True)
    (output_dir/(row_name+'.json')).write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n',encoding='utf-8',newline='\n')
    lines=['# Retrieval evaluation: '+row_name,'',f"Answerable questions: {len(details)}",'',
           'Retrieval relevance only; citation validity and human-reviewed citation support are separate.', 'Follow-up means the gold follow-up tag; other questions, including topic switches, are standalone.', '',
           '| Slice | n | Recall@3 (95% CI) | Recall@5 (95% CI) | MRR (95% CI) | Hit@1 (95% CI) |',
           '| --- | ---: | --- | --- | --- | --- |']
    slices={'overall':result['summary']['overall'],**result['summary']['slices']}
    for name,aggregate in slices.items():
        columns=[f"{aggregate[metric]['mean']:.3f} ({aggregate[metric]['ci95'][0]:.3f}, {aggregate[metric]['ci95'][1]:.3f})" for metric in ('recall@3','recall@5','mrr','hit@1')]
        lines.append('| '+name+' | '+str(aggregate['n'])+' | '+' | '.join(columns)+' |')
    lines.extend(['','## Latency (ms)','','| Stage | p50 | p95 |','| --- | ---: | ---: |'])
    for stage,value in latencies.items():
        lines.append(f"| {stage} | {value['p50']:.3f} | {value['p95']:.3f} |" if value['p50'] is not None else f'| {stage} | n/a | n/a |')
    lines.extend(['','## Machine and run conditions','', '```json',json.dumps(result['machine'],indent=2,ensure_ascii=False),'```',''])
    (output_dir/(row_name+'.md')).write_text('\n'.join(lines),encoding='utf-8',newline='\n')
    if corpus_chunks is not None:
        (output_dir/(row_name+'_failures.md')).write_text(failure_report(questions,details,corpus_chunks),encoding='utf-8',newline='\n')
    return result


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--gold-dir',default='eval/gold');parser.add_argument('--parsed-dir',default='data/parsed');parser.add_argument('--output-dir',default='eval/results')
    parser.add_argument('--min-recall-at-5',type=float,default=os.environ.get('EVAL_MIN_RECALL_AT_5',DEFAULT_MIN_RECALL_AT_5))
    parser.add_argument('--no-gate',action='store_true',help='Run a baseline without a regression gate')
    args=parser.parse_args()
    if args.min_recall_at_5 is None and not args.no_gate:parser.error('Regression threshold is unset; set --min-recall-at-5 after the baseline, or explicitly use --no-gate')
    if args.min_recall_at_5 is not None and not 0<=args.min_recall_at_5<=1:parser.error('Threshold must be between 0 and 1')
    if (Path(args.output_dir)/'row_a.json').exists():parser.error('Row A output exists; choose a new output directory to preserve recorded results')
    from eval.validate_gold import load_gold,load_chunks,validate_questions
    try:
        questions=load_gold(args.gold_dir);corpus=load_chunks(args.parsed_dir);validation=validate_questions(questions,corpus)
        if validation['errors']:
            print('Gold validation failed:')
            for error in validation['errors']:print('-',error)
            return 1
        for warning in validation['warnings']:print('Gold review warning:',warning)
        from app.retrieval.dense import open_local_baseline
        retriever=open_local_baseline(Path.cwd())
        try:
            retriever.retrieve('warmup',5)
            metadata=machine_specs();metadata['run_conditions']='Model and index loaded; one warmup query excluded from timings; no cold-start timings.'
            result=run_row(questions,retriever.retrieve,'row_a',args.output_dir,metadata=metadata,corpus_chunks=corpus)
        finally:retriever.close()
    except (OSError,ValueError) as exc:
        print('Evaluation error:',exc);return 1
    print('Row A complete; answerable questions:',result['summary']['overall']['n'])
    if not args.no_gate:
        dev=result['summary']['slices'].get('split:dev')
        if not dev or dev['recall@5']['mean'] is None:print('Cannot gate: no answerable dev questions');return 1
        if dev['recall@5']['mean']<args.min_recall_at_5:print('Regression gate failed on dev Recall@5');return 1
    return 0


if __name__=='__main__':
    raise SystemExit(main())

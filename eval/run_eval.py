"""Run an injected retrieval row and write reproducible JSON and Markdown reports."""
import argparse
import json
import os
from pathlib import Path
import re

from eval.metrics import score_question, summarize

# Deliberately unset until a threshold is selected after observing the baseline.
DEFAULT_MIN_RECALL_AT_5 = None


def run_row(questions, retrieve, row_name, output_dir, k=5, bootstrap_samples=1000, seed=0):
    """Evaluate a retrieval callable; only raw questions and k are sent to it."""
    if not re.fullmatch(r'[A-Za-z0-9_-]+',row_name):
        raise ValueError('Invalid row name')
    if k<5:raise ValueError('k must be at least 5 for Recall@5')
    evaluated=[];details=[]
    for question in questions:
        response=retrieve(question['question'],k)
        chunks=response['chunks'];texts=[c['text'] for c in chunks]
        evaluated.append((question,texts))
        details.append({'question_id':question['question_id'],'retrieved_chunk_ids':[c['chunk_id'] for c in chunks],
                        'latency_ms':response['latency_ms'],'metrics':score_question(question,texts)})
    result={'row':row_name,'n_questions':len(questions),'summary':summarize(evaluated,bootstrap_samples=bootstrap_samples,seed=seed),'questions':details}
    output_dir=Path(output_dir);output_dir.mkdir(parents=True,exist_ok=True)
    (output_dir/(row_name+'.json')).write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n',encoding='utf-8',newline='\n')
    overall=result['summary']['overall'];lines=['# Retrieval evaluation: '+row_name,'',f"Answerable questions: {overall['n']}",'','| Metric | Mean | 95% bootstrap CI |','| --- | ---: | --- |']
    for name in ('recall@3','recall@5','mrr','hit@1'):
        metric=overall[name];lines.append(f"| {name} | {metric['mean']} | {metric['ci95']} |")
    lines.extend(['','Retrieval relevance only; citation validity and human-reviewed citation support are separate.',''])
    (output_dir/(row_name+'.md')).write_text('\n'.join(lines),encoding='utf-8',newline='\n')
    return result


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--gold-dir',default='eval/gold')
    parser.add_argument('--parsed-dir',default='data/parsed')
    parser.add_argument('--output-dir',default='eval/results')
    parser.add_argument('--min-recall-at-5',type=float,default=os.environ.get('EVAL_MIN_RECALL_AT_5'))
    parser.add_argument('--no-gate',action='store_true',help='Run a baseline without a regression gate')
    args=parser.parse_args()
    if args.min_recall_at_5 is None and not args.no_gate:
        parser.error('Regression threshold is unset; set --min-recall-at-5 after the baseline, or explicitly use --no-gate')
    if args.min_recall_at_5 is not None and not 0<=args.min_recall_at_5<=1:
        parser.error('Threshold must be between 0 and 1')
    from eval.validate_gold import load_gold,load_chunks,validate_questions
    try:
        questions=load_gold(args.gold_dir)
        validation=validate_questions(questions,load_chunks(args.parsed_dir))
        if validation['errors']:
            print('Gold validation failed:')
            for error in validation['errors']:print('-',error)
            return 1
        for warning in validation['warnings']:print('Gold review warning:',warning)
        from app.retrieval.dense import open_local_baseline
        retriever=open_local_baseline(Path.cwd())
        try:result=run_row(questions,retriever.retrieve,'A',args.output_dir)
        finally:retriever.close()
    except (OSError,ValueError) as exc:
        print('Evaluation error:',exc);return 1
    print('Row A complete; answerable questions:',result['summary']['overall']['n'])
    if not args.no_gate:
        # Gate only on dev, so the test split is never used to select a threshold.
        dev=result['summary']['slices'].get('split:dev')
        if not dev or dev['recall@5']['mean'] is None:
            print('Cannot gate: no answerable dev questions');return 1
        if dev['recall@5']['mean']<args.min_recall_at_5:
            print('Regression gate failed on dev Recall@5');return 1
    return 0


if __name__=='__main__':
    raise SystemExit(main())

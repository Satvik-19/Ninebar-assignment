"""Run an injected retrieval row and write reproducible JSON and Markdown reports."""
import json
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
    print('No retrieval row configured yet; the regression threshold is unset.')
    return 1


if __name__=='__main__':
    raise SystemExit(main())

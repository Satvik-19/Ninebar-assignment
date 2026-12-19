"""Show score and regression gate consequences on development data only."""
import json
from pathlib import Path

from eval.validate_gold import load_gold


def main():
    from app.retrieval.dense import open_local_baseline
    questions=[q for q in load_gold('eval/gold') if q['split']=='dev']
    retriever=open_local_baseline(Path.cwd())
    try:
        rows=[]
        for q in questions:
            chunks=retriever.retrieve(q['question'],5)['chunks']
            rows.append({'id':q['question_id'],'answerable':q['answerable'],'top_score':chunks[0]['score'] if chunks else None})
    finally:retriever.close()
    baseline=json.loads(Path('eval/results/row_a.json').read_text(encoding='utf8'))
    dev=[q for q in baseline['questions'] if q['split']=='dev']
    recall=sum(q['metrics']['recall@5'] for q in dev)/len(dev)
    lines=['# Dev threshold decision tables','','No threshold is selected. Cosine similarity is not a probability.','','## Score-only abstention candidates','','| Candidate | Coverage | Precision | Recall | Predicted abstentions (question IDs) |','| ---: | ---: | ---: | ---: | --- |']
    for t in (0.0,.2,.3,.4,.5,.6,.7,.8):
        abstain=[r for r in rows if r['top_score'] is None or r['top_score']<t]
        tp=sum(not r['answerable'] for r in abstain);pos=sum(not r['answerable'] for r in rows)
        fmt=lambda v:'n/a' if v is None else f'{v:.3f}'
        lines.append(f"| {t:.2f} | {1-len(abstain)/len(rows):.3f} | {fmt(tp/len(abstain) if abstain else None)} | {fmt(tp/pos if pos else None)} | "+(', '.join(r['id'] for r in abstain) or 'none')+' |')
    lines+=['','## Regression-gate candidates','',f'The existing gate compares aggregate dev Recall@5, {recall:.3f}, to the threshold. The question IDs below are underlying per-question misses, not separate gates.','','| Candidate | Aggregate consequence | Questions with Recall@5 below 1 |','| ---: | --- | --- |']
    misses=', '.join(q['question_id'] for q in dev if q['metrics']['recall@5']<1) or 'none'
    for t in (.6,.7,.8,.85,.9,1.0):lines.append(f'| {t:.2f} | '+('pass' if recall>=t else 'fail')+f' | {misses} |')
    path=Path('eval/results/dev_threshold_decisions.md')
    if path.exists():raise FileExistsError('Refusing to overwrite threshold report')
    path.write_text('\n'.join(lines)+'\n',encoding='utf8')
    print('\n'.join(lines))


if __name__=='__main__':main()

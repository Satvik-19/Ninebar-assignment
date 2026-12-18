"""Prepare human-selected score-threshold candidates from dev questions only."""
from pathlib import Path

CANDIDATES=(0.0,0.2,0.3,0.4,0.5,0.6,0.7,0.8)


def calibrate(rows,thresholds=CANDIDATES):
    if not rows or any(row.get('split')!='dev' for row in rows):
        raise ValueError('Calibration accepts dev rows only')
    output=[]
    for threshold in thresholds:
        predicted=[r['top_score'] is None or r['top_score']<threshold for r in rows]
        tp=sum(pred and not r['answerable'] for pred,r in zip(predicted,rows))
        predicted_abstain=sum(predicted);actual=sum(not r['answerable'] for r in rows)
        output.append({'threshold':threshold,'coverage':1-predicted_abstain/len(rows),
                       'abstention_precision':tp/predicted_abstain if predicted_abstain else None,
                       'abstention_recall':tp/actual if actual else None,
                       'abstentions':predicted_abstain,'true_abstentions':tp})
    return output


def main():
    from eval.validate_gold import load_gold
    from app.retrieval.dense import open_local_baseline
    # Read only split, question and answerable for dev; never score or inspect test outcomes.
    rows=[{'split':'dev','question':r['question'],'answerable':r['answerable']}
          for r in load_gold('eval/gold') if r['split']=='dev']
    retriever=open_local_baseline(Path.cwd())
    try:
        for row in rows:
            chunks=retriever.retrieve(row['question'],5)['chunks']
            row['top_score']=chunks[0]['score'] if chunks else None
    finally:retriever.close()
    results=calibrate(rows)
    lines=['# Dev-only abstention calibration','','Score-only safeguard; not generation quality. No threshold selected.',
           f"Dev questions: {len(rows)}; unanswerable: {sum(not r['answerable'] for r in rows)}.",
           'Cosine similarity is not a probability. A candidate abstains when the top score is below it.','',
           '| Threshold | Coverage | Abstention precision | Abstention recall | Abstentions |','| ---: | ---: | ---: | ---: | ---: |']
    def fmt(value):return 'n/a' if value is None else f'{value:.3f}'
    for row in results:lines.append(f"| {row['threshold']:.2f} | {fmt(row['coverage'])} | {fmt(row['abstention_precision'])} | {fmt(row['abstention_recall'])} | {row['abstentions']} |")
    lines+=['','Candidates were fixed in advance; test questions and outcomes were not used.','']
    path=Path('eval/results/abstention_dev.md');path.parent.mkdir(parents=True,exist_ok=True);path.write_text('\n'.join(lines),encoding='utf-8',newline='\n')
    print('\n'.join(lines))
    return 0


if __name__=='__main__':raise SystemExit(main())

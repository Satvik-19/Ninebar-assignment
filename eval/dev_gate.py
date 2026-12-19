"""Offline dev-only A/B/B-offline evaluation and approved Row A regression gate."""
from pathlib import Path

from app.generation.abstention import DEFAULT_RETRIEVAL_THRESHOLD
from app.generation.cache import LLMCache
from eval.integrated_dev import evaluate
from eval.run_eval import DEFAULT_MIN_RECALL_AT_5
from eval.validate_gold import load_gold


def main():
    from app.retrieval.dense import open_local_baseline
    questions=[q for q in load_gold('eval/gold') if q['split']=='dev']
    # Use the model of the frozen committed dev recordings; no API key is read.
    import json
    records=sorted(Path('cache/rewrite_dev_v2').glob('*.json'))
    if not records:raise RuntimeError('Missing official rewrite replay recordings')
    model=json.loads(records[0].read_text(encoding='utf8'))['model']
    rewrites=LLMCache('cache/rewrite_dev_v2',replay=True)
    answers=LLMCache('cache/answer_grounding_v3_dev',replay=True)
    retriever=open_local_baseline(Path.cwd())
    try:
        retriever.retrieve('warmup',5)
        result=evaluate(questions,retriever,rewrites,answers,model,modes=('A','B'),prompt_version=3,threshold=DEFAULT_RETRIEVAL_THRESHOLD)
        result.update(evaluate(questions,retriever,None,None,model,modes=('B-offline',),threshold=DEFAULT_RETRIEVAL_THRESHOLD))
    finally:retriever.close()
    for row in ('A','B','B-offline'):
        item=result[row]; score=item['retrieval']['overall']['recall@5']['mean']
        print(f"{row}: answerable n={item['retrieval']['overall']['n']}, Recall@5={score:.3f}, answer mode={item['answer_mode']}")
    score=result['A']['retrieval']['overall']['recall@5']['mean']
    print(f'Row A dev Recall@5 gate: {score:.3f} >= {DEFAULT_MIN_RECALL_AT_5:.2f}: '+('PASS' if score>=DEFAULT_MIN_RECALL_AT_5 else 'FAIL'))
    return 0 if score>=DEFAULT_MIN_RECALL_AT_5 else 1


if __name__=='__main__':raise SystemExit(main())

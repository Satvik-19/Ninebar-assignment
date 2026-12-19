"""Compare frozen row A with rewritten dense retrieval on dev only."""
import argparse
from collections import Counter
import json
from pathlib import Path
from statistics import mean
from time import perf_counter

from app.conversation.row_b import retrieve_row_b
from app.conversation.rewrite import rule_based_result
from eval.metrics import bootstrap_ci, score_question, summarize
from eval.run_eval import percentile
from eval.validate_gold import load_gold


def evaluate(questions, retriever, cache, model, baseline, prompt_version=2, offline=False):
    """Evaluate only explicitly dev-tagged questions; preserve the old row A."""
    if any(q.get('split') != 'dev' for q in questions):
        raise ValueError('This runner accepts dev questions only')
    old = {d['question_id']: d for d in baseline['questions'] if d['split'] == 'dev'}
    rows, details = [], []
    for q in questions:
        history = [{'q': t['q'], 'a': t['a']} for t in q.get('gold_history', [])][-4:]
        if offline:
            start = perf_counter()
            rewrite = rule_based_result(q['question'], history)
            rewrite_ms = (perf_counter() - start) * 1000
            retrieved = retriever.retrieve(rewrite.query, 5)
            b = {'rewritten_query': rewrite.query, 'rewrite_source': rewrite.source, 'fallback_reason': rewrite.fallback_reason,
                 'chunks': retrieved['chunks'], 'latency_ms': {**retrieved['latency_ms'], 'rewrite': rewrite_ms}}
        else:
            b = retrieve_row_b(q['question'], history, retriever, cache, model, 5, prompt_version)
        texts = [c['text'] for c in b['chunks']]
        score = score_question(q, texts)
        if q['answerable']:
            rows.append((q, texts))
        details.append({'question_id': q['question_id'], 'question': q['question'], 'history': history,
                        'tags': q['tags'], 'answerable': q['answerable'], 'rewrite': b['rewritten_query'],
                        'rewrite_source': b['rewrite_source'], 'fallback_reason': b['fallback_reason'],
                        'retrieved': b['chunks'], 'latency_ms': b['latency_ms'], 'metrics': score,
                        'row_a_metrics': old[q['question_id']]['metrics'] if q['answerable'] else None,
                        'row_a_retrieved_ids': old[q['question_id']]['retrieved_chunk_ids'] if q['answerable'] else []})
    def aggregate(subset):
        result = {'n': len(subset)}
        for metric in ('recall@3', 'recall@5', 'mrr', 'hit@1'):
            values = [d['row_a_metrics'][metric] for d in subset]
            result[metric] = {'mean': mean(values) if values else None,
                              'ci95': bootstrap_ci(values, samples=1000, seed=0)}
        return result
    answerable = [d for d in details if d['answerable']]
    a = {'overall': aggregate(answerable),
         'follow-up': aggregate([d for d in answerable if 'follow-up' in d['tags']]),
         'standalone': aggregate([d for d in answerable if 'follow-up' not in d['tags']])}
    sources = Counter(d['rewrite_source'] for d in details)
    timing = {}
    for source in sorted(sources):
        values = [d['latency_ms']['rewrite'] for d in details if d['rewrite_source'] == source]
        timing[source] = {'n': len(values), 'p50_ms': percentile(values, .5), 'p95_ms': percentile(values, .95)}
    return {'split': 'dev', 'n': len(details), 'row_a': a, 'row_b': summarize(rows),
            'rewrite_sources': dict(sources), 'rewrite_latency_by_source': timing, 'questions': details}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--live', action='store_true')
    parser.add_argument('--output', default='eval/results/row_b_dev.json')
    parser.add_argument('--prompt-version', type=int, choices=(1, 2), default=2)
    parser.add_argument('--offline', action='store_true', help='Evaluate the existing rule-based helper')
    args = parser.parse_args()
    if Path(args.output).exists():
        parser.error('Output already exists; choose a new path to preserve recorded results')
    from app.retrieval.dense import open_local_baseline
    if args.live and args.offline:
        parser.error('--live and --offline cannot be combined')
    cache, model = None, None
    if not args.offline:
        from app.generation.cache import LLMCache
        from app.generation.config import load_settings
        from app.generation.gemini import GeminiTransport
        settings = load_settings()
        model = settings['model']
        transport = GeminiTransport(settings['api_key']) if args.live else None
        cache_dir = 'cache/rewrite_dev' if args.prompt_version == 1 else 'cache/rewrite_dev_v2'
        cache = LLMCache(cache_dir, replay=not args.live, transport=transport)
    questions = [q for q in load_gold('eval/gold') if q['split'] == 'dev']
    baseline = json.loads(Path('eval/results/row_a.json').read_text(encoding='utf-8'))
    retriever = open_local_baseline(Path.cwd())
    try:
        retriever.retrieve('warmup', 5)
        result = evaluate(questions, retriever, cache, model, baseline, args.prompt_version, args.offline)
        if args.live and any(d['fallback_reason'] for d in result['questions']):
            raise RuntimeError('Live rewrite failed or was malformed; recorded entries were preserved, no result written')
    finally:
        retriever.close()
    result['rewrite_mode'] = 'rule_based' if args.offline else 'llm_v' + str(args.prompt_version)
    Path(args.output).write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print('Dev-only evaluation complete:', result['n'], 'questions;', result['rewrite_sources'])


if __name__ == '__main__':
    main()

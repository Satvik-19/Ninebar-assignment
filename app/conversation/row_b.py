"""Compose query rewriting with the unchanged dense retrieval interface."""
from time import perf_counter

from app.conversation.rewrite import rewrite_query


def retrieve_row_b(question, history, retriever, cache, model, k=5, prompt_version=2):
    started = perf_counter()
    rewrite = rewrite_query(question, history, cache, model, prompt_version=prompt_version)
    rewrite_ms = (perf_counter() - started) * 1000
    result = retriever.retrieve(rewrite.query, k)
    return {'question': question, 'rewritten_query': rewrite.query,
            'rewrite_source': rewrite.source, 'fallback_reason': rewrite.fallback_reason,
            'chunks': result['chunks'], 'latency_ms': {**result['latency_ms'], 'rewrite': rewrite_ms}}

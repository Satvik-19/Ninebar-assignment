"""Retrieval relevance metrics; snippets are compared with shared normalization."""
import math
import random
from statistics import mean

from app.evaluation.normalization import normalize_evidence


def score_question(question, retrieved):
    """Score one answerable question against the ordered list of chunk texts."""
    if not question['answerable']:
        return None
    snippets=[normalize_evidence(x) for x in question['evidence_snippets']]
    if not snippets or any(not s for s in snippets):
        raise ValueError('Answerable questions require nonempty evidence snippets')
    texts=[normalize_evidence(x) for x in retrieved]
    def covered(k):
        return sum(any(snippet in chunk for chunk in texts[:k]) for snippet in snippets)
    first=next((i for i,chunk in enumerate(texts,1) if any(s in chunk for s in snippets)),None)
    return {'recall@3':covered(3)/len(snippets),'recall@5':covered(5)/len(snippets),
            'hit@1':float(covered(1)>0),'mrr':1/first if first else 0.0}


def bootstrap_ci(values, confidence=0.95, samples=1000, seed=0):
    """Percentile bootstrap interval over questions, reproducible with a seed."""
    if not values:
        return None
    if not 0 < confidence < 1 or samples < 1:
        raise ValueError('Invalid bootstrap configuration')
    rng=random.Random(seed);n=len(values)
    means=sorted(mean(rng.choice(values) for _ in range(n)) for _ in range(samples))
    def quantile(p):
        pos=(len(means)-1)*p;lo=math.floor(pos);hi=math.ceil(pos)
        return means[lo]+(means[hi]-means[lo])*(pos-lo)
    tail=(1-confidence)/2
    return (quantile(tail),quantile(1-tail))


def summarize(rows, bootstrap_samples=1000, seed=0):
    """Aggregate question-level metrics and independent tag/turn/split slices."""
    groups={'overall':[]}
    for question,retrieved in rows:
        score=score_question(question,retrieved)
        if score is None:
            continue
        groups['overall'].append(score)
        labels={'tag:'+tag for tag in question.get('tags',[])}
        labels.add('turn:'+('follow-up' if 'follow-up' in question.get('tags',[]) else 'standalone'))
        labels.add('split:'+question['split'])
        for label in labels:
            groups.setdefault(label,[]).append(score)
    def aggregate(scores):
        out={'n':len(scores)}
        for metric in ('recall@3','recall@5','mrr','hit@1'):
            values=[row[metric] for row in scores]
            out[metric]={'mean':mean(values) if values else None,
                         'ci95':bootstrap_ci(values,samples=bootstrap_samples,seed=seed)}
        return out
    return {'overall':aggregate(groups.pop('overall')),
            'slices':{key:aggregate(value) for key,value in sorted(groups.items())}}

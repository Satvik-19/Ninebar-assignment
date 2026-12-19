"""Score safeguard; cosine similarity is a similarity score, not a probability."""
import math

DEFAULT_RETRIEVAL_THRESHOLD = 0.60


def should_abstain(chunks,threshold=None):
    """Use a human-selected threshold, or abstain if no evidence was retrieved."""
    if not chunks:return True
    if threshold is None:return False
    if not isinstance(threshold,(int,float)) or not math.isfinite(threshold) or not -1<=threshold<=1:
        raise ValueError('Cosine threshold must be finite and between -1 and 1')
    scores=[c.get('score') for c in chunks]
    if any(not isinstance(score,(int,float)) or not math.isfinite(score) for score in scores):
        raise ValueError('A finite retrieval score is required when threshold is configured')
    return max(scores)<threshold

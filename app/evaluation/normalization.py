"""Shared evaluation normalization for matching human evidence snippets."""


def normalize_evidence(text):
    """Lowercase and collapse whitespace without changing other characters."""
    return ' '.join(text.lower().split())

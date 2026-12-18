# Evaluation

## Design and experiment matrix

## Human-owned gold and teacher-forced history

## Retrieval relevance

For answerable questions, Recall@k counts the fraction of evidence snippets found in the first k chunks; Hit@1 indicates any snippet in the first chunk; reciprocal rank is the inverse rank of the first chunk containing any snippet, or zero on a miss. MRR averages reciprocal ranks within the retrieved list. Unanswerable questions are excluded. Slice by tag, standalone/follow-up, and dev/test. Each aggregate reports n and a seeded 95% question-level percentile bootstrap interval; small samples and overlapping intervals can make differences uncertain.

## Citation validity

Not yet implemented; validity is separate from retrieval relevance and citation support.

## Human-reviewed citation support

Not yet reviewed. Human support review is separate from automatic citation validity and retrieval relevance.

## Answer correctness and abstention

## Latency and environment

## Sample sizes and uncertainty

The runner reports n and 95% bootstrap intervals; no real evaluation has run. Extractive answers are grounded by construction, so answer-quality comparisons require cached LLM runs. An honest null result is acceptable.

## Failure analysis

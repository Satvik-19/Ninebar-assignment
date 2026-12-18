# Evaluation

## Design and experiment matrix

## Human-owned gold and teacher-forced history

## Retrieval relevance

For answerable questions, Recall@k counts the fraction of evidence snippets found in the first k chunks; Hit@1 indicates any snippet in the first chunk; reciprocal rank is the inverse rank of the first chunk containing any snippet, or zero on a miss. MRR averages reciprocal ranks within the retrieved list. Unanswerable questions are excluded. Slice by tag, standalone/follow-up, and dev/test. Follow-up means the human gold `follow-up` tag; questions without it, including topic switches, are standalone. Each aggregate reports n and a seeded 95% question-level percentile bootstrap interval; small samples and overlapping intervals can make differences uncertain.

## Citation validity

Not yet implemented; validity is separate from retrieval relevance and citation support.

## Human-reviewed citation support

Not yet reviewed. Human support review is separate from automatic citation validity and retrieval relevance.

## Answer correctness and abstention

## Latency and environment

## Sample sizes and uncertainty

The runner reports n and 95% bootstrap intervals. Row A on the human-reviewed gold has 49 answerable questions; see `eval/results/row_a.md` for overall, dev/test, standalone/follow-up, and per-tag results. Extractive-mode answers are grounded by construction, so real answer-quality comparisons require cached LLM runs. An honest null result is acceptable.

## Failure analysis

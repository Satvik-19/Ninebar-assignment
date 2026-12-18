# Evaluation

## Design and experiment matrix

## Human-owned gold and teacher-forced history

## Retrieval relevance

For answerable questions, Recall@k counts the fraction of evidence snippets found in the first k chunks; Hit@1 indicates any snippet in the first chunk; reciprocal rank is the inverse rank of the first chunk containing any snippet, or zero on a miss. MRR averages reciprocal ranks within the retrieved list. Unanswerable questions are excluded. Slice by tag, standalone/follow-up, and dev/test. Follow-up means the human gold `follow-up` tag; questions without it, including topic switches, are standalone. Each aggregate reports n and a seeded 95% question-level percentile bootstrap interval; small samples and overlapping intervals can make differences uncertain.

### Committed Row A result

On 49 answerable questions, Recall@3 is 0.592, Recall@5 0.673, MRR 0.505, and Hit@1 0.388. On the 21 questions tagged follow-up, these are 0.190, 0.286, 0.186, and 0.143 respectively. The original confidence intervals, dev/test slices, and per-tag results remain in `eval/results/row_a.md`; these are retrieval relevance only.

## Citation validity

The generator flags malformed or unretrieved markers, removes invalid markers, and flags missing citations on answers and partial answers. The generation evaluator reports invalid and missing citations separately. In the 57-question cached Gemini replay, 12 responses contained malformed grouped markers such as `[1, 2]`; after those markers were removed, 9 responses had no required valid citation. These counts are validity findings, not claim-support judgments. Validity is separate from retrieval relevance and human-reviewed citation support.

## Human-reviewed citation support

Not yet reviewed. Human support review is separate from automatic citation validity and retrieval relevance.

## Answer correctness and abstention

The generation evaluator reports expected-fact coverage separately from citation signals, and reports abstention precision/recall. The dev-only score-safeguard candidates are in `eval/results/abstention_dev.md`; no threshold has been selected, and test outcomes were not used in calibration. Cosine similarity is not a probability. The LLM instruction and retrieval-score safeguard are separate. The extractive fallback is explicitly labeled, conservative, and cannot determine semantic support reliably.

## Latency and environment

## Sample sizes and uncertainty

The runner reports n and 95% bootstrap intervals. Row A on the human-reviewed gold has 49 answerable questions; see `eval/results/row_a.md` for overall, dev/test, standalone/follow-up, and per-tag results. Extractive-mode answers are grounded by construction, so real answer-quality comparisons require cached LLM runs. An honest null result is acceptable.

## Failure analysis

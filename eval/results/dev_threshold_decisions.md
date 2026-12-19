# Dev threshold decision tables

No threshold is selected. Cosine similarity is not a probability.

## Score-only abstention candidates

| Candidate | Coverage | Precision | Recall | Predicted abstentions (question IDs) |
| ---: | ---: | ---: | ---: | --- |
| 0.00 | 1.000 | n/a | 0.000 | none |
| 0.20 | 1.000 | n/a | 0.000 | none |
| 0.30 | 1.000 | n/a | 0.000 | none |
| 0.40 | 1.000 | n/a | 0.000 | none |
| 0.50 | 1.000 | n/a | 0.000 | none |
| 0.60 | 1.000 | n/a | 0.000 | none |
| 0.70 | 0.941 | 0.000 | 0.000 | Q-B-03 |
| 0.80 | 0.294 | 0.167 | 0.500 | Q-A-01, Q-A-02, Q-A-03, Q-A-17, Q-A-20, Q-B-02, Q-B-03, Q-B-16, Q-B-17, Q-B-20, Q-C-02, Q-C-07 |

## Regression-gate candidates

The existing gate compares aggregate dev Recall@5, 0.846, to the threshold. The question IDs below are underlying per-question misses, not separate gates.

| Candidate | Aggregate consequence | Questions with Recall@5 below 1 |
| ---: | --- | --- |
| 0.60 | pass | Q-B-03, Q-C-02 |
| 0.70 | pass | Q-B-03, Q-C-02 |
| 0.80 | pass | Q-B-03, Q-C-02 |
| 0.85 | fail | Q-B-03, Q-C-02 |
| 0.90 | fail | Q-B-03, Q-C-02 |
| 1.00 | fail | Q-B-03, Q-C-02 |

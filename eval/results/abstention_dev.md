# Dev-only abstention calibration

Score-only safeguard; not generation quality. No threshold selected.
Dev questions: 17; unanswerable: 4.
Cosine similarity is not a probability. A candidate abstains when the top score is below it.

| Threshold | Coverage | Abstention precision | Abstention recall | Abstentions |
| ---: | ---: | ---: | ---: | ---: |
| 0.00 | 1.000 | n/a | 0.000 | 0 |
| 0.20 | 1.000 | n/a | 0.000 | 0 |
| 0.30 | 1.000 | n/a | 0.000 | 0 |
| 0.40 | 1.000 | n/a | 0.000 | 0 |
| 0.50 | 1.000 | n/a | 0.000 | 0 |
| 0.60 | 1.000 | n/a | 0.000 | 0 |
| 0.70 | 0.941 | 0.000 | 0.000 | 1 |
| 0.80 | 0.294 | 0.167 | 0.500 | 12 |

Candidates were fixed in advance; test questions and outcomes were not used.

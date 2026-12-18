# Retrieval evaluation: row_a

Answerable questions: 49

Retrieval relevance only; citation validity and human-reviewed citation support are separate.
Follow-up means the gold follow-up tag; other questions, including topic switches, are standalone.

| Slice | n | Recall@3 (95% CI) | Recall@5 (95% CI) | MRR (95% CI) | Hit@1 (95% CI) |
| --- | ---: | --- | --- | --- | --- |
| overall | 49 | 0.592 (0.449, 0.714) | 0.673 (0.551, 0.796) | 0.505 (0.397, 0.620) | 0.388 (0.265, 0.531) |
| split:dev | 13 | 0.769 (0.538, 0.923) | 0.846 (0.615, 1.000) | 0.631 (0.438, 0.823) | 0.462 (0.231, 0.694) |
| split:test | 36 | 0.528 (0.361, 0.694) | 0.611 (0.444, 0.750) | 0.459 (0.310, 0.596) | 0.361 (0.194, 0.528) |
| tag:conceptual | 8 | 0.500 (0.125, 0.875) | 0.625 (0.250, 0.875) | 0.260 (0.104, 0.406) | 0.000 (0.000, 0.000) |
| tag:cross-section | 4 | 1.000 (1.000, 1.000) | 1.000 (1.000, 1.000) | 0.875 (0.625, 1.000) | 0.750 (0.250, 1.000) |
| tag:exact-term | 18 | 0.556 (0.333, 0.778) | 0.667 (0.444, 0.889) | 0.553 (0.333, 0.775) | 0.500 (0.278, 0.722) |
| tag:factual | 23 | 0.652 (0.435, 0.826) | 0.696 (0.478, 0.870) | 0.552 (0.378, 0.717) | 0.435 (0.261, 0.652) |
| tag:follow-up | 21 | 0.190 (0.048, 0.381) | 0.286 (0.095, 0.476) | 0.186 (0.048, 0.352) | 0.143 (0.000, 0.286) |
| tag:topic-switch | 2 | 1.000 (1.000, 1.000) | 1.000 (1.000, 1.000) | 0.500 (0.500, 0.500) | 0.000 (0.000, 0.000) |
| turn:follow-up | 21 | 0.190 (0.048, 0.381) | 0.286 (0.095, 0.476) | 0.186 (0.048, 0.352) | 0.143 (0.000, 0.286) |
| turn:standalone | 28 | 0.893 (0.786, 1.000) | 0.964 (0.893, 1.000) | 0.744 (0.619, 0.857) | 0.571 (0.393, 0.750) |

## Latency (ms)

| Stage | p50 | p95 |
| --- | ---: | ---: |
| embed | 13.471 | 21.370 |
| search | 3.230 | 4.552 |
| total | 16.940 | 25.365 |

## Machine and run conditions

```json
{
  "os": "Windows-10-10.0.26300-SP0",
  "architecture": "AMD64",
  "cpu": "AMD64 Family 25 Model 80 Stepping 0, AuthenticAMD",
  "logical_cpus": 12,
  "python": "3.10.11",
  "ram_bytes": 7852855296,
  "run_conditions": "Model and index loaded; one warmup query excluded from timings; no cold-start timings."
}
```

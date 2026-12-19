# Evaluation and reproduction

[Final report](FINAL_REPORT.md) contains the official dev and test results, intervals, latency and failures. The original live test report remains in `eval/results/official_test_live.json`. Its recovered replay is `official_test_recovered_replay.json`.

## Official design

Rows A, B and B-offline share the frozen index, dense ranking, k=5 and V3 answer generator. A searches the original question. B uses the frozen V2 LLM rewrite. B-offline uses deterministic rules. The keyless extractive answerer is a separate fallback and does not contribute to the official common-generator comparison.

The earlier [Row A commit](../eval/results/row_a.md) already recorded the test retrieval aggregate of 0.611 Recall@5 on 36 answerable questions, alongside 0.846 on 13 dev questions. The official three-row reports retain the same baseline aggregate.

The human-owned gold set contains 17 dev and 40 test questions. Rewriting receives up to four preceding gold questions and short answers. Generation receives the original question and prior questions as intent context. Real sessions use generated history. Current gold facts and evidence are not supplied to generation. Retrieval relevance is determined by normalized containment of the labelled snippets in retrieved chunks.

## Measures

- Retrieval uses normalized snippet containment. Recall@k is the fraction of a question's snippets covered, MRR uses the first relevant rank, and Hit@1 checks the first result. Unanswerable questions are excluded.
- Expected-fact coverage matches acceptable phrases in the answer. It is an automated proxy and cannot establish semantic correctness.
- Answer coverage counts non-abstentions. Abstention precision and recall compare predicted abstention with gold unanswerability.
- Structural citation validity checks markers and retrieved source membership. Human citation support checks whether cited passages support claims. The seeded review sheet contains all unanswerable answers and 15 sampled answerable row/question pairs. The owner approved the AI-assisted judgments in the [citation support review](../eval/results/citation_review_sheet.md).
- Intervals use 1,000 question-level percentile bootstrap resamples with seed 0. Stage p50/p95 timings distinguish recorded live execution from replay. Machine and warmup details are in the reports.

## Reproduce without a key

Install dependencies and ingest once as described in the [README](../README.md). Use fresh output paths. These commands read committed recordings and refuse to overwrite reports.

```sh
python -m eval.official --split dev --rows A B B-offline --output /tmp/ninebar-dev-review.json
python -m eval.official --split test --rows A B B-offline --rewrite-recovery eval/results/official_test_rewrite_recovery.json --output /tmp/ninebar-test-review.json
python -m eval.record_demos --output /tmp/ninebar-demo-review.json
python -m eval.dev_gate
```

On PowerShell use a fresh local output path instead of `/tmp`. Set `REPLAY=1` in the environment. Docker Compose provides the baked model and index for offline runtime. Replay misses fail explicitly. The demo command uses the separate demo recordings.

### Docker replay

Build the image once with network access for dependencies and embedding weights. Then run the official rows with networking disabled and no API key. These PowerShell commands save reports to `.scratch/` on the host. Choose fresh filenames for subsequent runs.

```powershell
docker build -t ninebar-review .
New-Item -ItemType Directory -Force .scratch | Out-Null
$review = (Resolve-Path .scratch).Path
docker run --rm --network none -e REPLAY=1 --mount "type=bind,source=$review,target=/review" ninebar-review python -m eval.official --split dev --rows A B B-offline --output /review/dev-review.json
docker run --rm --network none -e REPLAY=1 --mount "type=bind,source=$review,target=/review" ninebar-review python -m eval.official --split test --rows A B B-offline --rewrite-recovery eval/results/official_test_rewrite_recovery.json --output /review/test-review.json
```

The image contains the frozen index and recordings. Container reports retain the freeze hash; Git commit metadata may be absent because the image excludes `.git`.

The recovery manifest derives four observed original-query fallbacks from the live report and canonical cache identities. The original exceptions were not recorded. The manifest cannot establish HTTP statuses or distinguish transport from persistence failures. The [original freeze](../eval/results/FREEZE.md) and [amendment](../eval/results/FREEZE_AMENDMENT.md) retain the experimental identities and document the infrastructure repair.

### Artifact guide

- [Official dev replay](../eval/results/official_dev_replay.json) contains the three-row common-generator dev comparison.
- [Official test recording](../eval/results/official_test_live.json) is the original held-out run. [Recovered test replay](../eval/results/official_test_recovered_replay.json) reproduces its substantive outputs using the [recovery manifest](../eval/results/official_test_rewrite_recovery.json).
- [Row A](../eval/results/row_a.md), [V2 dev rewrites](../eval/results/row_b_v2_dev_replay.json) and [extractive results](../eval/results/extractive_supported_final_dev.json) are earlier development evidence. The extractive results use a different answerer.
- [Recorded demos](../eval/results/demo_replay.json) use real session history. [Citation review](../eval/results/citation_review_sheet.md) records the owner-approved, AI-assisted sample judgments.

Test abstention precision is 0.286 / 0.400 / 0.308 for A / B / B-offline. The 0.60 safeguard caught no unanswerable questions; all true abstentions came from V3. The [final report](FINAL_REPORT.md) separates source counts and mixed recording timings from offline replay timings.

## Review and gates

`make eval` runs the dev regression gate. The frozen Row A Recall@5 threshold is 0.80 and the retrieval-score safeguard is 0.60. Cosine similarity is not a calibrated probability. The gate passed at 0.846 on 13 answerable dev questions.

To generate a new blank review sheet from recorded reports:

```sh
python -m eval.review_sheet eval/results/official_dev_replay.json eval/results/official_test_recovered_replay.json --output /tmp/ninebar-citation-review.md
```

The sample consists of individual answers across rows. The committed review records the owner-approved judgments; the command produces a fresh blank sheet. Existing results are preserved.

`make eval-live` targets B-offline dev answer recording and requires a local key and committed freeze. The existing output path is protected from overwrite. Live calls can vary independently of recorded replay.

## Historical experiments

Earlier [Row A results](../eval/results/row_a.md), [rewrite comparisons](../eval/results/row_b_v2_dev_replay.json), [extractive results](../eval/results/extractive_supported_final_dev.json) and [grounding recordings](../eval/results/grounding_v3_ab_dev_replay.json) preserve development evidence. Extractive B-offline runs used a different answerer and cannot be compared as a common-generator experiment. Dev iterations may make dev results optimistic. No held-out tuning was performed.

## Recorded evidence-utilization failure

For B-offline / Q-B-18, the encoding passage `camera-software:rpicam-apps-rpicam-still-encoders:001` was retrieved at rank 4 and Recall@5 was 1.0. It states that the encoding option determines the format and the output filename does not. The recorded Gemini answer abstained. This is an evidence-utilization failure. The model’s internal reasoning is unknown. See the [citation support review](../eval/results/citation_review_sheet.md) for the owner-approved assessment.

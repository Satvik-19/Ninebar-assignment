# Final evaluation report

## Executive summary

On the frozen held-out set, Row B improved Recall@5 from 61.11% to 83.33% (22.22 percentage points, n=36). On 16 answerable follow-ups it rose from 18.75% to 68.75% (50 points). Expected-fact coverage rose from 57.41% to 79.63%. The retrieval gain is concentrated in contextual questions. The sample is small and intervals are wide.

## Problem and hypothesis

An isolated follow-up can omit the device or attribute needed for retrieval. We tested whether a standalone rewrite improves evidence retrieval while keeping the dense index, ranking and answer generator fixed.

## Experimental design and methodology

The ten frozen pages yield 638 chunks. Dev contains 17 questions (13 answerable); test contains 40 (36 answerable). Gold snippets define relevance by normalized containment. Recall averages the fraction of snippets covered per question, MRR uses the first relevant rank, and Hit@1 checks the first result. Evaluation supplies up to four preceding gold question/short-answer pairs to the rewriter. Generation sees the original question, prior questions and current retrieved evidence. Application sessions use generated turns.

A uses the original query, B the frozen V2 LLM rewrite, and B-offline deterministic rules with labelled augmentation. All official answer comparisons use V3 Gemini recordings. Extractive fallback is evaluated separately. Dev was used during development and may be optimistic. Test results were recorded after freezing. The recovered test replay matches the live report on substantive outputs.

## Results: retrieval and answer quality

Values in brackets are 95% question-level percentile bootstrap intervals (1,000 resamples, seed 0). Retrieval excludes unanswerable questions. Expected-fact coverage uses string matching and cannot establish semantic correctness. Structural citation validity checks source membership and syntax only. The owner-approved citation sample is reported separately in the [support review](../eval/results/citation_review_sheet.md).

| Split / row / slice | Retrieval n | R@3 | R@5 | MRR | Hit@1 | Fact coverage (n) | Answer coverage (n) | Abstain P / R | Valid citations / non-abstaining |
|---|---:|---|---|---|---|---|---|---|---|
| dev A overall | 13 | 0.769 [0.538, 0.923] | 0.846 [0.615, 1.000] | 0.631 [0.438, 0.823] | 0.462 [0.231, 0.694] | 0.769 [0.538, 1.000] (13) | 0.706 [0.471, 0.884] (17) | 0.8 / 1.0 | 12/12 |
| dev A follow-up | 5 | 0.400 [0.000, 0.800] | 0.600 [0.200, 1.000] | 0.340 [0.040, 0.700] | 0.200 [0.000, 0.600] | 0.600 [0.200, 1.000] (5) | 0.800 [0.400, 1.000] (5) | 0.0 / None | 4/4 |
| dev A standalone | 8 | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] | 0.812 [0.625, 0.938] | 0.625 [0.250, 0.875] | 0.875 [0.625, 1.000] (8) | 0.667 [0.417, 0.917] (12) | 1.0 / 1.0 | 8/8 |
| dev B overall | 13 | 0.923 [0.769, 1.000] | 1.000 [1.000, 1.000] | 0.788 [0.635, 0.923] | 0.615 [0.385, 0.846] | 0.923 [0.769, 1.000] (13) | 0.765 [0.529, 0.941] (17) | 1.0 / 1.0 | 13/13 |
| dev B follow-up | 5 | 0.800 [0.400, 1.000] | 1.000 [1.000, 1.000] | 0.750 [0.450, 1.000] | 0.600 [0.200, 1.000] | 1.000 [1.000, 1.000] (5) | 1.000 [1.000, 1.000] (5) | None / None | 5/5 |
| dev B standalone | 8 | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] | 0.812 [0.625, 0.938] | 0.625 [0.250, 0.875] | 0.875 [0.625, 1.000] (8) | 0.667 [0.417, 0.917] (12) | 1.0 / 1.0 | 8/8 |
| dev B-offline overall | 13 | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] | 0.795 [0.641, 0.923] | 0.615 [0.385, 0.846] | 0.923 [0.769, 1.000] (13) | 0.765 [0.529, 0.941] (17) | 1.0 / 1.0 | 13/13 |
| dev B-offline follow-up | 5 | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] | 0.767 [0.500, 1.000] | 0.600 [0.200, 1.000] | 1.000 [1.000, 1.000] (5) | 1.000 [1.000, 1.000] (5) | None / None | 5/5 |
| dev B-offline standalone | 8 | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] | 0.812 [0.625, 0.938] | 0.625 [0.250, 0.875] | 0.875 [0.625, 1.000] (8) | 0.667 [0.417, 0.917] (12) | 1.0 / 1.0 | 8/8 |
| test A overall | 36 | 0.528 [0.361, 0.694] | 0.611 [0.444, 0.750] | 0.459 [0.310, 0.596] | 0.361 [0.194, 0.528] | 0.574 [0.417, 0.722] (36) | 0.650 [0.500, 0.800] (40) | 0.286 / 1.0 | 26/26 |
| test A follow-up | 16 | 0.125 [0.000, 0.312] | 0.188 [0.000, 0.438] | 0.138 [0.000, 0.325] | 0.125 [0.000, 0.312] | 0.250 [0.062, 0.500] (16) | 0.500 [0.250, 0.750] (16) | 0.0 / None | 8/8 |
| test A standalone | 20 | 0.850 [0.700, 1.000] | 0.950 [0.850, 1.000] | 0.717 [0.567, 0.850] | 0.550 [0.350, 0.750] | 0.833 [0.683, 0.983] (20) | 0.750 [0.583, 0.917] (24) | 0.667 / 1.0 | 18/18 |
| test B overall | 36 | 0.778 [0.639, 0.917] | 0.833 [0.694, 0.944] | 0.671 [0.546, 0.799] | 0.556 [0.389, 0.722] | 0.796 [0.667, 0.917] (36) | 0.750 [0.625, 0.875] (40) | 0.4 / 1.0 | 30/30 |
| test B follow-up | 16 | 0.688 [0.438, 0.875] | 0.688 [0.438, 0.875] | 0.615 [0.375, 0.833] | 0.562 [0.312, 0.812] | 0.750 [0.562, 0.938] (16) | 0.750 [0.562, 0.938] (16) | 0.0 / None | 12/12 |
| test B standalone | 20 | 0.850 [0.700, 1.000] | 0.950 [0.850, 1.000] | 0.717 [0.567, 0.850] | 0.550 [0.350, 0.750] | 0.833 [0.683, 0.983] (20) | 0.750 [0.583, 0.917] (24) | 0.667 / 1.0 | 18/18 |
| test B-offline overall | 36 | 0.528 [0.361, 0.694] | 0.639 [0.472, 0.778] | 0.465 [0.323, 0.602] | 0.361 [0.194, 0.528] | 0.602 [0.444, 0.750] (36) | 0.675 [0.525, 0.825] (40) | 0.308 / 1.0 | 27/27 |
| test B-offline follow-up | 16 | 0.125 [0.000, 0.312] | 0.250 [0.062, 0.439] | 0.150 [0.013, 0.338] | 0.125 [0.000, 0.312] | 0.312 [0.125, 0.562] (16) | 0.562 [0.312, 0.812] (16) | 0.0 / None | 9/9 |
| test B-offline standalone | 20 | 0.850 [0.700, 1.000] | 0.950 [0.850, 1.000] | 0.717 [0.567, 0.850] | 0.550 [0.350, 0.750] | 0.833 [0.683, 0.983] (20) | 0.750 [0.583, 0.917] (24) | 0.667 / 1.0 | 18/18 |

## Latency

Milliseconds, p50 / p95. Dev and recovered test values are replay timings. Live timings below come from the original test recording and include cache hits and fallbacks. Machine details are in each report.

| Run / row | Rewrite | Embed | Search | Generate | Total |
|---|---|---|---|---|---|
| dev replay A | 0.00 / 0.00 | 20.27 / 33.29 | 5.89 / 7.86 | 2.46 / 8.07 | 30.55 / 45.48 |
| dev replay B | 0.03 / 24.16 | 20.20 / 25.44 | 5.02 / 6.73 | 1.74 / 9.35 | 29.80 / 60.90 |
| dev replay B-offline | 0.01 / 0.71 | 17.00 / 21.65 | 4.08 / 5.35 | 1.59 / 28.85 | 24.33 / 48.86 |
| test replay A | 0.00 / 0.00 | 15.76 / 24.11 | 3.92 / 5.35 | 2.52 / 3.18 | 22.43 / 32.80 |
| test replay B | 0.02 / 1.93 | 14.71 / 22.22 | 3.06 / 4.46 | 1.89 / 21.39 | 21.09 / 45.10 |
| test replay B-offline | 0.01 / 0.50 | 14.39 / 19.72 | 3.34 / 4.52 | 1.59 / 2.54 | 19.36 / 25.71 |
| test recording A | 0.00 / 0.00 | 18.19 / 24.15 | 4.23 / 5.47 | 1.48 / 787.13 | 24.17 / 807.90 |
| test recording B | 0.03 / 3838.63 | 14.24 / 20.60 | 2.97 / 3.79 | 1.22 / 1018.70 | 40.82 / 3915.62 |
| test recording B-offline | 0.01 / 0.46 | 14.58 / 26.22 | 3.23 / 5.70 | 1.21 / 1.97 | 19.66 / 36.44 |

## Interpretation and failures

### Paired comparison

Matching A and B by question ID on the 36 answerable test questions gives eight Recall@5 improvements, no regressions and 28 ties. The mean paired delta is +0.222, with a 95% bootstrap interval of [0.111, 0.361]. Expected-fact coverage also improves by +0.222. Its paired interval is [0.111, 0.361] under the same procedure. The audit reports a lower endpoint of 0.083 for facts; that endpoint was not reproduced with the repository's bootstrap settings.

For each metric, the analysis subtracts A from B per question, resamples the 36 differences with replacement 1,000 times using seed 0, and takes the interpolated 2.5th and 97.5th percentiles of the means. Questions are ordered by ID. The two metrics have different winning questions despite equal aggregate deltas. These intervals describe this sample.

### Abstention and latency

On test, abstention precision was 4/14 (0.286) for A, 4/10 (0.400) for B and 4/13 (0.308) for B-offline. Recall was 1.0 for each row. All four unanswerable cases per row abstained at the Gemini V3 answer stage. The 0.60 cosine safeguard caught none of the eight unanswerable questions across dev and test. On test it blocked two distinct answerable questions, Q-A-05 and Q-B-05. The remaining false abstentions came from V3: 8/10 for A, 5/6 for B and 8/9 for B-offline. Similarity measures proximity and does not establish answerability.

The [test recording](../eval/results/official_test_live.json) reports total p50/p95 of 24/808 ms for A, 41/3916 ms for B and 20/36 ms for B-offline. These are mixed live-call and cache-hit backend timings. B's rewrite p95 was 3839 ms and generation p95 was 1019 ms. The [recovered replay](../eval/results/official_test_recovered_replay.json) reports backend total p50/p95 of 22/33, 21/45 and 19/26 ms respectively. Neither measures browser rendering or network latency.

Earlier manual review identified Q-A-21 treating an example DHCP lease duration as a default, Q-A-02 adding unsupported storage claims, Q-B-17 dropping a device qualification, and Q-C-02 answering a different attribute. These illustrate grounding and relevance failures that structural checks cannot establish. Retrieval success alone cannot establish answer support. See the recorded responses and retrieved passages in the reports for review.

The original test report used freeze `fc48490` and implementation `56fe290`. Repair `172cd29` and amendment `e99c98e` add failure recording and retrospective recovery. Four fallback causes were not recorded. The manifest proves the observed original-query fallback behavior, and cannot establish original HTTP statuses. No prompt or threshold changed.

The owner approved the [citation support review](../eval/results/citation_review_sheet.md). Of 15 sampled answerable answers, 13 support their stated claims, one has partial support and one abstains unnecessarily. All 24 sampled unanswerable answers abstain appropriately. B / Q-B-16 omits the conditional CAM0 qualification despite support for its stated claims. B / Q-C-02 conflates supply voltage with the recommendation measured at the plug. The review records its AI-assisted provenance. Extractive fallback is excluded from official answer-quality comparisons.

Source reports are `official_dev_replay.json`, `official_test_live.json` and `official_test_recovered_replay.json` under `eval/results/`.

### Generalization and standalone queries

B-offline reached Recall@5 of 100% on five answerable dev follow-ups and 25% on 16 held-out follow-ups. On test, Row A retrieved the labelled evidence for 3 of 16 and B-offline for 4 of 16. The rules were developed on a small dev sample, and lexical entity carryover is fragile when references or attributes change. The gap is consistent with possible dev-set overfitting, although the sample does not establish its cause.

Standalone Recall@5 was 95% for A, B and B-offline on 20 answerable test questions. Eighteen of Row B's standalone questions had no history and bypassed rewriting. The two topic switches, Q-A-14 and Q-B-14, used rewrites and both retained Recall@5 of 1.0. These two cases provide limited evidence about context interference.

### Held-out examples

- **B / Q-B-05 — missing context.** “what about on a 4?” followed a question about connecting an official camera to a Pi 5. The effective query remained “what about on a 4?” after a recorded rewrite fallback. Top results included `compute-module:compute-modules-compute-module-4s:001` and `compute-module:compute-modules-compute-module-4:001`. Recall@5 was 0 and the answer abstained. The original query omits the cable attribute; the labelled passage is `camera-software:install-a-raspberry-pi-camera-step-1-prepare:001`.
- **B / Q-C-06 — retrieval after a rewrite.** “And for the Pi 5 and Pi 500?” followed a question about the Pi 4B/400 config.txt filter. The rewrite was “Which config.txt model filter covers the Pi 5 and Pi 500?” Top results included `config-txt:conditional-filters-the-serial-number-filter:002`, `config-txt:conditional-filters-the-none-filter:001` and `config-txt:conditional-filters-model-filters:003`. The model-filter result at rank 4 referenced `[pi5]` through the CM5 entry; the labelled `[pi5]` row was in `config-txt:conditional-filters-model-filters:001`. Recall@5 was 0 and the answer abstained. Similar filter terminology ranked above the exact model row.
- **B-offline / Q-B-18 — evidence utilization.** “does changing the filename extension in rpicam-still change the image format?” was searched unchanged. `camera-software:rpicam-apps-rpicam-still-encoders:001` ranked fourth and explicitly says `encoding` sets the format while the output filename does not. Recall@5 was 1.0, yet the generator abstained. The recording does not establish the model's internal reasoning.

Q-C-05 asked which config.txt model filter covers the Pi 4B and Pi 400. All rows ranked `config-txt:conditional-filters-the-serial-number-filter:002` first (score 0.794), missed the labelled model-filter row and abstained. For Q-C-06, A and B-offline instead retrieved `config-txt:boot-options-arm-64bit:002` first and answered “The Raspberry Pi 5 and Raspberry Pi 500 only support the 64-bit kernel [1].” The citation was structurally valid but addressed a different attribute. B abstained after the rewrite and section-level retrieval miss above.

### Bracket parsing limitation

The citation parser treats every square-bracket group as a reference. A focused check with “Use [pi4] [1]”, “[all]” and “[cm4]” flags a malformed citation; the answer path then abstains even with a valid [1]. A numeric code index such as `pin[1]` can also be mistaken for a citation. A rewrite beginning with `[pi4]` is rejected by the leading-bracket guard.

The official dev and recovered test reports contain no citation-validation failures. Inspection of the 26 dev and 51 test answer records found only numeric citation markers, with no adjacent code indices; the 5 dev and 14 test rewrite records contained no leading bracket filters. The collision is reproducible on synthetic text, with no observed effect on these official outputs. A targeted future correction would preserve literal code spans and config.txt filters, recognize citation markers in context, and distinguish JSON arrays from filter-prefixed rewrites. Unknown or malformed references must still fail closed.

### Recorded rewrite fallbacks

The [live report](../eval/results/official_test_live.json) contains five Row B answerable follow-ups with Recall@5 of 0. Four overlap the [recovery manifest](../eval/results/official_test_rewrite_recovery.json): Q-B-05, Q-B-06, Q-B-08 and Q-B-09. The remaining miss, Q-C-06, used a recorded rewrite. These are retrieval misses, not necessarily incorrect answers. The retrospective records do not establish the original exception details or what an unavailable rewrite would have retrieved.

Among the 12 answerable follow-ups with a recorded successful rewrite, 11 had Recall@5 of 1.0 (91.7%). This conditioned diagnostic excludes the four fallbacks. The official follow-up result remains 11/16 (68.75%).

## Dev failure analysis

### Q-A-02

Question: and the onboard storage choices?

Top retrieved chunk: `compute-module:compute-modules-compute-module-5:001`.

Earlier answers added storage claims beyond the requested capacities. The recorded response lists 0 GB (CM5Lite), 16 GB, 32 GB and 64 GB, matching the cited CM5 storage options.

### Q-A-21

Question: how many hours does the default DHCP lease last on a Pi?

Top retrieved chunk: `raspberry-pi:network-booting-known-problems-dhcp-requests-time-out-after-five-tries:001`.

Earlier generation promoted a DHCP example to a default. The current Row B response abstains. The retrieved network-boot troubleshooting section does not establish a default.

### Q-B-17

Question: what overlay line sets an HQ camera as the wired sync source?

Top retrieved chunk: `high-quality-camera:synchronous-captures:001`.

Earlier output omitted a hardware-specific qualification for the overlay. The recorded response gives the overlay string. The source also specifies the conditional CAM0 suffix for the applicable devices.

### Q-C-02

Question: What about the Pi 4 Model B?

Top retrieved chunk: `raspberry-pi:power-supply:001`.

Earlier output answered a different attribute. The current response discusses the Pi 4 power supply. The answer includes connector and supply details. The recommendation table measures voltage at the plug, which should remain distinct from the supply specification.

The three recorded real-session examples are in `eval/results/demo_replay.json` with rewritten queries and citations. They use generated history. The camera transcript and verbatim cited passages are in [BEST_INTERACTION.md](BEST_INTERACTION.md).

## Abstention intervals

| Split / row | Precision CI | Recall CI |
|---|---|---|
| dev A | [0.333, 1.000] | [1.000, 1.000] |
| dev B | [1.000, 1.000] | [1.000, 1.000] |
| dev B-offline | [1.000, 1.000] | [1.000, 1.000] |
| test A | [0.071, 0.545] | [1.000, 1.000] |
| test B | [0.111, 0.714] | [1.000, 1.000] |
| test B-offline | [0.077, 0.583] | [1.000, 1.000] |

Windows 10 (build 26300), AMD64, AMD Family 25 Model 80, 12 logical CPUs, 7.31 GiB RAM, Python 3.10.11. Index and model were warm after one warmup query.

## Recorded multi-turn examples

### power

- Which official power supply should I get for a Pi 5? → Which official power supply should I get for a Pi 5? (original_no_history)
- What about the Pi 4 Model B? → official power supply for Raspberry Pi 4 Model B (rewrite_replay)

### camera

- which sensor do the newer Camera Module 2 boards use? → which sensor do the newer Camera Module 2 boards use? (original_no_history)
- what sensor did the older ones use before the change? → What sensor did older Camera Module 2 boards use before the November 2026 manufacturing change (rewrite_replay)

### memory

- what RAM sizes can I buy the CM5 in? → what RAM sizes can I buy the CM5 in? (original_no_history)
- and the onboard storage choices? → what onboard storage choices are available for the CM5 (rewrite_replay)


## Results by tag

Retrieval metrics below use the same answerable-question bootstrap as the overall table. Tags may overlap.

| Split / row / tag | n | R@3 | R@5 | MRR | Hit@1 |
|---|---:|---|---|---|---|
| dev A cross-section | 2 | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] | 0.750 [0.500, 1.000] | 0.500 [0.000, 1.000] |
| dev A exact-term | 5 | 0.800 [0.400, 1.000] | 0.800 [0.400, 1.000] | 0.700 [0.300, 1.000] | 0.600 [0.200, 1.000] |
| dev A factual | 8 | 0.750 [0.500, 1.000] | 0.875 [0.625, 1.000] | 0.588 [0.362, 0.838] | 0.375 [0.125, 0.750] |
| dev A follow-up | 5 | 0.400 [0.000, 0.800] | 0.600 [0.200, 1.000] | 0.340 [0.040, 0.700] | 0.200 [0.000, 0.600] |
| dev B cross-section | 2 | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] | 0.750 [0.500, 1.000] | 0.500 [0.000, 1.000] |
| dev B exact-term | 5 | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] | 0.900 [0.700, 1.000] | 0.800 [0.400, 1.000] |
| dev B factual | 8 | 0.875 [0.625, 1.000] | 1.000 [1.000, 1.000] | 0.719 [0.531, 0.938] | 0.500 [0.125, 0.875] |
| dev B follow-up | 5 | 0.800 [0.400, 1.000] | 1.000 [1.000, 1.000] | 0.750 [0.450, 1.000] | 0.600 [0.200, 1.000] |
| dev B-offline cross-section | 2 | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] | 0.750 [0.500, 1.000] | 0.500 [0.000, 1.000] |
| dev B-offline exact-term | 5 | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] | 0.900 [0.700, 1.000] | 0.800 [0.400, 1.000] |
| dev B-offline factual | 8 | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] | 0.729 [0.542, 0.938] | 0.500 [0.125, 0.875] |
| dev B-offline follow-up | 5 | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] | 0.767 [0.500, 1.000] | 0.600 [0.200, 1.000] |
| test A conceptual | 8 | 0.500 [0.125, 0.875] | 0.625 [0.250, 0.875] | 0.260 [0.104, 0.406] | 0.000 [0.000, 0.000] |
| test A cross-section | 2 | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] |
| test A exact-term | 13 | 0.462 [0.231, 0.769] | 0.615 [0.308, 0.846] | 0.496 [0.246, 0.769] | 0.462 [0.231, 0.769] |
| test A factual | 15 | 0.600 [0.333, 0.800] | 0.600 [0.333, 0.800] | 0.533 [0.300, 0.767] | 0.467 [0.200, 0.733] |
| test A follow-up | 16 | 0.125 [0.000, 0.312] | 0.188 [0.000, 0.438] | 0.138 [0.000, 0.325] | 0.125 [0.000, 0.312] |
| test A topic-switch | 2 | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] | 0.500 [0.500, 0.500] | 0.000 [0.000, 0.000] |
| test B conceptual | 8 | 0.750 [0.497, 1.000] | 0.875 [0.625, 1.000] | 0.510 [0.292, 0.730] | 0.250 [0.000, 0.625] |
| test B cross-section | 2 | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] |
| test B exact-term | 13 | 0.692 [0.462, 0.923] | 0.769 [0.538, 1.000] | 0.622 [0.365, 0.846] | 0.538 [0.231, 0.769] |
| test B factual | 15 | 0.867 [0.667, 1.000] | 0.867 [0.667, 1.000] | 0.800 [0.600, 0.967] | 0.733 [0.532, 0.933] |
| test B follow-up | 16 | 0.688 [0.438, 0.875] | 0.688 [0.438, 0.875] | 0.615 [0.375, 0.833] | 0.562 [0.312, 0.812] |
| test B topic-switch | 2 | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] | 0.500 [0.500, 0.500] | 0.000 [0.000, 0.000] |
| test B-offline conceptual | 8 | 0.500 [0.125, 0.875] | 0.625 [0.250, 0.875] | 0.260 [0.104, 0.406] | 0.000 [0.000, 0.000] |
| test B-offline cross-section | 2 | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] |
| test B-offline exact-term | 13 | 0.462 [0.231, 0.769] | 0.692 [0.462, 0.923] | 0.512 [0.262, 0.769] | 0.462 [0.231, 0.769] |
| test B-offline factual | 15 | 0.600 [0.333, 0.800] | 0.600 [0.333, 0.800] | 0.533 [0.300, 0.767] | 0.467 [0.200, 0.733] |
| test B-offline follow-up | 16 | 0.125 [0.000, 0.312] | 0.250 [0.062, 0.439] | 0.150 [0.013, 0.338] | 0.125 [0.000, 0.312] |
| test B-offline topic-switch | 2 | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] | 0.500 [0.500, 0.500] | 0.000 [0.000, 0.000] |

## Reproducibility

Use the [evaluation guide](EVAL.md) for keyless commands and the [freeze](../eval/results/FREEZE.md) and [amendment](../eval/results/FREEZE_AMENDMENT.md) for provenance. Four of 18 history-bearing test turns fell back to the original query. The recovery manifest derives these observed decisions from the live report and missing canonical response records. Original exception details are unavailable; recovery cannot identify HTTP status or distinguish transport from persistence errors.

## Production implications and limitations

The conversational improvement depends on preserving entity identity and user intent. The deterministic path is useful without a model but can leave references unresolved. Structural citation checks do not establish support. A production service would need durable sessions, index versioning, access controls, observability and ongoing human support review. These are deployment recommendations.

## Conclusion

The frozen comparison supports using conversational rewriting for this corpus, especially for follow-ups. The result is domain-specific and does not establish general answer correctness. The sampled support review identifies qualifications that structural checks do not capture.

## Submission audit

| Requirement | Evidence and status |
|---|---|
| Local app, CLI and API | Implemented in app/, static/ and Docker Compose. Browser and HTTP checks passed in the previous milestone. |
| Frozen corpus and ingestion | Manifest, raw and parsed snapshots, D-001/D-004 and snapshot and vector-store tests. 638 chunks accepted above the approximate target. |
| Baseline and improvement | Row A committed before Row B; official reports and separate B-offline results preserve the comparison. |
| Quality measures | Results include retrieval, expected-fact coverage, abstention, structural citations, intervals and latency. Owner-approved support review is recorded separately. |
| Demonstrations | Three recorded multi-turn sessions in eval/results/demo_replay.json and the [camera transcript](BEST_INTERACTION.md). Unanswerable cases are included in official reports. |
| Reproducibility | Committed model recordings, original freeze, amendment and retrospective manifest; keyless replay verified. |
| Documentation | README, evaluation guide, decisions, agent workflow, handoff, attribution and steering excerpt are present. |
| Release | Submission tagged `v1.0-submission`; source credits and license terms are recorded in [attribution](../data/ATTRIBUTION.md). |

The internal workflow targeted 25–40 commits. Early planning history was consolidated with human approval; the Git history records the implementation and evaluation milestones.

## Dev evidence excerpts

These examples informed grounding work before the test freeze. The excerpts show retrieved text, not independent human support judgments.

### Q-A-02 · recorded V3

Question: and the onboard storage choices?

Answer: The onboard storage choices for the CM5 are 0 GB (CM5Lite), 16 GB, 32 GB, or 64 GB of eMMC flash memory [1].

Retrieved source `compute-module:compute-modules-compute-module-5:001`

> Compute Module hardware > Compute Modules > Compute Module 5
>
> Compute Module 5 (CM5) combines the core components of Raspberry Pi 5 with optional flash storage. Key features include:
>
> Processor. Broadcom BCM2712.
>
> Memory options. 2 GB, 4 GB, 8 GB, or 16 GB of RAM.
>
> Storage options. 0 GB (CM5Lite), 16 GB, 32 GB, or 64 GB of eMMC flash memory.
>
> Form factor. Two 100-pin high-density connectors for connecting to the companion carrier board.
>
> CM5 uses the same form factor as CM4 and provides input/output (I/O) interfaces beyond those available on standard Raspberry Pi boards, offering expanded options for more complex systems and designs.


### Q-A-21 · recorded V3

Question: how many hours does the default DHCP lease last on a Pi?

Answer: I cannot answer from the available evidence.

Retrieved source `raspberry-pi:network-booting-known-problems-dhcp-requests-time-out-after-five-tries:001`

> Raspberry Pi computer hardware > Network booting > Known problems > DHCP requests time out after five tries
>
> The Raspberry Pi will attempt a DHCP request five times with five seconds in between, for a total period of 25 seconds. If the server is not available to respond in this time, then the Raspberry Pi will drop into a low-power state. There is no workaround for this other than bootcode.bin on an SD card.


### Q-B-17 · recorded V3

Question: what overlay line sets an HQ camera as the wired sync source?

Answer: dtoverlay=imx477,always-on,sync-source [2]

Retrieved source `high-quality-camera:synchronous-captures-driver-configuration:001`

> High Quality Camera > Synchronous captures > Driver configuration
>
> Configure the camera drivers to keep their 1.8 V power supplies on when not streaming, and optionally to select the source and sink roles.
>
> Edit `/boot/firmware/config.txt`. Change `camera_auto_detect=1` to `camera_auto_detect=0`.
>
> Append this line for a source camera:
>
> dtoverlay=imx477,always-on,sync-source
>
> Or for a sink:
>
> dtoverlay=imx477,always-on,sync-sink
>
> When using the CAM0 port on a Raspberry Pi 5, Compute Module 4, or Compute Module 5, append `,cam0` to that line without a space. If two cameras are on the same Raspberry Pi, you need two `dtoverlay` lines, only one of


### Q-C-02 · recorded V3

Question: What about the Pi 4 Model B?

Answer: The Raspberry Pi 4 Model B requires a 5.1V supply [1] (or 5V at 3A with a recommended 15W USB-C power supply) [4] and uses a USB-C connector [1]. Additionally, the 3A USB-C supply is recommended for the Raspberry Pi 4 [3].

Retrieved source `raspberry-pi:power-supply:001`

> Raspberry Pi computer hardware > Power supply
>
> The power supply requirements differ by Raspberry Pi model. All models require a 5.1V supply, but the current required generally increases according to model. All models up to the Raspberry Pi 3 require a micro USB power connector, while Raspberry Pi 4, Raspberry Pi 400, and Raspberry Pi 5 use a USB-C connector.
>
> The current consumed by each Raspberry Pi depends on the peripherals connected.

Retrieved source `raspberry-pi:power-supply-recommended-power-supplies:001`

> Raspberry Pi computer hardware > Power supply > Recommended power supplies
>
> For Raspberry Pi 1, Raspberry Pi 2, and Raspberry Pi 3, we recommend the 2.5A micro USB supply. For Raspberry Pi 4 and Raspberry Pi 400, we recommend the 3A USB-C Supply for Raspberry Pi 4. For Raspberry Pi 5, we recommend the 27 W USB-C Power Supply.
>
> Note | No Raspberry Pi models support USB-PPS.
>
> Note | If you use a third-party USB-PD multi-port power supply, plugging an additional device into the supply when your Raspberry Pi is connected causes a renegotiation between the supply and the Raspberry Pi. If the Raspberry Pi is powered, this happens seamlessly. If the

Retrieved source `getting-started:hardware-prerequisites-power-supply-recommended-power-supply:001`

> Getting started > Hardware prerequisites > Power supply > Recommended power supply
>
> We recommend using an official Raspberry Pi power supply.
>
> Different Raspberry Pi models require different amounts of power to run properly. The following table lists which USB Power Delivery mode is required for each model.
>
> Note | The recommended voltage requirements shown here are measured at the plug, not the supply. Allow for voltage loss in the cable, especially if your power supply cable is removable.
>
> Model | Recommended voltage at current | Recommended Raspberry Pi power supply
> Raspberry Pi 4 Model B and Raspberry Pi 400 | 5 V at 3 A | 15 W USB-C power supply

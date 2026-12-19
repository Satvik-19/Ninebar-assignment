# Evaluation

## Official comparison and recording policy

The official answer-quality comparison uses the same frozen Gemini v3 answer prompt and settings for A, B and B-offline; only the retrieval query strategy changes. A uses the original question, B uses the frozen v2 LLM rewrite, and B-offline uses the frozen deterministic rewrite or labelled augmentation. All answer calls are recorded for offline replay. The extractive answerer is a distinct keyless fallback; its answer-quality results must not be mixed into the common-generator comparison. Earlier `integrated_offline_dev.json` results used extractive answers, while the earlier A/B grounding recordings used v2 or v3 Gemini as labelled; those results are historical, not a common-generator three-row comparison.

Rewrite rules and prompts were iterated on dev; dev results may be optimistic. Dev and test must be reported separately. The official runner uses the prior four teacher-forced questions and short answers for rewriting, but gives the answer generator only previous questions as intent context, never prior gold answers or current gold labels. Retrieval relevance, structural citation validity and human-reviewed citation support remain separate. `eval.official` uses 1,000 question-level percentile bootstrap samples with seed 0 and reports slices and stage timings; live-recording timings are distinguished from replay timings and grouped by source. Independent live model responses may vary even at temperature zero; replay reproduces the recorded response.

`eval/results/FREEZE.md` is preparatory until the implementation is reviewed and committed. Regenerate it with that full commit hash, then review and commit it separately. Live official/demo recording is blocked until the committed freeze names a preceding implementation commit. V3 dev B-offline recordings and all official test recordings are still missing. `eval.review_sheet` prepares blank human review sheets from completed official dev/test reports; it does not judge support.

After both commits, `python -m eval.official --split dev --rows B-offline --live --output eval/results/official_dev_boffline_live.json` records missing dev answers. A later explicitly authorized `--split test --rows A B B-offline --live` records test calls; rerun without `--live` to replay to a new output path. `python -m eval.record_demos --live --output eval/results/demos_live.json` records the three fixed real-session conversations and the same command without `--live` replays them. These commands never refresh historical recordings. Generate the blank combined review sheet with `python -m eval.review_sheet <dev-replay.json> <test-replay.json> --output <new-sheet.md>` after the final evaluation.

## Row B development retrieval review

The human-supplied rewrite prompt is evaluated on dev only, with at most four preceding teacher-forced questions and short answers. The current question's answer, evidence snippets and labels are not supplied to the rewriter. Row A is the previously recorded dense baseline; Row B uses the same dense retriever and k=5. Retrieval relevance is separate from citation validity, support, and answer relevance. No test-set evaluation or threshold tuning was performed.

For 13 answerable dev questions, Row A vs B: Recall@3 0.769 vs 0.846; Recall@5 0.846 vs 0.923; MRR 0.631 vs 0.750; Hit@1 0.462 vs 0.615. For five tagged follow-ups: Recall@3 0.400 vs 0.600; Recall@5 0.600 vs 0.800; MRR 0.340 vs 0.650; Hit@1 0.200 vs 0.600. Bootstrap intervals and per-question results are in `eval/results/row_b_dev.json`; this small sample has wide intervals and is not a final test result.

Q-B-03 retrieved the camera-identification evidence at rank 1 after rewriting; Q-C-02 retrieved the Pi 4 15 W USB-C supply row at rank 4. Q-A-02 improved from rank 5 to rank 1. Q-B-02 regressed: the model rewrote the older Camera Module 2 sensor question as a Camera Module v1 question, dropping Recall@5 from 1 to 0. No prompt tuning followed this result. The dev set has no standalone or topic-switch case with supplied history, so empirical behavior on those situations remains unmeasured.

The five actual live rewrite calls had p50 609.8 ms and p95 835.1 ms; offline replay of those calls had p50 15.7 ms and p95 21.5 ms on this run. These small-sample timings are not interchangeable. The original fallback handles failed rewriting; the separate minimal rule-based query helper is not evaluated as B-offline and may leave ambiguous entities unresolved.

Human-reviewed generation findings retained for later: Q-A-21 generalized a packet example into a DHCP default; Q-A-02 added inadequately supported storage claims; Q-B-17 lost the device qualification on CAM0; Q-C-02 contained some supported facts but did not answer the power-supply question. Answer relevance is distinct from factual support.

### Controlled rewrite-prompt comparison

One v2 experiment appends the human-supplied entity-identity instruction to v1; v1 caches and results remain unchanged. Dev-only answerable n=13: A/v1/v2 Recall@3 0.769/0.846/0.923; Recall@5 0.846/0.923/1.000; MRR 0.631/0.750/0.788; Hit@1 0.462/0.615/0.615. Follow-up n=5: Recall@3 0.400/0.600/0.800; Recall@5 0.600/0.800/1.000; MRR 0.340/0.650/0.750; Hit@1 0.200/0.600/0.600. Q-B-02 v2 retains Camera Module 2 and restores the relevant evidence at rank 2; the other four follow-ups retain their v1 metric values. No further prompt tuning occurred; sample size is small and bootstrap intervals are wide.

The separately recorded v2 synthetic diagnostics preserved an older revision within a product and an explicit generation change. They also exposed three failures against the requested behavior: a self-contained question was rephrased; a topic switch acquired an unsupported Raspberry Pi constraint; an ambiguous pronoun was converted to a two-device comparison. These are synthetic diagnostics, not gold metrics or proof of broader model quality. See `eval/results/rewrite_diagnostics_v2_replay.json`.

The brief requires B-offline separately. The previous incomplete helper prepended the last question on a few elliptical patterns and did not explicitly resolve pronouns or replace entities. Its dev-only Recall@3/Recall@5/MRR/Hit@1 were 1.000/1.000/0.795/0.615 overall (n=13) and 1.000/1.000/0.767/0.600 for follow-ups (n=5). This diagnostic is preserved in `eval/results/row_b_offline_dev.json`.

The subsequently implemented deterministic lexical rules attempt unambiguous recent entity carryover, pronoun substitution and explicit entity replacement; unclear or unrecognized references remain unchanged. The completed helper scores 0.769/0.846/0.669/0.538 overall and 0.400/0.600/0.440/0.400 for follow-ups on the same dev metrics. The earlier helper benefited from including the prior question as extra retrieval text, even when it did not resolve the intended entity. The new helper leaves Q-A-02, Q-B-03 and Q-C-02 unresolved and shortens Q-B-02's compound product name; Q-B-02 nonetheless improved from rank 2 to rank 1. It does not meet full general entity-preservation reliability. Retrieval scores do not establish query correctness. See `eval/results/row_b_offline_completed_dev.json`.

The human froze v2 as the official Row B default. Its synthetic limitations remain: the model added an unsupported Raspberry Pi constraint to a topic switch, changed a self-contained question, and turned an ambiguous reference into an unrequested comparison. These are not established as reliably solved.

### Dev grounding and end-to-end review

Answer prompt v2 preserves prior questions as untrusted intent context and emphasizes requested attributes, qualifications and example-versus-default distinctions. The existing answer prompt and recordings remain unchanged. The separate dev recordings are in `cache/answer_grounding_dev/`; `eval/results/integrated_ab_dev_replay.json` reports recorded Gemini answers and `eval/results/integrated_offline_dev.json` reports extractive B-offline answers. The latter is not an LLM quality comparison.

For 13 answerable dev questions, expected-fact coverage was 0.769 for the prior recorded A answers (95% bootstrap CI 0.538–1.000), and 0.692 for both new A and B (CI 0.462–0.923); these are independently recorded outputs with different prompts, not a controlled causal estimate. On all 17 dev questions, new A/B answer coverage was 0.647/0.588, abstention precision 0.667/0.571 and recall 1.000/1.000. A/B had 1/3 citation-validation failures, each producing a safe abstention. Structural validity does not establish support.

Q-A-21 now abstained rather than treating the example DHCP lease as a default. Q-A-02 new A returned only supported CM5 capacities, while B failed closed for a missing citation. Q-B-17 failed closed for a missing citation rather than returning the earlier unqualified CAM0 claim. Q-C-02 new A remained off-topic; new B retrieved and cited the Pi 4 power-supply evidence. These are limited dev observations, not a guarantee of improved semantic grounding.

The threshold candidates and affected question IDs are in `eval/results/dev_threshold_decisions.md`; neither the abstention threshold nor regression gate has been selected. Three real offline multi-turn interactions, including conservative abstentions, are in `eval/results/chat_dev_offline_examples.json`.

The human subsequently selected a retrieval-score threshold of 0.60 and a Row A dev Recall@5 gate of 0.80. The score safeguard abstains only if the maximum retrieved cosine score is strictly below 0.60; it is not a probability. In the 17 dev cases in each A, B and B-offline retrieval configuration, no top score fell below 0.60. Thus this cutoff detects none of the four dev unanswerable questions by itself. The 0.80 gate compares freshly computed Row A dev Recall@5 to 0.80; the frozen baseline is 11/13 (0.846). These are guardrails, not statistical guarantees. `make eval` runs the dev-only offline comparison and gate without overwriting stored results.

Answer prompt v3 added one general instruction requiring explicit citation markers even for short values and commands. Its separate recordings are in `cache/answer_grounding_v3_dev/`. On the same 17 dev questions, A/B expected-fact coverage is 0.769/0.923 (n=13), answer coverage 0.706/0.765, abstention precision 0.800/1.000 and recall 1.000/1.000; both rows had zero citation-validation failures. Q-C-02 A remained off-topic; B retrieved the requested power-supply evidence. These are small-sample lexical metrics, not human-reviewed semantic support.

The first extractive candidate matched meaningful terms across the heading and a verbatim paragraph or table row. Its dev comparison reduced expected-fact coverage from 0.077 to 0.000 and answer coverage from 0.059 to 0.000. That diagnostic remains in `eval/results/extractive_improved_dev.json`.

The subsequent evidence-block selector requires the requested attribute in the quoted block, anchors recognizable entity names to the heading/introduction or the cited table row, preserves the table header and qualifying introductory text, and declines missing default/example distinctions. On dev, the old/new supported-answer coverage is 1/13 vs 4/13; the old/new provisional unsupported-answer count is 0/1 vs 0/4 returned answers; unnecessary abstentions are 12/13 vs 9/13; structural citation validity is 1/1 vs 4/4. All four unanswerable cases abstained in both. These are preliminary investigator checks against the actual cited text, not the required human-reviewed support sample. The new responses are exact excerpts for Q-A-01 and Q-A-03 (model-specific RAM) and Q-C-01 and Q-C-02 (model-specific power-supply rows with official recommendation and headers). See `eval/results/extractive_supported_final_dev.json`. This small set does not establish general semantic reliability.

The final three unselected offline demonstrations are in `eval/results/chat_evidence_final_examples.json`: both power turns and the first memory turn return cited partial excerpts; both camera turns and the storage follow-up abstain. The final container image was built and tested with `--network none`: baked ONNX model and 638-point index, HTTP health/static/chat/source, session isolation, CLI and dev replay gate succeeded. The build downloaded its model and dependencies; runtime checks did not use network or a key. Host-published Compose networking was not exercised in that isolated check.

### Human citation-support review protocol

After final configuration is frozen and held-out evaluation is authorized, include every unanswerable answer in every row plus a reproducible random sample of 15 individual answerable answers from the complete evaluation set. Sample sorted `(row, question_id)` pairs using `random.Random(20261219).sample(pairs, min(15, len(pairs)))`. Record the seed, pairs and exact replay artifact. For each response, a human checks every material claim against the cited chunk text, records full/partial/unsupported/contradicted and whether citations cover all claims, and separately judges abstention and answer relevance. Preserve uncertainties and adjudication notes; report the denominator and do not substitute structural citation validity or an automatic judge. This review has not been performed.

### Combined offline rewriter

The current rule-based path resolves recognizable unambiguous references and preserves compound names; otherwise it can add the most recent identifiable question as retrieval context for a detected follow-up. It labels results `rule_resolved`, `rule_augmented`, or `rule_original`; augmentation is not a standalone rewrite. Multiple identifiable entities prevent augmentation. The original question remains separate for generation.

One bounded dev-only run of this combined path produced Recall@3/Recall@5/MRR/Hit@1 of 1.000/1.000/0.795/0.615 overall (n=13) and 1.000/1.000/0.767/0.600 for follow-ups (n=5). Compared with the preceding rule-only run, Q-A-02, Q-B-03 and Q-C-02 improved, while Q-B-02 fell from rank 1 to rank 2; Q-A-03 was unchanged. The combined scores match the earlier augmentation-only diagnostic, but Q-B-03 still uses an augmented, not resolved, query. This sample is small and retrieval relevance does not prove intent preservation; compound recognition and follow-up detection remain heuristic. See `eval/results/row_b_offline_combined_dev.json` and retain both previous offline reports.

## Design and experiment matrix

## Human-owned gold and teacher-forced history

## Retrieval relevance

For answerable questions, Recall@k counts the fraction of evidence snippets found in the first k chunks; Hit@1 indicates any snippet in the first chunk; reciprocal rank is the inverse rank of the first chunk containing any snippet, or zero on a miss. MRR averages reciprocal ranks within the retrieved list. Unanswerable questions are excluded. Slice by tag, standalone/follow-up, and dev/test. Follow-up means the human gold `follow-up` tag; questions without it, including topic switches, are standalone. Each aggregate reports n and a seeded 95% question-level percentile bootstrap interval; small samples and overlapping intervals can make differences uncertain.

### Committed Row A result

On 49 answerable questions, Recall@3 is 0.592, Recall@5 0.673, MRR 0.505, and Hit@1 0.388. On the 21 questions tagged follow-up, these are 0.190, 0.286, 0.186, and 0.143 respectively. The original confidence intervals, dev/test slices, and per-tag results remain in `eval/results/row_a.md`; these are retrieval relevance only.

## Citation validity

The generator flags malformed or unretrieved markers, removes invalid markers, and flags missing citations on answers and partial answers. The generation evaluator reports invalid and missing citations separately. In the 57-question cached Gemini replay, 12 responses contained malformed grouped markers such as `[1, 2]`; after those markers were removed, 9 responses had no required valid citation. These counts are validity findings, not claim-support judgments. Validity is separate from retrieval relevance and human-reviewed citation support.

The citation fix accepts comma-grouped numeric markers, resolves each only against retrieved chunks, and abstains on malformed, unretrieved, missing, ambiguous, or metadata-incomplete citations. Counts below are responses out of 57; valid mappings are unique marker-to-source mappings counted per response. The original validator flagged failures but did not fail closed. The separate new recording uses the same configured model and prompt; differences between recordings are not an answer-quality comparison.

| Run | Responses with valid mappings | Valid mappings | Malformed responses | Missing citations | Validation failures / flags |
| --- | ---: | ---: | ---: | ---: | ---: |
| Original validator, original responses | 32 | 38 | 12 | 9 | 12 flags |
| Fixed validator, same original responses | 41 | 67 | 0 | 0 | 0 |
| Fixed validator, separate new recording | 41 | 62 | 0 | 0 | 0 |

The separately recorded run and retrieved contexts are in `eval/results/citation_review_replay.json`. Both sets of raw responses remain in their separate cache directories. None of these numbers establish that a claim is supported.

## Human-reviewed citation support

Not yet reviewed. Human support review is separate from automatic citation validity and retrieval relevance.

## Answer correctness and abstention

The generation evaluator reports expected-fact coverage separately from citation signals, and reports abstention precision/recall. The dev-only score-safeguard candidates are in `eval/results/abstention_dev.md`; no threshold has been selected, and test outcomes were not used in calibration. Cosine similarity is not a probability. The LLM instruction and retrieval-score safeguard are separate. The extractive fallback is explicitly labeled, conservative, and cannot determine semantic support reliably.

## Latency and environment

## Sample sizes and uncertainty

The runner reports n and 95% bootstrap intervals. Row A on the human-reviewed gold has 49 answerable questions; see `eval/results/row_a.md` for overall, dev/test, standalone/follow-up, and per-tag results. Extractive mode quotes source text by construction, but quoting does not prove the excerpt answers the question or preserves its scope; real common-generator answer-quality comparisons require cached LLM runs and human support review. An honest null result is acceptable.

## Failure analysis

## Citation review: deterministic examples

Selection: first question ID alphabetically in each category; if no new validation failure exists, select the first original failure with a missing citation. These are syntax/mapping examples; all claim support requires human review.

### Answer candidate

Run: new recording

Question ID: Q-A-01
Question: what RAM sizes can I buy the CM5 in?

Returned outcome: answer
Returned answer: You can buy the CM5 with 2 GB, 4 GB, 8 GB, or 16 GB of RAM [1].
Citation issues: none

All retrieved chunk IDs:
- compute-module:compute-modules-compute-module-5:001 | Compute Module hardware > Compute Modules > Compute Module 5
- compute-module:compute-modules-memory-storage-and-wireless-variants:001 | Compute Module hardware > Compute Modules > Memory, storage, and wireless variants
- compute-module:compute-modules-compute-module-4s:001 | Compute Module hardware > Compute Modules > Compute Module 4S
- compute-module:compute-modules-compute-module-3:001 | Compute Module hardware > Compute Modules > Compute Module 3+
- compute-module:compute-modules-compute-module-4:001 | Compute Module hardware > Compute Modules > Compute Module 4

Returned citation mappings:
- [1] → compute-module:compute-modules-compute-module-5:001 | https://www.raspberrypi.com/documentation/computers/compute-module.html

Cited evidence, unchanged:

#### compute-module:compute-modules-compute-module-5:001

```text
Compute Module hardware > Compute Modules > Compute Module 5

Compute Module 5 (CM5) combines the core components of Raspberry Pi 5 with optional flash storage. Key features include:

Processor. Broadcom BCM2712.

Memory options. 2 GB, 4 GB, 8 GB, or 16 GB of RAM.

Storage options. 0 GB (CM5Lite), 16 GB, 32 GB, or 64 GB of eMMC flash memory.

Form factor. Two 100-pin high-density connectors for connecting to the companion carrier board.

CM5 uses the same form factor as CM4 and provides input/output (I/O) interfaces beyond those available on standard Raspberry Pi boards, offering expanded options for more complex systems and designs.
```

### Partial candidate

Run: new recording

Question ID: Q-C-02
Question: What about the Pi 4 Model B?

Returned outcome: partial
Returned answer: The Raspberry Pi 4 Model B is based on the Broadcom BCM2711 SoC, featuring a VideoCore VI GPU and a CPU with 4 × Cortex-A72 at 1.5 GHz [1]. It features two micro-HDMI ports and a 3.5 mm TRRS jack for audio and composite video [4], and it includes extra PMIC features providing functionality alongside voltage supply [5].
Missing: Detailed specifications regarding all features, memory options, and general capabilities of the Raspberry Pi 4 Model B beyond its SoC, CPU, GPU, display outputs, and PMIC features are missing from the evidence.
Citation issues: none

All retrieved chunk IDs:
- compute-module:compute-modules-models:001 | Compute Module hardware > Compute Modules > Models
- compute-module:compute-modules-compute-module-4:001 | Compute Module hardware > Compute Modules > Compute Module 4
- compute-module:compute-modules-compute-module-4s:001 | Compute Module hardware > Compute Modules > Compute Module 4S
- getting-started:hardware-prerequisites-equipment-output-peripherals-display-and-audio-displays:003 | Getting started > Hardware prerequisites > Equipment > Output peripherals (display and audio) > Displays
- raspberry-pi:power-supply-typical-power-requirements-extra-pmic-features-on-raspberry-pi-4-raspberry-pi-5-and-compute-module-4:001 | Raspberry Pi computer hardware > Power supply > Typical power requirements > Extra PMIC features on Raspberry Pi 4, Raspberry Pi 5 and Compute Module 4

Returned citation mappings:
- [1] → compute-module:compute-modules-models:001 | https://www.raspberrypi.com/documentation/computers/compute-module.html
- [4] → getting-started:hardware-prerequisites-equipment-output-peripherals-display-and-audio-displays:003 | https://www.raspberrypi.com/documentation/computers/getting-started.html
- [5] → raspberry-pi:power-supply-typical-power-requirements-extra-pmic-features-on-raspberry-pi-4-raspberry-pi-5-and-compute-module-4:001 | https://www.raspberrypi.com/documentation/computers/raspberry-pi.html

Cited evidence, unchanged:

#### compute-module:compute-modules-models:001

```text
Compute Module hardware > Compute Modules > Models

The following table summarises Raspberry Pi Compute Modules in reverse chronological order, listing their SoC, GPU, CPU, and form factor for quick reference. For more information about each of these models, including memory and storage options, see the following dedicated sections on this page.

Model | Based on | SoC | GPU | CPU | Form factor
CM5 (2024) | Raspberry Pi 5 | Broadcom BCM2712 | VideoCore VII | 4 × Cortex-A76 at 2.4 GHz | Dual 100-pin connectors

Model | Based on | SoC | GPU | CPU | Form factor
CM4S (2022) | Raspberry Pi 4 Model B (in CM3 form factor) | Broadcom BCM2711 | VideoCore VI | 4 × Cortex-A72 at 1.5 GHz | DDR2 SODIMM

Model | Based on | SoC | GPU | CPU | Form factor
CM4 (2020) | Raspberry Pi 4 Model B | Broadcom BCM2711 | VideoCore VI | 4 × Cortex-A72 at 1.5 GHz | Dual 100-pin connectors
```

#### getting-started:hardware-prerequisites-equipment-output-peripherals-display-and-audio-displays:003

```text
Getting started > Hardware prerequisites > Equipment > Output peripherals (display and audio) > Displays

Model | Display outputs | Cables and adapters for displays using full-size HDMI
Raspberry Pi 4 Model B | Two micro-HDMI ports, plus a 3.5 mm TRRS jack for audio and composite video. | Use a micro-HDMI-to-HDMI cable; connect the larger (full HDMI) end of the cable to your display.

Model | Display outputs | Cables and adapters for displays using full-size HDMI
Raspberry Pi 3 (all models) | HDMI port plus a 3.5 mm TRRS jack for audio and composite video. | Use a standard HDMI cable.

Model | Display outputs | Cables and adapters for displays using full-size HDMI
Raspberry Pi 2 Model B | HDMI port plus a 3.5 mm TRRS jack for audio and composite video. | Use a standard HDMI cable.

Model | Display outputs | Cables and adapters for displays using full-size HDMI
Raspberry Pi 1 Model A+ and B+ | HDMI port plus a 3.5 mm TRRS jack for audio and composite video. | Use a standard HDMI cable.
```

#### raspberry-pi:power-supply-typical-power-requirements-extra-pmic-features-on-raspberry-pi-4-raspberry-pi-5-and-compute-module-4:001

```text
Raspberry Pi computer hardware > Power supply > Typical power requirements > Extra PMIC features on Raspberry Pi 4, Raspberry Pi 5 and Compute Module 4

Extra PMIC features on Raspberry Pi 4, Raspberry Pi 5 and Compute Module 4

A range of PMIC devices have been used on Raspberry Pi 4, Raspberry Pi 5, and CM4. All the PMICs provide extra functionality alongside that of voltage supply. This document describes how to access these features in software.
```

### Failure example

Run: original recording, old validator failure with missing citation; fixed replay shown

Question ID: Q-A-04
Question: how much current can one GPIO output supply?

Original model answer: An individual GPIO pin can supply up to 16 mA to an attached device [1, 4]. For RP1 products, output currents vary depending on drive strength, ranging from min values of 4.5 mA up to max values of 40.5 mA under various conditions [3, 5].
Old validator issues: malformed_citation, missing_citation

Returned outcome: answer
Returned answer: An individual GPIO pin can supply up to 16 mA to an attached device [1][4]. For RP1 products, output currents vary depending on drive strength, ranging from min values of 4.5 mA up to max values of 40.5 mA under various conditions [3][5].
Citation issues: none

All retrieved chunk IDs:
- raspberry-pi:40-pin-gpio-header-gpio-pin-inputs-outputs-and-communication-protocols-outputs:001 | Raspberry Pi computer hardware > 40-pin GPIO header > GPIO pin inputs, outputs, and communication protocols > Outputs
- raspberry-pi:40-pin-gpio-header-voltage-specifications:001 | Raspberry Pi computer hardware > 40-pin GPIO header > Voltage specifications
- raspberry-pi:40-pin-gpio-header-voltage-specifications-rp1-products:002 | Raspberry Pi computer hardware > 40-pin GPIO header > Voltage specifications > RP1 products
- raspberry-pi:power-supply-typical-power-requirements:005 | Raspberry Pi computer hardware > Power supply > Typical power requirements
- raspberry-pi:40-pin-gpio-header-voltage-specifications-rp1-products:003 | Raspberry Pi computer hardware > 40-pin GPIO header > Voltage specifications > RP1 products

Returned citation mappings:
- [1] → raspberry-pi:40-pin-gpio-header-gpio-pin-inputs-outputs-and-communication-protocols-outputs:001 | https://www.raspberrypi.com/documentation/computers/raspberry-pi.html
- [3] → raspberry-pi:40-pin-gpio-header-voltage-specifications-rp1-products:002 | https://www.raspberrypi.com/documentation/computers/raspberry-pi.html
- [4] → raspberry-pi:power-supply-typical-power-requirements:005 | https://www.raspberrypi.com/documentation/computers/raspberry-pi.html
- [5] → raspberry-pi:40-pin-gpio-header-voltage-specifications-rp1-products:003 | https://www.raspberrypi.com/documentation/computers/raspberry-pi.html

Cited evidence, unchanged:

#### raspberry-pi:40-pin-gpio-header-gpio-pin-inputs-outputs-and-communication-protocols-outputs:001

```text
Raspberry Pi computer hardware > 40-pin GPIO header > GPIO pin inputs, outputs, and communication protocols > Outputs

A GPIO pin designated as an output can be set to high (3.3 V) or low (0 V) to control connected electronic components.

An individual GPIO pin can supply up to 16 mA to an attached device, and all GPIO pins combined can supply a maximum total current of 50 mA.

Warning | While connecting simple components to GPIO pins is generally safe when wired correctly, take care when connecting electronic components to your Raspberry Pi. For LEDs, use a suitable current-limiting resistor. For motors, use a suitable motor driver, such as an H-bridge or motor controller board; never connect motors directly to GPIO pins.
```

#### raspberry-pi:40-pin-gpio-header-voltage-specifications-rp1-products:002

```text
Raspberry Pi computer hardware > 40-pin GPIO header > Voltage specifications > RP1 products

Symbol | Parameter | Conditions | Min | Typical | Max | Unit
IOL | Output current | Drive strength = 4 mA | 9.2 | 14.3 | 20.2 | mA

Symbol | Parameter | Conditions | Min | Typical | Max | Unit
IOL | Output current | Drive strength = 8 mA | 15.3 | 23.9 | 33.7 | mA

Symbol | Parameter | Conditions | Min | Typical | Max | Unit
IOL | Output current | Drive strength = 12 mA | 18.4 | 28.7 | 40.5 | mA

Symbol | Parameter | Conditions | Min | Typical | Max | Unit
IOH | Output current | Drive strength = 2 mA | 4.5 | 6.3 | 8.4 | mA

Symbol | Parameter | Conditions | Min | Typical | Max | Unit
IOH | Output current | Drive strength = 4 mA | 6.8 | 9.5 | 12.6 | mA

Symbol | Parameter | Conditions | Min | Typical | Max | Unit
IOH | Output current | Drive strength = 8 mA | 11.4 | 15.8 | 21 | mA
```

#### raspberry-pi:power-supply-typical-power-requirements:005

```text
Raspberry Pi computer hardware > Power supply > Typical power requirements

Interface or peripheral | Typical current draw
GPIO pin (individual) | Up to 16 mA

Interface or peripheral | Typical current draw
HDMI port | 50 mA

Interface or peripheral | Typical current draw
Camera Module | 250 mA

Interface or peripheral | Typical current draw
Case fan | 60 mA at 5 V (300 mW)

Interface or peripheral | Typical current draw
USB keyboard or mouse | 100 mA to 1,000 mA

The following table describes the current (in amps) drawn by different Raspberry Pi models across various workloads:

 |  | Raspberry Pi 1B+ | Raspberry Pi 2B | Raspberry Pi 3B | Raspberry Pi Zero | Raspberry Pi 4B
Boot | Max | 0.26 | 0.40 | 0.75 | 0.20 | 0.85

 |  | Raspberry Pi 1B+ | Raspberry Pi 2B | Raspberry Pi 3B | Raspberry Pi Zero | Raspberry Pi 4B
 | Avg | 0.22 | 0.22 | 0.35 | 0.15 | 0.7
```

#### raspberry-pi:40-pin-gpio-header-voltage-specifications-rp1-products:003

```text
Raspberry Pi computer hardware > 40-pin GPIO header > Voltage specifications > RP1 products

Symbol | Parameter | Conditions | Min | Typical | Max | Unit
IOH | Output current | Drive strength = 12 mA | 13.6 | 19 | 25.2 | mA

Symbol | Parameter | Conditions | Min | Typical | Max | Unit
RPU | Pull-up resistor | - | 37 | 55 | 86 | kΩ

Symbol | Parameter | Conditions | Min | Typical | Max | Unit
RPD | Pulldown resistor | - | 35 | 55 | 98 | kΩ
```
# Post-execution freeze amendment proposed (2026-12-19)

The original implementation `56fe290` and freeze `fc48490` remain intact. After the held-out live recording, replay revealed that rewrite fallback events were not recorded. The proposed amendment records future official rewrite failures separately from Gemini responses and adds explicit, validated retrospective recovery for the existing recording. It changes no model, prompt, retrieval, thresholds, data or metrics. This amendment is uncommitted and requires human review; the original live-recording freeze guard continues to reject the changed implementation. It is not authorization for another live evaluation.

The recovery manifest is generated from the preserved live report and canonical rewrite identities. Its four entries represent observed original-query fallbacks with no response record; they do not establish the original exception, HTTP status, or whether the underlying OS error arose in transport or cache persistence. Cached malformed responses remain ordinary response records. Recovery replay requires explicit `--rewrite-recovery` and verifies the manifest against the original report, freeze hash and available rewrite records. New live failures are stored as typed events in a separate directory; an event recording failure aborts evaluation. Genuine replay misses still fail. Recovery replay is labeled retrospective rather than a new live recording.

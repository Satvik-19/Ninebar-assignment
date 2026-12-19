# Agent workflow

## Responsibilities

The human set scope, approved corpus boundaries, supplied the rewrite prompt and selected thresholds. Codex implemented the Python components, tests, documentation and reproducibility tooling. ChatGPT assisted planning, debugging and review in separate conversations. The owner approved the citation-review judgments, which were prepared with AI assistance.

Claude drafted gold candidates in separate chat sessions from the parsed corpus. The human reviewed every item, and `eval/validate_gold.py` validated the resulting labels.

The design sessions established corpus boundaries, the baseline comparison and the rewrite contract before their respective implementation slices. The human supplied the rewrite instructions, made scope and threshold decisions, manually saved the source pages and reviewed the gold labels. Codex made the implementation, test and report changes under that direction; the human approved the resulting experimental choices.

## Engineering decisions

| Decision | Intervention and result |
| --- | --- |
| Corpus scope | The human selected section boundaries for device differences and exact options, excluded generic setup instructions and froze hashes before gold writing. |
| Architecture | Plain Python and a thin VectorStore interface kept embedded Qdrant, retrieval and generation independently inspectable. |
| Baseline | Raw-query Row A results were committed before rewriting. The same index and settings were retained for the comparison. |
| Entity preservation | The human supplied a general V2 instruction after the Camera Module 2 revision failure, then froze the prompt after a bounded dev comparison. |
| Citations | Grouped markers exposed a parsing defect. Validation expands valid groups and rejects invalid source references; claim support remains a separate review. |
| Extractive fallback | The initial selector regressed on dev evidence. Codex tested an evidence-block selector that preserves qualifications; its conservative coverage remains separate from the official Gemini comparison. |
| Replay | Unrecorded rewrite failures prevented faithful replay. A labelled retrospective manifest recovered observed fallback decisions without inventing exception details. |
| Evaluation | A, B and B-offline share V3 generation. The human kept test results out of development tuning and approved the final review judgments. |

## Tools and skills

The human supplied the standalone-query prompt and approved V2 after the camera identity comparison. Codex implemented the versioned rewrite and session interfaces, recorded the calls and preserved V1 results. The V3 answer prompt uses retrieved evidence and prior questions for intent; evaluation supplies teacher-forced history, while the application stores actual turns.

Codex loaded the Matt Pocock setup and grilling instructions from their installed files to establish local decision records and corpus boundaries. The TDD skill guided behavioral tests for chunking, citations, replay, sessions and rewriting. GSD Pi was not used for the core pipeline. Docker and browser checks exercised the packaged application and recorded demos.

## Verification and audit

Review the [decision index](docs/DECISIONS.md), append-only handoff and commit trailers for the development trail. Snapshot verification checks the saved corpus; tests cover component behavior and API integration. The [evaluation guide](docs/EVAL.md) describes keyless replay and the dev gate. Compare claims with the passages in the [citation support review](eval/results/citation_review_sheet.md), which records the owner's approval of the AI-assisted judgments.

For a teammate audit, start with [D-001 and the indexed decisions](docs/DECISIONS.md), then compare the [original freeze](eval/results/FREEZE.md) and [replay amendment](eval/results/FREEZE_AMENDMENT.md). Run `python -m scripts.verify_snapshot`, `python -m unittest discover -s tests -v` and `python -m eval.dev_gate` locally. Use the [evaluation guide](docs/EVAL.md) for keyless replay into fresh output paths, then compare the metrics and cited passages with the recorded reports and review sheet.

The human-reported model for earlier Codex sessions was GPT-6.1 Terra (Medium). Session-specific provenance is recorded in the handoff.

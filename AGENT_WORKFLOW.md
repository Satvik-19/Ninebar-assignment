# Agent workflow

## Tools and sessions

- Task 1: Codex read the project brief, verified candidate URLs with web browsing, and created the scaffold and documentation. The prior session recorded only GPT-6; its exact variant was not independently visible.
- Task 2: Codex; GPT-6.1 Terra (Medium), as reported by human. The agent cannot independently see its exact variant. Commit trailer: `Agent: codex (model reported by human: GPT-6.1 Terra, Medium)`.

## Prompts and human steering

- Task 1 followed the human's first-session instruction and the final project brief.
- Task 2 followed the revised skills setup and ADR layout instructions and the human's review of the setup draft.

## AI-generated and manually changed work

Gold drafted by Claude in separate chat sessions from the parsed corpus; every item reviewed by the human; validated by eval/validate_gold.py

- Task 1 files were agent-generated; the project brief was supplied by the human. Task 2 documentation and scaffold fixes were agent-generated from human directions. Human review is pending.

## Skills used

- Task 1: none.
- Task 2: `setup-matt-pocock-skills`, loaded manually from its installed `SKILL.md` because it was absent from the exposed catalog. It guided repository inspection, user questions and draft review, and the local tracker and domain documentation setup. Triage labels were omitted at the human's direction.
- Task 3: `grill-with-docs` and its `grilling` and `domain-modeling` instructions were loaded manually from installed files to guide the corpus boundary discussion and decision record.

- Ingestion slice: `mattpocock-skills:tdd` guided behavior-focused chunking and vector-store tests; the public parsing and store interfaces cover the human-requested evidence and idempotence behaviors.

- Generation slice: `mattpocock-skills:tdd` guided public-seam tests for replay, citations, abstention, generation, and transport; no rewrite or session-state skills were run.
- Row B slice: `mattpocock-skills:tdd` guided behavior tests at the human-approved session, rewrite and retrieval seams. The human supplied the rewrite prompt and chose teacher-forced preceding questions and short answers; Codex implemented the interfaces and reviewed dev retrieval.
- Extractive correction: Codex used behavior-first synthetic tests and compared verbatim excerpts with cited dev evidence. The resulting support checks are preliminary; the human still owns the formal citation-support review. Docker verification used a uniquely named network-disabled test container, which was stopped after the checks.

## Skills

| Phase | Skill | When | Expected output |
| --- | --- | --- | --- |
| Corpus and design | grill-with-docs | Corpus boundaries; before ingestion/chunking, eval harness and gold schema, and rewriter/abstention design | Resolved questions and documented decisions. |
| Evaluation | to-spec | Once, for the eval harness only | Spec in `docs/specs/`; no to-tickets: HANDOFF Next is the ticket list. |
| Implementation | tdd | Chunker table headers; Recall/MRR on tiny hand-made cases; citation validator; session isolation; replay cache miss; rule-based rewriter | Behavioural tests and implementation in small cycles. |
| Investigation | diagnosing-bugs | Suspicious metrics, wrong retrievals, or rewrites dropping constraints | Evidence-backed diagnosis and fix. |
| Review | code-review | End of each phase and before release tag | Findings against `docs/PROJECT_BRIEF.md` as the Spec axis. |
| Agent instructions | writing-for-agents | AGENTS.md and prompt files | Clear, auditable agent instructions. |
| Architecture | improve-codebase-architecture | Optional, once near the end | Targeted architecture assessment. |
| Clarification | wait-what | When a decision or explanation needs clarification | Clarified understanding. |

Not used: handoff, claude-handoff, implement, implement-spec, software-factory, triage, wayfinder. GSD Pi is a separate harness, not a skill; do not run it for this task.

## Failures and corrections

- The brief was initially found at the repository root rather than the path stated in the request; it was moved to `docs/` before Task 2.
- The original single-file decision log conflicted with the skill's ADR layout; the human chose individual ADRs with an index.

## Audit

- Review commits and their agent trailers, decisions, handoff entries, tests, and future evaluation artifacts; verify human ownership of gold and interpret metrics separately.

## Engineering decisions and review trail

ChatGPT assisted planning, prompt development, debugging and review in separate conversations. Claude drafted gold candidates in separate chats. The human verified the gold items and selected thresholds. Citation support assessments were prepared with AI assistance and await owner confirmation. Codex implemented and tested the code, recorded decisions and maintained the documentation. The human supplied the rewrite prompt and selected V2 after reviewing dev behavior. The exact model provenance is recorded per session in HANDOFF. The human reported GPT-6.1 Terra (Medium) for earlier Codex work; this documentation session uses gpt-6-luna.

The [decision index](docs/DECISIONS.md) and [handoff](docs/HANDOFF.md) provide the review trail. The planning history was consolidated locally into three commits with a local backup branch before the first push. The independent dense baseline was committed before conversational improvement. Later commits preserve the experiments and corrections.

## Engineering episodes

| Decision or issue | Evidence and outcome |
|---|---|
| Corpus and chunker freeze | The human accepted 638 chunks and preserved boundaries before gold writing. Short sections remain a trade-off. |
| Independent baseline | Row A searches the raw question without a model. Its results precede Row B in Git. |
| Citation parsing | Grouped markers caused failures. Validation now expands valid groups and fails closed on invalid or missing citations. Support was assessed provisionally with AI assistance; owner confirmation remains pending. |
| Camera identity | V1 confused older Camera Module 2 boards with a different product. The human approved the V2 identity instruction after a bounded dev comparison. Topic switches and ambiguous references remain imperfect. |
| Offline rewriting | A strong retrieval score from the earlier helper did not prove intent preservation. The combined rules retain labelled augmentation and conservative resolution. |
| Extractive experiments | An early selector regressed. The later evidence-block selector retained qualifications but still abstained on many answerable dev questions. It remains a separate fallback. |
| Grounding | V3 requires citations for answers. The human selected the 0.60 score safeguard and 0.80 dev gate. Neither establishes semantic support. |
| Replay recovery | Four original-query fallbacks lacked failure records. The separate amendment preserves observed behavior and documents unknown exception details. |
| Docker and browser | Network-disabled runs verified the baked index, replay and gate. Browser review distinguished manual development recordings from built-in demo recordings. |

## Audit procedure

Inspect the brief, ADRs, Git diffs and agent trailers. Verify snapshot hashes, run the tests and dev gate, then replay the official reports using the [evaluation guide](docs/EVAL.md). Compare cited passages with claims in the human review sheet. The citation support review contains AI-assisted preliminary judgments and a separate owner confirmation section.

Skills actually applied are recorded above. The skills table describes intended usage as well as completed work. GSD Pi was not used for the core pipeline.

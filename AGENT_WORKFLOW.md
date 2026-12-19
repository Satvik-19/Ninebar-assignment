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

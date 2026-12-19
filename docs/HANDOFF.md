# Handoff

### [1] 2026-12-18 17:09 | Agent: codex (GPT-6) | Tool: Codex | Commit: dfc8ec7
- Goal: Complete Task 1 scaffold and propose a corpus for human approval.
- Done: Contract-only modules, pinned named dependencies, stub targets, one test, documentation templates, and ten verified HTML candidates; no ingestion or gold edits.
- Files touched: PROJECT_BRIEF.md, app/, eval/ modules, tests/, Makefile, requirements.txt, .gitignore, .env.example, AGENTS.md, README.md, AGENT_WORKFLOW.md, docs/, data/ATTRIBUTION.md.
- Tests/eval status: MinGW Make test: 1 passed; eval: not implemented (expected); no evaluation rows run.
- Broken / in progress: Eval and other non-test targets are stubs; empty directories are not tracked by Git.
- Decisions (D-NNN): D-001 proposed pending approval; D-002 embedded Qdrant boundary.
- Next (max 3, ordered): 1. Obtain corpus approval and boundaries. 2. Snapshot and attribute approved HTML. 3. Implement ingestion and chunking with tests.
- Gotchas: Brief is at repository root; GNU MSYS Make could not start in sandbox; MinGW Make required `SHELL=cmd.exe` for eval stub. Large pages may exceed chunk target.
- Needs human input: Approve or revise the proposed page list and any page boundaries.

### [2] 2026-12-18 17:20 | Agent: codex, GPT-6.1 Terra (Medium), as reported by human | Tool: Codex | Commit: bc53a7d
- Goal: Set up Pocock skills and fix the Task 1 scaffold without touching the corpus.
- Done: Manually loaded setup skill; local tracker/domain configuration, glossary, skills plan, ignored scratch, tracked empty directories, portable Make stubs, and ADR index.
- Files touched: AGENTS.md, AGENT_WORKFLOW.md, GLOSSARY.md, .gitignore, Makefile, directory placeholders, docs/agents/, docs/SKILLS_PLAN.md, docs/adr/, docs/DECISIONS.md, docs/PROJECT_BRIEF.md.
- Tests/eval status: POSIX `make test`: 1 passed; `make eval`: not implemented, expected; no evaluation rows run.
- Broken / in progress: Non-test Make targets remain stubs; setup skill was manually loaded; Python needed to be added to POSIX PATH.
- Decisions (D-NNN): D-001 remains PROPOSED; D-002 converted; D-003 skills policy DECIDED by human.
- Next (max 3, ordered): 1. Obtain human approval of corpus and boundaries. 2. Snapshot and attribute approved HTML. 3. Implement ingestion and chunking with tests.
- Gotchas: Entry [1] recorded the brief at the root and a single-file decision log; this entry supersedes those details. The brief moved to docs/ and sections 10 and 13 now specify indexed ADRs. `eval/gold/` contains only the human-authorized .gitkeep.
- Needs human input: Approve or revise the proposed corpus page list and boundaries before ingestion.

### [3] 2026-12-18 17:35 | Agent: codex, GPT-6.1 Terra (Medium), as reported by human | Tool: Codex | Commit: c2c4945
- Goal: Apply approved publish audit and complete local hygiene before first push.
- Done: Folded skills plan into workflow; retained placeholders; renamed branch main; added LF rules, MIT code license, truthful README, and ignores.
- Files touched: AGENTS.md, AGENT_WORKFLOW.md, docs/SKILLS_PLAN.md (removed), docs/PROJECT_BRIEF.md, docs/DECISIONS.md, docs/adr/0001-corpus.md, .gitattributes, .editorconfig, .gitignore, LICENSE, README.md.
- Tests/eval status: POSIX `make test`: 1 passed; `make eval`: not implemented, expected; no rows run.
- Broken / in progress: App and evaluation remain unimplemented; repository-level Git name and email are unset; no remote configured.
- Decisions (D-NNN): D-001 remains PROPOSED; brief sections 4 and 10 now set 250–600 chunks and retain sizing evidence with the final list in D-001.
- Next (max 3, ordered): 1. Obtain OK to push and push main. 2. Size proposed corpus in scratch and document findings. 3. Discuss boundaries and obtain a corpus decision.
- Gotchas: Renormalization changed no existing tracked content; POSIX shell needs Python on PATH. Proposal is temporary until D-001 is decided.
- Needs human input: OK to push; corpus boundaries and final approval remain pending.

### [4] 2026-12-18 18:12 | Agent: codex, GPT-6.1 Terra (Medium), as reported by human | Tool: Codex | Commit: e9617cc
- Goal: Verify and freeze the human-approved corpus before gold or retrieval.
- Done: Ten browser-saved HTML files, byte-stable Git attributes, SHA-256 manifest, offline verifier and tests; human approved boundaries and preregistered fallback.
- Files touched: data/raw/, data/manifest.json, .gitattributes, scripts/verify_snapshot.py, tests/test_snapshot.py, docs/adr/0001-corpus.md, docs/DECISIONS.md, docs/CORPUS_SIZING.md, README.md, AGENT_WORKFLOW.md; proposal removed.
- Tests/eval status: 7 tests passed; all 10 snapshots verified; no retrieval or evaluation rows run.
- Broken / in progress: Ingestion and chunking not implemented; 211–369 estimated chunks, midpoint 268, not a measured count.
- Decisions (D-NNN): D-001 DECIDED; hashes and heading boundaries frozen. Changes require dated rationale and gold-impact note; under-250 fallback order is recorded.
- Next (max 3, ordered): 1. Send all ingestion/chunking design questions in one numbered message with defaults. 2. Implement approved ingestion and tests. 3. Check page-specific eLinux attribution before submission.
- Gotchas: Remote access omits generic setup and has no explicit Pi 5 reference; USB boot modes fallback has no explicit Pi 4/5 mention. Saved HTML is browser-serialized; direct script requests returned 403.
- Needs human input: Ingestion/chunking design decisions; human owns all gold questions and labels.

### [5] 2026-12-18 18:17 | Agent: codex, GPT-6.1 Terra (Medium), as reported by human | Tool: Codex | Commit: 50d5f04 (pre-squash)
- Goal: Rebuild the planning history as three local commits and preserve the original history.
- Done: History squashed on 2026-12-18; local `backup/pre-squash` preserves the previous history. Earlier handoff commit hashes refer to that pre-squash history.
- Files touched: This handoff entry; all other tracked content is preserved by the history rewrite.
- Tests/eval status: First commit's isolated scaffold test passed; full suite and snapshot hashes to be checked after the rewrite; no evaluation rows run.
- Broken / in progress: Ingestion and evaluation remain unimplemented; do not push until the human recreates the remote and authorizes it.
- Decisions (D-NNN): D-001 remains DECIDED; corpus boundaries and raw hashes stay frozen.
- Next (max 3, ordered): 1. Await human answers to the bundled ingestion/chunking design questions. 2. Build approved ingestion and chunking with tests. 3. Verify page-specific eLinux attribution before submission.
- Gotchas: The prior remote has the old history; never force-push or push the local backup branch.
- Needs human input: Ingestion/chunking design choices and a later push instruction.

### [6] 2026-12-18 18:44 | Agent: codex, GPT-6.1 Terra (Medium), as reported by human | Tool: Codex | Commit: a846653 (parent)
- Goal: Implement the approved frozen-corpus ingestion and heading-aware chunker.
- Done: Parsed ten pages, preserved tables and code, cached BGE model, added cosine Qdrant store and deterministic IDs/content hashes, and wrote parsed Markdown.
- Files touched: app/ingestion/, app/retrieval/vector_store.py, app/evaluation/normalization.py, tests/, data/parsed/, Makefile, .gitignore, README.md, GLOSSARY.md, AGENT_WORKFLOW.md, docs/DECISIONS.md, docs/adr/0004-embedding-chunking.md.
- Tests/eval status: 15 tests passed with pinned dependencies; snapshot verifier 10/10; repeated ingestion: 638 chunks and points, unchanged parsed hashes; no eval rows run.
- Broken / in progress: 638 exceeds the approximate 250–600 target; boundaries remain frozen; 34 chunks are under 50 tokens. No fallback applied.
- Decisions (D-NNN): D-004 records model and chunk rules; D-001 frozen boundaries and hashes unchanged.
- Next (max 3, ordered): 1. Review parsed chunks and have the human write gold. 2. Design and build the evaluation harness. 3. Check page-specific eLinux attribution before submission.
- Gotchas: Four size exceptions are recorded in D-004. Docker must bake the embedding model into its image for offline review.
- Needs human input: Review the 638-chunk count and author all gold questions and evidence snippets.

### [7] 2026-12-18 18:49 | Agent: codex, GPT-6.1 Terra (Medium), as reported by human | Tool: Codex | Commit: a846653 (parent before amend)
- Goal: Check chunk-size distribution and record the accepted corpus count before evaluation work.
- Done: Measured 638 chunks; median 150.5 model tokens, 186 below 100, 406 below 200, three above 350. D-001 records the underestimated count and unchanged boundaries.
- Files touched: docs/adr/0001-corpus.md, docs/DECISIONS.md, docs/HANDOFF.md; folded into the local ingestion commit.
- Tests/eval status: No gold or evaluation rows run; ingestion tests to be rerun before amend.
- Broken / in progress: Chunker freeze awaits human decision on merging related short sections; no gold has been written.
- Decisions (D-NNN): D-001 human accepts 638; frozen source boundaries and hashes unchanged.
- Next (max 3, ordered): 1. Obtain human decision on chunker change and freeze. 2. Build gold validator, metrics, and runner using fake fixtures. 3. Build and test dense row A without real gold.
- Gotchas: Future parser/chunker changes after freeze require prior human notice and a gold-validator rerun; bake the embedding model into Docker later.
- Needs human input: Approve or reject the short-section merge, then explicitly freeze the chunker.

### [8] 2026-12-18 19:26 | Agent: codex, GPT-6.1 Terra (Medium), as reported by human | Tool: Codex | Commit: 036f79b (first slice)
- Goal: Freeze the chunker and implement gold validation, relevance metrics, and offline dense Row A.
- Done: Human declined sibling merging; added validator, seeded bootstrap and slices, runner, raw-query dense retrieval, and synthetic tests.
- Files touched: eval/metrics.py, eval/validate_gold.py, eval/run_eval.py, app/retrieval/dense.py, tests/, Makefile, README.md, GLOSSARY.md, docs/EVAL.md, docs/DECISIONS.md, docs/adr/0004-embedding-chunking.md.
- Tests/eval status: 28 tests passed with pinned dependencies; `make eval` fails before reading gold because the regression threshold is unset. No real evaluation row run.
- Broken / in progress: Human gold batches exist untracked; they were not edited, staged, or evaluated. No baseline results yet.
- Decisions (D-NNN): D-004 chunker frozen as-is; future parser/chunker changes require advance human notice and rerunning the gold validator.
- Next (max 3, ordered): 1. Human review and authorize validation of gold batches. 2. Run and commit baseline Row A after gold is ready. 3. Set a dev-only regression threshold after baseline.
- Gotchas: Baseline opens cached model locally only; no rewrite or LLM. Human gold and evaluation results remain separate from test fixtures.
- Needs human input: Review gold and choose the regression threshold after the baseline exists.

### [9] 2026-12-18 22:41 | Agent: codex, GPT-6.1 Terra (Medium), as reported by human | Tool: Codex | Commit: 2b57966
- Goal: Validate and commit human-reviewed gold, then record the offline dense baseline before rewriting.
- Done: Gold validation: 57 questions, zero errors or warnings; committed gold provenance and Row A results, slices, latencies, and seven raw misses.
- Files touched: AGENT_WORKFLOW.md, eval/gold/, eval/results/, eval/metrics.py, eval/run_eval.py, tests/test_metrics.py, tests/test_eval_runner.py, README.md, docs/EVAL.md, docs/HANDOFF.md.
- Tests/eval status: 30 tests passed. Row A answerable n=49: Recall@5 0.673, MRR 0.505; no abstention measurement. Follow-up n=21: Recall@5 0.286, MRR 0.186.
- Broken / in progress: `make eval` gate threshold remains unset as requested; no improvement or answer-quality evaluation exists yet.
- Decisions (D-NNN): D-004 chunker remains frozen; topic switches are standalone in the follow-up slice, based on human tags.
- Next (max 3, ordered): 1. Human review of baseline and raw misses. 2. Human selects a dev-only regression threshold. 3. Design the rewrite and replay improvement.
- Gotchas: Only one standalone Recall@5 miss exists; second standalone example is a top-1 miss. Model/index were warm; no cold-start timing.
- Needs human input: Regression threshold and human-owned rewrite prompt; no gold edits by agents.

### [10] 2026-12-18 23:10 | Agent: codex, GPT-6.1 Terra (Medium), as reported by human | Tool: Codex | Commit: 764140f (parent)
- Goal: Add generation, citations, abstention safeguards, and replay independently of rewriting and session state.
- Done: Evidence-only Gemini, citation checks, conservative extractive fallback, configurable score safeguard, dev-only calibration, and 57 answer caches for gemini-3.5-flash-lite.
- Files touched: app/generation/, eval/generation_eval.py, eval/calibrate_abstention.py, eval/results/abstention_dev.md, cache/*.json, tests/, Makefile, .env.example, README.md, AGENT_WORKFLOW.md, docs/EVAL.md, docs/DECISIONS.md, docs/adr/0005-generation-replay.md.
- Tests/eval status: 52 tests passed; all 57 answers replayed without a key with network blocked; extractive dev run covered 17. `make eval` failed because regression threshold is unset; Row A results unchanged.
- Broken / in progress: Human citation-support review not done. Of 57 cached responses, 12 had malformed grouped markers and 9 then lacked valid citations; flags are not support judgments.
- Decisions (D-NNN): D-005 generation and record/replay; retrieval-score threshold remains unset pending human decision.
- Next (max 3, ordered): 1. Human chooses a score threshold using the dev report. 2. Human reviews citation support. 3. Design rewriting and session state separately.
- Gotchas: Dev calibration has 17 questions, four unanswerable; cosine similarity is not a probability. Extractive fallback is conservative and explicitly labeled.
- Needs human input: Select the abstention threshold and later provide the human-owned rewrite prompt; regression threshold also remains unset.

### [11] 2026-12-18 23:38 | Agent: codex, GPT-6.1 Terra (Medium), as reported by human | Tool: Codex | Commit: d97f9e4 (parent)
- Goal: Repair grouped citation handling and fail closed on citation validation errors.
- Done: Inspected all 57 original responses; parsed grouped and duplicate markers, validated source metadata, and abstained on invalid/missing citations. Recorded and replayed 57 separate review calls.
- Files touched: app/generation/answer.py, app/generation/citations.py, eval/generation_eval.py, tests/test_citations.py, tests/test_generation.py, tests/test_generation_eval.py, cache/citation_review/, eval/results/citation_review_live.json, eval/results/citation_review_replay.json, docs/EVAL.md, docs/adr/0005-generation-replay.md, docs/DECISIONS.md, docs/HANDOFF.md.
- Tests/eval status: 62 tests passed; fresh 57/57 replayed with no key and network blocked. `make eval` failed as expected because its regression threshold is unset.
- Broken / in progress: Original run: 32 responses with valid mappings, 12 malformed, nine missing, 12 flagged. New run: 41 with mappings, zero malformed, missing, or validation failures; 16 abstentions.
- Decisions (D-NNN): D-005 updated for grouped markers and fail-closed behavior; no abstention threshold selected.
- Next (max 3, ordered): 1. Human reviews deterministic answer, partial, and historical failure examples in docs/EVAL.md. 2. Human reviews citation support. 3. Decide next work after review.
- Gotchas: Citation validity is structural, not proof of claim support; fresh and original recordings can differ. Original caches, gold, frozen chunker, 638-point index, and Row A results remain unchanged.
- Needs human input: Review example claims against cited retrieved chunks; abstention and regression thresholds remain undecided.

### [12] 2026-12-19 11:09 | Agent: codex, model reported by human: GPT-6.1 Terra (Medium) | Tool: Codex | Commit: uncommitted
- Goal: Build and review Row B rewriting and session context on dev only.
- Done: Human supplied the prompt and approved four-turn teacher-forced history and public seams; added isolated sessions, cached rewriting, Row B dev comparison, and five rewrite recordings.
- Files touched: app/conversation/, eval/row_b_dev.py, eval/results/row_b_dev*.json, cache/rewrite_dev/, tests/, AGENT_WORKFLOW.md, docs/EVAL.md, docs/DECISIONS.md, docs/adr/0005-generation-replay.md, this entry.
- Tests/eval status: 74 tests passed; replay of 17 dev questions with network blocked and no key matched live rewrites, chunk order and metrics; `make eval` fails because its threshold is unset.
- Dev retrieval: answerable n=13; Recall@5 A 0.846/B 0.923, MRR A 0.631/B 0.750; follow-up n=5 Recall@5 A 0.600/B 0.800. No held-out evaluation.
- Broken / in progress: Q-B-02 rewrite incorrectly changes Camera Module 2 to v1; standalone/topic-switch behavior with nonempty history is not empirically measured. The basic rule-based helper is not an evaluated B-offline row.
- Decisions (D-NNN): D-005 records teacher-forced rewriting; threshold decisions remain open.
- Next (max 3, ordered): 1. Human reviews dev rewrites, regression and retained generation-audit findings. 2. Decide response to Q-B-02 before held-out evaluation. 3. Complete and evaluate a separate offline-rule baseline if required.
- Gotchas: Dev results do not establish generation or citation support quality; live and replay latency are reported separately. Original caches, Row A and frozen inputs remain unchanged.
- Needs human input: Review dev regression and authorize any further tuning; held-out evaluation must remain protected until review is complete.

### [13] 2026-12-19 11:19 | Agent: codex, model reported by human: GPT-6.1 Terra (Medium) | Tool: Codex | Commit: uncommitted
- Goal: Compare one human-directed v2 rewrite prompt with v1 and the existing rule-based helper on dev.
- Done: Preserved v1; recorded five v2 dev rewrites and five synthetic diagnostics; evaluated the existing B-offline helper without expanding it.
- Files touched: app/conversation/rewrite.py, app/conversation/row_b.py, eval/row_b_dev.py, eval/rewrite_diagnostics.py, eval/results/, cache/rewrite_dev_v2/, cache/rewrite_diagnostics_v2/, tests/test_rewrite.py, docs/EVAL.md, docs/DECISIONS.md, docs/adr/0005-generation-replay.md, this entry.
- Tests/eval status: 75 tests passed; v1, v2 and synthetic recordings replayed with network blocked and no key; B-offline also ran offline. Regression gate remains unset.
- Dev n=13: Recall@5 A/v1/v2/B-offline 0.846/0.923/1.000/1.000; follow-up n=5 0.600/0.800/1.000/1.000. No held-out evaluation.
- Broken / in progress: v2 synthetic cases changed a standalone question, added a Raspberry Pi constraint on a topic switch, and guessed an ambiguous reference. The rule helper does not truly resolve pronouns or entity changes.
- Decisions (D-NNN): D-005 documents prompt comparison; selection and score thresholds remain human decisions.
- Next (max 3, ordered): 1. Human reviews v1/v2 and synthetic failures. 2. Decide prompt version and B-offline scope. 3. Protect held-out test until the approved final evaluation.
- Gotchas: Five follow-ups and five diagnostics are too few for generalization; B-offline retrieval scores do not establish semantic correctness. No original cache or Row A result changed.
- Needs human input: Prompt version selection and how to address the incomplete rule-based baseline.

### [14] 2026-12-19 11:25 | Agent: codex, model reported by human: GPT-6.1 Terra (Medium) | Tool: Codex | Commit: uncommitted
- Goal: Freeze human-approved v2 and implement the required deterministic B-offline rewrite path.
- Done: V2 is the default; v1 artifacts retained. Added lexical entity carryover, pronoun and replacement rules and evaluated once on dev without an LLM or cache.
- Files touched: app/conversation/rewrite.py and row_b.py, eval/row_b_dev.py, eval/results/row_b_offline_completed_dev.json, tests/test_rewrite.py and test_row_b.py, docs/EVAL.md, docs/DECISIONS.md, docs/adr/0005-generation-replay.md, this entry.
- Tests/eval status: 80 tests passed; B-offline ran without a key with network blocked; default v2 replay matched the existing five recordings. `make eval` fails because the regression threshold is unset.
- Dev n=13 Recall@5 A/v1/v2/old-offline/new-offline 0.846/0.923/1.000/1.000/0.846; follow-up n=5 0.600/0.800/1.000/1.000/0.600.
- Broken / in progress: Lexical rules miss unresolved references and can shorten compound names; Q-B-02 becomes 'Module 2'. V2 synthetic topic-switch scope addition and ambiguity failures remain.
- Decisions (D-NNN): D-005 v2 officially frozen by human; no held-out evaluation or prompt tuning.
- Next (max 3, ordered): 1. Human reviews weak offline rewrites and whether they satisfy the brief. 2. Decide any separate offline improvement without tuning on dev. 3. Review milestone before held-out evaluation.
- Gotchas: Earlier helper's higher retrieval scores reflect concatenated previous questions, not necessarily correct standalone rewrites; both reports are preserved.
- Needs human input: Assess whether rule-based limitations are acceptable for submission; select regression and abstention thresholds separately.

### [15] 2026-12-19 11:31 | Agent: codex, model reported by human: GPT-6.1 Terra (Medium) | Tool: Codex | Commit: uncommitted
- Goal: Combine offline resolution with labelled contextual retrieval fallback and audit submission requirements.
- Done: Preserved compound entity names, resolved unambiguous references and labelled augmentation; retained both prior offline result artifacts and ran one dev-only comparison.
- Files touched: app/conversation/rewrite.py, eval/row_b_dev.py, tests/test_rewrite.py and test_row_b.py, eval/results/row_b_offline_combined_dev.json, docs/EVAL.md, docs/DECISIONS.md, docs/adr/0005-generation-replay.md, this entry.
- Tests/eval status: 83 tests passed; offline B and frozen v2 replay ran without a key with network blocked; all 10 snapshots verified; `make eval` fails because the threshold is unset.
- Dev n=13: combined B-offline Recall@5 1.000, MRR 0.795; follow-up n=5 Recall@5 1.000, MRR 0.767. No held-out evaluation or prompt tuning.
- Broken / in progress: Heuristic augmentation is not a standalone rewrite; topic-switch and ambiguous-reference behavior remains imperfect. Full conversational app and official Row B evaluation are unfinished.
- Decisions (D-NNN): D-005 keeps frozen v2 and documents the labelled offline fallback; threshold choices remain with human.
- Next (max 3, ordered): 1. Integrate conversation, generation and evaluation with dev calibration. 2. Package offline app/Docker and complete human-reviewed final evaluation. 3. Finish attribution, docs, checks and release.
- Gotchas: The combined offline result matches the old helper aggregate, not proof of semantic correctness. Existing recordings and results were not overwritten.
- Needs human input: Choose score and regression thresholds from dev, review citation support and failure analysis, and authorize final held-out evaluation when ready.

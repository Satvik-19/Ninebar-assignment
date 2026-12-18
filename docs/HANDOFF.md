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

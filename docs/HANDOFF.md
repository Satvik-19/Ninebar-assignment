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

### [16] 2026-12-19 11:47 | Agent: codex, model reported by human: GPT-6.1 Terra (Medium) | Tool: Codex | Commit: uncommitted
- Goal: Connect conversational chat, improve grounding prompts and prepare dev evaluation and threshold decisions.
- Done: Prior conversational milestone committed as 670655c; added API, CLI, static UI, session pipeline, separate answer prompt v2, dev comparison, decision table, and source attribution.
- Files touched: app/api/server.py, app/cli.py, app/conversation/chat.py, app/generation/answer.py, static/, tests/test_chat_integration.py, eval/integrated_dev.py, eval/dev_decisions.py, eval/results/, cache/answer_grounding_dev/, README.md, Makefile, requirements.txt, data/ATTRIBUTION.md, docs/DECISIONS.md, docs/EVAL.md, docs/adr/0005-generation-replay.md, docs/adr/0006-asgi-server.md, this entry.
- Tests/eval status: 89 tests passed; ten snapshots verified; dev A/B answers replayed without a key with network blocked; B-offline used extractive answers; `make eval` fails while gate unset.
- Dev answer facts: old A 0.769; new A/B 0.692/0.692 (n=13); new A/B abstention precision 0.667/0.571, recall 1.000/1.000 (n=17). Citation failures 1/3; support requires human review.
- Broken / in progress: Offline extractive demo abstained in five of six turns; V2 A still misses Q-C-02 intent; missing citations cause safe abstentions. No held-out evaluation or Docker packaging.
- Decisions (D-NNN): Human approved pinned Uvicorn (D-006); abstention and regression thresholds remain unset. Page-specific eLinux attribution needs further verification.
- Next (max 3, ordered): 1. Human reviews dev grounding and selects thresholds. 2. Complete packaging and official offline evaluation after held-out approval. 3. Finish citation-support review, attribution, docs and release.
- Gotchas: Structural citation validity does not establish support; current LLM recordings cover dev only. Auto-review rejected a live-answer request for B-offline; the separate offline row uses extractive answers instead.
- Needs human input: Threshold selections, review of grounding regressions, page-specific attribution and later final evaluation authorization.

### [17] 2026-12-19 12:23 | Agent: codex, model reported by human: GPT-6.1 Terra (Medium) | Tool: Codex | Commit: uncommitted
- Goal: Review answer failures, configure human-selected thresholds and prepare offline Docker packaging.
- Done: Four citation failures were uncited model outputs; one v3 prompt experiment fixed those observed failures. Human selected 0.60 score safeguard and 0.80 Row A dev gate; added dev-only replay gate and Docker configuration.
- Files touched: app/generation/, app/conversation/chat.py, app/api/server.py, app/cli.py, eval/, cache/answer_grounding_v3_dev/, Dockerfile, docker-compose.yml, .dockerignore, Makefile, tests/, README.md, data/ATTRIBUTION.md, docs/EVAL.md, docs/DECISIONS.md, docs/adr/0005-generation-replay.md, this entry.
- Tests/eval status: 94 tests passed; all ten snapshots verified; offline dev A/B replay matched v3 recordings; `make eval` passed Row A dev Recall@5 0.846 >= 0.80. No held-out evaluation.
- Dev answer facts n=13: v2 A/B 0.692/0.692; v3 A/B 0.769/0.923; v3 A/B citation failures 0/0. Human semantic support review remains outstanding.
- Broken / in progress: Extractive candidate regressed from 0.077 to 0.000 expected-fact coverage; previous conservative fallback remains active and abstains on five of six demo turns. Docker daemon unavailable and build hit a buildx lock permission error; image/runtime not verified.
- Decisions (D-NNN): D-005 records provisional thresholds and v3; none of the 17 dev cases in A, B or B-offline had top similarity below 0.60, so this threshold alone detects no dev unanswerables.
- Next (max 3, ordered): 1. Resolve extractive quality with human review without tuning on held-out data. 2. Verify Docker build and offline runtime on a working daemon. 3. Complete attribution, human support review and authorized final evaluation.
- Gotchas: V3 A still answers Q-C-02 off-topic; citation validity is not claim support. E-Linux page-specific attribution outside the explicit hardware SPI credit remains unverified.
- Needs human input: Review semantic support, extractive regression, remaining attribution and held-out evaluation readiness.

### [18] 2026-12-19 13:11 | Agent: codex, model reported by human: GPT-6.1 Terra (Medium) | Tool: Codex | Commit: uncommitted
- Goal: Fix extractive regression conservatively and verify Docker without touching unrelated resources.
- Done: Added entity-anchored verbatim evidence-block selection, retained qualifying paragraphs and table headers, and separately recorded dev comparison and the same three multi-turn examples.
- Files touched: app/generation/extractive.py, app/generation/answer.py, app/conversation/chat.py, eval/integrated_dev.py, tests/test_extractive_quality.py, eval/results/extractive_supported_final_dev.json, eval/results/chat_evidence_final_examples.json, data/ATTRIBUTION.md, README.md, AGENT_WORKFLOW.md, docs/EVAL.md, docs/adr/0005-generation-replay.md, this entry.
- Tests/eval status: 102 tests passed; ten snapshots verified; `make eval` passed at 0.846 >= 0.80; keyless network-blocked v3 replay passed.
- Dev: supported cited excerpts 1/13 to 4/13; provisional unsupported 0/1 to 0/4; answerable abstentions 12/13 to 9/13; all four unanswerables abstained. Human citation-support review remains outstanding.
- Docker: final source image built with cached dependency layers and fresh ingestion (638 points); isolated `--network none` API, static HTML, chat, citation source, session isolation, CLI and dev replay gate passed. Baked ONNX present and all ten parsed hashes matched host.
- Broken / in progress: Lexical extraction still abstains on nine answerable dev questions; final held-out results and human support review are not done. Compose host-published browser interaction was not tested.
- Decisions (D-NNN): Frozen v2 rewrite, v3 answer prompt, 0.60 safeguard and 0.80 gate unchanged. D-005 notes the separately evaluated evidence-block selector.
- Next (max 3, ordered): 1. Human reviews dev support and outstanding attribution. 2. Authorize and run frozen held-out evaluation. 3. Complete release documentation, final checks and tag.
- Gotchas: Preliminary support checks are not the required human review. Generic eLinux notices do not identify every derived section; the saved hardware page explicitly credits RPi_SPI.
- Needs human input: Semantic support and attribution review; authorization for held-out evaluation and final release.

### [19] 2026-12-19 16:17 | Agent: codex, model reported by human: GPT-6.1 Terra (Medium) | Tool: Codex | Commit: uncommitted
- Goal: Prepare the frozen common-generator final evaluation without live calls or held-out evaluation.
- Done: Added dev/test official runner using v3 for all rows, guarded recording and real-session demo replay, example UI, freeze-manifest preparation and blank seeded human review-sheet generator.
- Files touched: eval/official.py, eval/freeze_manifest.py, eval/record_demos.py, eval/review_sheet.py, eval/integrated_dev.py, eval/results/FREEZE.md, app/api/server.py, app/conversation/chat.py, static/index.html, tests/, Makefile, README.md, docs/EVAL.md, this entry.
- Tests/eval status: 106 tests passed; ten snapshots verified; `make eval` passed Row A dev Recall@5 0.846 >= 0.80. Official dev A/B v3 replay passed offline; B-offline replay correctly reports missing calls.
- Broken / in progress: Implementation and freeze are uncommitted; manifest implementation hash is PENDING. Four distinct B-offline dev answer recordings and all official test recordings are missing; no live calls or held-out evaluation were performed.
- Decisions (D-NNN): Row B-offline denotes rule-based retrieval; official answer-quality comparisons use the same v3 Gemini generator. Frozen prompts, rules, thresholds and historical artifacts remain unchanged.
- Next (max 3, ordered): 1. Human reviews and commits implementation, regenerates and separately commits freeze. 2. Human records missing dev/test calls and three real-session demonstrations. 3. Human conducts citation-support review and completes release checks.
- Gotchas: Row A held-out aggregate was already committed in 2b57966. Published-port Compose HTTP checks passed; the image must be rebuilt after the final freeze/recordings and includes an older version of the final official recording guard.
- Needs human input: Review and commit implementation/freeze, run authorized recording commands without sharing the key, manually review citations and approve final release.

### [20] 2026-12-19 16:27 | Agent: codex, model reported by human: GPT-6.1 Terra (Medium) | Tool: Codex | Commit: implementation commit following this entry
- Goal: Audit and commit the finalization implementation, then commit a separate freeze manifest.
- Done: Confirmed common v3 generator and split isolation; fixed review sampling to select 15 individual answerable row/question answers plus every unanswerable answer; clarified citation denominators and recording guards.
- Files touched: eval/review_sheet.py, eval/official.py, tests/test_official_eval.py, docs/EVAL.md, this entry, and previously uncommitted finalization files; FREEZE.md committed separately.
- Tests/eval status: 107 tests passed; ten snapshots verified; `make eval` passed Row A dev Recall@5 0.846 >= 0.80; keyless network-blocked official dev A/B replay passed.
- Broken / in progress: Four B-offline dev answer recordings, official test recordings and three real-session demo recordings remain unrecorded; no live or held-out calls were made.
- Decisions (D-NNN): Frozen query/answer prompts, corpus, retrieval, 0.60 safeguard and 0.80 gate unchanged; human citation-support judgments remain pending.
- Next (max 3, ordered): 1. Human runs authorized recording commands. 2. Human completes seeded citation-support review. 3. Rebuild release image after recordings and finish release review.
- Gotchas: Docker host-published HTTP was verified; the image requires rebuilding after final commits and recordings. Prior Row A held-out aggregate already exists in 2b57966.
- Needs human input: Run recording and replay, review citations and attribution, and approve the final release.
### [21] 2026-12-19 16:58 | Agent: codex, model reported by human: GPT-6.1 Terra (Medium) | Tool: Codex | Commit: uncommitted
- Goal: Recover reproducible official held-out replay without live calls or held-out tuning.
- Done: Confirmed four original-query fallbacks lack canonical response records; generated a separately labelled manifest from the preserved live report, added typed future failure recording and sanitized official answer-fallback diagnostics.
- Files touched: eval/rewrite_recovery.py, eval/official.py, eval/integrated_dev.py, tests/test_rewrite_recovery.py, eval/results/official_test_rewrite_recovery.json, eval/results/official_test_recovered_replay.json, docs/EVAL.md, this entry.
- Tests/eval status: Keyless, network-blocked test replay matched all three recorded rows for queries, retrieved IDs/order, answer text, citations, outcomes and quality metrics; timings and execution sources differ. Snapshot and dev regression checks passed.
- Broken / in progress: Original exception details were not captured. The post-execution amendment is uncommitted and the original freeze guard still blocks new official live recordings until an explicit reviewed freeze amendment is established.
- Decisions (D-NNN): Original freeze and report remain unchanged; no tuning or threshold changes.
- Next (max 3, ordered): 1. Human reviews the retrospective recovery and proposed amendment. 2. Establish a reviewed committed amendment before any further official live recording. 3. Complete the human citation-support review.
- Gotchas: Missing response records establish replay fallback behavior in conjunction with the preserved live report, not the original HTTP status or precise failure cause. Existing official recordings remain untracked and must be preserved deliberately.
- Needs human input: Review this recovery, freeze amendment and recording retention.

### [22] 2026-12-19 | Agent: codex, model gpt-6-luna | Tool: Codex | Commit: uncommitted
- Goal: Prepare final documentation and release review.
- Done: Added recorded metric tables, failure analysis, camera transcript and attribution checks. Preserved demo recordings and blank human review sheet.
- Files touched: README.md, docs/FINAL_REPORT.md, docs/EVAL.md, docs/BEST_INTERACTION.md, data/ATTRIBUTION.md, demo recordings and this entry.
- Tests/eval status: Previously verified 113 tests and ten snapshots. Final Docker image built with 638 points; network-disabled official dev and recovered test rows, three demo replays, dev gate and HTTP health, UI and source checks passed.
- Broken / in progress: Human citation-support judgments and verification of possible additional eLinux-derived passages remain pending.
- Decisions (D-NNN): Original freeze fc48490 and amendment e99c98e retained. No experimental settings changed.
- Next (max 3, ordered): 1. Complete human citation and attribution review. 2. Review and commit release documentation and recordings. 3. Tag the approved release.
- Gotchas: Manual replay uses development caches; built-in examples select demo caches. Retrospective fallback causes remain unknown.
- Needs human input: Final review and release approval.

### [23] 2026-12-19 | Agent: codex, model gpt-6-luna | Tool: Codex | Commit: uncommitted
- Goal: Prepare professional reviewer documentation and audit submission evidence.
- Done: Reworked README, evaluation guide and final report; documented actual camera replay, workflow, attribution and outstanding human review.
- Files touched: README.md, docs/FINAL_REPORT.md, docs/EVAL.md, docs/BEST_INTERACTION.md, docs/HANDOFF.md, AGENT_WORKFLOW.md, data/ATTRIBUTION.md.
- Tests/eval status: 113 tests passed, ten snapshots verified, dev gate 0.846 >= 0.80. Relative links in reviewed documents resolve.
- Broken / in progress: Human citation-support review, remaining attribution verification and release tag pending. History contains 16 commits before documentation release.
- Decisions (D-NNN): Frozen experimental configuration unchanged.
- Next (max 3, ordered): 1. Complete human review. 2. Approve and commit release documentation. 3. Review the next frontend milestone separately.
- Gotchas: Docker verification from the previous milestone remains applicable. No image rebuild was needed for Markdown changes.
- Needs human input: Citation judgments, attribution sign-off and release approval.

### [24] 2026-12-19 | Agent: codex, model gpt-6-luna | Tool: Codex | Commit: uncommitted
- Goal: Verify the dark frontend and package it for review.
- Done: Added presentation-only freeze amendment with hashes, captured a genuine camera evidence screenshot and updated reviewer instructions.
- Files touched: README.md, docs/HANDOFF.md, docs/assets/camera-evidence.jpg, eval/results/FREEZE_PRESENTATION_AMENDMENT.md.
- Tests: 113 passed, ten snapshots passed. Browser checked 360, 768 and 1440 widths, three recorded demos, evidence dismissal and focus, keyless manual request and replay miss.
- Docker: Dedicated image built with 638 points. Network-disabled runtime replayed three demos and returned HTTP 200 for UI, health and source. Dedicated browser container stopped.
- Decisions: Experimental freeze and recovery amendment remain intact.
- Next: Review presentation, complete remaining keyboard and accessibility checks, then approve release separately.
- Gotchas: Browser automation could not inspect resource timing entries. Duplicate and stale-request safeguards were inspected in code.
- Needs human input: Presentation and release approval.

### [25] 2026-12-19 | Agent: codex, model gpt-6.1-terra | Tool: Codex | Commit: uncommitted
- Goal: Prepare consolidated submission documentation.
- Done: Consolidated preliminary citation review with the original evidence and blank human judgments; documented Q-B-18 and genuine human steering.
- Files touched: docs/EVAL.md, docs/BEST_INTERACTION.md, docs/HANDOFF.md, eval/results/citation_review_sheet.md; removed redundant untracked summary.
- Tests/eval status: 113 tests passed; dev Row A Recall@5 0.846 exceeds the 0.80 gate; official reports unchanged.
- Broken / in progress: Human citation support and eLinux provenance review remain pending.
- Decisions: Historical freezes and experimental settings remain unchanged.
- Next: Human review, release commits and tag.
- Gotchas: Browser IME, slow-request races and screen-reader checks remain manual.
- Needs human input: Citation judgments, attribution sign-off and release approval.

### [26] 2026-12-19 | Agent: codex | Tool: Codex | Commit: uncommitted
- Goal: Refine reviewer-facing documentation.
- Done: Recast the brief as an engineering specification and aligned the README, report, evaluation guide, workflow and interaction narrative with the released evidence.
- Files touched: docs/PROJECT_BRIEF.md, README.md, docs/FINAL_REPORT.md, docs/EVAL.md, AGENT_WORKFLOW.md, docs/BEST_INTERACTION.md, docs/HANDOFF.md.
- Verification: Documentation links, recorded metrics and diff integrity checked; no evaluation or implementation changes.
- Next: Owner review of the editorial diff.

### [27] 2026-12-19 | Agent: codex | Tool: Codex | Commit: uncommitted
- Goal: Incorporate the submission-readiness review.
- Done: Documented the public demo, clarified evaluation and tool provenance, and analyzed held-out failures and rewrite-fallback overlap from preserved reports.
- Files touched: README.md, docs/FINAL_REPORT.md, AGENT_WORKFLOW.md, docs/BEST_INTERACTION.md, docs/EVAL.md, docs/DECISIONS.md, docs/HANDOFF.md.
- Verification: Compared recorded metrics and recovery IDs; no evaluations or live calls were run.
- Next: Owner review of the documentation changes.

### [28] 2026-12-19 | Agent: codex | Tool: Codex | Commit: uncommitted
- Goal: Reconcile independent audit findings with the frozen evidence.
- Done: Added paired comparisons, abstention and latency attribution, held-out examples, bracket-parser findings and artifact navigation.
- Status: The owner-approved citation review supersedes the pending status in entry [25]. Attribution and release approval were recorded before the original submission tag.
- Verification: Read existing reports and caches and performed focused offline parser and bootstrap checks. No model calls, evaluation reruns or implementation changes.
- Next: Owner review of the documentation diff.

### [29] 2026-12-19 | Agent: codex | Tool: Codex | Commit: uncommitted
- Goal: Enable bounded interactive Gemini access in the deployment container.
- Done: Added a separate non-recording live path, shared Redis budget reservations, request limits, expiring session history and capability-aware defaults. Official recording guards and frozen artifacts remain unchanged.
- Verification: Mocked live requests and limiter failures; no Gemini calls were made. Deployment requires owner-provided server-side credentials and a shared Redis database.
- Next: Review the changes and configure the deployment using the README instructions.

### [30] 2026-12-20 | Agent: codex | Tool: Codex | Commit: uncommitted

- Goal: Synchronize reviewer documentation with the managed interactive deployment.
- Done: Clarified live, recorded and keyless modes and the deployment-specific quota controls, including the legacy local server distinction.
- Verification: Checked source, configuration and documentation links; no experiments or live calls were run.

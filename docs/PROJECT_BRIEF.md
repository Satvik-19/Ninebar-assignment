# PROJECT BRIEF (FINAL): Conversational RAG Evaluation, Ninebar take-home
Single source of truth. Supersedes all earlier versions. Last revised 2026-12-18.

## 0. Instructions to any AI agent reading this
You are helping build a take-home for Ninebar. Read this whole file, then AGENTS.md, then the LAST 3 entries of docs/HANDOFF.md. Follow Section 13 strictly. Do not add scope, frameworks or dependencies beyond this brief without a DECISIONS.md entry and human approval. Your last action every session: append a HANDOFF entry, then commit.

## 1. The assignment (essentials)
Ninebar values: ownership, moving fast, clear communication, thoughtful AI-tool use, practical work that is easy for the team to review.

Build a small conversational RAG app over a public or synthetic document set. A user asks follow-up questions across several turns; the system answers from the documents WITH CITATIONS. Then:
- build a baseline retrieval approach first
- add ONE improvement
- evaluate retrieval quality and answer quality SEPARATELY, on the SAME question set, before and after
- include a few multi-turn examples where the follow-up only makes sense with earlier turns
- include at least one question the documents cannot answer, with the system declining instead of guessing
- explain where it succeeds and where it still fails, with REAL examples

Submission must contain: understanding of the problem and users; architecture and workflow (ingestion, chunking, retrieval, conversation state, generation); sample inputs/outputs; assumptions, tradeoffs, risks; how AI tools were used and what judgment the human applied; a production measurement note; tool workflow (tools used, where they helped/failed, what was changed manually); ONE "best agent-user interaction" artifact (redacted, showing human steering); a GitHub repo with README (setup/run/demo, architecture, assumptions, limitations, reviewer instructions) plus Dockerfile/compose (1-2 commands); NO required paid or secret key, so a mock/fallback mode must let a reviewer run the FULL evaluation; tests or an eval script with the question set and gold checked in; AGENT_WORKFLOW.md (prompt/session summary, AI-generated vs manually changed parts, how a teammate audits the work). Budget: roughly 6-8 focused hours. Polish is not required; reasoning and reviewability matter more. Git commit history will likely be read as evidence of process.

## 2. Hard constraints (do not relax)
1. Plain Python. No LangChain / LlamaIndex.
2. No scope creep (no auth, no Redis/Kubernetes, no rerankers, no agent frameworks, no React build).
3. Gold labels are human-owned. Agents NEVER write or edit eval/gold/*. LLMs may only suggest candidates; the human verifies every item.
4. Baseline results are committed BEFORE the improvement exists.
5. Real failure analysis only. Never invent failures, results or gold.
6. docs/HANDOFF.md is append-only.
7. Never tune thresholds on the test split.

## 3. Problem and users
A person reading technical docs (a maker, a support engineer) asks related questions over several turns: "What power supply does the Pi 5 need?" then "What about the Pi 4?". A naive system searches with the vague follow-up alone and retrieves the wrong evidence, or ignores the docs and guesses. Two problems: (1) finding the right evidence, especially for follow-ups; (2) answering ONLY from that evidence, with citations, and honestly declining when the docs don't say. THE EVAL IS THE PRODUCT; the app stays small.

## 4. Dataset: Raspberry Pi official documentation
- License (verified 2026-12-18 from raspberrypi.com/licensing): online docs CC BY-SA 4.0; some eLinux-derived content CC BY-SA 3.0. Product PDFs/datasheets are CC BY-ND: DO NOT USE. The committed snapshot keeps attribution and the license (data/ATTRIBUTION.md); ShareAlike applies to the data, the code license is separate.
- Scope: 10-14 pages, about 250-600 chunks. Prefer pages with confusable entities (Pi 4 vs Pi 5 hardware, power, config.txt, GPIO, boot/EEPROM, networking, camera apps). Exclude generic Linux usage pages and PDFs.
- Format: snapshot the BUILT HTML pages (the AsciiDoc source uses includes that only resolve at build). Commit raw HTML + parsed text so reviewers never need the network.
- data/manifest.json per page: URL, title, retrieval date, repo commit hash if known, license.
- The page list is NOT yet frozen. The agent proposes pages (verified-reachable URLs only, never invented); the human approves (D-001).
- Tables matter (specs). Chunker must keep table rows with their headers, e.g. render "Pi 5 | Power supply | 5V/5A".

## 5. Architecture (no key required)
- Python, FastAPI, CLI, ONE static HTML chat page, docker compose. No node build.
- Ingestion (CLI, not an HTTP endpoint): HTML -> clean text -> heading-aware chunks (~200-350 tokens) with the heading path prepended, stable chunk ids, metadata (doc, section, URL). Idempotent.
- Embeddings: local fastembed (default bge-small-en-v1.5; log in DECISIONS).
- Vector store: Qdrant embedded/local mode behind a thin VectorStore interface (upsert, search(query_vec, k, filters)). Persisted to disk, no server. Set Distance.COSINE explicitly at collection creation. Point id = uuid5(chunk_id) (Qdrant ids must be int or UUID); keep the readable chunk_id in the payload. Upsert is idempotent. Production path: same client API pointed at a Qdrant server via config; state the embedded-mode scale limit in the README.
- Retrieval modes: dense (default). BM25 + RRF hybrid only as an optional ablation. The dense baseline stays an independent, untouched implementation; all modes go through the same retrieval layer.
- Conversation state: session-scoped (never global), last 4 turns, each turn's rewritten query + retrieved chunk ids stored. A topic switch must not drag old context in.
- Query rewriting: LLM rewrite to a standalone query for follow-ups (skip on turn 1), plus an offline rule-based rewriter (entity carryover + pronoun resolution). The ORIGINAL question goes to the generator; the rewritten query is for retrieval only.
- Generation: evidence-only prompt, [n] citations, three outcomes (answer / partial answer stating what is missing / abstain). Offline fallback: extractive answerer (top sentences + citations).
- Abstention: retrieval-score threshold tuned on the DEV split + an LLM instruction. Document that cosine similarity is not a calibrated probability. Test near-miss cases (relevant-looking chunks that lack the answer).
- Post-generation citation validation: drop/flag any cited id not in the retrieved set. Treat retrieved text as UNTRUSTED data (prompt-injection safe).
- Failure handling: timeouts on the LLM; LLM down -> extractive fallback; retrieval error -> controlled error; invalid session id handled explicitly.
- API: POST /chat (session_id, message, mode), GET /health, GET /sources/{chunk_id}. /chat response includes answer, citations, abstained, rewritten_query, mode, per-stage latency_ms.
- UI (single HTML): chat, expandable citations, visible abstention, mode toggle (dense/hybrid), dev panel (rewritten query, retrieved chunks, scores, latency).
- Latency optimisation (only what's worthwhile): precompute embeddings at ingest, load the model once at startup, persist the index, keep context small, cache repeated query embeddings if useful. Rewriting adds one LLM call: acknowledge the tradeoff.

## 6. Record/replay (reproducibility)
- Every LLM call (rewrite, answer, optional judge) is cached, keyed by hash(model, params, prompt), in cache/*.json, COMMITTED.
- Default REPLAY=1: reviewers reproduce all rows with no key, offline. A cache miss in replay mode fails loudly; it never silently calls out.
- `make eval-live` regenerates caches with Gemini (AI Studio key in .env; .env.example committed; the Gemini free tier may be flaky, hence replay).
- Baseline (row A) needs NO LLM and runs fully offline.

## 7. Experiment matrix (all rows on the SAME questions)
| Row | Retrieval | Query used | Needs LLM? |
|---|---|---|---|
| A (baseline) | dense | original user query | no |
| B (headline improvement) | dense | standalone rewritten query (cached LLM) | replay |
| B-offline | dense | rule-based rewrite | no |
| C (optional ablation) | hybrid BM25+RRF | original | no |
| D (optional ablation) | hybrid BM25+RRF | rewritten | replay |
| Control | none (closed-book) | n/a | answer metrics only |
The headline claim is ONLY A vs B. C/D exist to attribute effects and are cut first if time is short. Report B and B-offline separately and honestly.
Eval history policy: follow-up turns use gold earlier questions + gold short answers ("teacher-forced"), so retrieval eval does not depend on generation errors.

## 8. Evaluation design
Question set: ~40 questions, human-written from the docs, each tagged: factual, conceptual, exact-term, follow-up, cross-section, unanswerable. At least 14 follow-up turns across ~10-12 conversations; ~6 unanswerable including near-misses (topic present, fact absent). Dev/test split; thresholds tuned on dev only. Verify by grep that each unanswerable fact is truly absent from the corpus. Write answerable questions that need doc-specific detail (numbers, option names) so closed-book cannot pass by memory.

Gold schema (eval/gold/questions.json):
```
{ "question_id":"Q12", "conversation_id":"C04", "turn":2, "split":"test",
  "tags":["follow-up","exact-term"], "question":"What about the Pi 5?",
  "answerable":true,
  "evidence_snippets":["verbatim text from the docs"],
  "expected_facts":[["5V","5 V"],["5A","5 A"]],
  "gold_history":[{"q":"...","a":"..."}], "notes":"" }
```
(expected_facts: each inner list = acceptable phrasings of one required fact.)
A chunk is relevant iff it contains an evidence snippet (whitespace/case normalized). Gold survives re-chunking.

Separate signals; NEVER present as interchangeable:
1. Retrieval relevance (automatic): Recall@3, Recall@5, MRR, Hit@1 against evidence snippets; sliced by tag and standalone vs follow-up.
2. Citation validity (automatic): every cited id exists in the retrieved set.
3. Citation support (human-reviewed sample): all unanswerable answers + ~15 random answers: does the cited chunk actually support the claim? An optional cached LLM judge is supplementary and labelled as such.
Also: answer correctness (expected_facts coverage, automatic); abstention precision/recall (automatic); latency p50/p95 per stage (rewrite, embed, search, generate, total) with machine specs and warm/cold noted.
State in docs/EVAL.md: n, bootstrap confidence intervals, which differences may be noise; that extractive-mode answers are grounded by construction, so real answer-quality comparisons come from the cached LLM run; that an honest null result is acceptable.
`make eval` exits nonzero below a minimum threshold (regression gate).
Failure analysis (docs/EVAL.md): 3-4 REAL cases, each with: query, what was retrieved, what went wrong, why, what changed, whether it remains.

## 9. Repo layout (guide, not a mandate)
```
app/{ingestion,retrieval,conversation,generation,evaluation,api}/
eval/{gold/,results/,run_eval.py,metrics.py}   cache/   data/{raw,parsed,manifest.json,ATTRIBUTION.md}
scripts/   tests/   docs/   static/index.html
README.md AGENTS.md AGENT_WORKFLOW.md Dockerfile docker-compose.yml Makefile .env.example
```
Makefile targets: ingest, run, test, eval (replay, gated), eval-live.

## 10. Documentation (kept current as part of every iteration)
- README.md (includes the "Production measurement" section)
- AGENTS.md (<=1 page of rules)
- AGENT_WORKFLOW.md (tools, prompts, AI vs manual changes, where agents failed, skills used and what they changed, how a teammate audits the work)
- docs/BEST_INTERACTION.md (its own file: one real steering excerpt, redacted)
- docs/DECISIONS.md, docs/HANDOFF.md, docs/EVAL.md, docs/CORPUS_SIZING.md, data/ATTRIBUTION.md. Keep corpus sizing as evidence; the final page list lives in the D-001 ADR. docs/CORPUS_PROPOSAL.md is temporary and is deleted when D-001 is settled.
Decision records: one ADR per decision in docs/adr/, with docs/DECISIONS.md as a one-line-per-decision index. ADR format: D-NNN title | Context | Options | Decision | Tradeoff accepted | Revisit if | Decided by | Status. Log at minimum: corpus + pages (D-001), Qdrant embedded over Chroma/numpy and the VectorStore interface boundary (D-002), no framework, embedding model, chunk size, abstention threshold, record/replay, snippet-based gold, rewriting as headline, and agent suggestions the human REJECTED.
README "Production measurement" content: online proxies (re-ask/reformulation rate, thumbs, abstention rate, citation clicks); weekly sampled human/LLM-judge citation-support check calibrated on labelled samples; golden set as a CI gate; p95 latency, cost per query, LLM failure rate; more abstention is not automatically more reliability; real failures become new eval cases.

## 11. HANDOFF.md (append-only, newest at bottom, each entry <=15 lines)
Never edit or delete old entries. Template:
```
### [N] YYYY-MM-DD HH:MM | Agent: <name+model> | Tool: <Codex/Antigravity/Claude/GPT/etc> | Commit: <hash>
- Goal:
- Done:
- Files touched:
- Tests/eval status: (counts; Recall@5/MRR/abstention for rows run)
- Broken / in progress:
- Decisions (D-NNN):
- Next (max 3, ordered):
- Gotchas:
- Needs human input:
```
A new agent reads the last 3 entries first. If it contradicts an earlier entry, it says so explicitly in its own entry.

## 12. Git history and tests
Git (assume reviewers read it): 25-40 small commits, one logical change each; prefixes feat/fix/test/eval/docs/refactor/chore; messages explain WHY. Every agent commit carries a trailer "Agent: <tool> (<model>)", consistent with AGENT_WORKFLOW.md and HANDOFF.md. Order: scaffold -> ingestion + chunker tests -> eval set + harness -> baseline row A -> COMMIT BASELINE RESULTS -> rewriter + caches -> row B -> abstention -> (optional ablations) -> Docker -> docs. Keep failures and reverts visible; do not squash them away. No secrets ever (.env.example, .gitignore; verify history is clean). Tag the final commit `v1.0-submission`. Habit: end every session with "append HANDOFF, then commit".
Tests (separate from eval; tests check code, eval checks quality):
- Unit: chunker (table rows keep headers, heading paths, no empty chunks, stable ids); idempotent ingest (same pages twice -> same Qdrant point count); collection distance is cosine; scoring sanity; citation validator; rule-based rewriter; session trimming/isolation; cache miss fails loudly in replay.
- Offline end-to-end pipeline test (mock mode, deterministic).
- Edge cases: empty/whitespace query; very long query; follow-up as first turn; mid-conversation topic switch; ambiguous pronoun; unanswerable with high lexical overlap; garbled/non-English input; prompt injection inside a chunk and in the user message; bad session id; LLM returns a nonexistent citation; LLM timeout.

## 13. Agent rules (copy into AGENTS.md)
1. No new dependency or framework without an ADR indexed in DECISIONS.md + human approval.
2. Plan first (short), then small vertical slices; tests first where sensible.
3. Run `make test && make eval` before claiming done; never claim done without running.
4. Never edit eval/gold/*; never put gold answers or evidence snippets into any prompt.
5. Preserve the dense baseline as an independent implementation.
6. Never fabricate results or gold; report failing tests and bad numbers plainly.
7. Keep ingestion, retrieval, conversation, generation, evaluation independent.
8. Update docs in the same commit or the next; append HANDOFF last; commit.

## 14. Division of labor, tools, models
Human: approves the page list, writes/verifies ALL gold and eval questions, writes the rewriter prompt, chooses the abstention threshold, does the human citation-support review, writes the failure analysis and README framing, picks the best-interaction excerpt.
Agents: scaffolding, ingestion code, tests, Docker, UI, doc upkeep, mechanical refactors. Review every diff. Typical agent failures: sneaking in frameworks/hybrid, leaking gold into prompts, overstating gains, stale docs. Capture the best-interaction moment as it happens (ideally one where the human overrode the agent).
Codex models (observations from OpenAI docs/rate card checked 2026-12-18; re-check, limits and pricing change): GPT-6.1 Terra at Medium is the main driver (OpenAI's "everyday default"; roughly half Sol's per-token credit rate). GPT-6.2 Sol only for high-stakes steps (eval harness + gold schema design, rewriter/abstention logic, debugging suspicious metrics). GPT-6 Luna for mechanical work (Dockerfile, boilerplate tests, doc upkeep). Check the Codex Usage panel after each session.
Fallback tool: Antigravity (Gemini 4 Hydrogen is default on Google AI Plus; /plan, /grill-me, /usage exist; Orchestrator needs Pro; a personal API key there overrides plan quota). Use whichever tool is available; log it in HANDOFF.
Skills (GSD, Ponytail, Matt Pocock set): inspect their files before use; use 2-3 at defined phases (planning, TDD, review); log in AGENT_WORKFLOW.md what each ACTUALLY changed. No ceremonial name-dropping.

## 15. Time budget (~8h including buffer)
Setup + corpus freeze 0.75 | Ingestion/chunking 1.0 | Eval set (human) 1.5 | Baseline + eval harness 1.0 | Rewrite + abstention + state + caches 1.25 | UI + Docker 0.75 | Tests + docs + failure analysis + README 1.0 | Buffer 0.75.
Cut order if short: optional ablations (C/D), closed-book control, UI polish, dev-panel extras. NEVER cut the baseline-vs-improvement eval.

## 16. Final submission checklist
[ ] Runs in 1-2 commands via Docker, no key, offline (replay)
[ ] Row A vs Row B on the same questions; the three signals reported separately; n + CIs stated
[ ] 3+ multi-turn examples shown with the rewritten query
[ ] Unanswerable questions declined, including near-misses
[ ] 3-4 real failures explained
[ ] All docs in Section 10 present; HANDOFF append-only and complete
[ ] Tests + edge cases pass; `make eval` gate passes
[ ] Qdrant collection uses cosine; re-ingesting twice leaves the point count unchanged
[ ] Baseline committed before the improvement; clean history; no secrets; release tag
[ ] data/ATTRIBUTION.md present and correct
[ ] Skills used are documented with their real effects

## 17. First-session instructions for the agent (Task 1)
1. Read this file; check for AGENTS.md and HANDOFF.md.
2. Before editing: reply with your understanding (<=10 bullets), contradictions/ambiguities found, and your plan for this task.
3. Scaffold the structure (empty modules with contract docstrings only, no logic), pinned dependencies, docs skeletons, AGENTS.md from Section 13, Makefile stubs that fail with "not implemented", one passing test so `make test` works. eval/gold/ stays EMPTY.
4. Write docs/CORPUS_PROPOSAL.md: 10-14 candidate pages with URL, why chosen, confusable entities, table-heaviness. Verified-reachable URLs only; if offline, list topic areas to verify instead. Do NOT download or ingest anything.
5. Log D-001 (corpus: PROPOSED, awaiting approval) and D-002 (Qdrant embedded, VectorStore interface, cosine, uuid5 point ids).
6. Small logical commits, then append HANDOFF [1] and commit. STOP and wait for the human to approve the corpus.
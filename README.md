# Conversational Raspberry Pi documentation RAG

A conversational retrieval-augmented generation app over Raspberry Pi documentation, with a baseline-versus-improvement evaluation of retrieval and answer quality. The repository contains frozen documentation snapshots, ingestion, dense retrieval, conversational query rewriting, evidence-only generation, citation checks, replay and a minimal chat application.

**Status: in progress.**

## Repository map

- `app/` — ingestion, retrieval, generation, conversational state, CLI and API.
- `eval/` and `tests/` — human-owned gold, recorded results, evaluation code and tests.
- `docs/` — project brief, decisions, handoff, and corpus sizing.
- `data/` and `cache/` — frozen HTML snapshots, readable parsed chunks and replay recordings.

## Planned experiment

- Row A: dense retrieval on the original user query, without an LLM.
- Row B: dense retrieval on an LLM-rewritten standalone query for follow-ups, using replayed calls.
- Compare both on the same human-owned questions; report retrieval relevance, citation validity, and human-reviewed citation support separately.

## Setup and run

Install the pinned requirements with `python -m pip install -r requirements.txt`, then run `make ingest` to create the local index and `make run` to serve the chat at `http://127.0.0.1:8000`. The first ingestion downloads the embedding model; later runs use `.model-cache/`. `python -m app.cli` runs a terminal chat. The app defaults to the conservative extractive answerer and rule-based rewriting without a key; cached LLM modes require matching recordings and fail explicitly on a miss. The local Qdrant index lives in `.qdrant/`.

Run `docker compose up --build`, then visit `http://localhost:8000`. Building downloads dependencies and the embedding model, and creates the index inside the image; runtime replay requires no network. The image was built and its API, CLI, source lookup, session isolation and dev replay gate were verified in separate containers using `--network none`. A uniquely named Compose service also passed localhost-published HTTP checks for health, HTML, chat, source access, isolation, replay and fallback. To reproduce the isolated gate after Compose starts, run `docker run --rm --network none $(docker compose images -q app) python -m eval.dev_gate`. Browser interaction still needs a manual check.

The API exposes `GET /health`, `POST /chat` with JSON `session_id`, `message`, optional `mode` (`offline`, `baseline`, `rewrite`) and `answer_mode` (`extractive`, `replay`), and `GET /sources/{chunk_id}`. `make test` runs unit/integration checks; `make eval` runs the dev-only offline A/B/B-offline comparison and the 0.80 Row A Recall@5 regression gate. It does not run the held-out final evaluation.

The official answer-quality comparison uses `python -m eval.official --split dev --rows A B B-offline --output <new-file>`: all three rows use recorded Gemini v3 answers, while only retrieval rewriting varies. It defaults to replay and fails explicitly on missing calls. B-offline v3 dev answer recordings are not yet complete. `make eval` is a separate regression check and currently uses extractive answers for its B-offline path; its answer-quality figures must not be mixed with the official comparison.

After the implementation and freeze commits are reviewed, `make eval-live` records only missing official B-offline dev calls without refreshing historical caches; it requires a locally configured Gemini key and refuses to overwrite its output. Test-split recording is a separate explicit command and is not part of `make eval-live`.

The Example conversations selector can replay the three recorded Gemini conversations after their recordings are supplied, or use the keyless extractive fallback. Live generation requires explicit `REPLAY=0`, a local `.env` key, and a committed freeze verified using Git; use the local Git checkout for live recording because the runtime image intentionally excludes `.git`. The API labels the actual source and rejects a missing replay. Arbitrary unseen questions cannot be replayed unless their exact calls were recorded.

## Reviewer instructions

Review `docs/PROJECT_BRIEF.md`, `docs/DECISIONS.md`, and the append-only `docs/HANDOFF.md` for the plan and current state.

## Architecture and workflow

HTML snapshots are parsed into heading-aware chunks, embedded locally, and indexed in embedded Qdrant. A session-scoped four-turn history supports query rewriting. The original question and retrieved evidence go to the answerer; citations are validated against that turn's chunks. The default extractive answerer labels partial excerpts explicitly.

## Evaluation

The validator, retrieval metrics and dev answer evaluations are implemented. Frozen Row A results are in `eval/results/row_a.md`; the v3 answer dev comparison and threshold trade-offs are described in `docs/EVAL.md`. The human-selected score safeguard is 0.60; the dev-only regression gate is 0.80. Final held-out results and human citation-support review remain outstanding.

## Assumptions and tradeoffs

See the indexed decision records in `docs/DECISIONS.md`.

## Limitations and risks

The corpus snapshots and boundaries are approved and frozen. The current heading-aware ingestion produces 638 chunks, above the approximate 250–600 target. The extractive answerer quotes matching evidence blocks and may abstain despite available evidence; lexical selection cannot guarantee semantic support. A valid citation does not prove semantic support. V2 rewrite diagnostics include an unsupported topic-switch constraint and a guessed ambiguous reference; the rule-based path can use labelled context augmentation rather than a standalone rewrite. The dev set is small, and final held-out evaluation remains pending.

## Production measurement

Monitor re-asks and reformulations, feedback, abstention rate, citation clicks, p95 latency, cost per query and LLM failures. Review a weekly sample of citations with humans; any optional LLM judge must be calibrated against labelled examples. Use the golden set as a CI gate and add real failures to future evaluations. A higher abstention rate alone does not establish greater reliability.

## License

Code is licensed under the MIT License in `LICENSE`. Data under `data/` is separately licensed; the documentation snapshot is CC BY-SA 4.0, with applicable exceptions described in `data/ATTRIBUTION.md`.

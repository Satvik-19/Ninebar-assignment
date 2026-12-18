# Conversational Raspberry Pi documentation RAG

A planned conversational retrieval-augmented generation app over Raspberry Pi documentation, with a baseline-versus-improvement evaluation of retrieval and answer quality. The repository contains frozen documentation snapshots and an ingestion pipeline; the dense retrieval baseline, evidence-only generation, citation checks, and record/replay are implemented; rewriting and the conversational app are not yet implemented.

**Status: in progress.**

## Repository map

- `app/` — ingestion, dense retrieval, and vector-store implementation alongside remaining application contracts.
- `eval/` and `tests/` — evaluation contracts, an empty gold directory, and ingestion and snapshot tests.
- `docs/` — project brief, decisions, handoff, and corpus sizing.
- `data/` and `cache/` — frozen HTML snapshots, readable parsed chunks, and a placeholder for replay records.

## Planned experiment

- Row A: dense retrieval on the original user query, without an LLM.
- Row B: dense retrieval on an LLM-rewritten standalone query for follow-ups, using replayed calls.
- Compare both on the same human-owned questions; report retrieval relevance, citation validity, and human-reviewed citation support separately.

## Setup and run

Install the pinned requirements with `python -m pip install -r requirements.txt`, then run `make test` or `make ingest`. The first ingestion downloads the embedding model; later runs use `.model-cache/`. `python -m eval.generation_eval --mode extractive --split dev` runs a no-key generation evaluation; Gemini calls default to cache-only replay. The local Qdrant index lives in `.qdrant/`.

## Reviewer instructions

Review `docs/PROJECT_BRIEF.md`, `docs/DECISIONS.md`, and the append-only `docs/HANDOFF.md` for the plan and current state.

## Architecture and workflow

Planned; see the project brief.

## Evaluation

The validator, retrieval metrics, and Row A runner are implemented. Row A results are recorded in `eval/results/row_a.md`; human-owned gold must be validated before running. `make eval` fails until a dev regression threshold is configured.

## Assumptions and tradeoffs

See the indexed decision records in `docs/DECISIONS.md`.

## Limitations and risks

The corpus snapshots and boundaries are approved and frozen. The current heading-aware ingestion produces 638 chunks, above the approximate 250–600 target; the conversational app and query rewriting are not implemented; the committed Row A results cover retrieval relevance only.

## Production measurement

Planned; see the project brief.

## License

Code is licensed under the MIT License in `LICENSE`. Data under `data/` is separately licensed; the planned documentation snapshot is CC BY-SA 4.0, with applicable exceptions described in `data/ATTRIBUTION.md`.

# Decisions

- [D-001: Raspberry Pi documentation corpus](adr/0001-corpus.md) — DECIDED; frozen boundaries and hashes; 638 chunks accepted; under-250 fallback.
- [D-002: Embedded vector store boundary](adr/0002-vector-store.md) — DECIDED.
- [D-003: Skills policy](adr/0003-skills-policy.md) — DECIDED.
- [D-004: Embedding and chunking](adr/0004-embedding-chunking.md) — DECIDED; model tokenizer and evidence-preserving rules; chunker frozen.
- [D-005: Evidence-only generation and record/replay](adr/0005-generation-replay.md) — DECIDED; frozen V2 rewrite, V3 answer recordings, offline fallback and thresholds of 0.60 and 0.80.
- [D-006: ASGI server](adr/0006-asgi-server.md) — DECIDED; human approved a pinned Uvicorn runtime dependency.

## Public deployment

The [Live Demo](https://ninebar-rag.vercel.app/) runs on Vercel Hobby's Container runtime using the existing Dockerfile and ASGI server. The initial deployment used the packaged index and recordings without a Gemini key. Removing an invalid `REPLAY` override restored startup with `PORT=8000` and the Dockerfile's `REPLAY=1` default. The later interactive path is independent of official recording and replay.

Independent browser verification of the initial deployment covered the homepage and health endpoint, all six recorded turns, recorded and rule-based rewriting, keyless answers, citations and source inspection, the retrieval inspector, session reset, abstention and missing-recording handling.

The managed interactive entry point permits live Gemini rewriting and generation with server-side credentials. A shared Redis atomic reservation enforces the daily call budget across instances, with a per-IP rate limit. Limiter failures deny live access; each request reserves up to two calls and the interactive transport does not retry. Live outputs never enter experimental or demo caches. The deployment-specific Upstash Redis dependency is unnecessary for keyless operation or official evaluation. The legacy local `app.cli --serve` path does not enforce these managed controls and should not be exposed publicly. Sessions remain bounded and instance-local.

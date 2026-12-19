# Decisions

- [D-001: Raspberry Pi documentation corpus](adr/0001-corpus.md) — DECIDED; frozen boundaries and hashes; 638 chunks accepted; under-250 fallback.
- [D-002: Embedded vector store boundary](adr/0002-vector-store.md) — DECIDED.
- [D-003: Skills policy](adr/0003-skills-policy.md) — DECIDED.
- [D-004: Embedding and chunking](adr/0004-embedding-chunking.md) — DECIDED; model tokenizer and evidence-preserving rules; chunker frozen.
- [D-005: Evidence-only generation and record/replay](adr/0005-generation-replay.md) — DECIDED; frozen V2 rewrite, V3 answer recordings, offline fallback and thresholds of 0.60 and 0.80.
- [D-006: ASGI server](adr/0006-asgi-server.md) — DECIDED; human approved a pinned Uvicorn runtime dependency.

## Public deployment

The [Live Demo](https://ninebar-rag.vercel.app/) runs on Vercel Hobby's Container runtime using the existing Dockerfile and ASGI server. This reuses the packaged index and recordings for keyless demonstration. The public deployment has no Gemini key. An invalid `REPLAY` override initially prevented startup; removing it left `PORT=8000` and the Dockerfile's `REPLAY=1` default in effect.

Independent browser verification covered the homepage and health endpoint, all six recorded turns, recorded and rule-based rewriting, keyless answers, citations and source inspection, the retrieval inspector, session reset, abstention and missing-recording handling. Unrestricted live Gemini generation, durable cloud sessions, deployed mobile responsiveness and extended cold starts were outside that verification.

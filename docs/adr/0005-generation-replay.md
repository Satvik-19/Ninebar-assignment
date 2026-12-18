# D-005 | Evidence-only generation and record/replay

- Context: Answers need auditable sources and offline reproducibility while keeping the dense baseline unchanged.
- Options: Cached evidence-only Gemini calls, an extractive fallback, and a score safeguard selected from dev data.
- Decision: Use the original question and retrieved chunks only, with numbered citations validated against that request. Cache each LLM call by SHA-256 of canonical model, parameters, and prompt; replay is the default and a miss fails loudly. Use an explicitly labeled extractive fallback on live-service failures. Treat retrieved text as untrusted input. The score threshold is configurable and remains unset pending human selection.
- Tradeoff accepted: Extractive fallback is conservative and lexical; source text may not fully answer a question. Citation validity does not establish claim support. Cosine similarity is not a probability.
- Revisit if: The human selects the dev threshold or the model, cache, or evidence policy changes.
- Decided by: Human requirements and Codex implementation defaults.
- Status: DECIDED for generation/replay; abstention threshold pending human decision.
- Historical limitation: the original validator rejected grouped markers such as `[1, 2]`, which left some answers without a valid citation. The citation review now expands valid groups, verifies each source and metadata against retrieved chunks, and abstains on invalid or missing citations; human citation-support review remains outstanding.
- The human selected `gemini-3.5-flash-lite`; 57 answer calls for the current questions are cached. Rewrite calls and caches are outside this slice.

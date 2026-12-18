# D-004 | Embedding and chunking

- Context: Preserve frozen document evidence and ensure every embedding input fits the model.
- Options: Local FastEmbed BGE embeddings and heading-aware chunks; alternate models or approximate token counting.
- Decision: Use `BAAI/bge-small-en-v1.5` via FastEmbed, cached in `.model-cache/`. Count with its own untruncated tokenizer, including special tokens; the loaded model limit is 512. Target about 275 tokens; keep short sections and rows intact where possible. Prefix heading paths and repeat table headers; expand row/column spans. Split oversized inputs at line boundaries when possible and then word or character boundaries if necessary, logging exceptions. Use deterministic page/section/sequence IDs and content hashes. Parsed Markdown exposes exact chunk text and IDs.
- Tradeoff accepted: Heading isolation and preserved tables may produce chunks outside the target size or a corpus count outside the approximate range; no frozen boundaries are silently changed.
- Revisit if: Token limits, snapshot boundaries, or the approved model change.
- Decided by: Human requirements and Codex implementation defaults.
- Status: DECIDED.
- Model artifact revision used for this run: `aa8f8b060edb00e03bfdd08813a2949946c8ba55`; chunk payloads record this revision and the content hash.
- Observed exceptions: the Network booting DHCP request/reply block exceeded the model limit and was split at line boundaries; three sections exceeded the 275-token target while staying within 512: Compute Module camera selection; rpicam-still raw captures; and the `list-cameras` option.
- 2026-12-18: Chunker frozen as-is; 64% of chunks under 200 tokens, 29% under 100; sibling merging considered and declined to avoid mixing unrelated evidence; listed as a known limitation.

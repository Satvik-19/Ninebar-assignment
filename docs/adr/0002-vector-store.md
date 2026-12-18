# D-002 | Embedded vector store boundary

- Context: The local, reproducible dense baseline needs persistent vector search.
- Options: Embedded Qdrant, Chroma, or a NumPy-based store.
- Decision: Use embedded Qdrant behind a thin VectorStore interface with upsert and search; explicitly set cosine distance and derive each point UUID using uuid5(chunk_id), retaining chunk_id in the payload.
- Tradeoff accepted: Embedded mode has scale and concurrent access limits; a configured Qdrant server is the production path.
- Revisit if: Scale or deployment requirements exceed embedded mode.
- Decided by: Human project brief; recorded by Codex.
- Status: DECIDED

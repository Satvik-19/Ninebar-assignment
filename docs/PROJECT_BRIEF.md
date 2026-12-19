# Conversational Raspberry Pi documentation assistant

## Project overview

Ninebar's take-home investigates whether conversational query rewriting improves retrieval in a small, citation-grounded documentation assistant. The project pairs a local Python application with a reproducible comparison against an independent dense baseline.

## Problem statement

Technical follow-ups often omit the device or attribute established earlier. Searching for “What about the Pi 4 Model B?” alone can lose the power-supply question that preceded it. The assistant needs to retrieve the relevant passage, preserve product qualifications and decline when the documentation lacks the requested fact.

## Target users and use cases

Makers and support engineers can compare hardware specifications, locate exact configuration options and ask follow-up questions about cameras, power and boot behavior. Reviewers can inspect source passages and reproduce the measured comparison locally.

## Project objectives

- Build an evidence-grounded conversational assistant with visible citations and explicit partial or abstaining responses.
- Establish and preserve a raw-query dense baseline before evaluating one selected improvement.
- Measure retrieval, answer quality and citation support separately on the same human-owned questions.
- Provide keyless replay, a deterministic rewriting option and a practical local deployment.

## Scope and functional requirements

The corpus consists of ten approved built HTML pages from the official Raspberry Pi documentation. The manifest records source URLs, dates, hashes and section boundaries. The frozen corpus contains 638 chunks; the approximate 250–600 target was accepted with its size documented in D-001 and D-004.

The application exposes a browser, CLI, and FastAPI endpoints for chat, health and source lookup. Sessions retain up to four prior turns independently. The original question reaches generation; the selected query strategy controls retrieval. Responses include source mappings, outcome, rewrite provenance and stage timings. Empty evidence, low scores and invalid citations lead to explicit failure or abstention behavior.

The scope excludes authentication, distributed session infrastructure, agent frameworks and optional hybrid retrieval experiments. Code uses plain Python with the existing application dependencies.

## System architecture

```mermaid
flowchart TD
  H[Frozen HTML snapshots] --> P[Parse and heading-aware chunk]
  P --> M[Parsed text and source metadata]
  P --> E[Local BGE embeddings]
  E --> Q[Embedded Qdrant cosine index]
  U[Browser or CLI] --> S[Session history]
  U --> R[Query strategy]
  S --> R
  R --> A[Original, Gemini V2 or deterministic rewrite]
  A --> D[Dense retrieval]
  Q --> D
  D --> G[Evidence-only generation or extractive fallback]
  U --> G
  S --> G
  G --> V[Citation validation and abstention]
  V --> O[Answer and source links]
  O --> S
  F[Dev and held-out gold] --> T[Three-row evaluation]
  F -->|Prior turns only| R
  D --> T
  G --> T
  C[Recorded calls and replay] --> R
  C --> G
  T --> Z[Metrics and regression gate]
```

### Ingestion

Browser-saved HTML is parsed within approved boundaries. Heading-aware chunks preserve table headers, source paths and stable identifiers. Local embeddings are upserted into embedded Qdrant with explicit cosine distance and UUID5 point IDs. Parsed Markdown provides the exact text used for snippet labels.

### Runtime question answering

The session store supplies recent context to the selected query strategy. Dense retrieval searches the same index with the original question, a Gemini rewrite or deterministic rules. Generation uses the original question and retrieved passages; prior questions can clarify intent. The score safeguard, evidence-only prompt and citation validator govern answer, partial and abstain outcomes. The API and browser expose the resulting sources. Extractive fallback provides a separate keyless answer mode.

### Evaluation and reproducibility

Dev and held-out questions use the same corpus and settings. Evaluation supplies up to four preceding gold question/short-answer pairs to the rewriter, avoiding dependence on earlier generated answers. Recorded calls support keyless replay; missing records fail explicitly. Retrieval, answer metrics and structural citations are reported separately, with sampled citation support reviewed against passages.

## Technical approach

The VectorStore boundary keeps embedded Qdrant behind a small interface. Stable chunk IDs and idempotent upserts make ingestion repeatable. The original-query path remains independent of rewriting. The LLM path resolves conversational references, while the deterministic path uses conservative entity rules and labels augmentation when needed. The 0.60 cosine safeguard is a heuristic, not a probability.

## Baseline and selected improvement

| Row | Retrieval query | Answer generation |
| --- | --- | --- |
| A | Original user question | Recorded V3 Gemini |
| B | Frozen V2 conversational rewrite | Recorded V3 Gemini |
| B-offline | Deterministic rewrite or labelled augmentation | Recorded V3 Gemini |

Row A requires no LLM for retrieval. B-offline requires no LLM for rewriting. The common answerer isolates query strategy as the experimental variable; extractive fallback is reported separately.

## Evaluation methodology

The human-owned gold set contains 17 dev and 40 test questions, including answerable follow-ups and unanswerable near misses. Normalized snippet containment defines retrieval relevance. Recall@3, Recall@5, MRR and Hit@1 exclude unanswerable questions. Expected-fact coverage matches accepted phrases; answer coverage and abstention precision/recall measure response behavior.

Questions include factual, conceptual, exact-term, cross-section and follow-up tags. Gold records contain conversation and turn identifiers, answerability, evidence snippets, acceptable fact phrasings and preceding history. Thresholds are selected on dev; the held-out split is reserved for the frozen comparison.

Structural citation validity checks marker membership in the current retrieved set. Human citation support concerns whether passages substantiate claims. The review samples individual answer/row pairs and includes all unanswerable answers. Reports include question-level bootstrap intervals, sample sizes and stage latency.

## Success criteria

Compare A and B on the same held-out questions, with follow-up and standalone slices. Report B-offline separately, inspect real failures and distinguish support from citation validity. Preserve the independent baseline, frozen configurations and recorded outputs. The dev Row A Recall@5 gate is 0.80.

## Reproducibility and deliverables

The repository includes the application, CLI, Docker Compose configuration, tests, corpus manifest and snapshots, gold labels, recorded model calls, evaluation reports, decision records and reviewer guides. The README provides launch instructions; the evaluation guide documents keyless replay and the freeze amendments.

The submission includes three recorded multi-turn examples and analysis of real retrieval and grounding failures. Behavioral tests cover stable chunk IDs, table headers, idempotent ingestion, citation validation, session isolation, replay misses and input and evidence edge cases. The README includes a production measurement plan.

## Design constraints and trade-offs

Local embeddings and embedded storage simplify review and deployment for a small corpus. Rewriting adds latency and can alter intent; deterministic rules have limited reference resolution. Conservative abstention can miss answerable questions. The narrow domain and small held-out set limit generalization. Documentation data retains its separate attribution and ShareAlike terms; the application code is MIT licensed.

# Glossary

- **Baseline / row A:** Dense retrieval using the original user query, without an LLM.
- **Row B:** Dense retrieval using a cached LLM-rewritten standalone query.
- **Standalone query:** A rewritten follow-up query that can be understood without its earlier turns.
- **Teacher-forced history:** Gold earlier questions and short answers supplied for follow-up evaluation.
- **Evidence snippet:** Document text copied from inside a parsed chunk block (not its Markdown ID delimiter) to identify relevant chunks. For matching, lowercase and collapse whitespace only; preserve all other characters.
- **Gold:** Human-owned evaluation questions, answers, and evidence labels.
- **Replay / cache:** Reuse of recorded LLM responses keyed by model, parameters, and prompt; a replay miss fails loudly.
- **Abstain:** Decline to answer when the evidence does not support an answer.
- **Retrieval relevance:** Whether retrieved chunks contain the evidence snippets, measured separately from citation metrics.
- **Citation validity:** Whether each cited ID exists in the retrieved set.
- **Citation support:** Whether a cited chunk actually supports the claim, assessed in a human-reviewed sample.
- **Chunk:** A heading-aware piece of document text used for retrieval.
- **Section:** A part of a document identified by its heading path.
- **Dev/test split:** Separate question sets, with thresholds tuned on dev only and evaluated on test.

- **Recall@k:** The fraction of an answerable question’s evidence snippets contained in at least one of its first k retrieved chunks; report Recall@3 and Recall@5.
- **Hit@k:** Whether at least one evidence snippet occurs in the first k retrieved chunks; report Hit@1.
- **MRR:** The mean, over answerable questions, of the reciprocal rank of the first retrieved chunk containing any evidence snippet; a miss contributes zero.

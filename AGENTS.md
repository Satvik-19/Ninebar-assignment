# Agent rules

1. No new dependency or framework without an ADR indexed in DECISIONS.md and human approval.
2. Plan first (short), then small vertical slices; tests first where sensible.
3. Run `make test && make eval` before claiming done; never claim done without running.
4. Never edit `eval/gold/*`; never put gold answers or evidence snippets into any prompt.
5. Preserve the dense baseline as an independent implementation.
6. Never fabricate results or gold; report failing tests and bad numbers plainly.
7. Keep ingestion, retrieval, conversation, generation, evaluation independent.
8. Update docs in the same commit or the next; append HANDOFF last; commit.

Read `docs/PROJECT_BRIEF.md` and the last three handoff entries before work. End each session by appending a handoff and committing it. Use conventional commit prefixes and the model provenance specified in `AGENT_WORKFLOW.md` for agent trailers.

## Agent skills

- Work tracking: latest HANDOFF Next; local Markdown details in `docs/agents/issue-tracker.md`.
- Domain docs: single context; read `docs/agents/domain.md` and relevant ADRs.
- Follow the skills plan in `AGENT_WORKFLOW.md`; no triage labels.

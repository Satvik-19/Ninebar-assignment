# Ninebar · Conversational Raspberry Pi RAG

A local-first documentation assistant and reproducible evaluation of conversational query rewriting. Makers and support engineers often ask follow-ups such as “What about the Pi 4 Model B?” A dense search on that sentence alone loses the requested attribute. This project compares the original query with a standalone rewrite while keeping the corpus, index, retrieval settings and answer generator fixed.

**[Live Demo](https://ninebar-rag.vercel.app/)** · Public demonstration

The system includes 10 frozen documentation pages, 638 indexed chunks, a browser and CLI, source citations, keyless replay and a separate deterministic rewriting path.

## Results at a glance

Held-out results, 40 questions including 36 answerable questions and 16 answerable follow-ups:

| Metric | A · original | B · LLM rewrite | B-offline · rules |
|---|---:|---:|---:|
| Recall@5, answerable n=36 | 61.11% | 83.33% | 63.89% |
| Recall@5, follow-up n=16 | 18.75% | 68.75% | 25.00% |
| Expected-fact coverage, n=36 | 57.41% | 79.63% | 60.19% |
| Expected-fact coverage, follow-up n=16 | 25.00% | 75.00% | 31.25% |

Row B gained 22.22 percentage points in overall Recall@5 and 50 points on follow-ups. Expected-fact coverage is automated matching against acceptable phrases, not independent semantic correctness. Citation validity and human citation support are separate measures. See the [final report](docs/FINAL_REPORT.md) for intervals, dev results, latency and limitations.

## Quick start

Install Docker with Compose. The first build needs internet access for Python dependencies and embedding weights. The built image contains the index and model for keyless offline replay.

```sh
docker compose up --build -d
```

Open http://localhost:8000 or check http://localhost:8000/health. Under Example conversations, select **which sensor do the newer Camera Module 2 boards use?** to replay the recorded interaction. Open a citation to inspect its source. Select extractive answers for arbitrary keyless questions. Reset the session to start a fresh conversation.

```sh
docker compose down
```

Manual replay uses the development recording set. Built-in examples select the separate demo recordings. An unrecorded request returns an explicit replay miss. Extractive answers are labelled and may abstain.

The workspace opens citations in an evidence panel.

![Camera conversation and evidence panel](docs/assets/camera-evidence.jpg)

Expand **How this was answered** for the effective query, source IDs, provenance and timings. Settings control manual requests. Press Enter to send or Shift+Enter for a new line. The presentation change is recorded in the [presentation amendment](eval/results/FREEZE_PRESENTATION_AMENDMENT.md).

## Recommended reviewer walkthrough

1. Open the [Live Demo](https://ninebar-rag.vercel.app/) and select a recorded conversation about power, camera sensors or CM5 memory and storage. Each runs two turns with recorded Gemini answers.
2. Inspect the follow-up rewrite under **How this was answered**. Open a citation to view the exact source passage and heading.
3. Start a new session and type a question. When interactive live access is configured, manual questions default to Gemini rewriting and generation. Otherwise they default to conservative keyless extractive answers, which may be partial or abstain.
4. Compare Rows A and B in the [report](docs/FINAL_REPORT.md). Use the local Docker workflow and replay commands for the reproducible evaluation.

The [public demo](https://ninebar-rag.vercel.app/) runs on Vercel's Container runtime. With interactive live access configured, manually entered questions use Gemini rewriting and generation by default. The application retrieves passages and validates citations for each turn. The three example conversations use bundled recordings for deterministic demonstrations. Keyless extraction remains selectable, and Docker supports the frozen offline evaluation independently of public live access.

### Interactive live deployment

Create a single-region Upstash Redis database on the free plan with eviction disabled. Use the same database and limits for every instance of this deployment. In Vercel Project Settings → Environment Variables, configure Production:

| Variable | Value |
|---|---|
| `INTERACTIVE_LIVE_ENABLED` | `1` |
| `GEMINI_API_KEY` | Secret, restricted to the Gemini API |
| `GEMINI_MODEL` | `gemini-3.5-flash-lite` |
| `UPSTASH_REDIS_REST_URL` | HTTPS REST endpoint from the database |
| `UPSTASH_REDIS_REST_TOKEN` | Secret read/write REST token |
| `LIVE_RATE_LIMIT_SECRET` | Secret random value of at least 32 characters |
| `LIVE_DAILY_CALL_CAP` | `100` (example daily upstream-call budget) |
| `LIVE_REQUESTS_PER_MINUTE` | `5` (per IP) |
| `REPLAY` | `1` |
| `PORT` | `8000` |

Enable access to Vercel system environment variables and redeploy. Keep secrets in server-side settings only. Disable live access with `INTERACTIVE_LIVE_ENABLED=0` and redeploy. The container entry point provides live interaction independently of the official recording guard. Each live request atomically reserves two calls for a rewrite and answer, even when fewer are needed. Reservations reset at UTC midnight; no upstream retries are made. Redis errors deny live access. Keep eviction disabled and do not reset the database during the day, since either can erase the budget counter. The cap counts calls, not tokens or currency. Use provider-side quotas as an additional safeguard.

The Docker entry point and the documented `interactive_server:app` command use a shared atomic Redis reservation and per-IP rate limit for live requests. The legacy `app.cli --serve` path is for local development and does not provide those managed controls. Live questions, recent session context and retrieved passages are sent to Gemini. Interactive outputs are not written to recording caches. Sessions retain at most four turns in bounded, expiring instance memory and may be lost across container instances or restarts. Recorded examples and keyless extraction remain available without the live configuration.

## Architecture

### Corpus and index

```mermaid
flowchart LR
  H[Frozen HTML] --> P[Heading-aware parser]
  P --> C[Chunks with heading paths and table headers]
  C --> M[Readable parsed Markdown]
  C --> E[Local BGE embeddings]
  E --> Q[Embedded Qdrant · cosine]
```

### Conversation

```mermaid
flowchart LR
  U[User message] --> S[Session history · last 4 turns]
  U --> R[Query strategy]
  S --> R
  R --> D[Dense retrieval]
  D --> G[Answer generation]
  U --> G
  G --> V[Citation validation]
  V --> O[Answer · partial · abstain]
  O --> S
```

### Retrieval and grounding

```mermaid
flowchart TD
  Q[Original question] --> A[Original query]
  Q --> B[LLM rewrite]
  Q --> C[Rule-based rewrite]
  A --> D[Same dense retriever]
  B --> D
  C --> D
  D --> T[Retrieved chunks]
  T --> G[Evidence-only answerer]
  Q --> G
  G --> V[Validate citations and abstain on failure]
```

### Recording and replay

```mermaid
flowchart LR
  P[Model + parameters + prompt] --> K[Canonical hash]
  K --> C[Recorded response]
  K --> L[Authorized official recording]
  L --> C
  K --> F[Explicit recorded rewrite failure]
  K --> M[Missing replay fails]
  I[Managed interactive live calls] --> N[Return response without recording]
```

### Evaluation

```mermaid
flowchart TD
  G[Same gold split] --> A[A · original]
  G --> B[B · V2 LLM rewrite]
  G --> C[B-offline · rules]
  A --> R[Same retrieval and V3 generator]
  B --> R
  C --> R
  R --> E[Retrieval, answer and citation metrics]
  E --> H[Separate human support review]
```

## Technical stack and decisions

Python 3.10, FastAPI 0.115.12 and Uvicorn 0.27.0 serve the API and static HTML page. FastEmbed 0.6.1 runs BGE small English embeddings locally; Qdrant Client 1.14.2 provides embedded cosine search. Gemini provides conversational rewriting and evidence-based answers in live or recorded mode. Docker packages the runtime. Tests use the standard library `unittest`.

Plain Python keeps the evidence flow, cache identity and baseline inspectable. The [ADRs](docs/DECISIONS.md) record the trade-offs. Frozen HTML and snippet labels make retrieval judgments reproducible. Teacher-forced evaluation uses preceding gold questions and short answers; the application uses actual session turns. The original question reaches generation. Structural citation validation checks current-turn source membership; the score safeguard and generation instructions support abstention. Rules provide keyless query rewriting, and extractive fallback is a separate answer mode.

## Local development

Use Python 3.10. From PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
.\.venv\Scripts\python.exe -m app.ingestion.run
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe -m eval.dev_gate
.\.venv\Scripts\python.exe -m app.cli --serve
```

The initial ingestion downloads embedding weights if absent. Keep `REPLAY=1` for keyless operation. For the deployment entry point, run `python -m uvicorn interactive_server:app --host 127.0.0.1 --port 8000 --no-proxy-headers`. Interactive live access requires the configuration above. On Unix use `.venv/bin/python` and the same module commands. With Make installed, `make ingest`, `make test`, `make eval` and `make run` provide shortcuts.

## API and CLI

- `GET /health` returns `{"status":"ok"}`.
- `POST /chat` accepts `session_id`, `message`, `mode` (baseline, rewrite, offline), `answer_mode` (extractive, replay, live), and `recording` (default or demo). The deployment entry point enables live interaction only with the shared limiter configured. Official recording continues to require the committed freeze guard.
- `GET /sources/{chunk_id}` returns the frozen source text and metadata.

```json
{"session_id":"reviewer1","message":"which sensor do the newer Camera Module 2 boards use?","mode":"rewrite","answer_mode":"replay","recording":"demo"}
```

A follow-up response excerpt from the recorded camera demo is

```json
{
  "outcome": "answer",
  "answer": "Camera Module 2s manufactured before November 2026 used the Sony IMX219 sensor [1].",
  "source": "gemini_replay",
  "rewritten_query": "What sensor did older Camera Module 2 boards use before the November 2026 manufacturing change",
  "rewrite_source": "rewrite_replay"
}
```

Responses include `answer`, `citations`, `outcome`, `abstained`, `rewritten_query`, `rewrite_source`, `retrieved_chunk_ids` and `latency_ms`. Sessions are isolated by ID. Replay misses return HTTP 409; invalid inputs return 400. For terminal chat run `python -m app.cli`; use `quit` to exit.

For an abstention example, the recorded dev Row B response to “how many hours does the default DHCP lease last on a Pi?” is `{"outcome":"abstain","answer":"I cannot answer from the available evidence.","source":"gemini_replay","citations":[],"abstained":true}`. This is an excerpt from [official dev replay](eval/results/official_dev_replay.json), Q-A-21.

## Evaluation and reproducibility

Gold questions are human-owned and split into dev and test. Retrieval measures snippet containment using Recall@3, Recall@5, MRR and Hit@1. Answer evaluation reports expected-fact coverage, answer coverage, abstention precision/recall and structural citation validity. The [citation support review](eval/results/citation_review_sheet.md) records the owner-approved, AI-assisted assessments and their qualifications. Reports include question-level bootstrap intervals and stage latency.

Use fresh output paths:

```sh
python -m eval.official --split dev --rows A B B-offline --output /tmp/ninebar-dev-review.json
python -m eval.official --split test --rows A B B-offline --rewrite-recovery eval/results/official_test_rewrite_recovery.json --output /tmp/ninebar-test-review.json
python -m eval.record_demos --output /tmp/ninebar-demo-review.json
python -m eval.dev_gate
```

On Windows substitute a fresh local path for each `/tmp` file. The test recovery manifest reconstructs four observed original-query fallbacks from the live report and cache identities. Original exception details are unknown. See the [reproduction guide](docs/EVAL.md). `make eval` runs the dev regression gate. `make eval-live` records B-offline dev answers and requires live authorization and a local key; the existing output is protected from overwrite.

## Repository guide

```text
app/                 ingestion, retrieval, conversation, generation, API, CLI
static/              single-page chat
data/raw/            frozen HTML
data/parsed/         readable chunks
data/manifest.json   boundaries and hashes
cache/               recorded model calls, separated by experiment
eval/gold/           human-owned questions and labels
eval/results/        official reports, demos and freeze evidence
eval/                evaluation, replay and review tools
tests/               behavioral and integration tests
docs/adr/            decision records
docs/                brief, reports, handoff and reviewer guides
```

## Testing and quality assurance

Run `python -m unittest discover -s tests -v` and `python -m scripts.verify_snapshot`. Tests cover idempotent ingestion, cosine distance, stable chunks, citation parsing, malformed output, session isolation, rewriting, replay misses and API behavior. The dev gate checks Row A Recall@5 against 0.80. The official replay commands exercise the recorded three-row comparison without a key.

## Production measurement

Embedded Qdrant suits a single local process. A larger deployment would use a managed or server-hosted index, persistent session storage and explicit concurrency controls. Authentication and rate limiting would be needed at a public boundary. Version corpus snapshots and indexes together and gate changes on frozen evaluations.

Track p95 stage latency, model cost, failures, re-asks, reformulations, feedback, abstentions and citation clicks. Review a weekly sample of citation support with humans; calibrate any supplementary judge against those labels. Turn verified failures into new evaluation cases. More abstentions alone do not establish better reliability.

## Limitations

The small Raspberry Pi dataset limits generalization. Rule-based rewriting can miss references, and the LLM can alter intent. Conservative abstention can omit answerable material. Replay covers recorded inputs only. Citation membership cannot establish claim support.

## Assumptions

- The ten frozen Raspberry Pi documentation pages and their approved boundaries define the evidence available to the assistant.
- Results concern this technical domain and small question set; they do not establish performance on other documentation.
- Evaluation supplies up to four preceding gold question/short-answer pairs to rewriting. The application uses actual session turns.
- Public examples use recorded Gemini outputs. Manual questions default to live Gemini when configured; otherwise they default to keyless extraction. The fallback can also be selected explicitly. Official results use frozen recordings and teacher-forced history, independently of interactive sessions.

## Documentation

[Project brief](docs/PROJECT_BRIEF.md) · [Final report](docs/FINAL_REPORT.md) · [Evaluation guide](docs/EVAL.md) · [Best interaction](docs/BEST_INTERACTION.md) · [Decisions](docs/DECISIONS.md) · [Agent workflow](AGENT_WORKFLOW.md) · [Handoff](docs/HANDOFF.md) · [Attribution](data/ATTRIBUTION.md)

## License

Code is MIT licensed under [LICENSE](LICENSE). Raspberry Pi documentation has separate CC BY-SA 4.0 terms and possible CC BY-SA 3.0 eLinux material. See [corpus attribution](data/ATTRIBUTION.md) for source credits and license details.

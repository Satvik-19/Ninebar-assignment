# D-006 | ASGI server for the local application

- Context: FastAPI requires an ASGI server to run the requested HTTP application in a clean environment.
- Options: Depend on a preinstalled server, or explicitly pin a server.
- Decision: Pin `uvicorn==0.27.0`, the version available in the implementation environment, for `make run`.
- Tradeoff accepted: One additional runtime dependency; update and retest the pin during maintenance.
- Revisit if: Packaging or the ASGI server requirements change.
- Decided by: Human approval and Codex implementation.
- Status: DECIDED.

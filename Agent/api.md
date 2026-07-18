# API

This project does not currently expose a separate API. The prediction flow is a standard Django form POST → server-rendered result page (see `architecture.md`).

This file is kept as a placeholder in case a JSON API endpoint (e.g., for programmatic access to predictions) becomes a requirement later. If that happens, document the endpoint(s) here in the following format:

## POST /api/predict/ (example — not implemented)

Request:
# API

OpenAPI 3.1 lives at `docs/openapi.yaml`. The standard local endpoints are:

- `GET /health`
- `GET /api/v1/summary`
- `GET /api/v1/samples`
- `POST /api/v1/demo/run`

Project-specific contract endpoints:

- `POST /v1/venues`
- `POST /v1/scenarios`
- `POST /v1/simulation-runs`
- `POST /v1/simulation-runs/{id}/cancel`
- `GET /v1/simulation-runs/{id}/metrics`
- `POST /v1/reports/export`
- `POST /v1/scenarios/compare`

The MVP returns synthetic mock-adapter payloads for contract endpoints that are
not part of the core local demo path. These responses are intentional: they let
client code exercise workflows without connecting to regulated, private, or
unsafe external systems.

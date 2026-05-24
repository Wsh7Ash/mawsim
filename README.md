# Mawsim

Simulation-first crowd flow, evacuation, and heat-stress planning platform.

FICTIONAL VENUE SIMULATION - NOT OPERATIONAL SAFETY CERTIFICATION

## Mission and Scope

Mawsim is a runnable MVP for fictional crowd-flow and heat-risk simulation. It demonstrates one safe,
synthetic vertical slice: local API, deterministic domain logic, seeded demo
data, a bilingual English/Arabic interface with RTL support, tests, OpenAPI,
Docker Compose, and documentation for responsible expansion.

```mermaid
flowchart LR
  User[Operator or analyst] --> UI[studio static UI]
  UI --> API[Local Python API]
  API --> Core[Domain invariants and demo adapters]
  Core --> Data[Synthetic fixtures]
  API --> Contracts[OpenAPI and JSON Schema]
  API -. future adapter .-> External[Reviewed sandbox or public integrations]
```

## MVP Features

- Synthetic seed data in `data/samples/seed.json`.
- Local HTTP API with `/health`, `/api/v1/summary`, `/api/v1/samples`, and `/api/v1/demo/run`.
- Project-specific domain checks covered by unit tests.
- Static bilingual UI in `apps/studio` with Arabic RTL toggle.
- Database migration sketch in `services/api/migrations/001_initial.sql`.
- Docker Compose development stack in `infra/docker-compose.yml`.
- OpenAPI 3.1 at `docs/openapi.yaml` and JSON Schema contracts in `docs/schemas/`.

## Prerequisites

| Tool | Purpose |
| --- | --- |
| Python 3.12+ | API and tests |
| Node.js 20+ | Static UI syntax check/build |
| Docker Compose | Local container validation |
| GitHub CLI | Optional publishing and roadmap issues |

## One-Command Local Setup

```bash
./scripts/bootstrap.sh
```

On Windows PowerShell:

```powershell
./scripts/verify.ps1
python services/api/app.py
```

Then open <http://localhost:8000>.

## Environment Variables

Copy `.env.example` or `infra/env/.env.example`. The MVP only uses `PORT`,
`APP_ENV`, and a placeholder `DATABASE_URL` for local development.

## API Examples

```bash
curl http://localhost:8000/health
curl http://localhost:8000/api/v1/summary
curl -X POST http://localhost:8000/api/v1/demo/run -H "Content-Type: application/json" -d '{"synthetic":true}'
```

Project contract endpoints:

- `POST /v1/venues`
- `POST /v1/scenarios`
- `POST /v1/simulation-runs`
- `POST /v1/simulation-runs/{id}/cancel`
- `GET /v1/simulation-runs/{id}/metrics`
- `POST /v1/reports/export`
- `POST /v1/scenarios/compare`

## Tests

```bash
python -m unittest discover -s tests -v
node --check apps/studio/app.js
```

## Privacy, Safety, and Compliance

This repository ships synthetic data only. Real integrations must be reviewed
for legality, consent, privacy, data minimization, security monitoring, and
operator training before any deployment. See `NOT_FOR_PRODUCTION.md` and
`docs/security-privacy.md`.

## Roadmap

- ORCA comparison study
- WebXR training mode
- transit arrival module
- validated WBGT adapter
- GPU benchmark
- external peer review protocol

## Contributing

Read `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, and the Arabic
quick start at `docs/ar/QUICKSTART.md`.

## License

Apache-2.0. See `LICENSE`.

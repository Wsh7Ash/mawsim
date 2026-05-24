# Data Model

The baseline schema is expressed as SQL migration placeholders and JSON
fixtures. Tables:

- `venues`
- `zones`
- `portals`
- `barriers`
- `populations`
- `scenarios`
- `simulation_runs`
- `metrics`
- `heat_profiles`
- `incident_events`

Seed fixture keys:

- `venue`
- `scenarios`
- `zones`

Every future ingestion path must record source permission, provenance,
timestamp, synthetic/public/private classification, and retention rules.

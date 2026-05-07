# Cassini Hackathon - StrataGuard

Project workspace for the CASSINI Hackathons - Space for Water submission by ObudAI Orbiters.

StrataGuard is a freight corridor resilience intelligence concept. It uses Sentinel-based satellite signals and risk modelling to predict road vulnerability under rainfall, flooding, ground deformation, and heavy-truck exposure. The goal is to turn geospatial observations into operational decisions: risk scores, route alerts, maintenance priorities, business impact estimates, and insurance exposure intelligence.

## External Project Links

- Official TAIKAI project page: https://taikai.network/cassinihackathons/hackathons/space-for-water/projects/cmoaev9se00k2pbh4ypddpmqs/idea
- Public project website: https://strata-guard-intel.lovable.app/

## Current Status

This repository contains an early local prototype plus structured documentation for the next iteration.

The local scripts are still partly named `YieldGuard` and focus on Sentinel-1/Sentinel-2 data fetching and anomaly analysis. The public-facing project name is `StrataGuard`. See [docs/technical/migration-notes.md](docs/technical/migration-notes.md) for the rename and cleanup plan.

## Repository Layout

```text
.
|-- docs/
|   |-- business/
|   |-- operations/
|   |-- pitch/
|   |-- security/
|   `-- technical/
|-- config/
|-- data/
|   |-- processed/
|   `-- raw/
|-- notebooks/
|-- src/
|-- analyze.py
|-- fetch_data.py
|-- test_auth.py
|-- token.txt
|-- processed_leaks*.json
`-- radar_data*.tif
```

## Important Security Note

This folder currently contains local credentials/token material used during the prototype:

- `token.txt`
- `test_auth.py`

Do not publish this directory as-is. Rotate the exposed Copernicus credentials before sharing the project publicly, and move secrets into environment variables or an encrypted local vault.

## Main Documentation

- [Project Brief](docs/project-brief.md)
- [Technical Architecture](docs/technical/architecture.md)
- [Data Pipeline](docs/technical/data-pipeline.md)
- [Demo Script](docs/pitch/demo-script.md)
- [Business Model](docs/business/business-model.md)
- [Roadmap](docs/operations/roadmap.md)
- [Security Checklist](docs/security/security-checklist.md)


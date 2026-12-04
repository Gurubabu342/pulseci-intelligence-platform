# PulseCI Intelligence Platform

Evidence-driven cybersecurity and IT services revenue intelligence, plus an independent SME security SaaS concept — a public, modular research-engineering starter.

## Quick start
Requires Python 3.11+; no external packages. From repository root:

```sh
python -m unittest discover -s tests -v
python -m pulseci.app
```
Open http://127.0.0.1:8000. Read-only API: `/api/demo`; health: `/health`. Local demo only; not a production server. All data is fictional and explicitly synthetic. Do not use for commercial targeting or actual market estimates.

## Product architecture
- **PulseCI Cyber:** Attack → Loss → Spend → Outcome → Peer Exposure → Vendor Fit → Opportunity → Action. Starter implements only illustrative priority scoring.
- **ITSIP / ITSRIP:** Reported company revenue → evidence → normalized service/industry/geography taxonomy → modeled allocations and intersections → reconciliation → analyst review. Starter implements weighted allocation and a naive independence baseline, not real company revenue estimates.
- **Shared core:** evidence classification, source IDs, as-of dates, confidence validation. Future: durable source register, taxonomy versioning, entity resolution, provenance and audit log.

- **PulseCI Trust:** Separate commercial product concept for SMEs in the USA, Europe and India: identity, secure access, data protection and compliance evidence workflows. See [product brief](products/pulseci-trust/README.md) and [delivery roadmap](products/pulseci-trust/ROADMAP.md). The public repository contains a synthetic demonstration only; the production SaaS, customer data and proprietary commercial implementation are separate.

## Product portfolio
| Product | Positioning | Commercial model |
|---|---|---|
| PulseCI Cyber | Cyber demand intelligence | Complimentary intelligence |
| ITSIP / ITSRIP | IT services revenue intelligence | Complimentary intelligence |
| PulseCI Trust | SME security and compliance operations | Commercial SaaS concept |

## Geographic focus
The initial portfolio covers only the **USA, Europe and India**. Cyber demand and ITSIP revenue intelligence use end-market geography; PulseCI Trust targets SME customers in these three markets. See [geographic scope and research boundaries](docs/GEOGRAPHIC_SCOPE.md). No expansion to other markets without a deliberate scope revision.

## Contribute
See [CONTRIBUTING.md](CONTRIBUTING.md), [roadmap](docs/ROADMAP.md), [methodology](docs/METHODOLOGY.md), [data policy](docs/DATA_POLICY.md) and [security policy](SECURITY.md). Start with a small issue, add tests, and submit a PR. Public release requires owner review of intellectual-property rights and selection of a license; no blanket license is granted by this starter.

## Status
v0.1.0 local prototype. No external connectors, real company/incident database, authentication, calibration, validated forecasts or hosted deployment. CI is configured. PulseCI Trust is an independent product concept with an offline policy simulation example; no live security controls are implemented.

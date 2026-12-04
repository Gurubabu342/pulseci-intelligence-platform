# Roadmap and initial issue backlog

| ID | Title | Label | Acceptance criteria |
|---|---|---|---|
| CORE-01 | Source registry | good first issue | Unique source ID, URL, date, rights, checksum and provenance; tests reject missing required fields |
| CORE-02 | Versioned ICT taxonomy | good first issue | Country, industry, service-line and solution mappings with versioned IDs |
| CORE-03 | SQLite persistence | enhancement | Reproducible migration, observations and evidence foreign keys |
| CORE-04 | Confidence calibration | research | Transparent rubric; classification never conflated with confidence; review gate |
| CYBER-01 | CISA KEV public metadata adapter | good first issue | Public documented source; cached fixture; deduplication; no exploit content |
| CYBER-02 | Incident-loss-spend graph | enhancement | Link observations without assuming causation; separate measured and inferred outcomes |
| CYBER-03 | Risk-spend gap and vendor fit | research | Calibrated features; missing-value handling; documented sensitivity |
| CYBER-04 | Sector benchmark and demand radar | enhancement | Aggregated, anonymized intelligence; provenance and caveats |
| ITSIP-01 | Filings evidence adapter | enhancement | Public filings; exact source locator, period, units, currency, reporting perimeter |
| ITSIP-02 | Revenue reconciliation | good first issue | Detect overlapping segments, currency errors and mismatched totals |
| ITSIP-03 | Constrained cross-cut model | research | Fit marginal totals, disclose assumptions, validate against disclosed intersections |
| ITSIP-04 | Company coverage | enhancement | Accenture, TCS, Infosys, Cognizant and Wipro only from permitted public evidence |
| UI-01 | Evidence drill-down | good first issue | Display source, date, method and evidence class for each observation |
| UI-02 | CSV export | good first issue | Include units, evidence class and source IDs |
| OPS-01 | Production deployment | enhancement | Authentication, authorization, logging, security review, backups |

Priority: source registry + taxonomy + reconciliation → permitted source adapters → validated models → product UI. No live ingestion until source terms and data quality gates pass.

## Independent product track — PulseCI Trust

See [PulseCI Trust roadmap](../products/pulseci-trust/ROADMAP.md) for ten additional development tasks. Keep research intelligence complimentary; build the operational security product separately. Public contributions focus on synthetic examples, policy semantics and tests; production architecture, tenant data and commercial implementation require a separate private environment.

## Geographic prioritization
All product tracks are limited to USA, Europe and India. CORE-02 must include versioned geographic membership and explicit unallocated/out-of-scope reconciliation buckets; CYBER-01/04 and ITSIP-01/04 prioritize source coverage by these markets. The country/jurisdiction breakdown for Europe requires validation before reporting a Europe-wide aggregate. See [scope](GEOGRAPHIC_SCOPE.md).

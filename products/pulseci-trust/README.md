# PulseCI Trust — SME Security SaaS

## Product thesis
Identity, secure access and data protection for SMEs in the USA, Europe and India. The initial target is IT services and B2B software businesses with roughly 25–200 employees, where fragmented access controls and manual security evidence create operational friction. The initial buyer hypotheses are founders, IT managers and security/compliance owners.

**Promise:** Help organizations control who can access systems, reduce unnecessary personal-data exposure, and organize evidence for compliance readiness. Not a certification service or legal assurance.

## Product capabilities (proposed)
| Module | MVP capability | Boundary |
|---|---|---|
| Identity protection | Identity inventory, MFA posture, joiner/mover/leaver workflows | Integrate existing identity providers; no custom password vault |
| Secure access | Application inventory, least-privilege rules, ZTNA policy simulation | No live tunnel, gateway or policy enforcement in public demo |
| Data protection | Classification, data-sharing review, sensitive-data access requests | No endpoint DLP or scanning real customer data in public demo |
| Regional privacy operations | Data inventory, purpose/retention review, request and incident workflows | Legal applicability and exact obligations require qualified review |
| Compliance workspace | Evidence register, approval workflows, audit trail and reports; jurisdiction-specific readiness mapping | No claim of compliance or certification |

## Geographic focus
Only USA, Europe and India are in scope for discovery, product localization and commercial pilots. Keep a single core product with regional policy and evidence configurations. See [geographic scope](../../docs/GEOGRAPHIC_SCOPE.md). Candidate frameworks are research targets, not claims of legal applicability or certification. Validate SME definitions, pricing, integration requirements, distribution channels and legal obligations separately in each market; no launch order or country-level European pilot list is committed.

## Product boundary and economics
PulseCI Cyber and ITSIP remain complimentary intelligence products. PulseCI Trust is a distinct commercial SaaS concept. Use the intelligence layer only for aggregated, permissioned market research and product prioritization. Do not transfer real SME security telemetry or identifiable customer data into the intelligence products. Pricing, entitlements, integration costs and validation milestones are not yet committed.

## Prototype
Run the independent offline synthetic example from this repository's root:
```sh
python products/pulseci-trust/demo.py
python -m unittest discover -s tests -v
```
This example evaluates fictional access requests against an illustrative policy. It does not authenticate users, enforce access, implement MFA, handle actual personal data or demonstrate compliance. It is not suitable for production deployment.

See [roadmap](ROADMAP.md) for development tasks. Before a real pilot, implement tenant isolation, authentication/authorization, encrypted storage, incident handling, privacy and retention controls, independent security testing, legal review and explicit customer permission. Keep commercial implementation in a separate private repository.

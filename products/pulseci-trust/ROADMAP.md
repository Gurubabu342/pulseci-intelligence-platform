# Product development roadmap

The following are proposed tasks, not completed capabilities or opened GitHub Issues.

| ID | Workstream | Acceptance criteria |
|---|---|---|
| TRUST-01 | ICP discovery | Interview target SMEs separately in USA, Europe and India; validate access and compliance pain, buyer, willingness to pay; record anonymized findings |
| TRUST-02 | Identity inventory | Synthetic identity and app inventory schema; ownership and MFA status; no secrets |
| TRUST-03 | Secure-access policy simulator | Deny by default; test unknown identity, unknown application, missing MFA, inactive account and role mismatch |
| TRUST-04 | Lifecycle workflows | Model onboarding, offboarding and approvals with accountable owners and timestamps |
| TRUST-05 | Data protection workspace | Synthetic data categories, owners, classification and sharing approval workflows |
| TRUST-06 | Compliance evidence mapping | Source-linked jurisdiction-specific review for USA, Europe and India; human/legal approval of mappings |
| TRUST-07 | Audit and evidence reporting | Structured, exportable event and evidence records; synthetic examples; no claims of certification |
| TRUST-08 | Private SaaS architecture | Tenant isolation, SSO/RBAC, secure secrets, threat model, retention policy and privacy review |
| TRUST-09 | Pilot integrations | Select identity provider and access/data controls; sandbox tests and independent security review before live operation |
| TRUST-10 | Commercial pilot | Validate onboarding effort, retention, conversion, unit economics and support burden separately by geography |

Phase 1: discovery + synthetic workflow design. Phase 2: private integration proof of concept. Phase 3: security and privacy gates. Phase 4: controlled customer pilot and commercial validation.

The public repository contains only illustrative, non-production assets. No real customer data, private credentials, proprietary pricing model or confidential implementation.

Regional discovery must precede localization. For Europe, select pilot countries and review EU, UK and other national requirements separately where relevant. Do not assume a single Europe-wide legal or commercial regime. No launch sequencing is committed.

# Methodology

Cyber priority is an illustrative weighted combination of exposure (30%), impact (30%), control gap (25%), fit (15%). Inputs are bounded 0–1. Score is not a probability, ROI forecast or verified buying signal. No scoring of real organizations in v0.1.

IT services revenue: reported totals must be scoped by entity, period, currency, revenue recognition, consolidation perimeter and reporting segment. Allocation weights must be nonnegative and sum to 1. Do not multiply across overlapping categories or mix periods. The cross-cut baseline assumes independent vertical, service and geographic dimensions; it can reproduce marginal totals but cannot establish actual intersections. Future models should incorporate disclosed constraints, uncertainty bands, holdout validation and residual checks. Never label modeled observations as reported.

Evidence classes: reported (source explicitly reports metric); derived (deterministic calculation from identified reported inputs); estimated (model or proxy); synthetic (fictional, zero evidentiary confidence). Confidence scores are not statistical confidence intervals. Current demo has no calibration. Store assumptions, transformation versions, source IDs and review status for future real datasets.

## Geographic boundaries
USA, Europe and India only. Attribute demand and revenue to the customer end-market, not supplier headquarters or offshore delivery location. Preserve separately labeled delivery and HQ dimensions where permitted evidence exists. Never allocate global revenue exclusively to the three target geographies: reconcile disclosed or modeled in-scope revenue plus rest-of-world and unallocated amounts to the global total. Demo revenue is a synthetic in-scope total. Record country membership and taxonomy version for Europe, and avoid mixing Europe, EU, EEA and UK measures. See [geographic scope](GEOGRAPHIC_SCOPE.md).

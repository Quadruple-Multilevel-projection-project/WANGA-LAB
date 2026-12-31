# Patient 0 — Cognitive Optimization System

**Version:** 0.1.0  
**Status:** Additive engineering scaffold; implementation tests are required; no claim of autonomous cognition or intelligence gain.

## Purpose
Create a GitHub-native, source-preserving optimization loop for Semantic 180. It evaluates system preservation, cognitive process quality, and intelligence-related capabilities as three independent domains.

## Fit with existing architecture
- Semantic 180 / AoA Cognitive Kernel remains the source-and-distinction authority.
- RDMS derives candidate architecture and learning requirements from an approved task specification.
- Vitruvius maintains architecture lineage and compatibility context.
- Existing Dynamic Architecture & Extraction Cycle remains the research catalog's three-pass source discovery, verification, and build/publication cycle.
- Patient 0 consumes their verified artifacts; it does not replace these systems.

## Operating loop
1. Intake: collect a bounded task, source envelope, version, baseline, and evaluation budget.
2. Classify: route the evaluation to one or more of the three independent domains.
3. Measure: require reproducible artifacts, stable task-set identity, and comparable resource budgets.
4. Diagnose: report gaps, regressions, uncertainty, and conflicting evidence.
5. Propose: generate a change proposal only; preserve the original source and current known-good state.
6. Verify: run unit, integration, semantic regression, provenance, security, and reproducibility tests.
7. Review: open a feature branch or draft PR for human decision.
8. Learn: append measured outcomes and failure traces; do not silently rewrite policy or axioms.
9. Recover: on failure, retain the last known-good snapshot and issue a repair report.

## Domain-specific evaluation
### A. Self-preservation
Measure availability, test pass rate, recovery time, unrecoverable failure count, resource cost per successful run, backup integrity, and rollback success.

### B. Cognitive optimization
Measure source/provenance completeness, semantic regression, false validation, UNKNOWN preservation, task reconstruction, contradiction handling, and relation/edge integrity.

### C. Intelligence optimization
Measure held-out task success, novel problem solving, cross-domain transfer, verified model construction, and ability to explain the decisive distinctions. Compare baseline and candidate under the same task set and resource budget. Do not use a single composite score.

## Automation boundary
The initial workflow is observe-and-report. It runs on schedule, manual dispatch, and relevant pull requests. It does not mutate source code, update model weights, rewrite definitions, alter permissions, deploy services, or merge pull requests. Those actions require separate authorization and a reviewed change set.

## Evidence states
- SOURCE_ESTABLISHED
- IMPLEMENTATION_OBSERVED
- MEASURED
- INFERENCE / HYPOTHESIS
- UNKNOWN

A missing observation is UNKNOWN, not zero. A workflow run is evidence only for the steps and artifacts it actually completed.

## Initial limitations
- The observations file is intentionally empty until real, attributable measurements are supplied.
- No causal improvement claim is possible from the scaffold alone.
- No claim is made about 3,205 components or 216 repositories; these totals require a live inventory and deduplication.
- Cloud Run webhook deployment is deferred. GitHub Actions is the existing, auditable control plane for the first increment. A webhook can be added later behind authenticated event validation and least-privilege authorization.

# Patient 0 — Copilot Instructions

## Scope
Work on the Patient 0 cognitive optimization system as an additive extension of Semantic 180 / AoA / RDMS / Vitruvius. Inspect existing source files, specifications, tests, and lineage before proposing a new component. Do not duplicate an existing engine.

## Three independent optimization domains
1. Self-preservation: integrity, recoverability, continuity, bounded resource cost.
2. Cognitive optimization: intake, distinction, provenance, analysis, logic, integration, error correction, and UNKNOWN preservation.
3. Intelligence optimization: held-out problem solving, novel problem solving, cross-domain transfer, and verified model construction.

Never collapse these domains into one score. A passing software test is not evidence of increased intelligence.

## Source and epistemic governance
- Preserve source text, locator, version, context, and provenance.
- Distinguish source-established, implementation-observed, measured, inference/hypothesis, and UNKNOWN.
- UNKNOWN must remain UNKNOWN. Do not infer missing values as zero, false, or success.
- A representation, graph, metric, model output, or benchmark is not the object itself.
- Do not convert chronology or correlation into causation.
- Never rewrite axioms, semantic definitions, ontology, source records, or authority boundaries automatically.

## Engineering behavior
- Prefer small, reversible, additive changes.
- Add deterministic tests and regression cases for every behavior change.
- Default to dry-run / observe-and-propose.
- Create a feature branch and draft PR for proposed changes; do not merge automatically.
- Do not deploy, modify secrets, alter permissions, or call external services without explicit approval.
- Record baseline, candidate, task-set identity, resource budget, evidence artifact, test results, and rollback path.

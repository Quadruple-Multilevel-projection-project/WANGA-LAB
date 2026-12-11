# Research Priority Tree — Johnson Abstract Points / Johnson Mapping Processor
Prepared: 2026-12-11

## Decision rule
Prioritize sources by (1) direct relevance to a concrete implementation, (2) ability to inspect code and tests, (3) usefulness for the point/relationship/provenance data contract, and (4) value for identifying reproducible failure modes. This is a work-order, not a quality ranking. No AGI capability or architectural superiority is inferred from project descriptions alone.

## Priority tree

```text
P0 — Establish a trustworthy evidence baseline
 |
 +-- P1 — Etz Chaim AI: inspect runnable package, schemas, assertions, rectifiers, probes, tests
 |    +-- Extract: assertion format, evidence/confidence labels, typed modules, repair loop
 |    +-- Test: whether labels are enforced, whether probes have measurable outcomes,
 |              whether repairs are evaluated and regressions are prevented
 |
 +-- P2 — Yochai Open KG / Atlas / MCP: inspect schema, data model, API/tool contracts
 |    +-- Extract: SemanticUnit, canonical concept, typed relations, citations, provenance
 |    +-- Test: source traceability, ambiguity handling, contradictory-source representation,
 |              stable identifiers and graph query behaviour
 |
 +-- P3 — Kabbalah System Theory papers (2011–2014): read primary papers
 |    +-- Extract: ontology, three-level model, feedback loops, fuzzy-system decomposition
 |    +-- Test: distinguish published formal method from conceptual analogy; record evaluations
 |
 +-- P4 — Sefaria AppliedAI / Virtual Havruta: inspect retrieval and grounding
 |    +-- Extract: retrieval pipeline, citation generation, source filtering, evaluation design
 |    +-- Test: citation precision, answer support, contradiction handling, abstention
 |
 +-- P5 — Tzimtzum Engine: inspect agent orchestration and workflow constraints
 |    +-- Extract: role boundaries, staged generation, context limits, correction mechanism
 |    +-- Test: role leakage, failure recovery, repeatability, quality after correction
 |
 +-- P6 — Small or prompt-led projects (Sefirot, Layer8, seal-for-every-mind, qbl-graph,
 |       PITOMADOM.C, Jewish-AI-Projects index)
 |    +-- Use as targeted comparisons, not as the first implementation baseline
 |    +-- Record code/document status and avoid generalizing from a README
 |
 +-- P7 — Build Johnson comparison matrix and prototype
      +-- Define AbstractPoint and typed REL contract
      +-- Preserve source, interpretation, epistemic status, uncertainty and alternatives
      +-- Model superposition as explicit coexisting candidate interpretations, not a claim
      |  about physical quantum superposition
      +-- Build baseline tests, then compare with source systems on identical tasks
      +-- Publish results with reproducible evidence and limitations
```

## P0 — Evidence baseline (required before scoring)
For every candidate repository or live site, capture:
- Canonical URL, owner, license, last meaningful commit/release and current availability.
- Exact files inspected and commit hash or release tag.
- Separate fields for: project claim, directly observed implementation, test evidence,
  documented limitation, independently reproduced failure, and unknown/audit gap.
- Whether the project is code, a paper, a demo, a dataset, or a directory of links.
- Do not call a capability "missing" until relevant code paths and tests have been checked.

## First audit sprint

### Sprint A — Etz Chaim AI
1. Inventory repository tree and package entry points.
2. Locate assertion/specification data, confidence/evidence labels, rectifiers and probes.
3. Run documented installation/tests if environment and dependencies permit.
4. Trace one assertion from source through processing to an output.
5. Record concrete defects only when reproduced; otherwise record audit questions.

### Sprint B — Yochai Open KG
1. Locate schema and sample records; identify entity, SemanticUnit, relation and citation IDs.
2. Trace one source passage through canonicalization and graph retrieval.
3. Inspect MCP tool schemas and read-only boundaries.
4. Test ambiguous terms, conflicting sources, missing provenance and unsupported queries.

### Sprint C — KST + Sefaria AppliedAI
1. Read the primary KST papers and extract formal definitions, diagrams and claimed evaluations.
2. Inspect the AppliedAI retrieval/citation pipeline and available tests.
3. Compare both against a shared rubric; do not treat a theoretical model and a running service as equivalent evidence.

## Johnson Abstract Point: minimum comparison contract
Each candidate design should be assessed against the same fields:
- `point_id`, `label`, `definition`, `scope`
- `source_refs[]`, `source_spans[]`, `interpretation`
- `epistemic_status`, `confidence` (with a documented calibration meaning)
- `relations[]` with typed predicate, direction, scope and provenance
- `alternatives[]` and explicit unresolved contradictions
- `context_id`, `version`, `created_by`, `validation_status`
- `tests[]` and links to reproducible results

The contract is a proposed design for this project, not a claim that every source system already supports it.

## Stop/go gates
- Gate 1: sources and versions are verifiable.
- Gate 2: schemas and representative data can be inspected.
- Gate 3: at least one end-to-end path is traced.
- Gate 4: baseline tests exist before making superiority claims.
- Gate 5: comparative scores are assigned only where a rubric and evidence support them; otherwise use "not assessed."

## Deliverables
1. Repository/source register.
2. Field-level schema comparison.
3. Failure-mode register with reproducibility status.
4. Johnson Abstract Point JSON Schema and sample records.
5. Benchmark task set, baseline outputs and evaluation report.
6. Wix pages that summarize the evidence with links back to primary sources.

## Initial conclusion
Start with Etz Chaim AI and Yochai Open KG in parallel after P0. They offer complementary audit targets: a cognition/repair-oriented framework and a source-linked knowledge graph. Then inspect the Kabbalah System Theory primary papers and Sefaria AppliedAI. Keep theological correspondence, software implementation, empirical evaluation and AGI claims as four distinct evidence categories.

# Neural Wikipedia — Technical Blueprint v1

**Status:** FOUNDATION_DRAFT — proposal, not a claim of deployed runtime.
**Purpose:** define the technical construction model for WANGA Neural Wikipedia. Vitruvius is an architectural description method, not a truth engine.

## 1. Design intent
Build a knowledge system whose units are inspectable, typed, source-linked, versioned, and testable. Distinguish source statements, interpretations, hypotheses, formal rules, implementations, and test results. A graph edge is not proof of entailment unless its relation type and evidence support that inference.

## 2. Architectural layers
1. **Source layer** — primary texts, project documents, repository artifacts, datasets, and external references. Record stable ID, version/hash, locator, access date, and status.
2. **Extraction layer** — source-derived claims and concepts with locators; preserve uncertainty.
3. **Knowledge unit layer** — atomic articles with canonical ID, title, type, definition, provenance, status, and revision history.
4. **Relation layer** — typed edges such as defines, part_of, depends_on, implements, contradicts, supports, derived_from, and tested_by. Each edge carries evidence and status where required.
5. **Johnson / Thinking Language layer** — candidate symbols, operators, types, grammar, semantics, and transformations. Track formal validity separately from empirical validity.
6. **Semantic180 layer** — provenance and epistemic status: observed, quoted, inferred, proposed, tested, or verified.
7. **Logic Wiki layer** — conceptual catalog, relation explorer, rule registry, and test index. Taxonomy links are navigational by default, not entailment.
8. **Vitruvius architectural layer** — technical design vocabulary for modules, interfaces, dependencies, composition, and review. Labels remain modern engineering interpretations unless a primary-text passage is verified.
9. **Validation layer** — schema checks, ID integrity, source resolution, relation-type checks, contradiction review, reproducible tests, and readiness gates.
10. **Application layer** — search, maps, agents, and controlled automation.

## 3. Vitruvius as technical description
Use architectural thinking as a design checklist: parts; arrangement; dependencies; proportion of responsibilities; composition; fitness for purpose; auditability. These are modern engineering questions inspired by architectural thinking. Do not call them direct quotations or canonical Vitruvian doctrine without a specified edition, book, chapter, and passage.

## 4. Core records
- Source: source_id, title, source_type, uri_or_path, version_or_commit, content_hash, locator, accessed_at, source_status.
- Knowledge unit: node_id, title, node_type, definition, content, source_ids, epistemic_status, confidence, timestamps, supersedes, review_status.
- Relation: edge_id, from_node, relation_type, to_node, evidence_source_ids, evidence_locator, epistemic_status, validity_status, review_note.
- Formal rule: rule_id, name, language_version, premises, conclusion, constraints, test_ids, status, provenance.
- Test: test_id, target_id, test_type, input_fixture, expected_result, actual_result, run_environment, run_at, status.

## 5. Epistemic status vocabulary
- SOURCE_ASSERTION — explicitly stated by a cited source.
- EXTRACTED — extracted with a locator.
- INTERPRETATION — interpretation of source material.
- HYPOTHESIS — proposed, not established.
- SPECIFICATION — intended behavior or contract.
- IMPLEMENTED — artifact exists; behavior not yet verified.
- TESTED — test run and result recorded.
- VERIFIED — acceptance criteria passed with reproducible evidence.
- CONTRADICTED — evidence conflicts with the claim.
- UNAVAILABLE — source or capability could not be inspected.

Never promote a record from proposed to verified merely because it appears in a diagram or registry.

## 6. Graph invariants
1. Every node has a unique stable ID and declared type.
2. Every factual source-derived claim has a source and locator, or is explicitly marked as missing evidence.
3. Every edge uses an allow-listed relation type.
4. supports, contradicts, and derived_from edges carry evidence metadata.
5. part_of and depends_on are not interchangeable.
6. A taxonomy or semantic association is not entailment.
7. A source supports only what its cited passage supports.
8. Runtime integration claims require execution evidence.
9. Old graph versions remain archived; new versions supersede rather than silently erase.
10. Generated or agent-authored records identify author/process and review status.

## 7. Initial build sequence
**A — Inventory:** enumerate accessible repositories and documents.
**B — Source ledger:** register source files and commit hashes; mark expired uploads unavailable until re-uploaded.
**C — Type system:** finalize node, edge, source, rule, and test schemas.
**D — Seed wiki:** create atomic source-linked articles before expanding the graph.
**E — Johnson language:** extract candidate terms from the actual catalog; separate source vocabulary from new formalization.
**F — Vitruvius filter:** map useful design patterns to technical questions, keeping primary-source attribution separate from modern application.
**G — Validation:** run schema and graph-integrity tests.
**H — Integration:** connect Second Brain, Semantic180, Logic Wiki, and agents through explicit contracts after data shapes and permissions are confirmed.

## 8. Acceptance criteria
- Schema parses and validates.
- IDs are unique; edge endpoints and source references resolve.
- Every record carries a status.
- Unsupported claims are marked as hypotheses or missing evidence.
- Vitruvius primary-source claims include edition/book/chapter/passage.
- Johnson constructs trace to a catalog source or are labeled new proposals.
- No live-integration claim without an executed integration test.
- A reviewer can trace important statements to sources.

## 9. Current limits and next work
This is the first technical description, not a finished or deployed neural Wikipedia. Treat the prior Vitruvius graph as a legacy candidate artifact: useful for review, not canonical truth. Next create a fresh typed schema and source ledger, then seed from inspectable repository sources. Previously uploaded documents that expired must be re-uploaded if they are needed.
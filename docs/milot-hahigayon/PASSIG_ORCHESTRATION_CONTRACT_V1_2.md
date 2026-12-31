# MILOT-HAHIGAYON × PASSIG — ORCHESTRATION CONTRACT v1.2
Status: SPECIFIED_NOT_DEPLOYED

## Roles
- PASSIG Neural Orchestrator: routing and coordination contract.
- Analytics agents A0–A4: dynamic operators.
- Logic E1–E7: static formal system operated by agents.
- Secondbrain: project index and versioned working records.
- Recall: read-only research memory; preserve original card IDs and provenance.
- GitHub: version-controlled source and review surface.
- Human owner: final approval authority.

## Routing
1. Resolve canonical term/gate IDs from existing index.
2. Retrieve source and record provenance.
3. Route source processing to A1/A2/A3 as needed.
4. Route formal operations to E1–E6 through analytics operator.
5. If E7 or primary-source coverage is missing, return ABSTAIN / UNVERIFIED.
6. Validate evidence and relation types.
7. Prepare append-only index/crosswalk changes.
8. Open Draft PR; never merge automatically.

## Evidence envelope
Every candidate assertion carries: record_id, source_system, source_record_id, source_url, source_version, source_locator, extraction, interpretation, epistemic_status, relation_ids, conflict_status, retrieval_timestamp, and reviewer state.

## Fail-closed rules
- INDEXED is not SOURCE-CHECKED.
- OCR output is not a primary witness.
- Similarity or adjacency is not a relation.
- 4,900 edges are not accepted without edge-level evidence.
- Missing E7 capability blocks the relevant decision.
- Missing primary source coverage remains UNKNOWN.
- No write to Recall; it is read-only.
- No Notion update is claimed unless the exact PASSIG page is accessible through an authorized Notion connector. No such connector was available in this execution.

## Runtime boundary
The installed plugin has four MCP service scaffolds. A live remote service, authenticated endpoint, and successful E2E test have not been evidenced here. Do not claim the orchestrator has executed a production workflow.

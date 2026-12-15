# Multi-Brain Link Network — Integration Plan v0.1

**Status:** PROPOSED / NOT DEPLOYED  
**Date:** 2026-12-15  
**Tags:** @Airtable @Recall: Second Brain @GitHub @Supabase @Plugin-Autopilot

## 1. Objective
Build a federated network of multiple personal/model-specific knowledge bases connected by explicit, inspectable links. Each brain remains independently owned and versioned. Links enable discovery and comparison without silently merging content or treating model agreement as evidence.

## 2. Current evidence and limits
- GitHub artifact exists at docs/knowledge-index/ARI-SRC_NEURAL_NODE_INDEX_GATES_06_07_ENTRIES_061-070.md in Quadruple-Multilevel-projection-project/WANGA-LAB.
- It preserves NODE_061–NODE_070 and user-supplied edges; source references have not yet been independently verified.
- Recall search surfaced “2. שש מישורי האחריות” and “Magma X: המוח השלישי (The Operational Mind)”. The former requires typed, scoped, provenance-bearing relations and says UNKNOWN must remain explicit.
- Recall connector currently supports search/read; no write to Recall is claimed.
- Airtable inventory found one available base: Johnson Abstract Points — Registry (permission: create). It contains tables “נקודות ג׳ונסון” and “מקורות”; neither is yet confirmed as the target for multi-brain links. Do not repurpose them without approval.
- The known Supabase project was reported INACTIVE. Do not assume schema access or deploy until active and inspected.
- Plugin Autopilot is a workflow/design layer, not a source of truth. Verify available actions before automation.

## 3. Architecture
1. Source layer: original documents, books, pages, user text, URLs, and files.
2. Canonical registry: stable IDs for sources, claims, concepts, nodes, relations, model instances, and artifacts.
3. Per-brain stores: each model/workspace keeps its own content, permissions, versions, and local interpretations.
4. Link registry: references between brains; does not copy or overwrite content by default.
5. Adapters: one per platform (GitHub, Airtable, Recall, Supabase, future model/workspace endpoints).
6. Review/governance: human approval for external writes, publication, permission changes, and merges.

## 4. Link envelope
- link_id
- from_brain_id, from_item_id, from_url
- to_brain_id, to_item_id, to_url
- relation_type (cites, derived_from, overlaps_with, contradicts, candidate_match, supersedes)
- direction, purpose, scope
- source_or_convention, evidence_refs, limitations
- claim_status (SOURCE_FACT / EXTRACTION / INFERENCE / HYPOTHESIS / MODEL_OUTPUT / UNKNOWN)
- review_state (UNREVIEWED / ACCEPTED / REJECTED / HOLD / CONTRADICTION)
- created_by, created_at, updated_at, content_hash, schema_version, access_policy

A URL is a locator, not proof that the target is accurate, current, accessible, or authoritative.

## 5. Provenance rules
- Stable IDs must not depend on titles or model providers.
- Preserve original wording, language, source location, and version.
- Keep SOURCE → EXTRACTED → FORMALIZED → DERIVED → MAPPED → TESTED → VERIFIED as distinct stages.
- Never auto-upgrade model output to VERIFIED.
- Do not merge nodes based only on lexical similarity or model consensus.
- Keep conflicting claims as separate records with explicit contradiction links.
- UNKNOWN is valid; missing evidence must not be filled silently.
- Every relation needs type, purpose, scope, provenance, limitations, and review status.

## 6. Suggested data model
**Brains:** brain_id, display_name, provider, workspace_url, owner_scope, permission_model, adapter_type, status, created_at, last_verified_at.
**Items:** item_id, brain_id, item_type, title, canonical_url, source_id, version, content_hash, language, claim_status, review_state, access_scope.
**Sources:** source_id, source_type, locator, author_or_school, edition, page_or_span, availability, verification_status, hash, notes.
**Relations:** relation_id plus the link-envelope fields.
**Audit events:** event_id, actor_id, action, target_id, timestamp, input_hash, output_hash, approval_ref, result, error_details.
**Model runs:** run_id, brain_id, provider, model_label, task_ref, input_item_ids, output_item_ids, run_time, validation_status, human_review_status. Never store secrets or credentials.

## 7. Proposed platform roles
- GitHub: versioned schemas, source artifacts, migrations, tests, change history.
- Airtable: available base Johnson Abstract Points — Registry can be inspected as a possible home, but current tables are domain-specific; prefer adding dedicated tables only after user approval.
- Recall / Second Brain: retrieval and cross-reference; confirm a write/import path separately.
- Supabase: structured registry, relation graph, access control, audit events after project status/schema are verified.
- Other model brains: receive a bounded link envelope and return proposed links with provenance; outputs remain MODEL_OUTPUT / UNREVIEWED until reviewed.
- Avoid duplicating the full corpus across systems; keep canonical data in a designated store and mirror only required fields.

## 8. Safe synchronization protocol
1. Discover bases, tables, projects, adapters, permissions, and supported write actions.
2. Snapshot schemas/current records and export a backup before writes.
3. Normalize stable IDs while preserving source text and URLs; do not infer missing fields.
4. Similarity generates candidate_match, not identity.
5. Validate endpoints, permissions, hashes, schema version, duplicate IDs, and relation type.
6. Queue ambiguous links, contradictions, and model-generated claims for human review.
7. Use idempotent upserts only after destination and authorization are confirmed.
8. Read back writes and compare hashes/counts.
9. Audit each change and preserve rollback instructions.
10. Report missing endpoints, stale links, access failures, contradictions, and unverified items.

## 9. Phased implementation
### Phase 0 — Inventory (read-only)
- Confirm Airtable base/schema; determine Recall write/import support; inspect Supabase only when active; inventory user-supplied model/workspace links.
- Output: INVENTORY.md; no operational writes.

### Phase 1 — Contract and schema
- Define the envelope and status vocabulary; add versioning, stable IDs, provenance, privacy scopes, examples, and invalid-case tests.
- Output: schema and architecture decision record in GitHub.

### Phase 2 — Initial seed
- Seed only ARI-SRC nodes 061–070 from the existing GitHub artifact.
- Preserve supplied edges verbatim; source verification remains pending.
- Add Recall cards as candidate related records, not proof of semantic equivalence.
- Output: reviewed seed and unresolved-link queue.

### Phase 3 — Airtable review workflow
- Use/create tables for Brains, Items, Sources, Relations, Review Queue, and Audit Events.
- Require reviewer and reason for accepted/rejected relation changes.
- Do not create a new base until the user confirms destination and any costs/permissions.

### Phase 4 — Supabase registry
- After project activation and inspection, implement normalized tables, foreign keys, uniqueness constraints, RLS, and migration tests.
- Keep secrets out of GitHub and content tables. Deploy only after explicit approval of the exact migration.

### Phase 5 — Adapters and model exchange
- Implement one adapter at a time, starting with GitHub + Airtable.
- Give each model only authorized excerpts and links.
- Require provider/model, run context, source references, uncertainty, and proposed relation types in returned content.
- Keep generated mappings quarantined until reviewed.

### Phase 6 — Evaluation and operations
- Test duplicates, broken links, contradictory claims, revoked access, stale content, idempotency/replay, and rollback.
- Use explicit denominators for coverage; do not invent success percentages.
- Run a human-reviewed pilot before scheduled synchronization.

## 10. Acceptance criteria
- Every item/relation has stable ID and provenance.
- Every relation has type, purpose, scope, evidence references or explicit no-evidence status, limitations, and review state.
- Model consensus never automatically verifies a claim.
- Broken/inaccessible links remain marked as such.
- Conflicts and unknowns remain visible.
- Writes are idempotent, permission-checked, auditable, and reversible.
- Cross-brain content is never shared outside its access scope.
- Link envelopes can be exported/imported without all brains using the same provider.

## 11. Immediate blockers
1. Confirm whether to use Johnson Abstract Points — Registry for this project or keep it separate. Its existing tables are “נקודות ג׳ונסון” and “מקורות”.
2. Supply the first model/workspace URLs to register.
3. Confirm whether Airtable tables may be created/modified after schema inspection.
4. Confirm the Supabase project choice; the known project was INACTIVE.
5. Keep Recall read-only until a supported write path is verified.

**Current status:** plan drafted; no Airtable records, Supabase tables, or Recall cards were changed by this plan.
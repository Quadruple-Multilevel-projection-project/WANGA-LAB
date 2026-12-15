# Third Model + Second Brain Connection Construction v0.1

**Status:** PROPOSED / NOT DEPLOYED  
**Purpose:** Define the connection contract for Model 3 and its own Second Brain, and the minimum links required for a three-model orchestration network.

## 1. Boundary and truth status

This document is an integration blueprint, not evidence that the models or services are already connected. A link is operational only after endpoint, credentials, permissions, a successful test, and an audit record are verified.

Recall's available connector in this environment is read-only. It can retrieve/search saved cards but cannot write new cards or establish a live model-to-model channel. Store the canonical integration specification in GitHub; add a copy to Recall manually if desired.

## 2. Target topology

```text
                         HUMAN AUTHORITY
                               |
                         XT-800 / POLICY
                               |
                    ORCHESTRATOR / EVENT BUS
                     /          |          \
               MODEL 1       MODEL 2       MODEL 3
             integration    UI/diagrams    extraction/
             architecture   visualization  ontology/relations
                 |              |              |
                 +--------------+--------------+
                                |
                     CANONICAL GRAPH + PROVENANCE
                                |
          +---------------------+---------------------+
          |          |          |          |          |
       GitHub      Supabase   Airtable    Recall     Modal
      versioned    structured review     retrieval   compute
       specs       graph/db     queue     read-only  jobs
          |
    Excel / CSV artifacts:
    XL_X, XL_Y, XL_Z, XL_360, XL_230, XL_231, XL_GRAPH
```

The diagram expresses the intended architecture only. Model 1/2/3 are role labels, not claims about specific vendors or running instances.

## 3. Required connections

| Connection | Direction | Purpose | Required setup | Acceptance test |
|---|---|---|---|---|
| Model 3 ↔ Orchestrator | bidirectional | receive task envelope; return structured result | authenticated API/adapter, timeout, request ID | send one test task and receive matching correlation ID |
| Model 3 → Canonical Graph | read/write by scoped permission | add candidate nodes/relations and provenance | schema, service identity, least-privilege role | candidate write then read-back |
| Model 3 → GitHub | read; write only through approved change path | read specs and versioned schemas; submit proposed changes | repo URL, branch, token/app permissions | fetch pinned file and create test branch/PR or approved commit |
| Model 3 ↔ Supabase | scoped read/write | canonical records, relations, run state | project URL, service role kept server-side, RLS policies | authorized read/write; denied unauthorized access |
| Model 3 → Airtable | scoped read/write | human review queue and issue triage | base/table IDs, field map, limited token | create test review item and verify fields |
| Model 3 → Recall | retrieval only through available connector | search saved notes/cards for context | connected Recall account; card IDs and source links | retrieve a known card and preserve its card ID/source URL |
| Orchestrator → Modal | job submission/status | run bounded compute jobs when required | Modal app/function name, secret configuration, job ID | launch harmless test job and retrieve status/result |
| Model 1 ↔ Model 2 ↔ Model 3 | via orchestrator, not direct uncontrolled mesh | structured handoff and independent review | common message envelope and explicit permissions | round-trip message; validate schema and trace |
| All services → Audit/Event Bus | append-only events | trace, error handling, review | event schema, retention, access control | each test run has start/result/error events |

**Important:** actual URLs, project IDs, base/table IDs, Modal function names, credentials and provider-specific model endpoints are not present in this spec. They must be supplied/configured securely; never place secrets in this file, Excel, prompts, or logs.

## 4. Shared message envelope

Every handoff should include:
- `schema_version`
- `task_id`, `correlation_id`, `parent_task_id`
- `sender_instance_id`, `recipient_instance_id`, `role`
- `operation` (extract | compare | validate | propose_relation | summarize | execute)
- `input_refs[]` (canonical file/card/record IDs; no invented references)
- `source_ids[]` and precise locators where available
- `claims[]` with `claim_type`, `evidence_ref`, `epistemic_status`
- `candidate_nodes[]`, `candidate_relations[]`
- `contradictions[]`, `unknowns[]`, `rejected_candidates[]`
- `permissions_scope`, `requested_action`
- `operational_state` (PASS | ABSTAIN | LOCK | FAIL)
- `created_at`, `model_version`, `run_id`

A model response is not a source of truth by itself. Model-to-model agreement is not proof. Preserve raw outputs separately and mark them as AI-generated evidence candidates.

## 5. Model responsibilities

- **Model 1 — Integration/architecture:** maintains overall topology, interface contracts, version boundaries and integration decisions.
- **Model 2 — Presentation/visualization:** diagrams, interfaces, readable views and visualization tests; it does not silently change canonical semantics.
- **Model 3 — Extraction/ontology:** extracts source-grounded nodes and relations, preserves locators, flags contradictions and unknowns; it must not invent missing catalogue entries.
- **Human authority / policy gate:** approves external actions, publication, deployment, sensitive access and unresolved semantic changes.
- **Orchestrator:** assigns tasks, enforces scopes, correlates results, records audit events and returns PASS / ABSTAIN / LOCK / FAIL.

These roles are proposed and can be reassigned explicitly; do not infer identity from a model vendor.

## 6. Workbook/graph contract

Expected artifacts:
- `XL_X.xlsx`, `XL_Y.xlsx`, `XL_Z.xlsx`: coordinate projections or dimensions, pending a decision whether X/Y/Z are independent attributes or alternative views.
- `XL_360.xlsx`: angular point catalogue; do not infer 360 distinct semantic entities from angular indexing alone.
- `XL_230.xlsx`: crystallographic space-group catalogue; keep its native source and identifiers.
- `XL_231.xlsx`: 231 pair/gate catalogue; if defined as unordered pairs of 22 distinct letters, `C(22,2)=231`.
- `XL_GRAPH.xlsx`: canonical node/relation/provenance registry and mapping tables.

Do not assume one-to-one mappings between 360, 230 and 231. Each mapping needs a `mapping_rule_id`, source, rationale, version and validation state. Empty mappings remain empty; placeholders must not be counted as verified data.

Minimum shared fields:
`schema_version, record_id, node_id, relation_id, source_id, source_locator, mapping_rule_id, epistemic_status, review_state, created_at, updated_at, run_id`.

Recommended epistemic labels:
`SOURCE_EXPLICIT, EXTRACTED, INFERRED, HYPOTHESIS, ANALOGY, ILLUSTRATIVE, AI_CANDIDATE, UNKNOWN, CONTRADICTED, REJECTED`.
Keep epistemic status separate from operational state.

## 7. Security and governance

1. Use least privilege per service; separate read-only and write identities.
2. Keep API keys/tokens in the platform's secret manager; never in repository files or workbook cells.
3. Require explicit approval for publication, deployment and consequential external writes.
4. Use idempotency keys for writes and record request/response hashes where appropriate.
5. Keep raw source, extracted representation, candidate interpretation and approved canonical record separate.
6. Record tool name, instance, timestamp, task/correlation IDs, result status and error details.
7. Support credential revocation, model replacement, rollback and per-instance memory scope.
8. If provenance is missing, return ABSTAIN; if a defined boundary is violated, return LOCK; integration failure is FAIL.

## 8. Implementation sequence

1. Confirm the exact Model 3 provider/runtime and its API or invocation mechanism.
2. Choose the canonical graph store and finalize the node/relation schema.
3. Register service endpoints and secrets outside the repository.
4. Implement the shared envelope and orchestrator adapters.
5. Connect GitHub read access, then controlled write path.
6. Connect Supabase and validate RLS; connect Airtable review queue.
7. Add Recall retrieval as a context source (read-only in this environment).
8. Add Modal only for explicitly defined compute workloads.
9. Generate/validate workbook artifacts from canonical records; do not hand-edit competing canonical copies.
10. Run a small end-to-end test with one source, one node, one candidate relation, one contradiction/unknown and one review decision.
11. Mark each integration VERIFIED only after recorded acceptance evidence.

## 9. Connection register (fill during setup)

| Service | Endpoint / resource | Auth method (no secret values) | Scope | Status | Evidence / test run |
|---|---|---|---|---|---|
| Model 3 | TBD | TBD | task-specific | NOT_CONFIGURED | |
| Orchestrator/Event Bus | TBD | TBD | publish/consume | NOT_CONFIGURED | |
| GitHub | Quadruple-Multilevel-projection-project/WANGA-LAB | GitHub App/token via secret manager | repo/path/branch-limited | REPO_FOUND; connection test pending | |
| Supabase | TBD | server-side secret + RLS | tables/functions required | NOT_CONFIGURED | |
| Airtable | TBD | scoped token | review base/table only | NOT_CONFIGURED | |
| Recall | connected connector | connector auth | read/search only | READ_ONLY_CAPABILITY | |
| Modal | TBD | configured secret/profile | named functions only | NOT_CONFIGURED | |
| Model 1 | TBD | provider-specific | orchestrator contract | NOT_CONFIGURED | |
| Model 2 | TBD | provider-specific | orchestrator contract | NOT_CONFIGURED | |

## 10. Definition of done

The construction is considered operational only when:
- each configured connection has a successful test and evidence reference;
- unauthorized access tests fail as expected;
- every model handoff uses the shared envelope;
- source provenance and unknowns survive a full round trip;
- the event log records the run;
- no service or model can self-approve a restricted action;
- the workbook exports reproduce the canonical graph and pass validation.

**Current status:** architecture blueprint prepared; only the WANGA-LAB repository was located in this action. No model endpoint, Supabase project, Airtable base, Modal function, or live inter-model channel has been verified.

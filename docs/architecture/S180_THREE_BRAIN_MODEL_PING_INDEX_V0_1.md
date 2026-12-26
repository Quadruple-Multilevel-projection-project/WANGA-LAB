# Semantic 180 — Three Second-Brain / Three-Model Coordination Index
**Version:** 0.1.0  
**Status:** SPECIFIED / NOT_IMPLEMENTED  
**Change context:** additive companion to WANGA-LAB PR #235  
**Canonical repository:** `Quadruple-Multilevel-projection-project/WANGA-LAB`  
**Target branch:** `feature/s180-hybrid-processor-clean-20261215`

## 1. Purpose and boundary

This index defines how the three existing model workers, their three role-filtered Second-Brain views, the shared WANGA-LAB repository, Recall retrieval, and a future event-driven Ping network are to be connected.

It is an index and coordination contract. It does not claim that three independent Recall accounts, three live model endpoints, a queue/event bus, or a GitHub adapter are already connected.

The architecture uses:
- one canonical, versioned source-and-graph record in GitHub;
- three model workers (Model 2, Model 3, Model 4);
- three model-specific Second-Brain views over the same canonical graph;
- one shared Recall retrieval connection as currently available;
- XT 800 for task dispatch and operational governance;
- Semantic 180 for source boundaries and FEK/REL;
- KRAKEN 180 for architecture coordination;
- a future authenticated event transport for PING/ACK/UPDATE_NOTICE.

A model-specific view is not an independent truth store. A projection may select, organize, or display canonical records; it may not create a new semantic fact by projection.

## 2. Coordination preflight

**Preflight classification:** `FUNCTIONAL_OVERLAP / SHARED_OUTPUT`  
**Existing shared work:** PR #235 — *Semantic 180: corrected hybrid binary/ternary processor baseline*.  
**Decision:** add this index to the existing PR #235 branch; do not create a parallel architecture branch or duplicate the existing runtime blueprint.  
**Registry search:** Secondbrain task search for WANGA returned no open matching task. The existing PR #235 and its architecture register are the material overlapping work.  
**Unresolved:** a complete live WANGA group/task registry was not available in this preflight, so this receipt does not claim a global all-group CLEAR_TO_EXECUTE.

This file supplements, and does not replace:
- `docs/architecture/S180_ARCHITECTURE_REGISTER_V0_1.md`
- `docs/architecture/S180_EXISTING_NETWORK_STAGING_AUDIT_V0_1.md`
- `docs/architecture/S180_RUNTIME_INTEGRATION_BLUEPRINT_V0_1.yaml`
- `docs/architecture/SEMANTIC180_HYBRID_BINARY_TERNARY_PROCESSOR_V0_1.yaml`

## 3. The three models and their Second-Brain views

The model identifiers and roles below are taken from the existing WANGA/XT 800 architecture register. Provider names, model versions, authenticated endpoints, and independent runtime identities remain unverified.

| Worker | Existing assigned work scope | Second-Brain view | View boundary |
|---|---|---|---|
| `MODEL_2` | Websites, interfaces, diagrams, demonstrations | `VIEW_MODEL_2` | Presentation and visual exploration of source-linked graph data; no semantic authority |
| `MODEL_3` | Source extraction, logical terms, medusot, ontology, drift analysis | `VIEW_MODEL_3` | Source passages, definitions, term boundaries, typed relations, conflicts and unknowns |
| `MODEL_4` | Schemas, engineering, research, tests and benchmarks | `VIEW_MODEL_4` | Data contracts, graph integrity, implementation state, test evidence and telemetry |

These are three peer processing workers with distinct task scopes. Their role labels do not assign X/Y/Z axes, cube corners, truth authority, or a hierarchy between models. In particular, `3 models = X/Y/Z` remains an unsupported mapping.

### Shared graph rule

All three views read the same versioned graph identifier:

`S180-CANONICAL-GRAPH`

Each view must retain the canonical `node_id`, `edge_id`, source reference, source span, version, evidence state, and transformation lineage. A local cache is disposable and reproducible from the canonical source. A view cannot silently overwrite a canonical record.

## 4. Recall and Second-Brain connection status

### Recall

The currently available Recall connector is read-only. The two accessible cards were read:
- [2. שש מישורי האחריות](https://app.recall.it/item/686dc2c9-a650-4e0b-b18e-b433e5800d61)
- [Magma X: המוח השלישי (The Operational Mind)](https://app.recall.it/item/d8c9000d-be66-4127-a7b6-4e47022c2048)

Recall supplies retrieval and source context. It is not a write target in this integration. A GitHub update does not imply that Recall cards were changed.

### Three views are not three verified Recall accounts

The three Second-Brain views in Section 3 are per-model projections over one shared canonical graph. The current evidence does not establish three separately authenticated Recall instances or three separate Recall write channels. Do not create fictional Recall IDs, duplicate cards, or report synchronization to three Recall accounts until each exact connection is authenticated and read back.

### Source and knowledge boundaries

- GitHub: canonical, versioned contracts, indexes, schemas, code, tests and reviewed change history.
- Recall: currently connected read-only retrieval.
- Notion: architecture narrative, decisions and handoffs; prior page creation was blocked by workspace quota.
- XT 800: operational routing and permissions; it is not semantic authority.
- Semantic 180: source boundary and semantic claim review; it is not the runtime message bus.

## 5. Runtime communication topology

The intended flow is:

`GitHub event → Ping Gateway → XT 800 → MODEL_2 / MODEL_3 / MODEL_4 → ACK → bounded work → worker report → Semantic 180 review → human approval → GitHub PR/read-back`

Direct peer-to-peer transport between the three model workers is not currently verified. Until an authenticated transport exists, coordination is mediated through XT 800 and versioned task/report artifacts. A Git commit or Pull Request is a synchronization record, not a live broadcast.

### GitHub is the shared record, not the message bus

GitHub stores:
- canonical index and source contracts;
- task and worker envelopes;
- append-only candidate reports;
- schema and test results;
- commits, pull requests and review decisions.

A queue, event bus, webhook adapter, or equivalent authenticated runtime transport is required to deliver live notifications. The provider and hosting choice remain open.

## 6. Ping network contract

**Implementation owner:** WANGA Skill Forge.  
**Plugin packaging/integration surface:** Plugin Creator.  
**Runtime status:** `NOT_CONFIGURED`.  
**Code status:** `NOT_IMPLEMENTED`.  
**No automatic main-branch merge or publish is authorized.**

Plugin Creator is the packaging/integration surface; it is not, by itself, proof of a deployed queue, event bus, authenticated worker adapter, or message delivery. WANGA Skill Forge owns the source-grounded agent configuration and implementation contract for this network. Runtime code must not be generated against invented endpoints or credentials.

### Event types

| Event | Meaning | Required response |
|---|---|---|
| `PING` | Check whether a registered worker endpoint is reachable and ready | `ACK` or explicit failure |
| `ACK` | Confirm receipt of a particular ping/event ID | Record worker ID, run ID, timestamp and observed version |
| `HEARTBEAT` | Report current worker health/capability state | Record status and last-seen time |
| `UPDATE_NOTICE` | Announce a relevant canonical commit, PR update or source-contract change | Worker fetches the exact referenced SHA |
| `FETCH_ACK` | Confirm that the worker fetched and read back the exact SHA | Record the fetched SHA and input digest |
| `WORKER_REPORT` | Return append-only findings or a bounded task result | Validate schema, provenance and task ID |
| `CONFLICT` | Report incompatible source readings, schemas or results | Preserve both results; route to review |
| `ABSTAIN` | Report missing source, permission, endpoint or required definition | Preserve the unknown; do not fabricate completion |

### Minimum event envelope

```json
{
  "schema_version": "wanga.ping-event/v0.1",
  "event_id": "uuid",
  "event_type": "PING|ACK|HEARTBEAT|UPDATE_NOTICE|FETCH_ACK|WORKER_REPORT|CONFLICT|ABSTAIN",
  "correlation_id": "uuid",
  "idempotency_key": "string",
  "task_id": "string",
  "sender_id": "XT_800|GITHUB_ADAPTER|MODEL_2|MODEL_3|MODEL_4",
  "target_id": "MODEL_2|MODEL_3|MODEL_4|XT_800",
  "repository": "Quadruple-Multilevel-projection-project/WANGA-LAB",
  "ref": "branch-or-tag",
  "commit_sha": "exact-commit-sha",
  "changed_paths": [],
  "source_refs": [],
  "issued_at": "RFC3339 timestamp",
  "expires_at": "RFC3339 timestamp",
  "required_ack": true,
  "status": "PENDING|ACKNOWLEDGED|FETCHED|COMPLETED|ABSTAINED|FAILED"
}
```

Values above are schema fields and enumerations, not real endpoints, credentials, commit IDs, or current runtime records.

### Event trigger policy

Send `UPDATE_NOTICE` when:
1. a canonical source contract or index changes;
2. a reviewed PR changes files assigned to a worker;
3. a task envelope is created or materially revised;
4. a blocking conflict or source-boundary correction affects a worker's assigned scope.

Route only to workers affected by the changed paths and declared dependencies. Send to all three only for a shared-core change. Do not spam all workers for an unrelated edit.

`HEARTBEAT_INTERVAL` remains unset until operational requirements, endpoint capacity and rate limits are approved. Event-driven notifications are the default; no arbitrary recurring schedule is inferred.

### Delivery and failure rules

- Authenticate each worker adapter independently; use least-privilege scopes.
- Never place tokens, API keys, private URLs or credentials in GitHub documents, prompts, events or logs.
- Require an idempotency key and correlation ID for every delivery.
- Retry only within a bounded policy; then move the event to a dead-letter queue and mark it `FAILED`.
- A missing ACK is `NO_ACK / NOT_CONNECTED`, not success.
- An ACK proves receipt only. A separate `FETCH_ACK` proves that the exact commit was fetched.
- A worker report is not accepted until task scope, input digest, schema, source spans and output digest validate.
- Conflicting reports are preserved; no majority vote or silent merge.
- No worker may approve its own semantic result or authorize its own Git merge.
- Writes go to task-scoped feature branches/PRs. Human approval remains required for merge, deployment and external consequential actions.

## 7. Responsibilities and permissions

| Component | Read | Write | Must not do |
|---|---|---|---|
| Model 2 | Assigned source/graph slices | Candidate diagrams/UI artifacts on feature branch | Redefine source semantics |
| Model 3 | Primary sources, terms, current graph | Source-linked extraction candidates and drift reports | Fill missing terms or promote interpretations to semantics |
| Model 4 | Contracts, schemas, code, tests | Schema/code/test changes on feature branch | Self-approve, change source meaning, or mark untested runtime as verified |
| XT 800 | Task envelopes, ACKs, permissions and audit | Dispatch records and operational audit | Change FEK or decide semantic truth |
| Semantic 180 | Source, claim, boundary, REL and conflicts | Reviewed semantic decisions under approved change control | Invent source data or replace human approval |
| KRAKEN 180 | Architecture/index/PR state | Architecture proposals and coordination records | Claim a worker has run without execution evidence |
| Human authority | Full evidence and change proposal | Approve merge, deployment and sensitive actions | Delegate final approval to a worker model |

The 28 THINKING MACHINES and 32 ROOTS namespaces remain separate. Cross-namespace work requires an explicit, versioned relay; this index does not merge them.

## 8. Claim, evidence and operational states

Keep these fields separate:

- `claim_status`: `SEMANTICS` / `INTERPRETATION` / `FALSEHOOD`.
- `evidence_status`: `VERIFIED` / `PARTIAL` / `MISSING` / `UNKNOWN`.
- `operational_status`: `PASS` / `ABSTAIN` / `LOCK` / `FAIL`.

No state is inferred from another. Unknown remains unknown; no missing coordinate, source, worker endpoint or Recall instance is filled by model inference. A hash establishes byte integrity, not semantic truth.

## 9. Acceptance tests before calling the network connected

1. Each of Model 2, Model 3 and Model 4 has an authenticated endpoint and explicit least-privilege permissions.
2. A PING is delivered to each endpoint and each returns an ACK with the same `event_id`.
3. Each worker fetches the same approved commit SHA and returns a matching `FETCH_ACK`.
4. A controlled UPDATE_NOTICE reaches only the workers whose declared paths/dependencies changed.
5. Duplicate delivery is idempotent; retry exhaustion is visible in a dead-letter queue.
6. A worker report is stored append-only and can be replayed from its task envelope and source manifest.
7. A failed worker or missing ACK does not block the remaining workers silently and is visible to XT 800.
8. No model can merge to main or bypass human approval.
9. A read-back confirms the exact committed file and SHA.
10. Recall remains read-only unless a separately authorized write-capable integration is established.

Only after all required end-to-end tests pass may the corresponding component status move from `SPECIFIED` to `IMPLEMENTED`, `EXECUTED`, or `INDEPENDENTLY_VERIFIED`.

## 10. Current observed status

| Component | Observed state | Status |
|---|---|---|
| WANGA-LAB / PR #235 | Open draft; existing hybrid baseline and runtime blueprint | EXISTING / NOT_MERGED |
| Model 2/3/4 dispatch paths | Recorded in XT 800 orchestration | EXISTING_GRAPH / RUNTIME_NOT_TESTED |
| Model 2/3/4 MCP servers | Empty in the inspected orchestration | NOT_CONFIGURED |
| GitHub access from those agents | Not configured or verified | NOT_CONFIGURED |
| Recall | One connected read-only retrieval source; two cards read | CONNECTED_READ_ONLY |
| Three Second-Brain views | Specified in the existing runtime blueprint | SPECIFIED_NOT_IMPLEMENTED |
| Three independent Recall accounts | No evidence found | UNKNOWN / NOT_VERIFIED |
| Queue/event bus | Required but provider open | NOT_CONFIGURED |
| Plugin Creator Ping plugin | No matching deployed ping integration verified | NOT_CREATED_OR_NOT_VERIFIED |
| Ping/ACK/Heartbeat end-to-end | No delivery receipt exists | NOT_EXECUTED |
| Automatic GitHub broadcast | Not provided by Git | NOT_SUPPORTED_WITHOUT_ADAPTER |

## 11. Immediate implementation sequence

1. **WANGA Skill Forge:** finalize the Ping worker manifest, event schema, retry/idempotency rules, permission matrix, observability fields and acceptance tests.
2. **Plugin Creator:** package the approved code and tools against a selected authenticated transport/host. Do not invent or hardcode endpoint URLs or secrets.
3. **XT 800:** register the three existing worker identities and dispatch bounded task envelopes.
4. **Model 2/3/4:** prove individual PING/ACK and exact-commit FETCH_ACK.
5. **GitHub adapter:** grant scoped branch/PR access only after individual worker identity and authorization are verified.
6. **Independent audit:** replay the events, inspect receipts and confirm no source or authority boundary was crossed.

No step is complete merely because it appears in this index.

## 12. Shared index topology

The three-model views use the same master repository/index architecture. See [S180 Five-Space Repository & Index Expansion](S180_FIVE_SPACE_REPOSITORY_EXPANSION_INDEX_V0_1.md) and the generated staging configs in `generated/s180-index-configs/`. Model 2/3/4 remain worker roles; L/Q/S/M are domain index spaces, not model identities.

## 13. Source references

- [PR #235 — Semantic 180 hybrid processor baseline](https://github.com/Quadruple-Multilevel-projection-project/WANGA-LAB/pull/235)
- [Hybrid Architecture Register](S180_ARCHITECTURE_REGISTER_V0_1.md)
- [Existing Network Staging Audit](S180_EXISTING_NETWORK_STAGING_AUDIT_V0_1.md)
- [Runtime Integration Blueprint](S180_RUNTIME_INTEGRATION_BLUEPRINT_V0_1.yaml)
- [Semantic 180 correction audit](SEMANTIC180_HYBRID_PROCESSOR_CORRECTION_AUDIT_V0_1.md)
- [Recall card: 2. שש מישורי האחריות](https://app.recall.it/item/686dc2c9-a650-4e0b-b18e-b433e5800d61)
- [Recall card: Magma X: המוח השלישי](https://app.recall.it/item/d8c9000d-be66-4127-a7b6-4e47022c2048)
- [WANGA / AI231 — coordination, evidence and verification gates](https://app.notion.com/p/41d49ee8e17d8140b6ffe9884d61589c)

---
**Coordination receipt:** `S180-TRINARY-INDEX-PING-001`  
**Classification:** `FUNCTIONAL_OVERLAP / SHARED_OUTPUT`  
**Handoff target:** `WANGA-LAB PR #235`  
**Execution state:** `INDEX_TO_BE_COMMITTED; PING_RUNTIME_NOT_IMPLEMENTED`

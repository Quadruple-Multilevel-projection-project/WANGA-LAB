# 06 — OPEN_ISSUES_AND_BLOCKERS
**Version:** v0.1 | **Status:** DRAFT

## P0 — required before end-to-end POC
1. **Runtime environment:** choose and provision a supported runtime for Google ADK and Playwright; versions and deployment target are not yet fixed.
2. **Browser credentials and quotas:** verify access, concurrency limits, session duration, regional availability, and actual pricing for the selected browser approach.
3. **Raw evidence storage:** select an immutable object store and retention policy; no store is configured in this branch.
4. **Task state:** choose durable queue/state backend with idempotency keys, leases, retry ceilings, timeout, cancellation, and recovery semantics.
5. **Extraction integration:** Firecrawl account/API availability and limits are unverified.
6. **Independent verifier:** implement and test schema, hash, reference, and locator validation.
7. **Write isolation:** ensure runtime credentials have no canonical database write permissions.

## P1 — required before controlled scale-up
- Site policy, robots directives, rate limits, and legal/access review per source.
- Observability: structured logs, trace IDs, metrics, alerting, and redaction.
- Secret management and credential rotation.
- Dead-letter queue and operator replay procedure.
- Deduplication and canonical URL policy.
- Human review UI and auditable approval identity.
- Backup, retention, deletion, and data residency policy.
- Cost attribution per task and per source.

## Unresolved architecture decisions
| Decision | Current position |
|---|---|
| Orchestrator | Google ADK selected as candidate; not deployed |
| Browser execution | Playwright selected as candidate; not launched |
| Extractor | Firecrawl selected as candidate; not connected |
| Structure mapping | Deterministic Python module proposed |
| Verifier | Separate deterministic Python module proposed |
| Durable queue | UNRESOLVED |
| Raw object storage | UNRESOLVED |
| Evidence/metadata database | UNRESOLVED |
| Human approval mechanism | Required; implementation UNRESOLVED |
| Deployment target | UNRESOLVED |

## Explicit prohibitions
- No agent collection output writes directly to canonical records.
- No merge to main from this work branch.
- No scale-out or extra integrations in v0.1 without a new approved change.
- No invented performance, reliability, capacity, or cost metrics.

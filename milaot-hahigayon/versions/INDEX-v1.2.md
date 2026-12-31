# MILOT-HAHIGAYON — Versioned Index & Orchestration Contract v1.2

**Status:** DRAFT / REVIEW REQUIRED  
**Created:** 2027-01-01  
**Base:** existing `milaot-hahigayon/INDEX.md`, `ORCHESTRATOR.md`, and `docs/LOGIC_FACTORY/MASTER_MAP_INTEGRATION_CONTRACT.md`  
**Change policy:** append-only; this file does not replace canonical sources, term records, gate records, maps, or prior versions.

## 1. Governing distinction: Logic and Analytics

- **Logic is the static system being operated**: the organized structure of terms, distinctions, gates, relations, boundaries, and inference rules.
- **Analytics is the operator**: the process/agent that selects, traverses, tests, compares, and reports over that static system.
- The operator must not silently redefine the system it operates. Any proposed change to a logical distinction or relation is emitted as a separately reviewable change proposal with source evidence.
- The 175 term records and 14 gate records remain the existing indexed corpus. Their presence in the index does not, by itself, prove source verification or relation verification.

## 2. Canonical registry and preservation

The following existing structures remain authoritative within their stated scope:

| Structure | Existing location / identity | Treatment |
|---|---|---|
| 175-term index | `milaot-hahigayon/INDEX.md` | Preserve; this v1.2 file is a versioned companion |
| Term records | `milaot-hahigayon/terms/001.md` … `175.md` | Preserve IDs and individual records |
| Orchestrator | `milaot-hahigayon/ORCHESTRATOR.md` | Preserve retrieval/status rules |
| Sentence extraction index | `milaot-hahigayon/sentences/INDEX.md` | Preserve extraction state |
| Map integration contract | `docs/LOGIC_FACTORY/MASTER_MAP_INTEGRATION_CONTRACT.md` | Preserve; this file does not supersede it |
| Map registry | `docs/LOGIC_FACTORY/map_registry.v1.json` | Preserve identifiers and unresolved destinations |

No existing file is replaced by this change. No duplicate term or gate records are created.

## 3. Structural counts and boundaries

- Indexed corpus: **175 term records** across **14 gates**, using the ranges in the canonical index.
- Existing sentence extraction status: gates **ט׳–י״ד** are marked EXTRACTED; gates **א׳–ח׳** remain incomplete in the current extraction index.
- The 14-gate registry must not be conflated with the separate 13-diagram family, chapter maps, or the separate 231-gate / Qualia architecture.
- A chapter-to-gate correspondence is not inferred from matching numbers; it requires explicit source-backed evidence.
- Existing Language Logic map `MtqMb-QuaKwyNmrB` is a navigation/work scaffold, not proof that all semantic relations have been verified.

## 4. Epistemic status vocabulary

Use the existing distinctions without promotion by implication:

1. **INDEXED** — an item has a registry entry.
2. **SOURCE-CHECKED** — its wording and location have been checked against the relevant source artifact.
3. **RELATION-CHECKED** — a specific relation has been checked against evidence.
4. **VERIFIED** — sufficient source evidence supports the exact claim being made.
5. **HYPOTHESIS** — a proposed interpretation or relation not yet established by source evidence.
6. **UNRESOLVED / UNKNOWN** — evidence is missing, ambiguous, inaccessible, or contradictory.

A successful render, an index entry, a repeated label, or a prior assistant statement does not upgrade a status.

## 5. Audit ledger — unresolved claims retained as unresolved

| Item | Current assessment | Required evidence before promotion |
|---|---|---|
| D-05 / Gate ח׳ source gap | **UNRESOLVED** | A source edition or witness that covers Gate ח׳; the Arabic Efros 1938 witness known to cover א׳–ז׳ cannot settle ח׳ |
| `96 VERIFIED / 78 UNVERIFIED / 1 DISCREPANCY` | **NOT RE-VERIFIED** | Recount from the individual records and source-check evidence; sample records previously inspected were INDEXED, not source-verified |
| `4,900 edges` | **UNVERIFIED** | Reproducible graph export, stable edge IDs, source/evidence references, and deduplicated count |
| `21 sources` | **RECONCILIATION REQUIRED** | Source registry with artifact identity, edition, language, scope, availability, and verification state |
| Gates א׳–ח׳ extraction | **INCOMPLETE** | Source-backed extraction records and readback validation |
| 13 diagrams / chapter maps | **SEPARATE FAMILIES** | Explicit mapping evidence before cross-linking |
| E1–E7 and A0–A4 | **SPECIFICATION REFERENCES ONLY** | Canonical definitions, input/output contracts, and test cases before executable status is claimed |

These statuses intentionally preserve UNKNOWN. This table is an audit snapshot, not a claim that the underlying gaps have been resolved.

## 6. Orchestration model

The existing routing contract supports three distinct execution configurations. They remain separately versioned and their outputs must not be silently merged:

### A. SERIAL / RETURN
Immutable source snapshot → gate routing → term retrieval → relation checks → validation → readout. Each stage consumes the prior stage's immutable result.

### B. PARALLEL 14-GATE
Dispatch independent gate-scoped workers against the same immutable source snapshot. Each returns terms, relations, evidence, and unresolved items. The aggregator reconciles collisions without overwriting source records.

### C. COMPARISON
Compare serial and parallel outputs against the same snapshot. Report omissions, contradictions, drift, and unsupported edges. Comparison does not silently select a winner.

### Required control roles
- OR-01 — top-level router; routes requests and does not author source facts.
- SRC-01 — source locator and exact-text checker.
- TERM-175 — term identity and record retrieval.
- GATE-01 … GATE-14 — gate-scoped analysis.
- SER-01 — serial executor.
- PAR-01 … PAR-14 — parallel gate workers.
- CMP-01 — comparison and reconciliation.
- DRIFT-01 — change and semantic-drift detection.
- VAL-01 — evidence and status-transition validation.
- DELTA-01 — affected-map/dependency closure.

These are role specifications, not claims that deployed autonomous agents or live MCP services exist. The PASSIG Neural Orchestrator v0.2.0 is treated as a coordination/governance specification unless a live service endpoint and successful runtime test are independently evidenced.

## 7. PASSIG boundary

The Logic × PASSIG bridge may expose source-bound logical structures and status-aware retrieval to PASSIG. It must not:
- infer user psychology or profile the user;
- invent user intent or substitute an inferred intent for the explicit question;
- convert hypotheses into facts;
- alter source records or gate definitions during a prediction run;
- report a model, agent, workflow, or service as deployed/tested without a corresponding execution artifact.

The bridge returns source-bound structures, evidence references, and UNKNOWN states. PASSIG remains responsible for its own forecasting processes; this document does not redefine the PASSIG engine.

## 8. Map and graph integrity

Every relation edge requires:
- stable edge ID;
- source and target node IDs;
- relation type and direction;
- evidence reference and source location;
- relation status (PROPOSED / SOURCE-BACKED / VERIFIED / REJECTED);
- change event and version provenance.

A shared label or diagram proximity is not evidence. Candidate edges remain candidates. Graph counts must be reproducible from a committed export or deterministic build, with source-backed and candidate edges reported separately.

## 9. Change protocol

1. Capture the base commit and immutable source/index snapshot.
2. Add new versioned artifacts; do not rewrite canonical source records in this change.
3. Preserve original IDs, gate ranges, source distinctions, and unresolved states.
4. Validate links, ranges, duplicate IDs, and status vocabulary.
5. Compare the new index against the existing canonical index and map contract.
6. Publish as a **Draft PR only**.
7. Do not merge, deploy, alter orchestration membership/topology, or change GitHub Actions pins under this PR without separate approval.
8. After any Second Brain write, read the exact document back and verify the saved version before reporting success.

## 10. Review checklist

- [ ] 175 term IDs and 14 gate ranges match the canonical index.
- [ ] No term/gate records were duplicated or overwritten.
- [ ] Gates ט׳–י״ד extraction status retained; א׳–ח׳ remain incomplete.
- [ ] D-05 remains unresolved pending a source that covers Gate ח׳.
- [ ] No unverified counts (96/78/1, 4,900 edges, 21 sources) promoted to fact.
- [ ] No chapter/gate or diagram/gate equivalence inferred from numbering.
- [ ] No claim of live PASSIG orchestration deployment without runtime evidence.
- [ ] Draft PR only; no merge or deployment.

## 11. Provenance

This v1.2 companion is derived from the user-approved `MILOT-HAHIGAYON-MASTER.md v1.2` handoff and the repository artifacts listed above. It is a coordination/indexing artifact, not a primary edition or independent verification of Rambam's text. Claims not supported by the current source registry remain explicitly unresolved.

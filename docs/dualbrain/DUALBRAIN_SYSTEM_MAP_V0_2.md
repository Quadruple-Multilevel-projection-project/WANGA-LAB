# DualBrain / Semantic 180 — Unified System Map v0.2
Snapshot: 2026-12-29  
Status: SOURCE-MAPPED / CONFIGURATION-STAGED / REMOTE-MUSE-WRITE-ACCESS-LOCKED

> This is a source-audited configuration plan, not a claim of live sync. The two Muse graphs are user-generated share artefacts. Graph links do not prove runtime connectivity.

## 1. System layers

| Plane | Owner | Responsibility | Status |
|---|---|---|---|
| Human authority | User / Architect / Bat Ayin review | Scope, approvals, final merge | Required; no autonomous approval |
| Semantic control | Semantic 180 Cognitive Core / WANGA Truth Contract | Meaning, distinctions, source fidelity, UNKNOWN and evidence | Specifications and bounded prototypes; full runtime not verified |
| Orchestration | PASSIG / Reflexive 18-Method / Neural Brain Orchestrator | Route bounded work across methods, tools and model adapters | PASSIG Four-Service MCP v0.2 documented as ADAPTER_SCAFFOLD_ONLY |
| Execution/compute | Approved MCP adapters; KRAKEN as distinct compute fabric | Execute bounded approved tasks and isolate failures | KRAKEN specification; physical/QPU counts not verified |
| Memory/source stores | Secondbrain, Notion, GitHub, Drive/Sheets, Obsidian, Muse, BrainStorm | Source records, project decisions, code, evidence and graph work | Multiple stores readable; no automatic cross-store sync proven |

Semantic 180/WANGA is the semantic authority; PASSIG is the orchestrator; KRAKEN is an execution/compute fabric; Secondbrain/Notion/GitHub/Drive are separate stores. Do not collapse them into one brain.

## 2. Source graphs

### Institute Graph Browser — core-brain
Source: https://muse.ai/s/dpdpn-grp-hmkvn-ls78xoxosxqmwxx/KwtFJeLeCOLCqcal21x97f1SHr-ct4mS6zUDkI8NMmw

Observed rendered snapshot: graph גרף האינדקס של המכון, 65 nodes, 68 edges. Root is המכון לממשל עולמי נוירוני. Three arenas: economic (ashmedai), technological (sandbag), scope (trooper231). PASSIG/Bat Ayin is described as the experiment engine. The graph includes a shared-drive hub, Google Sheets/Slides, GitHub AAL-231, GitHub Enterprise a-1project01-index, Obsidian Project 14.9, Notion Diagram Intelligence Hub, BrainStorm, Wix and Secondbrain doc 1611. A direct root edge points to hub-secondbrain / PASSIG Obsidian Bridge (doc 1611).

The page exposes node-edit controls but the current share session is anonymous/viewer; account-level edit/publish permission was not established. Treat as read-only for this integration.

### Shared Muse graph — merged-config
Source: https://muse.ai/s/mvkh-mshvtp-lshnykm-xdxi7ajv2xx6lxp/aqel8Un4y2yIkWyi1rZcLja0pomrykluG0xkhIaXmyQ

Observed/source-stated snapshot: 42 nodes, 86 gates, 31 ABSTAIN. It includes core-brain, meira-brain-sim (Meira simulation), second-model (a distinct model/brain node), and proposed center merged-config. The documented exchange with second-model is human-mediated JSON handoff through Eran, not a verified direct API connection. UI indicates 18 fields per node; an 18/18 display is not an independent validator receipt.

Do not merge second-model and meira-brain-sim by name or assumption.

### BrainStorm map
Source: https://app.brainstorm-map.com/shared/85802dc1f1bfmy4n53cr

Read-only map has five clusters / 68 topics: PASSIG Project Plan (41), Document Relation (11), Video & Event Context (10), Knowledge Graph Foundations (3), Visual Overlay Graphics (3). Its work order is Phase 0 experiment basis → Phase 1 schema → Phases 2–3 prototype and tests → Phase 4 intake environment.

## 3. Integration diagram

~~~mermaid
flowchart TB
  HUMAN[Human Architect / Bat Ayin Review]
  subgraph SRC[Source graphs and repositories]
    INST[Institute Muse graph<br/>core-brain<br/>65 nodes / 68 edges]
    SHARED[Shared Muse graph<br/>42 nodes / 86 gates<br/>31 ABSTAIN]
    MEIRA[Meira simulation<br/>meira-brain-sim]
    MODEL2[Distinct second-model<br/>manual JSON handoff]
    BRAINSTORM[BrainStorm<br/>5 clusters / 68 topics]
    DRIVE[Drive + FILES_INDEX.xlsx<br/>31 catalogue rows]
  end
  subgraph SEM[Semantic and evidence control]
    FIRE[FIRE-SEAL quarantine]
    RITTAL[RITTAL evidence / falsification gates]
    WANGA[WANGA semantic truth contract]
    S180[Semantic 180 Cognitive Core]
  end
  subgraph ORCH[Orchestration]
    PASSIG[PASSIG / Reflexive 18-method router]
    NB[Neural Brain Orchestrator<br/>scaffold only]
  end
  subgraph STORES[Memory / code]
    SB[Secondbrain]
    NOTION[Notion]
    GH[GitHub WANGA-LAB]
    OBS[Obsidian Project 14.9]
  end
  subgraph EXEC[Approved execution boundary]
    GW[Single sandbox gateway<br/>not verified]
    KRAKEN[KRAKEN compute fabric<br/>not hardware-verified]
  end
  HUMAN --> SEM
  INST -->|read-only capture| FIRE
  SHARED -->|read-only capture| FIRE
  MEIRA -.->|graph-level relation| SHARED
  SHARED -.->|proposed center| INST
  MODEL2 -->|manual JSON| HUMAN
  BRAINSTORM --> SB
  DRIVE --> FIRE
  SB --> WANGA
  NOTION --> WANGA
  GH --> WANGA
  FIRE --> RITTAL --> WANGA --> S180
  S180 --> PASSIG --> NB
  PASSIG --> GW
  GW --> KRAKEN
  PASSIG --> SB
  PASSIG --> NOTION
  PASSIG --> GH
  HUMAN -->|approve exact hash| GW
~~~

Dashed lines are graph-level/proposed relationships, not live network traffic.

## 4. Canonical ownership

| System | Canonical responsibility | Not a substitute for |
|---|---|---|
| Muse Institute graph | Institute domain graph, arenas and work-centre links | Runtime integration proof |
| Shared Muse graph | DualBrain topology and proposed merged-config | Completed synchronization |
| Secondbrain | Operational memory, Atlas, tasks, project journal, doc 1611 | Git code source control or Muse transport |
| Notion | Specifications, decisions, research | Canonical executable code |
| WANGA-LAB GitHub | Canonical code, contracts, schemas, diagrams and tests | Proof that every described service is deployed |
| Drive/Sheets | Shared assets and file inventory | Read access to every binary listed |
| BrainStorm | Project plan and workstream clustering | Runtime execution system |
| Obsidian | Named routing/working-note target in PASSIG spec | Active adapter until a sync test passes |
| KRAKEN | Compute/execution fabric | Semantic authority or verified QPU machine |

## 5. 18-field alias map

Source labels shown/described by the Muse graph and canonical bridge keys:

| Source label | Canonical key | Open issue |
|---|---|---|
| id | id | type unknown |
| name | name | type unknown |
| layer | layer | type unknown |
| topic12 | topic | 12-category vocabulary missing |
| source | source | type unknown |
| status | status | preserve original enum |
| access | access | type unknown |
| address | address_path | alias mapped; type unknown |
| role | role_in_brain | alias mapped; type unknown |
| input | input | type unknown |
| output | output | type unknown |
| gate | gate | separate from epistemic status |
| weight | pre_differentiation_weight | type/range unknown |
| metadata | metadata | append-only |
| drift | drift | type unknown |
| place | place_generation | alias mapped; type unknown |
| cell | cell_part | alias mapped; type unknown |
| next | next_step | alias mapped; type unknown |

No field is fabricated. Until the authoritative topic-12 vocabulary and weight type/range are supplied, only key presence and provenance can be checked—not full semantic/type validation.

## 6. State and governance

Epistemic status: SOURCE_VERIFIED, SOURCE_STATED, OBSERVED, EXTRACTED, INTERPRETATION, STRUCTURAL_HYPOTHESIS, PROPOSAL, DISPUTED, UNKNOWN.

Operational gate: LOCK, ABSTAIN, FAIL, HUMAN_REVIEW, PASS.

- Immutable raw source + separate normalized copy.
- Preserve duplicate MD5s as links; do not delete/merge them automatically.
- Conflicts remain as parallel claims / Dispute Vector; no forced averaging.
- Unknowns remain UNKNOWN. ABSTAIN is a valid outcome.
- No auto-merge, auto-publish, Muse write or deployment from a diagram/model output.
- Human approval must name the exact destination and packet hash.

## 7. Phase plan / first vertical slice

0. Freeze source URLs, IDs, graph snapshot counts, FILES_INDEX rows and access limits.
1. Export actual nodes/edges; confirm authoritative field types, topic vocabulary and weight range; publish JSON Schema and alias map.
2. Build read-only ingestion for Muse, Secondbrain, Notion, Drive/Sheets and GitHub; hash raw payloads; store raw and normalized data separately.
3. Validate schema, provenance, relation direction, duplicates, temporal integrity, injection, contradictions and abstention; use FIRE-SEAL and RITTAL/WANGA gates.
4. Pilot exactly one source node + one edge: stage envelope → validate → human review → controlled test write → read back → compare hash and source pointer.
5. Live Muse bridge only after authenticated owner/editor permission, supported API/adapter endpoint, gateway code, host boundary, auth scopes and receipt exist.

Acceptance: source snapshot, stable IDs, 18/18 field and type validation, provenance for every field, no unauthorized source mutation, exact read-back receipt, preserved conflicts/UNKNOWNs and rollback/replay test.

## 8. Current blockers

1. Muse owner/editor access not confirmed; current shares render as anonymous viewer.
2. brain_gateway.py, gateway/inbox/, gateway/outbox/ were named but not supplied/verified.
3. No actual Muse API/MCP endpoint, transport or auth scopes surfaced.
4. No source-exported handshake JSON or validator receipt; topic12 and weight remain unknown.
5. GitHub Enterprise a-1project01-index remains inaccessible to the connected GitHub account. WANGA-LAB is accessible.
6. Notion AI231/KRAKEN and Diagram Intelligence Hub links were marked deleted; use a new private draft.
7. Earlier chat uploads have expired; the Drive file inventory remains, but underlying binary contents require re-upload or accessible Drive permissions.

## 9. Source pointers

- Institute Muse graph: above.
- Shared Muse graph: above.
- BrainStorm: above.
- Drive folder visible in Institute graph: https://drive.google.com/drive/folders/1eEx-3IFKY4TIwR_W6jYZeCATHxQ2X5Sa
- FILES_INDEX.xlsx: 31 rows; duplicate MD5 candidates include PASSIG/Bat Ayin PDFs, PARAMETERS.md and a JPG. No files were deleted.
- Secondbrain docs: 1611, 1379, 1238, 1230, 1376, 1290, 1051, 1048, 1033.
- WANGA-LAB: https://github.com/Quadruple-Multilevel-projection-project/WANGA-LAB
- GitHub Enterprise index: https://github.com/enterprises/a-1project01-index (ACCESS_BLOCKED/UNKNOWN).

## 10. Decision log

- Keep one architecture: Semantic 180/WANGA = semantic control; PASSIG = orchestration; KRAKEN = compute/execution; DualBrain Coordinator = graph/source bridge.
- No write through anonymous Muse viewer.
- GitHub changes go through feature branch + Draft PR; no main writes or automatic merge.
- Secondbrain is operational memory; Notion stores specs/decisions; no automatic per-turn Secondbrain ping assumed.
- Configuration is staged; live remote bridge remains NOT_CONNECTED/UNKNOWN pending permissions, gateway and handshake evidence.

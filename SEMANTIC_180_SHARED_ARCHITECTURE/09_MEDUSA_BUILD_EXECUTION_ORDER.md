# 09 — MEDUSA BUILD EXECUTION ORDER
**To:** Model 2 (implementation owner)  
**From:** Model 1 (architecture owner)  
**Priority:** P0 — implement now  
**Version:** 0.1 provisional pseudo-prototype  
**Target branch:** `model2/semantic-180-architecture-v0.1`  
**Status:** EXECUTION INSTRUCTION / DRAFT / NON-CANONICAL

## 1. Directive
Proceed from planning to implementation. Build the first runnable, inspectable and replayable pseudo-prototype of the 14-medusa constellation using the existing 175-term corpus and the exact 14 gate ranges. Do not wait for semantic completion of all source material.

This is a graph-based neural-style prototype. It is not a trained neural network and must not be represented as one. Its purpose is to demonstrate the architecture: 14 distinct graph structures, shared term identities, typed relations, ports, provenance, validation, interaction and deterministic replay.

## 2. Immutable source baseline
Read these exact files before coding:
- `milaot-hahigayon/INDEX.md` — authoritative gate-to-term allocation.
- `milaot-hahigayon/terms/001.md` … `175.md` — individual term records. Read actual records; do not generate wording from the index.
- `milaot-hahigayon/sentences/INDEX.md` — extraction status.
- `milaot-hahigayon/ORCHESTRATOR.md` — retrieval/evidence protocol.
- `docs/LOGIC_FACTORY/MASTER_MAP_INTEGRATION_CONTRACT.md` — node/edge and validation contract.
- `docs/LOGIC_FACTORY/RECONSTRUCTION_LEDGER_2026-11-18.md` — map-family and source-boundary rules.

Exact gate ranges:
| Gate | Term IDs | Count |
|---|---|---:|
| א | 001–004 | 4 |
| ב | 005–018 | 14 |
| ג | 019–023 | 5 |
| ד | 024–036 | 13 |
| ה | 037–040 | 4 |
| ו | 041–051 | 11 |
| ז | 052–063 | 12 |
| ח | 064–079 | 16 |
| ט | 080–089 | 10 |
| י | 090–107 | 18 |
| יא | 108–123 | 16 |
| יב | 124–132 | 9 |
| יג | 133–149 | 17 |
| יד | 150–175 | 26 |
| **Total** | **001–175** | **175** |

The 175 terms are one shared corpus allocated by the index. Do not duplicate them as 175 independently owned terms in every medusa. Each medusa holds references to its indexed term nodes. A full 14×175 matrix, if useful for display, is a matrix of reference slots—not proof of 2,450 semantic memberships.

## 3. What one medusa is
Implement each medusa as a distinct, versioned graph object with:
- a stable `medusa_id` (MEDUSA-01 … MEDUSA-14);
- one `gate_id` and source term range;
- a graph root / gate node;
- references to its assigned TERM nodes;
- typed input and output ports;
- typed edges with provenance and status;
- source and extraction status;
- validation status, version and build commit.

A medusa is not merely a document/card. It must be queryable and renderable as a graph. It must have a unique identity, nodes, edges, input/output port definitions and an inspectable state. The 14 medusot are separate graph instances that can be loaded into one constellation viewer.

### 3.1 Node types
Use stable IDs and preserve source identity:
- `GATE-A` … `GATE-N` (or a documented Hebrew gate-ID mapping);
- `TERM-001` … `TERM-175`;
- `PORT-IN-MEDUSA-XX`, `PORT-OUT-MEDUSA-XX`;
- optional `CONSTELLATION-ROOT` as a technical container only.

Each term node must include:
- `term_id`, `node_id`, `source_ref` (exact term file path);
- exact source wording/title copied from that term file;
- `gate_id` from the index;
- `epistemic_status` and `extraction_status`;
- `version` and `content_hash` where available.

Do not infer term definitions, synonyms, chapter links or semantic relationships from the term title alone.

### 3.2 Edges
At first build, create only the index-backed membership relation:
`GATE-X --HAS_INDEXED_TERM--> TERM-NNN`.

Every edge must carry:
- `edge_id`, `from_node`, `relation_type`, `to_node`;
- `evidence_ref` and exact `evidence_locator`;
- `relation_status`;
- `weight: null` unless supported by a cited source or approved measured experiment;
- `created_by`, `version`, `change_event_id`.

Allowed statuses: `SOURCE_BACKED`, `PROPOSED`, `UNRESOLVED`, `REJECTED`. Membership can be SOURCE_BACKED only to the extent the index explicitly assigns the term to that gate. Do not mark semantic edges SOURCE_BACKED based on co-occurrence, similar labels, generated embeddings or visual proximity.

### 3.3 Neural-style relation layer
Provide a separate candidate-edge layer for later experimentation:
- `candidate_id`, `from_node`, `relation_type`, `to_node`;
- `hypothesis` (clearly marked as proposal);
- `evidence_ref: null` until sourced;
- `relation_status: PROPOSED` or `UNRESOLVED`;
- `weight: null`.

Candidate edges must be visually and programmatically distinct from source-backed membership edges. Do not randomly initialize weights and do not claim that a graph edge is a learned synaptic weight. If a later controlled experiment assigns numeric scores, record the method, dataset, run ID, scale and result separately; scores remain experimental, not semantic truth.

## 4. Input and output ports
Give each medusa an explicit interface, initially local and read-only.

Input port contract (minimum):
- `request_id`
- `query` or `term_ids[]`
- `source_snapshot_id`
- `requested_operation` (LOOKUP | TRACE_SOURCE | SHOW_RELATIONS | VALIDATE)
- `caller_id`
- `mode` (READ_ONLY | STAGING_EXPERIMENT)

Output port contract (minimum):
- `request_id`
- `medusa_id`, `gate_id`
- `matched_term_ids[]`
- `source_refs[]` and locators
- `source_backed_edges[]`
- `candidate_edges[]`
- `unresolved_items[]`
- `validation_status`
- `snapshot_hash`

For v0.1 these ports may be implemented as local functions or JSON interfaces. No network transport, external writes, or credentials are needed. A port is an interface definition, not proof of an active external connection.

## 5. Constellation layer
Create a constellation registry that loads all 14 medusa objects by ID. It may:
- enumerate medusot;
- route a term lookup to the medusa assigned by the index;
- display all medusot together;
- show explicit cross-medusa candidate links;
- preserve independent versions and validation states.

It must not infer cross-gate semantic identity. Any cross-medusa edge must carry its own evidence or remain PROPOSED/UNRESOLVED. Chapter maps remain a separate family; do not equate 14 gates with 14 chapters.

## 6. Visual demo requirements
Build a browser-viewable interactive demo (plain HTML/JS is acceptable; use a graph library only if its source and licensing are suitable). It must show:
1. all 14 distinct medusa graph shells;
2. the 175 shared term nodes distributed by the exact ranges;
3. gate membership edges in a visually distinct style;
4. candidate/unresolved edges in a different style and toggleable layer;
5. term and gate search/filter;
6. selecting a node opens its exact source file reference, title and statuses;
7. selecting an edge shows its relation type, evidence and status;
8. source-extraction warning for gates א׳–ח׳;
9. a constellation overview and per-medusa detail view;
10. an explicit banner: “PROVISIONAL GRAPH PROTOTYPE — NOT A TRAINED NEURAL NETWORK”.

The display must not imply that layout coordinates, proximity, color or line thickness are semantic weights. Label layout values DISPLAY_ONLY.

## 7. Required file layout
Create under a new non-canonical directory, for example `prototypes/medusa-14-v0.1/`:
- `manifest.json`
- `terms.json`
- `medusot.json` (14 graph objects with ports and node/edge references)
- `edges.json` (source-backed membership edges)
- `candidate_edges.json` (initially empty or explicitly unresolved candidates)
- `demo/index.html` plus local JS/CSS assets
- `schemas/` for JSON schemas or validation contracts
- `tests/` and a reproducible test runner
- `README.md` with exact commands, source lineage, known limitations and results
- `receipts/` containing deterministic build/test output and snapshot hash

Keep source term files unchanged. Do not write generated descriptions into canonical term records.

## 8. Structural and replay tests — must pass
Automate the following:
1. Exactly 14 unique medusa IDs and gate IDs.
2. Exactly 175 unique term IDs, 001–175.
3. Every term file reference resolves to the exact existing file.
4. Every term is assigned to exactly one gate according to `milaot-hahigayon/INDEX.md`.
5. Per-gate counts equal 4,14,5,13,4,11,12,16,10,18,16,9,17,26; total equals 175.
6. No missing, duplicate, out-of-range or unassigned term IDs.
7. Every membership edge points to an existing gate and term and matches the index allocation.
8. Every edge has a valid relation type, status and provenance fields.
9. Candidate edges are never included in the source-backed edge count.
10. Gates א׳–ח׳ retain incomplete source-extraction status; gates ט׳–י״ד retain the status recorded in the current extraction index.
11. JSON schemas validate all emitted artifacts.
12. A clean rebuild produces byte-identical canonical JSON and the same SHA-256 snapshot hash.
13. A staging-only test adds one candidate edge, validates it, removes/reverts it, and proves the canonical source files and baseline snapshot are unchanged.
14. Browser demo loads and reports 14 medusot / 175 term nodes / source-backed membership edge count.

A render succeeding is not a semantic validation. Report structural tests and semantic unknowns separately.

## 9. Future-change and correction behavior
Implement a staging mutation path:
- add a candidate term relation or revise a candidate edge;
- record before/after snapshot IDs and a change event;
- calculate affected medusa and dependent views;
- mark affected outputs STALE until validation;
- allow rollback;
- never modify the canonical term record or index.

Later term additions require an authorized source update and a new index version. The builder must not silently invent term 176 or alter the existing 175 records.

## 10. Adapter boundaries
- Network-48: 48 named placeholders only; each UNRESOLVED / NOT_CONNECTED until Model 1 verifies the registry and schema.
- Kraken 0.7: target version may be recorded, but transport remains disabled and status BLOCKED_INTERFACE_NOT_VERIFIED until its authoritative v0.7 contract and authorization are supplied.
- Local mock serialization tests are allowed, clearly labelled MOCKED.
- Do not call external endpoints or claim live connectivity.

## 11. Completion report required
When finished, report:
- branch and commit SHA;
- exact file inventory;
- actual medusa count, term count, membership edge count;
- test commands and full pass/fail summary;
- deterministic SHA-256 hash and replay comparison;
- browser demo path and screenshots/replay;
- which edges are source-backed vs candidate/unresolved;
- extraction status preserved per gate;
- confirmation no canonical source files were modified;
- Network-48 and Kraken adapter states.

## 12. Authority and stop conditions
Model 2 implements and tests. Model 1 reviews the architecture and approves later integration. No merge to `main`, no canonical writes, no public deployment and no external connection in this phase.

Stop and report if:
- source term file is missing or differs from index;
- duplicate IDs or contradictory gate assignment appears;
- relation cannot be traced to an exact source location;
- a proposed relation is being presented as a fact;
- source extraction status would need to be silently upgraded;
- a requested interface requires an undocumented endpoint or permission.

**Definition of done:** a working local/branch-only viewer that renders 14 independently addressable graph objects, 175 source-linked term nodes and the index-backed membership edges, supports node/edge inspection and deterministic replay, and keeps every unsupported relation visibly provisional. This is the first pseudo-prototype, not a completed semantic or trained neural system.

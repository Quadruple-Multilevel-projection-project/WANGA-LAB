# 08 — MEDUSA_14_POC_HANDOFF
**Owner:** Model 2  
**Architecture authority:** Model 1  
**Priority:** IMMEDIATE / P0  
**Version:** provisional pseudo-prototype v0.1  
**Status:** DRAFT / PROPOSED / NOT_YET_CONNECTED  
**Target branch:** `model2/semantic-180-architecture-v0.1`

## 0. Mission
Build a demonstrable, deliberately provisional pseudo-prototype of the 14-medusa logical network. The goal is to prove the concept of a structured, inspectable, replayable neural-style graph and its interface boundaries — not to claim a finished neural model, semantic correctness, production readiness, or a final ontology.

Do not wait for the full corpus to be perfect. Use the existing 175-term index as the starting corpus, preserve all gaps, and make later term additions and edge corrections possible without rebuilding the whole graph.

## 1. Verified source baseline — read before building
The following repository sources were inspected:
- `milaot-hahigayon/INDEX.md`: 175 numbered term records, 001–175, distributed across 14 gates.
- `milaot-hahigayon/ORCHESTRATOR.md`: retrieval protocol and status vocabulary.
- `milaot-hahigayon/sentences/INDEX.md`: gates ט׳–י״ד marked EXTRACTED; gates א׳–ח׳ extraction remains incomplete.
- `docs/LOGIC_FACTORY/MASTER_MAP_INTEGRATION_CONTRACT.md`: exact gate-to-term ranges, map node/edge schema, and proposed serial / parallel-14-gate / comparison pipelines.
- `docs/LOGIC_FACTORY/map_registry.v1.json`: 14 gate records, 175 term IDs, and map-family status.
- `docs/LOGIC_FACTORY/RECONSTRUCTION_LEDGER_2026-11-18.md`: reconstruction inventory and explicit blockers.
- `ai-drift-forensics/david-jones-kraken/KRAKEN_CONFIGURATION_V0_2.md`: current located Kraken integration contract; KRAKEN v0.2 is SPECIFIED / NOT_YET_VERIFIED.

The repository sources do **not** establish that 14 neural medusa networks already exist or are running. They establish the 175-term index and the 14-gate routing structure.

## 2. Corpus interpretation — do not change source allocation
Build 14 provisional medusa shells, one per existing gate (א–יד). The 175 term records are the shared corpus, allocated to gate shells by the exact ranges in `MASTER_MAP_INTEGRATION_CONTRACT.md`:
א 001–004; ב 005–018; ג 019–023; ד 024–036; ה 037–040; ו 041–051; ז 052–063; ח 064–079; ט 080–089; י 090–107; יא 108–123; יב 124–132; יג 133–149; יד 150–175.

Each medusa may expose cross-references to the shared 175-term corpus, but do not duplicate or claim all 175 terms are semantically owned by every gate. If the intended design later requires a full 14×175 reference matrix, represent those as explicit cross-reference slots with relation_status=UNRESOLVED until sourced. Do not fabricate neural weights, edge strengths, semantic relations, or term definitions.

## 3. Required pseudo-prototype artifacts
Create under a dedicated non-canonical staging directory:
1. `medusa-14/manifest.json` — 14 medusa IDs, gate IDs, source term ranges, statuses, versions, source refs.
2. `medusa-14/terms.json` — 175 stable term nodes (TERM-001 … TERM-175), each referencing its existing term file; preserve original wording only from the actual term record.
3. `medusa-14/edges.json` — typed edges. Initially create only source-backed membership edges from gate to term according to the index. All other neural/cross-term edges must be PROPOSED or UNRESOLVED.
4. `medusa-14/demo.html` or equivalent minimal viewer — show 14 medusa shells, term counts, gate allocation, edge types, unresolved edges, and source status. Include filtering by gate and term ID.
5. `medusa-14/README.md` — exact run instructions, data lineage, limitations, test results and screenshots or replay artifacts.

Keep the demo local/private or branch-only. Do not publish to a public site.

## 4. Neural-style graph representation
For the pseudo-prototype, model each medusa as a graph object, not as a trained neural network:
- medusa_id, gate_id, version;
- term_nodes[];
- relation_edges[];
- input_ports[];
- output_ports[];
- source_refs[];
- epistemic_status;
- verification_status;
- build_commit.

Every edge must include:
- edge_id, from_node, relation_type, to_node;
- source_ref and source_locator (or null);
- relation_status = SOURCE_BACKED | PROPOSED | UNRESOLVED | REJECTED;
- weight = null unless a source or approved test supplies it;
- created_by, version, change_event_id.

No randomly generated or model-invented weights. For visual demo only, layout coordinates may be generated and must be labelled DISPLAY_ONLY, not semantic weights.

## 5. Minimum test — one reproducible vertical slice
Implement and record:
1. Load all 14 gate ranges from the source registry.
2. Load/validate all 175 term IDs.
3. Assert no missing IDs, duplicate IDs, or out-of-range allocations.
4. Assert the sum of gate allocations is 175.
5. Assert every membership edge points to an existing gate and term.
6. Assert all eight incomplete source gates remain marked incomplete; do not promote them.
7. Render the 14 shells and 175 term nodes.
8. Export a deterministic JSON snapshot; rerun and compare hashes to prove stable replay.
9. Demonstrate one controlled term addition or edge correction in a staging branch, then show dependency invalidation without touching source records.

This is the acceptance test for the pseudo-prototype. It proves graph construction, source linkage, structural integrity and replay — not semantic truth or trained neural behavior.

## 6. Integration target A — internal network of 48
The phrase “internal network of 48” has not been mapped to an exact repository contract, node registry, or endpoint inventory in the sources inspected. Do not invent the 48 identities or claim a live connection.

Build a provisional adapter interface only:
- `network48_adapter` with 48 addressable slots (N01–N48);
- each slot status initially UNRESOLVED / NOT_CONNECTED;
- fields: node_id, endpoint_ref, capability, input_schema, output_schema, auth_ref (secret reference only; never store secrets), status, last_verified_at;
- route medusa outputs to a sandbox/test bus only;
- allow explicit mapping of medusa/gate IDs to network slots after Model 1 supplies or verifies the actual network-48 registry.

Do not send data to unknown endpoints. No credentials, external calls or write privileges are to be guessed.

## 7. Integration target B — KRAKEN 0.7
A repository-wide source search did not locate a `KRAKEN_CONFIGURATION_V0_7` file or a version-0.7 interface contract. The inspected current repository contract is KRAKEN v0.2, which is SPECIFIED / NOT_YET_VERIFIED.

Therefore:
- implement a versioned `kraken_adapter` interface compatible with the documented v0.2 workload envelope only as a PROPOSED adapter;
- set target_version=`0.7`, adapter_status=`BLOCKED_INTERFACE_NOT_VERIFIED`;
- do not claim connection to Kraken 0.7 or invoke an endpoint until its authoritative contract, endpoint and authorization are provided and verified;
- keep the adapter transport disabled by default;
- create a compatibility test using a local mock that validates serialization only and label it MOCKED, not CONNECTED or WORKING.

KRAKEN receives bounded, typed workload packages; it does not determine semantic truth. The medusa layer may propose graph structures, but source/logic validation remains upstream of workload admission.

## 8. Integration topology for the demo
```
175 indexed term records
        |
14 gate membership ranges (source-indexed)
        |
14 provisional Medusa graph shells
        |
structural validator + deterministic replay
        |
staging output bus
       / \
      /   \
Network-48 adapter (48 unresolved slots)   Kraken adapter (v0.7 blocked; mock only)
```

All links beyond the source-indexed gate membership edges are PROPOSED until evidence and target contracts exist.

## 9. Permissions and write boundaries
- All files are provisional and branch-only.
- No writes to canonical term records, canonical source text, or canonical semantic definitions.
- No direct write path from collector/medusa builder into canonical corpus.
- No public publication, merge to main, or deployment.
- Model 2 builds and tests; Model 1 reviews architecture and approves any later integration.
- Preserve source IDs, exact term IDs, and all unresolved statuses.

## 10. Report back to Model 1
Return:
- exact commit SHA and branch URL;
- list of artifacts created;
- number of medusa shells and term nodes rendered;
- test command, environment, output, deterministic hash;
- screenshots or replayable demo;
- what is structural-only, what is source-backed, what remains unresolved;
- proof that no canonical files were changed;
- explicit status for Network-48 and Kraken 0.7 adapters.

**Success definition:** a visible, replayable pseudo-prototype showing 14 provisional medusa graphs over the existing 175-term index, with safe adapter boundaries. It is a concept demo, not a claim of complete or production neural networks.

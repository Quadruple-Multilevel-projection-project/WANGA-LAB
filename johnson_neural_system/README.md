# Johnson Neural System — Unified 360° / Graph / Wiki

**Version:** 0.1.0  
**Status:** IMPLEMENTATION_SEED / SOURCE_REVIEW_REQUIRED  
**Repository:** WANGA-LAB  
**Integration branch:** `feat/johnson-neural-runtime-network-v0-1`

This package joins three mutually connected subsystems in one configurable architecture:

1. **360° Abstract Point Field** — continuous address space, nested frames, arbitrary precision and versioned states. It owns point identity and coordinate addressing.
2. **Neural Johnson Graph** — typed nodes and provenance-bearing edges. It owns topology, traversal, intersections and cross-repository relationships.
3. **Johnson Neural Wikipedia** — source-led knowledge pages generated from point and graph records. It owns article identity, source trace, definition state and review state.

These are not three independent products. They are three projections of one system, connected by explicit interface contracts.

## Core integration loop

`sources → point addresses → graph nodes/typed edges → wiki candidates → source review → approved article versions`

A Wiki page may reference a point and graph node; a graph node may be projected into several point frames; a point may be connected to many graph nodes. None of these projections rewrites the source.

## Johnson components

| Component | Role | Current status |
|---|---|---|
| Johnson Language | Proposed formal language for expressing typed semantic/logical structures | GRAMMAR_PENDING |
| Johnson Processor | Parser/compiler/runtime for Johnson expressions | CONTRACT_PENDING |
| Neural Johnson Graph | Nodes, typed relations, traversal, repository/site cross-links | SEED_IMPLEMENTED |
| Johnson Neural Wikipedia | Source-linked article catalog and page generation | INITIAL_GENERATOR_IMPLEMENTED |
| Johnson Persona | Stable identity/profile boundary, separate from model instance | ARCHITECTURE_DEFINED / REGISTRY_INTEGRATION_PENDING |
| 360° Abstract Point Field | Continuous address and resolution model | SEED_IMPLEMENTED |
| Epistemic Bridge | Source checks, Bat Ayin focus, Bat Kol decision boundary | CONTRACT_REFERENCED / FULL_RUNTIME_PENDING |

The names above are project components. A name or architecture entry is not evidence that a complete runtime or canonical grammar already exists.

## Three integrated layers and interfaces

- `POINT_FIELD_TO_GRAPH`: `point_id ↔ graph_node_id`, frame, resolution, state and provenance.
- `GRAPH_TO_WIKI`: candidate article links from typed graph nodes/edges; only source-backed relations may be promoted.
- `WIKI_TO_SOURCE`: each article preserves repository, file, URL, source span and extraction status.
- `JOHNSON_LANGUAGE_TO_PROCESSOR`: grammar version, parse tree, validation report and compiled graph delta. This interface remains blocked until a canonical grammar is approved.
- `EPISTEMIC_DECISION_GATE`: `PASS / ABSTAIN / LOCK / FAIL`; it is distinct from truth status.

## Truth and operation are separate

Truth status: `SEMANTICS / INTERPRETATION / FALSEHOOD / UNKNOWN`  
Operational state: `PASS / ABSTAIN / LOCK / FAIL`

Unknown remains unknown. Similarity, co-occurrence, shared repository membership or geometric proximity does not establish semantic identity or entailment.

## Repository and Wix integration

The integrated source set references `../neural_johnson_repository_graph/config/source_registry.json` (eight seeded repositories) and `config/priority_inventory.json` (15 prioritized GitHub candidates and 39 Wix site rows). The 400 figure is the target catalog size, not 400 verified live sites. The workbook itself says the account had 67 repositories and that 15 relevant ones were found in an initial name scan. These are discovery/ranking records, not a claim of exhaustive validation. Live extraction, content review and equivalence checks are separate jobs.

Three repository families are represented:
- semantic/core and language infrastructure;
- neural logic / graph / wiki infrastructure;
- governance and research corpora.

The underlying repository records retain their original names and branches. A mirror candidate is not treated as an identical repository until commit/tree equivalence is verified.

## Neural Wikipedia initial scope

The initial catalog covers the architecture's own components and interfaces, the priority source inventory and the Etz Chaim source index (306 indexed source units; definitions and Johnson mappings pending). Each entry records:
- stable article ID and title;
- article type and lifecycle status;
- source references;
- point-frame and graph integration targets;
- what is established versus proposed or still unknown;
- blockers and required next evidence.

It does not manufacture definitions for the Johnson grammar, the 175 receptors, the 14 medusot, or the 14×175 relation matrix.

## Run tests and build the initial Wiki export

```bash
python3 johnson_neural_system/scripts/build_source_graph.py --root .
python3 johnson_neural_system/scripts/build_neural_processing_network.py --root .
python3 -m unittest discover -s johnson_neural_system/tests -v
python3 johnson_neural_system/scripts/validate_source_indexes.py --root .
python3 johnson_neural_system/scripts/build_source_graph.py --root .
python3 johnson_neural_system/scripts/build_wiki.py --root .
```

Generated output is written under `johnson_neural_system/output/` and is a derived artifact, not a canonical source.

## Config-derived neural processing network

The runtime topology is built as a projection of the existing source graph: the 14 Medusa Cells link to canonical `block:` and `gate:` records, and their trigger terms link to canonical `logic:` nodes. Missing source endpoints fail closed. The scheduler and topology are documented in [Neural Processing Network v0.1](docs/NEURAL_PROCESSING_NETWORK_V0_1.md) and implemented in:
- `engine/neural_processing_network.py`
- `tests/test_neural_processing_network.py`

It derives 14 Medusa Cell nodes, term-trigger edges, declared routes, rule-priority nodes and hard-veto nodes from `config/weight_blocks_14.json`. It executes only the existing cell operators. PASS follows configured routes; ABSTAIN halts the affected route; LOCK/FAIL stops the run. Truth remains UNKNOWN.

**Boundary:** the configuration's `weight_priority` is a logical rule priority, not a trained synaptic weight. W-BLK-01…06 are the implemented rule slices; W-BLK-07…14 remain ABSTAIN. This is a runnable processing-network scaffold, not a trained neural model.

```bash
python3 -m unittest discover -s johnson_neural_system/tests -v
```

## Source extraction milestone — 2026-12-12

A live scan of the 15 prioritized GitHub entries is recorded in `config/github_source_scan_2026-12-12.json`. Fourteen repository trees were scanned and pinned to commits. The main neural-order repository's 14 chapter IDs, 175 unit IDs and 48-term initial concept index were imported as source snapshots. The Etz Chaim 306-row index was imported with its source SHA-256 and original empty definition/Johnson fields preserved.

A separate project PDF supplied a table of all 175 global logic IDs, with gate, term name, input port, output port and boundary. The table was extracted into a source snapshot. Two gate-local count conflicts (G07 and G14) remain unresolved, and the MED/LOGIC and CH/gate crosswalks remain candidates only.

The deterministic source graph builder composes **819 nodes and 1,604 edges** (984 source-structural; 620 candidate). The Wiki builder projects **782 pages**, including 175 individual logic-term pages and 14 gate pages. CI validated the graph and Wiki build; publication remains disabled. See [Source Extraction Report](docs/SOURCE_EXTRACTION_REPORT_2026-12-12.md). The latest validated build (25 tests passed) is [GitHub Actions run #48909357399](https://github.com/Quadruple-Multilevel-projection-project/WANGA-LAB/actions/runs/48908130428); download the `source_network.json` and `wiki_catalog.json` bundle from its Artifacts section (artifact ID `16587561503`).

## Immediate blockers

1. Canonical Johnson Language grammar and semantics are not present in the verified source set.
2. Johnson Processor input/output/state/ownership contract is incomplete.
3. The exact canonical contents of 175 receptors and 14 medusot require primary-source extraction.
4. The relation mapping between those sets is not approved; no 4,900 edges are auto-created.
5. The 360° coordinate frames for Maqom, Olamot, Reshimu I1–I4 and epistemic layers require explicit source-backed mapping rules.
6. Wix content access is not equivalent to public HTTP reachability; authenticated extraction credentials are not assumed.
7. Wiki publication and deployment require human authorization.

## Status discipline

This package is a working architecture seed with code and tests. It is not a claim that the entire semantic network, language runtime, ontology, Wix network or AGI system is complete or deployed.

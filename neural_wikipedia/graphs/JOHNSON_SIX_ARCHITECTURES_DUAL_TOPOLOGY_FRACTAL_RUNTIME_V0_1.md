# Johnson Neural Graph — Six AI Architectures / Dual Topology / Fractal Runtime v0.1

**Status:** Experimental integration specification and minimal executable prototype.  
**Target:** `neural_wikipedia/` in WANGA-LAB.  
**Base graph:** `neural_wikipedia/graphs/JOHNSON_NEURAL_GRAPH_V0_1.md`.  
**This is not a merge into the canonical graph.**

## 1. Corrected sixfold model

The six units are five established AI architecture families plus the project's own integrated architecture:

1. Transformer / LLM
2. RAG / GraphRAG
3. Neuro-Symbolic AI
4. Multi-Agent Systems
5. Knowledge Graph / Ontology
6. Semantic 180

The project proposes the following *functional design mapping* to the six collective partzufim named in the supplied source passage, Etz Chaim, Shaar 1, Anaf 4:

| Partzuf role | AI architecture | Functional responsibility |
|---|---|---|
| Atik | Semantic 180 | Global semantic identity, source authority, governance and cross-graph invariants |
| Arich Anpin | Transformer / LLM | Language processing and candidate generation |
| Abba | RAG / GraphRAG | Source retrieval and evidence-context assembly |
| Imma | Neuro-Symbolic AI | Typed concepts, rule application, constraints and contradiction checks |
| Zeir Anpin | Multi-Agent Systems | Routing, coordination and execution |
| Nukva | Knowledge Graph / Ontology | Materialization and exposure of approved structured knowledge |

This one-to-one alignment is an engineering analogy/role allocation, not a claim that the technologies are identical to the traditional partzufim. It must remain tagged `PROJECT_DESIGN_MAPPING`.

## 2. Two topologies over shared graph identities

### Circular topology — Igulim
Represents enclosure, containment, nesting, scope, hierarchy, inclusion and contextual boundaries. It answers: **within what scope, enclosure or level does a node/event sit?**

### Yosher topology
Represents directional order, path, dependency, transfer and transformation. It answers: **through what ordered relation or operation does a node/event proceed?**

The two topologies are not duplicate drawings and their edge types are not interchangeable. A node may participate in one topology but not the other; do not fabricate a missing correspondence.

## 3. Meet field

A meet is allowed only when:
- at least one circular witness exists;
- at least one yosher witness exists;
- both witnesses share an anchor/node identity;
- scope and valid-time are compatible;
- source references and context are present.

The output is `EVENT_CANDIDATE`, never a fact merely because the geometries intersect. The event stores the witness IDs, shared anchor IDs, context, scope, valid-time and evidence references.

## 4. Epistemic observer

Two checks are distinct:
- **Logic eye:** identity, typed relation, scope, rule validity and contradiction checks.
- **Evidence eye:** source anchor, provenance, source version, context and corroboration.

Lenses control inspection resolution (source fidelity, logic, scope, time, place, uncertainty and contradiction). The observer evaluates a candidate; it does not create the underlying event. `OBSERVED` is not equivalent to primary-source or scientific verification.

## 5. Fractal projections into Johnson Neural Wikipedia

The current canonical scaffold explicitly contains three separate maps:
- Representation
- Reduction
- Execution

The dual-topology design can be projected into each of these. Epistemic Control, Logic/175 and Research Targets are conditional projection targets, not claimed to be already registered graph files. They become active only after a corresponding schema or source-backed graph is found.

Each projection must preserve:
`source_graph_id`, `target_graph_id`, `projection_id`, topology, source node/edge IDs, projected IDs, typed relation, mapping status and source references.

No cross-graph semantic edge is created merely because two elements occupy analogous positions.

## 6. Recursive extraction

The cycle is:

`source → passage → concept → relation → subgraph → cross-graph projection → global architecture`.

Conceptually repeatable at arbitrary depth; operationally bounded by max depth, iteration budget, invariant stability and source-review gates. A fixed point is stability under an explicit equivalence criterion, not proof of truth.

## 7. Runtime profiles

| Profile | Max depth | Candidate generation | Edge policy | Intended use |
|---|---:|---|---|---|
| strict_source_grounded | 3 | Low | Source-backed only | Canonical curation |
| balanced_research | 5 | Medium | Proposal and verified layers separate | Default research |
| fractal_exploration | 7 | High | Proposal only | Discovery |
| low_latency_runtime | 2 | Low | Existing verified edges only | Interactive serving |

All profiles abstain on unknowns. None may promote a proposal without observer checks.

## 8. Executable prototype

`runtime/dual_topology_runtime.py` implements:
- meet validation across both topologies;
- shared anchor, scope and time checks;
- mandatory provenance;
- dual-eye observation;
- bounded recursive rounds with stability and depth stops.

Unit tests cover successful candidate creation, missing topology, unrelated anchors, missing provenance, observer blocking/dispute, and recursion termination.

This is a minimal working kernel, not yet wired to external LLMs, RAG stores, agents, live Johnson graph data, production databases or orchestration services.

## 9. Status and limits

**Source-supported:** the supplied Etz Chaim excerpt describes circular and yosher arrangements, their different enclosure/order relations, and six collective partzufim.  
**Existing graph scaffold:** Representation, Reduction and Execution remain separate; dashed catalog associations are not semantic entailments.  
**Project proposal:** six-family mapping, dual-topology meet field, event candidates, epistemic lenses and recursive projections.  
**Locally tested:** minimal Python runtime and its unit tests.  
**Not validated:** full graph integration, mathematical invariants, performance, production concurrency, physical/quantum interpretation or AGI capability.

## 10. Guards

- Preserve source fact, interpretation, analogy and hypothesis as distinct states.
- Geometry is not semantic identity.
- Event candidate is not verified fact.
- Recursive stability is not truth.
- Quantum analogy is not physical quantum behavior.
- Do not overwrite the canonical Johnson graph from this experimental branch without review.

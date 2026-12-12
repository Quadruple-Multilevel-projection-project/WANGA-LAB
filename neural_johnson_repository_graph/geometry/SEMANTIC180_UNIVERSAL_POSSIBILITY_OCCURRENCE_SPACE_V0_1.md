# Semantic 180 — Universal Possibility and Occurrence Space (UPOS) v0.1

**Status:** architecture specification / implementation target; not a claim that all reality has been exhaustively represented.
**Branch:** feat/semantic180-logic-175x14-neural-network-v0-1

## Purpose

Define the sparse integration layer that connects:
1. the 360-point abstract base field and its private graph slots;
2. the per-private-graph weighting network;
3. source-grounded possible configurations and observed/defined occurrences.

The layer is an open representational space for what may be formed and where an occurrence may be situated. It does not assert that every possibility is known, instantiated, or physically real.

## Core design choice: sparse typed hypergraph

Do not connect every point to every other point. Use typed nodes, typed edges and relation/factor nodes (hyperedges) so one relation can connect multiple participants without materializing a complete pairwise graph.

Target storage complexity is proportional to nodes plus explicitly asserted relations: O(V + E + H), not O(V^2). H is the number of relation/factor nodes.

## Node families

- BasePoint — stable address in the 360-point field (J360-P000 … J360-P359).
- PrivateGraph — graph container anchored to one BasePoint; contents remain empty until supported by source material.
- WeightProfile — parameters belonging to a specific private graph or typed relation. Store initializer, learned value, status, training provenance and version separately.
- Possibility — a structurally expressible configuration; not automatically an actual occurrence.
- Occurrence — a source-grounded or observed instance, with time/context and provenance where available.
- Context/Place — a typed context or locus in which a possibility or occurrence is defined. Avoid claiming exhaustive physical coordinates where none are supplied.
- RelationFactor — a typed n-ary relation joining the minimum required participants.
- Source/Definition — provenance node identifying the text, passage, definition or observation supporting a node or relation.

## Minimal-link rules

1. Create a node once; refer to it by a stable ID.
2. Reuse shared context, type and source nodes rather than duplicating their descriptions.
3. Represent an n-ary relation with one RelationFactor and participant edges, not all pairwise edges.
4. Add only typed, justified edges. No implicit all-to-all connectivity.
5. Keep possibility, occurrence, actuality, truth, confidence and source authority as distinct fields.
6. Unknown relations remain absent/UNKNOWN; do not infer an edge merely because two nodes coexist.
7. Expand local neighborhoods lazily when a source or validated operation requires them.

## Integration paths

- BasePoint -> PrivateGraph: anchors one private graph to one abstract address.
- PrivateGraph -> WeightProfile: attaches that graph's own parameters.
- Possibility -> RelationFactor -> BasePoint / Context: describes where and through which structural relations a possibility is representable.
- Occurrence -> Possibility: instantiates, partially_instantiates, contradicts, or unresolved; only use a relation when evidence supports it.
- Any semantic node/relation -> Source/Definition: provenance link.

## Weight semantics

Weights are scoped to a named relation or graph and carry a declared meaning. Never use one scalar as a mixture of truth, similarity, probability, salience and authority.

Required fields: value, meaning, status (INITIALIZER, CONFIGURED, TRAINED, VALIDATED, ABSTAIN), training_dataset_id (nullable), objective_id (nullable), evaluation_id (nullable), source_ids, version.

A value of 1.0 may be used only as a neutral engineering initializer and must remain INITIALIZER, never TRAINED.

## Open-world and reality boundary

The graph is an open-world model. It can represent a possibility without asserting that it occurs; an occurrence without claiming that all its causes are known; a context/place without asserting that every possible place has been enumerated; and an unknown or disputed claim without forcing a resolution.

No finite graph can be certified as containing every fact, possibility or place in reality from the current project sources alone. Completeness is therefore tracked as a scoped coverage claim with sources and evaluation, never as a global assertion.

## Build sequence

1. Validate the existing 360-point scaffold and preserve its IDs.
2. Define the private-graph weight schema and its separate parameter scope.
3. Add the sparse universal integration schema and validators.
4. Import only source-supported terms and relations from the Book of Logic / 175-term corpus.
5. Add possibility and occurrence instances only when their definitions and provenance exist.
6. Test duplicate suppression, stable IDs, relation arity, provenance completeness, weight-scope isolation and open-world abstention.

## Current blockers

- Private graph contents have not yet been populated and source-validated.
- No approved training corpus/objective/evaluation has been supplied for learned weights.
- The project sources must be parsed and mapped before any claim of coverage of the full 175-term corpus or the 14 medusot.

# M Domain — Master Architecture

## 1. Role

The M domain formalizes source-derived mathematical meaning: units, positional notation, cyclic structures, permutations, linguistic morphology, source-specific letter relations, and their controlled representations. It is one domain language among Q/S/M, coordinated by L. It is not a universal ontology.

## 2. Layer contract

| Layer | Input | Output | Prohibited collapse |
|---|---|---|---|
| Source envelope | edition, passage, scan/OCR, context | immutable source record | source ≠ extraction |
| Extraction envelope | exact phrase, table, diagram, locator | claim candidates with source spans | extraction ≠ interpretation |
| Linguistic/logical layer | terms, predicates, definitions, scope | typed distinctions and inference constraints | same word ≠ same meaning |
| Mathematical layer | typed objects, relations, operations | formal structure and proof obligations | notation ≠ semantics |
| Semantic interpretation | formal object + source context | bounded explanation of what it represents | interpretation ≠ source fact |
| Ontological layer | established typed relations | candidate entity/type commitments | do not fix ontology before relation analysis |
| Epistemic/status layer | evidence, proof, counterexamples | VERIFIED / PROVISIONAL / HYPOTHESIS / UNKNOWN | confidence ≠ truth |
| Projection layer | validated source-local model | Q/S comparison or visual projection | projection ≠ identity |

## 3. Three source and method domains

1. **Method 1 — Ibn Ezra / Saadia / Sefer Yetzirah:** positional unit, wheel/zero, place value, decimal scale, cyclic time, aspects, modular arithmetic, morphology, and source comparisons.
2. **Method 2 — Abulafia / Ari:** permutations, letter matrices, vocalization, TANTA source layer, Rishimu, and source-bounded recursive structures.
3. **Method 3 — Rambam / logic:** terms, equivocation, definition, propositions, inference, category boundaries, and abstention.

This grouping is a repository navigation proposal. It does not claim that the historical authors formed one unified historical system or endorsed modern computational terminology.

## 4. Unified macro-method

`AIPREFIELD → source/boundary intake → three orthogonal planes → six definition configurations → domain methods → evidence/logic guard → approved projections`

The three planes are kept distinct:
- Ontological: what kind of entity is being discussed?
- Analytical: what follows from the stated definition/structure?
- Logical: what is permitted, contradictory, or undecidable?

The order is a Semantic 180 architectural rule, not a quotation from any historical source.

## 5. Formal object model

A source-grounded claim is represented as:
`Claim = (claim_id, proposition, source_spans, scope, relation_types, epistemic_status, version)`.

A typed graph is:
`G = (V, E, τV, τE, π)`, where V is the node set, E the edge set, τV/τE assign node/edge types, and π records provenance. A hypergraph may be used where one relation has more than two participants; it must not be flattened into pairwise edges unless equivalence is demonstrated.

A recursive envelope is:
`Env = (identity, source, context, claims, relations, children, transformations, status, lineage)`.

## 6. Mathematical modules

- Discrete arithmetic and modular checks.
- Combinatorics and permutation spaces.
- Cyclic geometry and angle partitions.
- Number/place-value systems.
- Graphs, typed multigraphs and hypergraphs.
- Morphological/root-pattern structures.
- Topology and knot invariants only where a concrete embedding and equivalence problem is specified.
- Projection operators with explicit domain/codomain.
- Functor-like mappings only after objects, morphisms, composition and identity laws are defined.

## 7. M ↔ L ↔ Q/S bridge

M supplies source-grounded candidate structures. L supplies typed relations, definitions, contradiction checks and proof contracts. Q and S remain autonomous domain languages. A crosswalk must identify:
- source-local object in each domain;
- proposed map and direction;
- preserved structure;
- non-preserved structure;
- assumptions and domain restrictions;
- proof obligation and counterexample search;
- status and reviewer.

## 8. Build order

1. Freeze source inventory and locators.
2. Normalize claim/node/edge/envelope schemas.
3. Import the 60-value registry without promoting it to verified axioms.
4. Reconstruct the full 70-sheet PCE workbook and the 60-sheet consolidated workbook as separate source assets.
5. Map existing sheets to module IDs and record unmatched content.
6. Define mathematical operators with explicit types.
7. Add diagrams generated from registry data.
8. Implement guards and tests only after contracts are reviewed.
9. Publish a reviewed PR; do not auto-merge.

# M1 / M2 / M3 — typed method-interaction graph v0.1

**Status:** architecture map of candidate partial correspondences. Edges are navigation/research contracts, not proven equivalences or semantic entailments.

## Nodes

- **M1 — Ibn Ezra / Saadia:** positional arithmetic, number theory, combinatorics, ratios, cyclic astronomy/calendar, mathematical language.
- **M2 — Abulafia / Arizal:** letter inventory and operations, permutations/substitution/milui, matrices/gates, projections/vectors, TANTA source-layer mapping.
- **M3 — Rambam / Millot ha-Higgayon:** terms/propositions/inference, predication, five predicables, ten categories, genus/species hierarchy, definition/description, modality, priority, homonymy.

## Pairwise interaction families

| Edge ID | Pair | Candidate relation family | Source-local meaning retained | Formal obligation |
|---|---|---|---|---|
| E12-01 | M1 ↔ M2 | unit / position / ordering | number-place system remains distinct from letter position and letter order | define typed carrier sets and a partial map; no identity by shared index |
| E12-02 | M1 ↔ M2 | permutation / combinatorial counting | arithmetic permutations remain distinct from letter transformations and milui | specify ordered/unordered, repeated/diagonal and reversal conventions |
| E12-03 | M1 ↔ M2 | cycles / calendar / transformation sequence | astronomical cycles remain distinct from textual or letter-operation sequences | specify time domain and operation order |
| E13-01 | M1 ↔ M3 | quantity / universal-particular predication | numerical quantity remains distinct from logical quantifier scope | define semantics and counterexamples; no numeric/logical conflation |
| E13-02 | M1 ↔ M3 | ratio / relation / comparison | mathematical ratio remains distinct from predicative or correlative relation | define relation arity, units and invariants |
| E13-03 | M1 ↔ M3 | mathematical vocabulary / term discipline | source-language forms remain distinct from logical terms and propositions | add lexeme/sense IDs and source locators |
| E23-01 | M2 ↔ M3 | letter transformations / lexical senses | transformations of written forms remain distinct from synonymy, homonymy and equivocation | preserve form, sense and speech-level separately |
| E23-02 | M2 ↔ M3 | nested structures / genus-species hierarchy | a nested matrix is not automatically a taxonomy of beings | specify whether relation is structural analogy or typed mapping |
| E23-03 | M2 ↔ M3 | interpretation / logical boundary | textual interpretation remains distinct from logical validity and source entailment | define PASS/LOCK/ABSTAIN authority and source boundary |

## Multi-method integration motifs

The following are cross-cutting comparison families, not single universal operators:
1. Identity: numerical unit (M1), letter identity (M2), term/concept identity (M3).
2. Position: place value (M1), letter position/vector (M2), logical/category placement (M3).
3. Transformation: arithmetic operation (M1), letter permutation (M2), conversion/inference (M3).
4. Invariant: modular/numerical invariant (M1), letter/matrix invariant (M2), validity/non-equivocation constraint (M3).
5. Hierarchy: scale and factorization (M1), nested letter structures (M2), genus/species/category hierarchy (M3).
6. Time/change: calendar cycle (M1), ordered transformation (M2), priority/potentiality/actuality (M3).
7. Relation/language: ratio and mathematical terminology (M1), pair/gate relation (M2), predication/correlation/definition (M3).

## Graph

```mermaid
flowchart TB
  M1["M1 — Ibn Ezra / Saadia<br/>arithmetic · number · ratio · cycles"]
  M2["M2 — Abulafia / Arizal<br/>letters · permutations · gates · projection"]
  M3["M3 — Rambam / Logic<br/>terms · predication · categories · inference"]
  M1 <-->|"E12: position, permutation, cycles"| M2
  M1 <-->|"E13: quantity, ratio, terminology"| M3
  M2 <-->|"E23: form/sense, nesting, interpretation"| M3
  M1 -.-> X["Cross-method motifs<br/>identity · position · transformation<br/>invariant · hierarchy · time · relation"]
  M2 -.-> X
  M3 -.-> X
  X --> MAP["Typed partial maps<br/>domain / codomain / invariants / loss / evidence"]
  MAP --> G["S180-MASTER global index"]
```

## Edge contract

Each realized edge record must include: edge_id, source_method_id, target_method_id, relation_type, direction, source_locators, domain_type, codomain_type, preserved_invariants, known_losses, inverse_status, assumptions, counterexamples, epistemic_status and version.

Default status is PROPOSAL; if a required field or source locator is missing, retain UNKNOWN. Do not promote a visual edge to an established relation.

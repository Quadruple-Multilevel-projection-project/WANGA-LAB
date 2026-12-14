# Semantic 180 — Five-Repository Topology v0.1

**Status:** proposed topology staged for review; not a claim that five standalone repositories exist.
**Current implementation surface:** additive M-domain module inside WANGA-LAB, PR #231.

## 1. The five repositories

| ID | Proposed repository | Responsibility | Does not own |
|---|---|---|---|
| R0 | S180-MASTER | Global index, repository topology, stable IDs, provenance registry, cross-repository graphs, release map and governance | Source-local definitions or domain-specific semantics |
| R1 | S180-L (Logic) | Shared formal language: terms, propositions, predication, definitions, typed relations, inference, proof obligations, validation contracts | Quantum/string/meaning domain truth |
| R2 | S180-Q (Quantum) | Quantum mathematical language, source corpus, operators and domain-local formalism | Logic's shared type system or M/S source definitions |
| R3 | S180-S (String/Topology) | String/topological mathematical language, source corpus, geometry/topology and domain-local formalism | Logic's shared type system or Q/M source definitions |
| R4 | S180-M (Meaning) | Mathematical meaning language and source corpora; M1/M2/M3 historical methods | Q/S physical definitions or shared L contracts |

The five-repository reading is the existing four-domain plan (L/Q/S/M) plus one umbrella master (R0). Names are proposed until the owner confirms naming, permissions and repository creation.

## 2. Do not conflate the three different “threes”

### Three mathematical languages (domain axis)
- Q: quantum.
- S: string/topological.
- M: mathematical meaning/language.

### Three historical method families inside M
- M1: Ibn Ezra / Saadia.
- M2: Abulafia / Arizal.
- M3: Rambam / Millot ha-Higgayon.

### Three operation channels in the extracted compilation
- Calc: arithmetic/algorithmic.
- Geom: geometric/projective.
- Sem: letter/form/combinatorial/semantic.

These axes intersect by explicit partial maps; none is a substitute for another. The four mathematical branches listed in Treatise on Logic Chapter XIV (arithmetic, geometry, astronomy, music) are a fourth independent classification axis.

## 3. Required indices and graphs

1. **Global inclusive index (R0):** all five repositories, all stable module IDs, source families, versions, dependencies and typed cross-links.
2. **Detailed M index (R4):** M1/M2/M3, each recursively decomposed into source → operation family → submethod → procedure → data structure → validation.
3. **M1/M2/M3 interaction graph (R4, mirrored in R0):** pairwise and higher-order interaction records with domain/codomain, relation type, source evidence, preserved invariants, information loss, inverse status and UNKNOWN fields.
4. **Q/S/M cross-language graph (R0):** only explicit typed partial maps; L supplies shared logical contracts. Similarity of notation or numerical count is not sufficient for an edge.
5. **Local index in every repository:** source-local tree plus a pointer to R0; never copy/overwrite source text from another repository.

## 4. Chapter X logical architecture

Keep these as separate layers:
- Five predicables: species, genus, difference, property, accident.
- Ten categories: substance, quantity, quality, relation, time, place, posture, possession, action, passion.
- Taxonomic depth: highest genus → subaltern genus/species → lowest species → individual.
- Definition constructor: genus + essential difference.
- Description constructor: genus + property or accident.

The role of genus/species is relative to position in the taxonomy. A subaltern term can be species relative to a higher genus and genus relative to lower terms. The five predicables are not category roots and are not the project's five proposed mathematical primitives.

Separate this from Chapter VI syllogistic first/major, middle, last/minor terms; Chapter IX causal priority; and Chapter XIV's four mathematical branches.

## 5. Typed integration contract

Every cross-repository relation must specify:
- source object and source locator;
- source-local type and target-local type;
- mapping domain and codomain;
- direction and whether an inverse exists;
- preserved invariants and known losses;
- assumptions and counterexamples;
- epistemic status: SOURCE / EXTRACTED / INTERPRETATION / PROPOSAL / HYPOTHESIS / VERIFIED / UNKNOWN;
- version and authorization.

Use typed forests for category taxonomies, a separate predicable-role relation layer, and typed multigraph/hypergraph only where relation arity requires it. Do not infer ontology from a visualization.

## 6. Current staging and blockers

- M-domain baseline is staged in WANGA-LAB at `semantic_180_mathematical_meaning_language/`.
- PR #231 is Draft; this is not a standalone M repository.
- The GitHub connector currently exposes file/branch/PR operations but no repository-creation operation.
- Therefore this topology and its indices can be reviewed and staged now; creating R0–R4 as separate repositories requires a supported repository-creation path and confirmation of final names/ownership.
- No PR merge or standalone repository creation is claimed.

# Semantic 180 — Multidimensional Coordinate Atlas & Proposed Fiber-Bundle Model

**Version:** 0.2 — source and logic correction  
**Repository:** `Quadruple-Multilevel-projection-project/WANGA-LAB`  
**Branch:** `feature/s180-mathematical-meaning-language-v1`  
**Target:** PR #231 (Draft; this update does not merge the PR)  
**Status:** `PROPOSAL` for the atlas and all cross-chart mathematics  
**Source basis:** uploaded *ספר מלות ההגיון להרמב״ם*, HebrewBooks scan of the Efros edition containing the Arabic text and three Hebrew translations; supplemented by the uploaded `Logic_175x14_Pipeline_HE.md`. The 175×14 workbook described in the pipeline is explicitly a reconstructed scaffold, not the missing original workbook.

> **Core correction:** Maimonides' treatise supplies logical, linguistic and classificatory distinctions. It does not describe the TANTA atlas, a fiber bundle, the Q/S/M/L domains, the 21×11 matrix, the 231 Wheel, crystallographic space groups, or the proposed geometric equations. Those belong to the Semantic 180 modeling layer and must remain `PROPOSAL` unless independently sourced and formalized.

---

## 1. Architecture: atlas first, graph as a secondary index

The supplied visual interpretation proposes a multi-dimensional coordinate atlas with nested layers, projection maps, local cells and fibers. A flat graph (G=(V,E)) can index objects and relations, but by itself it does not preserve coordinate charts, dimension, containment, phase, resolution, projection or fiber structure.

The repository should therefore retain two complementary representations:

1. **Coordinate atlas:** chart-local geometry, coordinate systems, domains, codomains, transition maps, fibers, boundaries and invariants.
2. **Typed graph/index:** stable IDs, provenance, cross-references, dependencies and navigation between source objects and charts.

The graph is not discarded; it is not treated as a sufficient geometric model.

### 1.1 Epistemic and operational layers — do not mix them

| Layer | Values | Meaning |
|---|---|---|
| Source status | `VERIFIED_SOURCE`, `SOURCE_UNREAD`, `UNKNOWN` | What the historical or project source actually says, with witness and locator |
| Claim status | `EXTRACTED`, `INTERPRETATION`, `PROPOSAL`, `HYPOTHESIS` | What kind of claim is being made |
| Formal status | `UNDEFINED`, `PARTIALLY_DEFINED`, `FORMALIZED`, `PROVED`, `REFUTED` | Mathematical maturity |
| Engineering status | `NOT_BUILT`, `BUILT`, `TESTED`, `MERGED` | Implementation lifecycle |
| Runtime guard | `PASS`, `LOCK`, `ABSTAIN` | Result of a specified operational check |

A `PASS` does not make a historical claim `VERIFIED_SOURCE`. A `LOCK` is a freeze/hold state, not proof of an isomorphism. `ABSTAIN` means the requested decision cannot be made from the available evidence. No one status substitutes for another.

---

## 2. Correct source model: what *Treatise on Logic* does and does not establish

### 2.1 Source witness and terminology

The uploaded HebrewBooks volume contains the Arabic treatise and three Hebrew translations (Ibn Tibbon, Ahitub and Vivas) in the Efros edition. Hebrew terms and some renderings differ between witnesses. Therefore:

- Record the exact translation/witness used for every extracted term.
- Do not silently merge variant Hebrew labels into one canonical term.
- Preserve the Arabic term where it is available and relevant.
- A normalized project label is a separate field from the source wording.

The treatise's conclusion states that the work has **14 chapters/sections and 175 names/terms**. The chapter subtotals in the accessible inventory sum to 175:

| Chapter | Count | Source subject (concise) |
|---|---:|---|
| I | 4 | Subject, predicate, proposition and enunciative sentence |
| II | 14 | Proposition quality/quantity and its forms |
| III | 5 | Proposition composition and related linguistic/logical terms |
| IV | 13 | Opposition and modal distinctions |
| V | 4 | Conversion/inversion |
| VI | 11 | Syllogism, premises, conclusion and terms |
| VII | 12 | Figures and forms of syllogism |
| VIII | 17 | Knowledge, premises and kinds of argument |
| IX | 10 | Matter, agent, form, purpose and causes |
| X | 17 | Five predicables, ten categories, genus/species and definition |
| XI | 16 | Per se/per accidens, potential/actual, opposition and correlation |
| XII | 9 | Priority and simultaneity |
| XIII | 18 | Linguistic forms, names and kinds of shared names |
| XIV | 25 | Three senses of logos, logic as instrument, sciences and mathematical branches |
| **Total** | **175** | **14 chapters/sections** |

The book's own chapter/term count is source-grounded in the uploaded edition. The claim that these are 175 unique, translation-independent canonical lemmas is **not** established until the three Hebrew witnesses and Arabic terminology are collated.

### 2.2 “14 chapters” versus project “14 gates”

The source is divided into 14 chapters/sections; some Hebrew witnesses use the word שערים in their framing, while chapter headings in the translations are rendered פרק. The repository may use `Gate_01…Gate_14` as an operational alias, but must record:

`source_unit_type = CHAPTER_OR_SECTION`  
`repository_alias = GATE`

The alias is a project convention, not evidence that the source's chapters are independent system gates or runtime modules.

### 2.3 The 175×14 / 4,900 scaffold is not a source table

The treatise reports 175 terms distributed across 14 chapters. It does **not** say that every one of the 175 terms belongs to every one of the 14 chapters.

- (175 	imes 14 = 2,450) is the size of a possible term-by-chapter cross-product.
- (2 	imes 2,450 = 4,900) is the size of two directional views of that cross-product.
- These are generated indexing capacities, not 2,450 or 4,900 source-attested relations.
- Populate a cell only when a source locator or explicit project rationale supports it. Otherwise leave it `UNMAPPED` or `UNKNOWN`.
- The original `Millot_HaHiggayon_175x14_4900.xlsx` was not available in the uploaded set; the pipeline document explicitly says the workbook is a reconstructed scaffold and its IDs are placeholders.

The 175 source terms should first be extracted chapter-by-chapter. Only then should the project build a many-to-many crosswalk.

---

## 3. Chapter X — five predicables, ten categories and taxonomic depth

**Source status:** `VERIFIED_SOURCE` for the distinctions below, subject to the selected Hebrew witness.  
**Project mapping status:** any mapping of these distinctions onto atlas charts is `PROPOSAL`.

Chapter X presents **two different classification schemes plus a taxonomic hierarchy**. They must not be collapsed into one tree.

### 3.1 Five predicables / universal predication roles

1. **מין — species:** a universal that includes the individuals of a species and is constitutive of what they are.
2. **סוג — genus:** a universal that includes two or more species and is constitutive of them.
3. **הבדל — differentia:** the essential feature by which a species is distinguished from another and which helps constitute its essence.
4. **סגולה — property/proprium:** something found in every individual of a species, but not constitutive of the species' essence.
5. **מקרה — accident:** something that occurs in more than one species or in only some members, without constituting the essence. The chapter distinguishes permanent/inseparable accidents from separable accidents, and discusses accidents broader or narrower than a given species.

These five are **predicables**: ways in which a predicate relates to a subject/species in classification and definition. They are not five highest genera, not five ontological substances, and not five layers placed above the ten categories.

The source examples matter: speech/reason is presented as a differentia of human; laughter as a property; blackness and motion as accidents, with permanent and separable cases distinguished. The examples do not license treating every property or accident as a separate substance.

### 3.2 Ten categories / highest genera

1. עצם — substance
2. כמה / כמות — quantity
3. איך / איכות — quality
4. הצטרף — relation
5. מתי — time
6. אנה — place
7. מצב — posture/state
8. לו — possession/having
9. שיפעל — action
10. שיתפעל — passion/being-acted-upon

Chapter X identifies substance as the first category and the other nine as accidents. It names all ten categories and says that each has intermediate species, lowest species, individuals, differences and properties. **It elaborates substance in detail and explicitly declines to explain the remaining nine in the same depth.** Do not invent nine complete category trees and attribute them to the treatise.

### 3.3 Taxonomic depth is a third, separate axis

The chapter's hierarchy is relational:

`highest genus → intermediate genus/species → lowest species → individual`

A term such as “animal” can be a genus relative to human/horse and a species relative to a higher genus. Thus “genus” and “species” are relative roles in a taxonomic relation, not permanently fixed ranks attached to a word in every context.

The source's worked examples are principally in the substance domain: body/substance, nourished body, animal, plant, and lowest species such as human, horse and eagle. This does not mean the five predicables are levels in the same tree as the ten categories.

### 3.4 Definition versus description

- **Definition (גדר):** genus + essential differentia.
- **Description/characterization (רושם):** genus + property, or genus + accident(s).

A property can belong to every member of a species without being part of its essence. An accident may be inseparable or separable. These distinctions must remain typed and must not be merged into one generic “attribute” edge.

### 3.5 The crucial correction for Semantic 180

There are at least three different questions:

- **Category question:** What highest category does the item or predicate belong to? (e.g. redness as quality)
- **Predicable question:** How does “red” relate to this subject/species in the particular predication? (e.g. accident rather than differentia)
- **Taxonomic question:** Where does the subject sit in a genus/species hierarchy?

These questions can concern the same example without being the same relation. For example, an apple is a substance; its redness is a quality; “red” may be predicated accidentally of this apple. The redness is not thereby a second substance inside the apple. This example is a modern explanatory application of the source's distinctions, not a quotation from Chapter X.

**Do not assert that the five predicables are ontologically prior to or higher than the ten categories.** Chapter X gives two distinct logical schemes; it does not state that the five are a superior ontological layer. Any stronger thesis must be recorded as a separate interpretation and argued independently.

---

## 4. Chapters XIII and XIV — correct scope of the logical guard

### 4.1 Chapter XIII: linguistic structure and shared-name disambiguation

Chapter XIII is not a general “contradiction detector.” It treats grammatical and linguistic building blocks used in logical expression, including word/name forms, inflection, derived and auxiliary forms, pronouns, and compound expressions. It distinguishes:

- different names for one meaning (synonymous names);
- one name used for different meanings (shared/equivocal name);
- distinct names for distinct meanings.

It then divides shared names into six modes. The precise Hebrew labels vary among the translations; the conceptual list is:
1. pure homonymy, with no shared defining feature;
2. use by agreement/univocally, where a common constitutive meaning is shared;
3. equivocal/ambiguous use, where a shared feature does not constitute the essence in each case;
4. general and particular use of one name;
5. metaphorical/borrowed use;
6. transferred use, where a name is carried from its original meaning to another.

Use Chapter XIII as a **lexical and semantic disambiguation protocol**. It can flag a term whose sense changes across sources or charts. It does not, by itself, decide whether two mathematical structures are isomorphic, whether a proposition is contradictory, or whether a geometric map is valid.

### 4.2 Chapter XIV: logos, sciences and mathematics

Chapter XIV distinguishes three senses of the relevant term (rendered in the Hebrew witnesses as הגיון/דבור and related forms):

1. the human rational faculty by which a person understands intelligibles and learns arts;
2. the intelligible content conceived by the person — inner speech;
3. the linguistic expression of that content — external speech.

The chapter describes logic as giving rules that protect thought from error and help external expression agree with inner thought, neither adding nor subtracting from it. It explicitly characterizes logic as an **instrument for the sciences**, not one of the theoretical sciences themselves.

The chapter divides theoretical philosophy into mathematical, natural and divine philosophy. It names four branches of mathematical learning:
- arithmetic;
- geometry;
- astronomy;
- music/harmonics.

This fourfold division is a source-derived classification. It is **not** identical to the project's `Calc / Geom / Sem` channels, the M1/M2/M3 historical method families, or the four TANTA layers.

### 4.3 What the three chapters can legitimately contribute to L-domain governance

| Source chapter | Source-grounded contribution | Proposed use in Semantic 180 |
|---|---|---|
| X | Predicables, categories, genus/species hierarchy, definition/description | Typed category and predication checks; prevent category/predicable/taxonomy collapse |
| XIII | Grammatical forms and six shared-name modes | Lexical sense resolution and ambiguity flags before cross-source mapping |
| XIV | Three senses of logos; logic as instrument; sciences and four mathematical branches | Separate mental content, linguistic expression and formal rule; preserve the distinction between logic as instrument and subject-domain mathematics |

The right-hand column is a project design proposal. Maimonides does not specify the Semantic 180 L-guard or the atlas transitions.

---

## 5. Mathematical distinctions that the previous draft conflated

### 5.1 Stereographic projection

The standard stereographic projection is:

`σ : S² \ {N} → ℝ²`

It is not, by itself, a map from a generic 2D Bet-plane to a 3D cube. If the intended construction starts with a planar Bet diagram and ends in a 3D representation of Aleph, define the actual map separately:

`f_B : P_B ⊂ ℝ² → C ⊂ ℝ³`

If a sphere is genuinely part of the construction, define the sphere, projection point, stereographic map and any subsequent embedding as separate stages. Do not call the composite “stereographic projection” unless it is mathematically that map.

### 5.2 Bravais lattice versus finite cubic envelope

A finite box `[0,5]^3` is a coordinate domain, not automatically a Bravais lattice. To claim a Bravais lattice, specify the three basis vectors and lattice:

`Λ = {n₁a₁ + n₂a₂ + n₃a₃ | nᵢ ∈ ℤ}`

Then define the unit cell, lattice parameters, origin, boundary conditions and which lattice points are included. Until then use “proposed cubic coordinate cell,” not “verified Bravais lattice.” “Gravitational centroid” is not justified by the supplied diagram description; use “chosen origin/reference point” unless a physical model defines mass and a gravitational field.

### 5.3 Fiber bundle

A genuine fiber bundle requires at least:
- base space (B);
- total space (E);
- projection `π:E→B`;
- typical fiber (F);
- structure group and local trivializations/transition functions, where applicable.

For the proposed floor-matrix model, define how each matrix cell maps to a base point, what the fiber over that point contains, and how neighboring trivializations relate. Until those are supplied, call `U_ALPHA_BETA` a **proposed fiber-assignment/transition map**, not an established fiber bundle.

### 5.4 Direct sum versus tensor product

`V₁ ⊕ V₂ ⊕ V₃` is a direct sum of spaces.  
`V₁ ⊗ V₂ ⊗ V₃` is a tensor product.

They encode different constructions. Select one only after defining the spaces and the intended operation. The phrase “three-alphabet tensor” must not be used as a synonym for a direct sum.

### 5.5 Wave-to-node expression

`ρ(r)=Σδ(r−rᵢ)` is, at most, a schematic discrete point measure (weights and the underlying space may also be needed). It does not itself define a physical quantization process or prove that interference creates the points. Define the wave field, boundary conditions, node-selection rule, sampling map and any weights.

### 5.6 Phase and knot invariants

- `ΔΦ=2πn` is a phase congruence condition modulo (2π), if phase is defined; it is not automatically an invariant of a chart transition.
- `ΔΦ=(2n+1)π` is a proposed half-turn/odd-π condition; no physical phase jump follows from the notation alone.
- `J_K(q)` may denote a knot polynomial (for example, the Jones polynomial), but the knot/link (K), its diagram, equivalence relation and polynomial convention must be specified.
- A knot invariant is preserved under ambient isotopy of the same knot/link. It is not automatically preserved by a wave-to-node map or by a TANTA layer transition.

### 5.7 Coordinate axes and symbolic values

The assignments `X=111`, `Y=222`, `Z=333` are symbolic coding proposals. Numerical labels do not establish orthogonality. Orthogonality requires a vector space, basis and inner product. The arithmetic identity (111+222=333) is valid, but it does not prove a geometric, semantic or historical relation among the three alphabets.

---

## 6. Chart 0 — ambient atlas (all geometry remains proposed)

**Image IDs supplied by the project description:** `Na3RzU`, `WkOGVB`, `a9sIrM`, `y4VMa0`, `jQp9Ej`.

Proposed elements:
1. **Generative plane:** a planar Bet representation with anchors `A,B,C,D,O`.
2. **3D representation:** a proposed cubic coordinate envelope with a selected origin `O=(0,0,0)=P*_0`.
3. **Floor matrix:** a proposed `21×11` ordered grid.
4. **Radial macro-atlas:** a proposed collection of local cubic cells around a central multi-layer structure.
5. **Concentric shells:** a proposed representation of TANTA layers.

No uploaded image files were attached to the latest message. The IDs above are project identifiers, not image evidence. Therefore no independent visual verification of the ten diagrams is claimed here.

### 6.1 21×11 versus 231

`21×11=231` is an arithmetic count. It does not prove that the matrix enumerates the same objects as the classical unordered pairs of 22 distinct letters:

`C(22,2)=22×21/2=231`

The equality of cardinalities does not establish equality of elements, ordering, orientation, multiplicity or a bijection. If the matrix includes both `אב` and `בא`, it cannot simply be identified with a set of unordered pairs without a quotient/reconciliation rule. The relationship remains:

`PCE_21x11 ↔ classical_231 : UNKNOWN`

The treatise *Maimonides' Treatise on Logic* does not establish the 231-gate construction; that requires its own Sefer Yetzirah source and a separate PCE sheet audit.

### 6.2 231 gates versus 230 crystallographic space groups

The proposed expression `G230 ≃ Ψ(C231)` is not currently valid as an isomorphism claim. If these are finite sets of 230 and 231 elements, no bijection exists between them. A relation, incidence structure, quotient, or map with an explicitly treated exceptional element might be investigated, but each would be a different claim and must be defined. Numerical proximity is not structural equivalence.

---

## 7. Four proposed coordinate charts

The chart/domain assignments below are project hypotheses, not claims made by Maimonides.

### Chart I — Teamim / T1

- **Proposed domain alignment:** Q + S.
- **Proposed geometry:** continuous wave/oscillation and braid/link representation.
- **Candidate objects:** spherical-harmonic expansion, phase field, knot/link representation.

Candidate expression:

`Ψ(r,θ,φ)=Σ_{ℓ,m}R_{nℓ}(r)Y_{ℓm}(θ,φ)`

Before formalization, define (n,ℓ,m), radial basis, normalization, boundary conditions, time dependence (if any), and the state space. Spherical harmonics alone do not establish a quantum interpretation. Mapping cantillation signs such as Zarka, Pashta, Etnachta or Telisha to knots/braids is a proposal until each diagram and equivalence rule is specified.

### Chart II — Nekudot / T2

- **Proposed domain alignment:** M.
- **Proposed channels:** Calc + Geom.
- **Proposed geometry:** discrete point/lattice representation.
- **Candidate symbolic axes:** X=איק/111; Y=בכ״ר/222; Z=א״ת ב״ש/333.

The five-anchor structure, `5→12→20` progression and 24-point perimeter are proposals until the exact source diagram, counting rules and object definitions are available. Do not call the axes orthogonal until a metric is defined.

### Chart III — Tagin / T3

- **Proposed domain alignment:** M + Q.
- **Proposed channels:** Geom + Sem.
- **Proposed geometry:** directed vector/crown representation between discrete and boundary layers.

Candidate expression:

`Φ : V₁ ⊕ V₂ ⊕ V₃ → W`

This is only a typed placeholder. Define each vector space, basis, dimensions, map Φ, and whether the construction is linear, multilinear or something else. `א״ל=31`, `ת״ג=403`, the association with `שב״א–סגו״ל`, and the odd-π phase condition are project-derived proposals, not statements from the Treatise on Logic.

The four “celestial resolution ranks” (letters → geometric skeleton → linked pairs → radial base points) are a proposed taxonomy. They are not yet established as a refinement order or as a mathematical resolution scale.

### Chart IV — Otiyot Mamash / T4

- **Proposed domain alignment:** M + L.
- **Proposed channels:** Sem + Logic.
- **Proposed geometry:** crystallized boundary and logical validation interface.

Candidate stability conditions:

`||∇E(P*_0)|| < ε`  
`Δ = Σᵢ(vᵢ−O) → 0`

These are not operational until (E), its domain, differentiability, norm, ε, index set, convergence parameter and interpretation of (v_i) are defined. A vector sum tending to zero requires a specified limit process; otherwise it is only a schematic balance expression.

The phrase “the lower reveals the upper” may be recorded as a proposed disclosure/dependency relation. Do not encode it as set inclusion `T1 ⊃ T2 ⊃ T3 ⊃ T4` unless actual subsets and inclusion maps are defined. Generation order, dependency, containment and interpretive disclosure are different relations.

---

## 8. Typed transitions — corrected contract

Every transition must declare source, target, mathematical type, assumptions, invariant, information loss and evidence.

| Operator | Source → target | Correct current description | Required before formalization |
|---|---|---|---|
| `f_B` | Bet plane → 3D Aleph representation | Proposed embedding/lift; not yet a stereographic projection | Explicit coordinate formula, domains, image, injectivity/surjectivity claims, metric and anchor correspondence |
| `Q_{T1→T2}` | T1 → T2 | Proposed sampling or node-extraction map | Wave/state definition, node criterion, sampling scale, boundary conditions and loss profile |
| `T_{T2→T3}` | T2 → T3 | Proposed coupling of three symbolic/vector channels | Spaces, basis, operation (⊕ or ⊗), map Φ, codomain and proof obligations |
| `F_{fiber}` | 21×11 base → proposed 3D state space | Proposed fiber assignment/lift | Base B, total E, projection π, fiber F, local trivializations and transition functions |
| `G_L` | T4 representation → validation result | Proposed project guard using source-aware logical checks | Typed predicates, chapter/source references, error classes, guard semantics and test cases |

### 8.1 What the L-guard may check

- **Chapter X check:** distinguish category membership, predicable role, taxonomic level and definition/description structure.
- **Chapter XIII check:** detect lexical ambiguity, homonymy, metaphorical or transferred use, and translation variants.
- **Chapter XIV check:** distinguish rational faculty, inner content and external expression; preserve logic as an instrument rather than reclassifying it as one of the mathematical sciences.
- **Modern formal check:** separately validate map types, dimensions, invariants, assumptions and proofs. This is modern mathematics, not a rule stated in the medieval text.

The L-guard may reject a cross-chart claim when its source sense or mathematical type is unresolved. It must not claim that Chapters X, XIII or XIV explicitly prescribe these atlas transitions.

---

## 9. TANTA and atlas relations — avoid false nesting

The labels T1=Teamim, T2=Nekudot, T3=Tagin and T4=Otiyot Mamash form the project's proposed four-layer TANTA organization. The Treatise on Logic does not define TANTA and does not validate these four layers as nested manifolds.

Use separate relation types:
- `CONTAINS` — only when literal set/spatial containment is defined;
- `FOLIATES` — only when a foliation and its leaves are mathematically specified;
- `PROJECTS_TO` — for an explicit map;
- `FIBERS_OVER` — for a defined bundle projection;
- `GENERATES` — for a defined construction process;
- `REVEALS` — for the interpretive “lower reveals upper” relation;
- `DEPENDS_ON` — for a dependency relation.

Do not encode all of these as a single edge or as the same `⊃` symbol.

---

## 10. YAML machine-readable record (valid YAML)

```yaml
atlas:
  id: S180_MULTIDIMENSIONAL_ATLAS_V1
  version: "0.2"
  status: PROPOSAL
  target:
    repository: Quadruple-Multilevel-projection-project/WANGA-LAB
    branch: feature/s180-mathematical-meaning-language-v1
    pull_request: 231
  representation:
    primary: coordinate_atlas
    secondary: typed_graph_index
    graph_replaces_geometry: false
  source_basis:
    maimonides_treatise:
      status: VERIFIED_SOURCE
      uploaded_edition: HebrewBooks_org_39019.pdf
      witnesses: [Arabic, Ibn_Tibbon_Hebrew, Ahitub_Hebrew, Vivas_Hebrew]
      chapters: 14
      reported_terms: 175
      chapter_x: [five_predicables, ten_categories, taxonomy, definition_description]
      chapter_xiii: [grammar, lexical_classes, six_shared_name_modes]
      chapter_xiv: [three_logos_senses, logic_as_instrument, four_math_branches]
    source_to_atlas_equivalence: NOT_CLAIMED
  ambient_space:
    planar_base:
      label: Bet_anchor_plane
      coordinates: UNKNOWN
      anchors: [A, B, C, D, O]
      status: PROPOSAL
    spatial_representation:
      label: Aleph_3D_cell
      coordinate_bounds: [[0.0, 5.0], [0.0, 5.0], [0.0, 5.0]]
      origin: [0.0, 0.0, 0.0]
      lattice_type: UNKNOWN
      bravais_basis: UNKNOWN
      status: PROPOSAL
    floor_matrix:
      dimensions: [21, 11]
      ordering: ordered
      relation_to_classical_231: UNKNOWN
    crystallographic_relation:
      proposed_space_group_count: 230
      proposed_gate_count: 231
      isomorphism_claim: REJECTED_PENDING_REDEFINITION
  charts:
    - id: Chart_I_Teamim_T1
      domains: [Q, S]
      status: PROPOSAL
      geometry: continuous_wave_and_link_model
      equations: UNFORMALIZED
    - id: Chart_II_Nekudot_T2
      domains: [M]
      status: PROPOSAL
      geometry: discrete_point_or_lattice_model
      symbolic_axes:
        X: 111
        Y: 222
        Z: 333
      orthogonality: NOT_ESTABLISHED
    - id: Chart_III_Tagin_T3
      domains: [M, Q]
      status: PROPOSAL
      geometry: vector_coupling_model
      map_phi: UNDEFINED
      phase_jump: UNVERIFIED
    - id: Chart_IV_Otiyot_Mamash_T4
      domains: [M, L]
      status: PROPOSAL
      geometry: boundary_and_validation_interface
      stability_function: UNDEFINED
  bundle:
    status: NOT_FORMALIZED
    base_space: UNDEFINED
    total_space: UNDEFINED
    projection: UNDEFINED
    fiber: UNDEFINED
    structure_group: UNDEFINED
    local_trivializations: UNDEFINED
  transitions:
    stereographic_projection:
      status: NOT_CLAIMED
      standard_type: "S2_without_N_to_R2"
      bet_to_aleph_map: UNDEFINED
    wave_to_node: UNDEFINED
    three_channel_coupling: UNDEFINED
    fiber_lift: UNDEFINED
    logical_guard: PROPOSAL
  logical_governance:
    chapter_x:
      source_scope: [predicables, categories, taxonomy, definition, description]
      atlas_use: PROPOSAL
    chapter_xiii:
      source_scope: [linguistic_forms, shared_name_modes]
      atlas_use: PROPOSAL
    chapter_xiv:
      source_scope: [logos_senses, logic_as_instrument, sciences, four_math_branches]
      atlas_use: PROPOSAL
    guard_states:
      PASS: specified_check_passed
      LOCK: freeze_or_hold
      ABSTAIN: insufficient_or_conflicting_evidence
  evidence:
    ten_image_readback: NOT_AVAILABLE
    pce_21x11_source_readback: NOT_AVAILABLE_IN_THIS_UPDATE
    runtime_implementation: NOT_BUILT
    tests: NOT_RUN
```

---

## 11. Acceptance gates and promotion rules

A chart, relation or operator may be promoted only when its own proof obligations are met.

1. **Source gate:** exact source file, witness/edition, chapter/page/region, and faithful extraction.
2. **Semantic gate:** source term, normalized term, sense, subject and relation are distinguished.
3. **Type gate:** domain, codomain, object types, units and coordinate conventions are explicit.
4. **Geometry gate:** maps, boundaries, metric, topology and coordinate transformations are defined.
5. **Bundle gate:** base, total space, projection, fiber and local trivializations are specified.
6. **Invariant gate:** preservation is stated as a theorem or tested property under explicit assumptions.
7. **Loss gate:** information discarded or made non-invertible by the transition is recorded.
8. **Counterexample gate:** plausible failure cases and counterexamples are recorded.
9. **Implementation gate:** implementation and tests are reported separately from mathematical formalization.
10. **Human decision gate:** unresolved historical or semantic interpretation remains with the project owner; the system must not silently decide it.

### Current status

- Maimonides source distinctions in Chapters X, XIII and XIV: `EXTRACTED_FROM_UPLOADED_EDITION`; Hebrew witness collation still open.
- Four-chart TANTA atlas: `PROPOSAL`.
- Fiber-bundle formalization: `NOT_FORMALIZED`.
- Bet-to-Aleph map: `UNDEFINED`.
- 21×11 ↔ classical 231: `UNKNOWN`.
- 230 ↔ 231 structural correspondence: `NOT_ESTABLISHED`; the current isomorphism claim is withdrawn.
- Ten image read-back: `NOT_AVAILABLE`.
- Runtime implementation and tests: `NOT_BUILT` / `NOT_RUN`.

---

## 12. Architecture links

- [WANGA-LAB PR #231](https://github.com/Quadruple-Multilevel-projection-project/WANGA-LAB/pull/231)
- [M-domain README](../README.md)
- [Master index](../architecture/MASTER_INDEX_V0_2.md)
- [14-chapter / 175-term inventory](../methods/method_3/chapters01_14_term_inventory.md)
- [Chapter X: five predicables and ten categories](../methods/method_3/chapter10_five_universals_ten_categories.md)
- [PCE 231 enumeration audit](../verification/231_gate_enumeration_audit.md)

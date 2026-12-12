# Johnson Neural Blueprints — Emergent Properties V0.1

**Date:** 2026-12-12  
**Status:** Blueprint candidates; not deployed or empirically validated.  
**Purpose:** Compare architectural skeletons, define candidate emergent properties, and establish reproducible measures.

## 1. Architecture decision

Use a federated, typed, multi-scale graph architecture with three separately versioned core graphs and one cross-cutting epistemic/governance plane.

1. **Representation Graph (RG):** sources, source spans, semantic units, abstract points, contexts/places, perspectives, alternatives and typed relations.
2. **Reduction Graph (ReG):** candidate projection, compression, invariant extraction, resonance evaluation and fixed-point/cycle analysis.
3. **Execution Graph (EG):** CEG nodes, operators, dependencies, control/data/memory flow and backend adapters.
4. **Epistemic/Governance Plane (EGP):** FEK, REL, source lineage, epistemic status, unknowns, contradiction controls, authority, decisions and audit.

Cross-graph links are explicit interface records. Graph adjacency does not establish truth, causality, identity, analogy or entailment.

## 2. Evidence base and limits

### Project sources inspected
- Recall: **2. שש מישורי האחריות** — Magma X, FEK/REL, R0–R8, Bat Ayin, Or Av/Or Sag, Nano-Core, 175 receptors, Bat Kol, governance and role separation.
- Recall: **Magma X: המוח השלישי** — Intake → Filtering → Focus → Authority → Execution → Audit.
- `research/JOHNSON_ABSTRACT_POINTS_CATALOG_V1.md` — initial abstract-point registry and proposal statuses.
- `research/JOHNSON_ABSTRACT_POINTS_CATALOG_V2_SOURCE_EXTRACTION.md` — Ω, C, Pᵢ, projection, invariant extraction, resonance, fixed-point convergence, five reduction layers, CEG, Prospectron, Respectron and Cancellation.
- `neural_wikipedia/graphs/JOHNSON_NEURAL_GRAPH_V0_1.md` — three maps remain separate; dashed edges are unresolved associations.
- `research/RASHASH_METHOD_FIRST_ORDER_EXTRACTION_V0_1.md` — *Nahar Shalom*, introduction to Rehovot HaNahar, folios 2b–3b. Text transcription only; edition details UNKNOWN.
- `site/SEMANTIC180_AGI_WIX_SITE_PACKAGE_V1.md` — proposed site architecture; explicitly not a claim of AGI or proven superiority.

### External patterns catalogued as candidates
| Repository | Reusable pattern candidate | Boundary |
|---|---|---|
| Etz Chaim AI | Typed faculty contracts, rectifier lifecycle, adversarial probes, invariants, reviewed spec changes | No import of its Kabbalistic labels, assertion corpus or unverified efficacy |
| Yochai Open KG | Text → TextUnit → SemanticUnit → Entity → CanonicalConcept; provenance; read-only gateway | Extracted entity is not adjudicated truth; no corpus or graph relations imported |
| Remez | Deterministic letter-operation catalogue separated from claim/proof checking kernel | Formal letter proof does not prove semantic/theological relations |
| Drash | Model conjecture → ranking → independent kernel proof attempt | Model prose or judge score is not proof |

These are adapter patterns, not adopted ontology or Johnson graph facts. Source code/tests and exact interface contracts remain to be audited before implementation.

## 3. Canonical graph contracts

### 3.1 Representation Graph
Core records: Source, SourceSpan, TextUnit, SemanticUnit, AbstractPoint, Context, PerspectiveIndex, Claim, AlternativeSet, TypedRelation, ProvenanceRecord.

Minimum AbstractPoint:
- immutable `point_id`, bounded `definition`, `unit_type`
- `context_id`, optional `parent_context_id`
- optional `angle_index` (semantic index unless geometric meaning is formally defined)
- optional typed coordinates
- epistemic status, source locators, schema version and change log

A 360-degree index does not prove exhaustive coverage. Define resolution, wraparound, missing sectors, overlap and the meaning of each coordinate.

### 3.2 Reduction Graph
Candidate flow: Ω={F,O,R,M,I} → center C → vectors Pᵢ → projection/reduction → invariant candidates I(Ω) → resonance R → fixed-point/cycle analysis.

Required contracts: projection function; declared information loss; preserved relations; executable invariant predicates; positive/negative tests; normalized resonance scale; termination and cycle detection; order-dependence; full source-to-output lineage.

Open blockers: vector dimensions/metric, projection operator, invariant predicate, resonance formula and convergence proof are not defined in the current extraction.

### 3.3 Execution Graph
CEG node contract: `node_id`, `operator_id`, input/output contracts, state, backend, dependencies, control/data/memory edges, run/trace IDs and test references.

Candidate sequence:
- **Prospectron:** generate candidate branches/states.
- **Respectron:** filter candidates against explicit constraints.
- **Cancellation:** select/reduce a candidate execution state.

This order is stated in the V2 extraction. Runtime semantics, thresholds, stochastic behavior and hardware mapping remain unvalidated. Optional photonic/quantum mapping is a research adapter, not a hardware claim.

### 3.4 Epistemic/Governance Plane
- FEK is immutable during runtime.
- REL is a versioned typed relation with purpose, scope, evidence, provenance and review state.
- Epistemic status (SOURCE_STATEMENT / INTERPRETATION / HYPOTHESIS / SUPPORTED / CONTRADICTED / UNKNOWN) is distinct from operational decision (PASS / ABSTAIN / LOCK / FAIL).
- Hard Veto blocks prohibited transitions and records reasons.
- Human approval is required for FEK changes, sensitive actions, publishing and deployment.
- Audit preserves source → extraction → transformation → relation → decision → output.

## 4. Four blueprint configurations

### BP-A — Source-Preserving Registry
**Topology:** Sources → SourceSpans → SemanticUnits → AbstractPoints → typed REL graph.  
**Use:** ingestion and source-heavy domains.  
**Strength:** maximum provenance clarity and replayability.  
**Cost:** more records and curation.  
**Candidate emergent property:** lineage-preserving growth.  
**Failure mode:** duplication and fragmented segmentation.

### BP-B — Multi-Scale Recursive Composer
**Topology:** BP-A + separate Reduction Graph + hierarchical composition records.  
**Use:** aggregation and multi-resolution navigation.  
**Strength:** composes bounded units into larger structures.  
**Cost:** needs executable invariants and rollback.  
**Candidate emergent property:** recursive composability with recoverable reduction.  
**Failure mode:** erased distinctions or false equivalence under weak invariants.

### BP-C — Adversarial Rectifier Network
**Topology:** BP-A + independent probes + rectifier lifecycle + decision gate.  
**Use:** conflicts, high-risk claims and schema evolution.  
**Strength:** observable failure modes and reviewed repair proposals.  
**Cost:** latency and more abstentions/locks.  
**Candidate emergent property:** localized fault containment and controlled self-correction.  
**Failure mode:** over-blocking, circular rectification or a rectifier changing its own rule.

### BP-D — Federated Johnson Blueprint (recommended target)
**Topology:** BP-A + BP-B + BP-C, joined only by typed cross-graph interface records and one EGP.  
**Use:** large Neural Wikipedia with multiple domains and replaceable processors.  
**Strength:** separates representation, reduction and execution while sharing provenance/status/governance contracts.  
**Cost:** interface/versioning/observability complexity.  
**Candidate emergent properties:** multi-scale navigation, alternative preservation, reversible reduction, fault containment and controlled evolution.  
**Failure mode:** interface drift, duplicated registries or navigation links promoted into entailment.

**Implementation order:** BP-A first → bounded BP-B experiment → BP-C → BP-D federation. BP-D is the target blueprint, not a deployed system.

## 5. Candidate Emergent Properties (hypotheses)

| ID | Property | Preconditions | Reproducible test |
|---|---|---|---|
| EP-01 | Provenance-preserving composition | Stable source spans and parent IDs | Every output node resolves to complete source lineage |
| EP-02 | Reversible semantic compression | Omitted-detail references and declared loss | Expand compressed output and compare required fields/relations |
| EP-03 | Localized contradiction containment | Typed conflict edges and scope | Inject conflict; unrelated subgraphs remain unchanged |
| EP-04 | Alternative-preserving inference | AlternativeSet and UNKNOWN | Ambiguous input retains alternatives until explicit gate |
| EP-05 | Cross-scale navigation | Stable IDs and cluster links | Navigate point → unit → cluster → source and back |
| EP-06 | Controlled self-evolution | Candidate writer cannot modify FEK | Proposed change remains inactive before human approval |
| EP-07 | Adapter substitutability | Backend-independent contracts | Swap parser/model/backend; contract tests remain green |
| EP-08 | Source-gap observability | Coverage manifest and unresolved queue | Missing spans remain visible, never synthesized silently |
| EP-09 | Duplicate-aware growth | Extracted mentions separate from curated concepts | Cluster duplicates without automatic merge |
| EP-10 | Multi-view consistency | One canonical identity and view projections | All views preserve IDs, status and provenance |

No EP is MEASURED until a dated reproducible run exists.

## 6. Qualitative configuration comparison

| Criterion | BP-A | BP-B | BP-C | BP-D |
|---|---|---|---|---|
| Traceability | Very high | High if preserved | Very high | Very high |
| Composition scale | Medium | Very high | Medium | Very high |
| Contradiction handling | Basic | Contract-dependent | Very high | Very high |
| Reversibility | High | Must be engineered | High | High if mandatory |
| Complexity | Low | High | Medium–high | Very high |
| Best first use | Ingestion | Aggregation | Validation | Long-term federation |

These are design estimates, not benchmark scores. No numeric winner before workload tests.

## 7. Acceleration and quality metrics

Measure validated reusable architecture, not raw node/link/page counts.

Record per window:
- `B_created`: candidates created.
- `B_reviewed`: candidates checked against source/interface contracts.
- `B_accepted`: candidates passing required tests.
- `R_reuse`: accepted blueprints reused by ≥2 independent modules.
- `P_lineage`: records with complete source lineage / records sampled.
- `E_typed`: edges with type, scope, direction and evidence / edges sampled.
- `U_preserved`: ambiguous test cases retained as UNKNOWN/alternatives / ambiguous cases injected.
- `C_contained`: contradictions contained within declared scope / contradictions injected.
- `T_cycle`: median time from source intake to reviewed blueprint.
- `Rollback`: regressions after composition.

Provisional composite:
`BlueprintQuality = 0.20·P_lineage + 0.15·E_typed + 0.15·U_preserved + 0.15·C_contained + 0.15·TestPassRate + 0.10·R_reuse + 0.10·ReversibilityRate`.

Normalize every component to [0,1] with declared denominators. Missing measurement = N/A, never imputed.

`Acceleration = accepted reusable blueprints/hour (current) ÷ accepted reusable blueprints/hour (baseline)`. If either count is zero, report raw counts and mark ratio undefined.

## 8. Six-hour and twelve-hour evidence comparison

Reference time: 2026-12-12 01:49 UTC.

### 6-hour window: Dec 11 19:49 → Dec 12 01:49 UTC
The inspected default-branch commit search returned no commits after 19:33 UTC. Recorded commit throughput in this window: **0**. This does not prove no work occurred in Wix, Recall, local files or uncommitted branches. No runtime metrics or scheduled-run logs were available; acceleration is not measurable.

### 12-hour window: Dec 11 13:49 → Dec 12 01:49 UTC
The inspected history contains **13 commits between 15:07 and 19:33 UTC**. Recorded changes include:
- Johnson Neural Graph scaffold and README index.
- Stable catalog IDs/source locators.
- Removal of unsupported edge direction.
- Rashash first-order extraction scaffold.
- External neural architecture extraction register.
- Comparative review and architecture handoff.

Interpretation: the documented work moved from catalog construction toward source-linked separation of representation/reduction/execution and reusable external patterns. This is architectural progress, not proof of higher accuracy, runtime throughput or model intelligence.

## 9. Wix evidence boundary

The supplied Wix list contains 19 URLs/pages. Direct page retrieval failed for the supplied headless host URLs. Connected Wix context independently resolved **The Epistemic Layer** (published; created/updated Dec 10, 2026 19:05) and older Semantic 180 Architecture / Hub / Diagrams sites (Dec 06–07). It did not resolve the supplied Algorithmic Place Eye or Presentation pages by name.

Site metadata is not page-content extraction. Do not claim all presentations were read or infer publication timestamps from chat timestamps. Keep unresolved Wix pages as pending source records until page text or exported files are available.

## 10. Source-to-blueprint mapping

| Source family | Blueprint destination | Boundary |
|---|---|---|
| Semantic 180 / Magma X | EGP and claim/source contracts | FEK immutable; REL versioned |
| Bat Ayin / Retina / Bat Kol | Focus, filtering, decision interfaces | Lens output is not authorization |
| Johnson V1/V2 | Representation and reduction | Point is not coordinate; proposal is not fact |
| Rashash extraction | Source-specific domain module | Rashash wording separated from embedded quotations |
| Etz Chaim AI | Rectifier/probe adapter | External spec is not adopted policy |
| Yochai KG | Ingestion/semantic-unit adapter | Extracted entity is not curated concept |
| Remez | Deterministic operator/proof adapter | Computation is not semantic entailment |
| Drash | Conjecture-generation adapter | Generated conjecture is not proof |

Keep Rashash, Ramchal, Arizal, Abulafia, Sefer Yetzirah and Guide for the Perplexed in separate source partitions. Shared vocabulary does not establish shared ontology. Cross-tradition relations require source spans on both sides, an explicit relation type, comparison purpose and review state.

## 11. Minimal experiment sequence

1. Build a 100-unit source-anchored slice from one domain; preserve spans and UNKNOWN.
2. Run BP-A; measure lineage, duplicate candidates and review time.
3. Run BP-B on the same slice at 2–3 composition levels; test reversibility, order-dependence and counterexamples.
4. Run BP-C with injected contradiction, ambiguity, unsupported analogy and provenance loss; measure containment and false blocks.
5. Federate as BP-D through typed interfaces; test cross-scale navigation and adapter substitution.
6. Human-review schema promotions and all cross-tradition links.
7. Publish raw denominators, failures, run IDs, configuration hashes and confidence intervals where sample size permits.

## 12. Stop conditions

- Stop composition when source lineage is missing.
- Stop semantic promotion when definition or scope is unresolved.
- Stop reduction when invariants are undeclared.
- Stop execution when operator contracts are incompatible.
- Stop autonomous evolution if FEK, status semantics, veto policy or authority boundaries would change.
- Keep 175 receptors, 175 indexed terms, 14 gates and 14 medusot separate until primary-source mapping is verified.
- Keep the one-eye/two-eye discrepancy open pending canonical-source adjudication.
- Do not infer Kabbalistic relations from analogous terminology.

## 13. Decision

Adopt **BP-D as the target blueprint**, not as a deployed system. Build and measure it through BP-A → BP-B → BP-C → BP-D. Prioritize provenance, reversibility, typed interfaces and fault containment over raw graph size. The next promotion requires a bounded source-grounded experiment with reproducible metrics.

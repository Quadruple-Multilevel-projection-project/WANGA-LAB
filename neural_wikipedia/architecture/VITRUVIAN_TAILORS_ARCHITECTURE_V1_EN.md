# Vitruvian Tailors Architecture (VTA) — Domain-Specific Tailoring Subsystem within AoA

**ID:** VITRUVIAN_TAILORS_ARCHITECTURE_V1_EN  
**Version:** 1.0 — design specification  
**Location:** Neural Wikipedia → Architecture  
**Status:** SPECIFIED. The Tailor's Kit Generator and Scissors Unit are not yet implemented and verified.

## 1. Definition

The Vitruvian Tailors Architecture (VTA) is a domain-specific architectural tailoring subsystem within Semantic 180's Architecture of Architectures (AoA), an infrastructure intended to support the development of advanced Artificial General Intelligence (AGI). VTA derives a subject-specific architecture from a source-grounded, differentiated understanding and from learning requirements diagnosed upstream by the Cognitive Kernel and RDMS. VTA is not AoA itself, is not the Cognitive Kernel, and is not a universal template or a graph engine that interprets one graph by overlaying a second graph.

VTA begins with the subject and its sources. It builds a faithful description of manifestations described in words, extracts — only to the extent supported by sources — an account of the internal mechanism, connects the two without erasing their differences, and only then derives requirements, structure, components, and interfaces.

**Operational definition:** VTA accepts a subject and sources, produces a traceable understanding envelope, derives a subject-specific Blueprint, and additionally generates a Tailor's Kit: a dedicated set of tools required to derive, assemble, validate, and maintain that architecture.

## 2. Four entities that must remain distinct

1. **VTA:** the meta-system that understands the subject and determines which operations and tools are required.
2. **Blueprint / Pattern:** the structural specification for the domain-specific architecture.
3. **Generated Tailor's Kit:** an artifact produced by VTA for a particular Blueprint; it is not a fixed toolbox assumed in advance.
4. **Johnson Scissors Unit:** the central cutting operator within VTA. “Johnson” is a project working term; no historical invention claim is made.

VTA generates both a Blueprint and a Tailor's Kit specification. The Kit may contain suitable existing tools, adapted tools, and newly designed tools. It is specific to a Blueprint and version and may evolve independently while retaining its lineage. The Scissors are not the entire Kit; they are the derivation unit.

## 3. Two descriptions — not a graph explaining another graph

### 3.1 Manifest Graph
The semantic description of manifestations as they appear in the source: terms, names, phenomena, states, actions, distinctions, and relationships described in words. It is a structured representation of source-described semantics, not a claim that reality itself is a computer graph. Every node and relation retains source, location, context, and epistemic status. Unsupported relations remain interpretations/proposals or UNKNOWN.

### 3.2 Internal Mechanism Description
A separate description of internal operation as stated or cautiously derived from sources. It is not “a graph that explains the graph” and may not overwrite the manifestation description. Depending on the source and domain, it may be text, an action sequence, constraints, dependencies, a process diagram, or a formal model. If the source does not describe an internal mechanism, do not invent one: record UNKNOWN or NOT_SPECIFIED.

### 3.3 Integrated Understanding Envelope
The connection preserves what is described; how the source describes the mechanism; which relations connect the descriptions; the source of each statement; and what is source semantics, interpretation, or unknown. This is integration with explicit boundaries, not a merge that erases distinctions.

## 4. Derivation principle — tailoring from the subject

**Do not derive an architecture before a sufficiently grounded understanding envelope exists, based on the manifestation description and the available internal-mechanism description, while preserving sources, context, relations, boundaries, and unknowns.**

Tailoring cycle: (1) Measure sources, versions, contexts, requirements, constraints, and use cases; (2) distinguish terms, manifestations, states, actions, relations, boundaries, and ambiguities; (3) cut semantic/functional units without severing provenance or essential relations; (4) pattern components, responsibilities, interfaces, flows, constraints, and metrics; (5) generate the Kit by selecting, adapting, or designing tools; (6) assemble; (7) validate fit; (8) revise and version without overwriting history.

## 5. Johnson Scissors Unit

The Scissors are a controlled derivation unit, not a text summarizer or arbitrary sentence splitter.

**Operations:** identify source spans and context; extract units of meaning (term, manifestation, state, action, relation, condition, exception, or UNKNOWN); detect boundaries between manifestation and mechanism descriptions; distinguish source semantics, interpretation, and engineering proposal; identify dependencies and preserve cross-boundary relations; detect possible duplicates without automatic merging; produce Blueprint derivation units; and report what was separated, why, from which source, and which links were retained.

**Invariants for every Cut:**
- `source_traceability` — source and location for every unit, or `UNKNOWN_SOURCE`.
- `context_retention` — retain context required for understanding.
- `relation_preservation` — never silently discard essential relations.
- `distinction_integrity` — do not merge explicit distinctions without justification and authorization.
- `no_analogy_as_identity` — analogy is not identity.
- `uncertainty_preservation` — UNKNOWN remains UNKNOWN.
- `reversible_cut` — source units and cut structure can be reconstructed.
- `versioned_decision` — every cutting decision is recorded and comparable.

Each Cut Unit contains: `unit_id`, `source_ref`, `source_span`, `context_ref`, `unit_type`, `semantic_status`, `relations`, `boundary_notes`, `confidence`, `unknowns`, `derivation_operation`, and `version`.

## 6. Tailor's Kit Generator

An independent VTA module. It receives a Blueprint and implementation requirements and produces a toolset dedicated to that pattern.

**Workflow:** read requirements; derive required operations; map them to technical capabilities; search an approved tool catalogue; assess I/O contracts, domain fit, performance, licensing, security, provenance, and version compatibility; select a decision; create missing tool specifications; generate code/adapters only from approved templates; run tests; package and version the Kit.

**Kit item types:** Tool Specification, Adapter, Parser/Extractor, Validator, Connector, Test Pack, Runbook, Policy/Capability Manifest, and Generated Code Artifact (only when an approved backend exists).

| Decision | Meaning | Condition |
|---|---|---|
| `REUSE` | Use an existing tool | Its contract covers the Blueprint requirements |
| `ADAPT` | Adapter/extension | The tool partially fits and the gap is bounded |
| `BUILD` | Design a new tool | No suitable tool exists and the capability is specified |
| `BLOCK` | Stop generation | A source, permission, requirement, backend, or test is missing |

The generator cannot claim a tool was created or tested without an artifact and actual test result. A tool specification does not authorize code execution.

## 7. Relationship to Semantic 180 and WANGA-X

VTA does not replace WANGA-X or create a competing Blueprint engine. It is a semantic/domain derivation layer that feeds structured requirements into the existing Blueprint engine and adds Tailor's Kit generation.

- **Semantic 180:** sources, context, distinctions, Manifest Graph, mechanism description, understanding state, and UNKNOWN.
- **Johnson Scissors:** controlled cutting and preservation of units and relations.
- **WANGA-X:** requirement normalization, required-computation derivation, candidate strategy comparison, and Blueprint IR generation.
- **Tailor's Kit Generator:** dedicated toolset generation.
- **NTM / Rational Logic:** critique, ranking, and decisions under existing contracts and permissions.
- **Model Fabric:** model/compute resource catalogue; no endpoint is assumed active without a check.
- **Evidence / Provenance:** sources, decisions, hashes, tests, and versions.
- **Reversible Build Frames:** snapshots, pause, inspect, rollback, rebuild, and commit.

```mermaid
flowchart TD
  S["Subject and sources"] --> M["Manifest Graph"]
  S --> H["Internal Mechanism Description: source-supported only"]
  M --> U["Integrated Understanding Envelope"]
  H --> U
  U --> J["Johnson Scissors Unit"]
  J --> R["Traceable requirements and cut units"]
  R --> W["WANGA-X Requirement / Computation Derivation"]
  W --> B["Architecture Blueprint / IR"]
  B --> K["Tailor's Kit Generator"]
  K --> T["Dedicated Tailor's Kit"]
  B --> A["Assembly / Materialization Plan"]
  T --> A
  A --> V["Validation & Evidence"]
  V --> C["Versioned Build / Commit"]
  V --> X["Revise / Rollback / Re-derive"]
  X --> J
```

The diagram describes proposed responsibility boundaries, not verified implementation.

## 8. End-to-end protocol

| Stage | Input | Operation | Output | Gate |
|---|---|---|---|---|
| P0 Intake | Sources/request | Record source, version, permission, scope | Source Envelope | Source identified or explicitly missing |
| P1 Describe | Sources | Extract manifestations and separate mechanism description | Dual Description | Layers are not conflated |
| P2 Integrate | Both descriptions | Connect relations and preserve boundaries | Understanding Envelope | Source/status for each relation |
| P3 Cut | Understanding Envelope | Controlled derivation | Cut Manifest | Invariants pass |
| P4 Derive | Cut Manifest and requirements | WANGA-X derives capabilities/candidates | Blueprint IR | Requirement coverage and dependencies |
| P5 Kit | Blueprint IR | Select/generate tools | Tailor Kit Manifest | Explicit decision for every tool |
| P6 Assemble | Blueprint + Kit | Approved assembly | Build Artifact | Permissions and dependencies valid |
| P7 Validate | Build + tests | Structural, semantic, operational, and security tests | Validation Report | Acceptance criteria pass |
| P8 Commit | Validated report | Save version | Versioned Architecture | Hash and provenance |
| P9 Evolve | Changed requirement/source | New branch, rollback, or re-derivation | New Build Lineage | History preserved |

A failed gate stops the process and reports what is missing; the system does not proceed as if validation passed.

## 9. Proposed API contracts

**These are design proposals only — not existing or deployed endpoints.** Proposed base path: `/api/v1`; HTTPS; JSON; UUIDs; every write includes `Idempotency-Key`; every object includes `schema_version`, `created_at`, `source_refs`, and `status`.

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/subjects` | Create subject and source envelope |
| POST | `/subjects/{id}/descriptions` | Store Manifest and Mechanism separately |
| POST | `/subjects/{id}/understanding` | Integrated understanding envelope |
| POST | `/derivations` | Run Johnson Scissors |
| GET | `/derivations/{id}` | Derivation log and Cut Manifest |
| POST | `/blueprints` | Send requirements to WANGA-X |
| POST | `/tailor-kits` | Generate toolset from Blueprint |
| GET | `/tailor-kits/{id}` | Read manifest |
| POST | `/builds` | Plan/execute approved assembly |
| POST | `/validations` | Run tests |
| POST | `/builds/{id}/rollback` | Create recovery branch |
| GET | `/lineage/{id}` | Source→derivation→Blueprint→Kit→Build |

Example derivation request:

```json
{
  "schema_version": "1.0",
  "subject_id": "SUBJECT-UUID",
  "understanding_id": "UNDERSTANDING-UUID",
  "source_policy": "preserve_all_distinctions",
  "unknown_policy": "retain_unknown",
  "requested_outputs": ["blueprint", "tailor_kit_manifest"],
  "constraints": {
    "allow_generated_code": false,
    "require_human_approval_before_build": true,
    "preserve_reversible_history": true
  }
}
```

## 10. Data model

Keep separate, linked entities: `SourceRecord`; `ManifestNode` / `ManifestRelation`; `MechanismElement`; `UnderstandingEnvelope`; `CutUnit` / `CutOperation`; `Requirement` / `Capability`; `Blueprint`; `TailorKit` / `ToolArtifact`; `BuildFrame`; `ValidationReport`.

Do not merge records merely because their names are similar. A merge requires semantic identity evidence or a documented human decision.

## 11. Metrics and acceptance tests

Metrics: Source Coverage; Distinction Preservation; Relation Preservation; Unknown Integrity; Requirement Coverage; Kit Fit; Build Reproducibility; Safety/Permission Compliance; Cost/Latency.

Mandatory tests: (1) similar but non-identical source terms are not automatically merged; (2) an unspecified mechanism remains UNKNOWN; (3) a cross-boundary relation survives in the Cut Manifest; (4) an existing tool that fails its contract is not selected as REUSE; (5) a new tool without an approved backend remains SPECIFIED_NOT_BUILT; (6) rollback creates a new branch and preserves previous frames; (7) a changed requirement produces a new Blueprint with an explained delta; (8) an output that does not cover a requirement fails validation.

## 12. Recommended implementation technologies

Initial recommendations; final selection depends on experiments, security, and compatibility.

| Layer | Technology | Use |
|---|---|---|
| API | Python 3.11+ / FastAPI / Pydantic | REST, validation, OpenAPI |
| Blueprint | Extend `wanga_x_v1` | Reuse normalization, ranking, Blueprint IR |
| Source/files | PostgreSQL + object storage | Sources, versions, metadata |
| Relations | PostgreSQL; graph DB only if needed | Explicitly typed relations |
| Search | PostgreSQL FTS; vector index only for validated tasks | Text/vector search |
| Queues | Redis Streams or RabbitMQ | Long jobs, retries, events |
| Packaging | OCI images / ZIP manifests | Kit packaging |
| Tests | pytest + JSON Schema + contract tests | Unit, structure, contracts |
| Provenance | SHA-256 + signed manifests | Integrity and traceability |
| CI | GitHub Actions | lint, tests, schema validation |
| Observability | OpenTelemetry + structured logs | traces, metrics, audit |

**Integration rule:** Do not duplicate WANGA-X. Add an adapter that converts the Cut Manifest and domain requirements into the input format accepted by the existing engine, and record the conversion. According to existing WANGA-X documentation, the engine generates a Blueprint and checks structure; it does not train weights or create endpoints. Neural materialization remains blocked without a verified backend.

## 13. Permissions and safety

A tool specification does not authorize execution. Code generation requires an approved backend, sandbox, security review, and tests. Installation/deployment requires explicit approval. External actions or equipment control require dedicated scopes and permissions. Never commit secrets to Git. Record each action with actor, scope, input/output hashes, and result. UNKNOWN, NOT_SPECIFIED, BLOCKED, and NOT_VERIFIED are valid states, not success.

## 14. Vitruvian principles

“Vitruvian” is used as an evaluation frame inspired by three principles in the Vitruvian tradition:
- **Firmitas — durability:** consistency, resilience, traceability, boundary preservation.
- **Utilitas — utility:** fit to requirement and role.
- **Venustas — harmony:** coherence, clarity, balanced component relationships.

These are historically inspired evaluation criteria; this is not a claim that Vitruvius formulated VTA.

## 15. Knowledge and implementation boundaries

This document specifies a proposed architecture and implementation contracts. It does not prove that the Tailor's Kit Generator, Scissors, API, or tool generation already exist.

Statuses: CONCEPT, SPECIFIED, PROTOTYPED, BUILT, TESTED, VERIFIED, DEPLOYED.

At document creation:
- WANGA-X Blueprint Engine V1: documented experimental prototype.
- VTA: SPECIFIED.
- Johnson Scissors Unit: SPECIFIED AS DESIGN CONCEPT; implementation not verified.
- Tailor's Kit Generator: SPECIFIED; not implemented.
- APIs: PROPOSED CONTRACTS; not deployed.
- Neural materialization: blocked under current WANGA-X boundaries until a verified backend exists.

## 16. Phased implementation plan

1. Data contracts: JSON Schema for Cut Manifest, Blueprint Adapter, Tailor Kit Manifest.
2. WANGA-X integration: adapter only; round-trip and provenance tests.
3. Johnson Scissors MVP: extract source-text units with spans, boundaries, relations, UNKNOWN.
4. Tailor Kit MVP: select tools from a catalogue and emit a manifest; no automatic code generation.
5. Adapter generation: approved templates, sandbox, tests.
6. Assembly and rollback: build artifact and preserved frames.
7. Domain pilot: baseline, counterexamples, success metrics, human review.

## 17. Internal sources

- [Semantic 180 — Neural Cognitive Weave](../SEMANTIC_180_COGNITIVE_WEAVE_MAIN_V1.md)
- [Cognitive Weave Resource Registry](../COGNITIVE_WEAVE_RESOURCE_REGISTRY_V1.md)
- [Neural Wikipedia README](../README.md)
- [Johnson Neural Graph V0.1](../graphs/JOHNSON_NEURAL_GRAPH_V0_1.md)
- [WANGA-X Blueprint Engine](../../wanga_x_v1/README.md)
- [WANGA-X Prototype Boundaries](../../docs/WANGA_X_EXECUTABLE_BLUEPRINT_ENGINE_V1.md)
- [WANGA-X Research Foundations](../../docs/WANGA_X_RESEARCH_FOUNDATIONS.md)
- [WANGA-X Reversible Architecture](../../docs/WANGA_X_REVERSIBLE_ARCHITECTURE.md)
- [Recursive Cognitive Envelopes](SEMANTIC_180_RECURSIVE_COGNITIVE_ENVELOPES_V0_1.md)

**Summary principle:** Do not fit the subject into a ready-made architecture. Understand it through its sources, derive a Blueprint, and generate the toolset required by that specific pattern — preserving distinctions, sources, and unknowns.



## 18. Architectural placement correction — AoA, Cognitive Kernel, and RDMS

This section clarifies VTA's relationship to the repository's existing foundational architecture documents. It supersedes any wording that could imply that VTA is the entire meta-architecture of Semantic 180.

**VTA is a specialized sub-architecture within the Architecture of Architectures (AoA), not a replacement for AoA.** It operationalizes architectural tailoring: deriving a pattern/Blueprint and generating a dedicated tool kit from a particular subject.

Hierarchy and responsibility:

1. **AoA — Architecture of Architectures:** the meta-framework for discerning, deriving, representing, relating, testing, and implementing multiple architectures while preserving distinctions between source domains.
2. **Cognitive Kernel:** the operation that precedes graph construction: identify the object, the wisdom/discipline authoritative for the question, the distinctions made by the source, what is explicit, what can be derived, what remains UNKNOWN, and which representation can preserve the structure.
3. **RDMS — Requirement-Derived Model Synthesizer:** diagnoses the learning requirement, intended intelligible, distinctions, relations, learning operation, evidence regime, and success conditions; it derives model requirements and candidate architectures.
4. **VTA — Vitruvian Tailors Architecture:** receives the understanding envelope and model requirements, performs controlled derivation through Johnson Scissors, generates an architectural pattern, and produces the dedicated Tailor's Kit.
5. **WANGA-X:** receives structured requirements/capabilities and emits Blueprint IR through the existing derivation engine. VTA must not duplicate that engine.
6. **Vitruvius Orchestrator:** manages lineage context, architecture families, compatibility history, and model selection before the Rational Logic layer. It is neither the Cognitive Kernel nor the Tailor's Kit Generator.

Connections between these modules are explicit contracts. VTA may return alternatives, gaps, and fit metrics to AoA and RDMS; it cannot self-authorize or rewrite its source of authority.

### 18.1 Decision order before derivation

Corrected sequence:

- **Source Envelope:** preserve exact source, wording, location, context, edition, and status. A derived model may not rewrite its source.
- **Cognitive Kernel:** select the wisdom relevant to the question and establish its source authority. Do not choose a graph or formalism before this discernment.
- **Manifest / Phenomenal Description:** describe manifestations and relations stated in words or in the phenomenon's model, according to the domain.
- **Internal / Semantic Mechanism Description:** separately describe the internal mechanism or structure to the extent supported by the relevant source. Do not turn it into an alternative graph that overwrites the manifestation description.
- **Typed Bridge:** explicit relations between descriptions, with source, relation type, direction, status, assumptions, and gaps.
- **RDMS Diagnosis:** determine learning requirements, model capabilities, and success conditions.
- **Johnson Scissors / VTA:** derive units, boundaries, pattern, and tool kit.
- **WANGA-X Blueprint:** generate Blueprint IR.
- **Validation / Human Acceptance:** check fit, evidence, counterexamples, permissions, and approval.

### 18.2 Distinguishing graph and representation families

Do not impose one generic graph on every subject. The AoA foundation distinguishes the source's linguistic-textual structure, a mathematical graph/formalism, and the semantic interpretation that connects the formalism to what it represents.

For VTA:
- Manifest Graph is a source- and domain-bounded description of manifestations and stated relations.
- Internal Mechanism Description need not be a graph; it may be text, a sequence, constraints, a nested structure, or another suitable model.
- Mathematical / Phenomenal Graph is a possible formalization only when the domain requirements justify it.
- Semantic Interpretation / Typed Bridge explains what nodes and relations represent and the limits of the mapping.

A graph is a representation, not the phenomenon itself. Graph adjacency does not establish truth, causality, identity, analogy, or entailment. Distinguish a proof-carrying formal derivation from a plausible pattern match.

### 18.3 Recursive inclusion and operational networks

Where the source warrants it, a component may be complete at its own level while containing internal structure. Nesting depth is not fixed in advance. Every projection to a higher level must retain a traceable path to the internal structure from which it was derived.

Keep the three AoA work-network families distinct:
- Point-and-Place Network — identity, address, place, and participation in multiple contexts.
- Envelope Network — containment, source preservation, extraction, nesting, splitting, recombination, and versions.
- Pipeline / Tube Network — routing, branching, convergence, feedback, quarantine, and controlled transfer.

Do not collapse them into one network without a contract proving which relations are preserved.

### 18.4 Source-domain boundary

The Rashash is the principal derivation source for recursive inclusion and internal composition in the relevant Kabbalistic research track; it is not a default source for every domain. The Ari's writings, Sefer Yetzirah, Abulafian methods, logic, mathematics, and physics remain distinct source domains. Cross-domain connections require explicit mappings; analogy is not identity.

### 18.5 Canonical sources for the hierarchy

- [AoA Cognitive Kernel and Rashash Derivation](../../johnson_axiom_wiki/ARCHITECTURE_OF_ARCHITECTURES_COGNITIVE_KERNEL_V0_1.md)
- [Requirement-Derived Model Synthesis](../../johnson_axiom_wiki/REQUIREMENT_DERIVED_MODEL_SYNTHESIS_V0_1.md)
- [Vitruvius Orchestrator Architecture](../../docs/ARCHITECTURE/VITRUVIUS_ORCHESTRATOR_ARCHITECTURE.md)
- [Global Architecture Registry](../../GLOBAL_ARCHITECTURE_REGISTRY.md)
- [WANGA-X Blueprint Engine](../../wanga_x_v1/README.md)

**Corrected summary:** AoA is the meta-architecture; the Cognitive Kernel discerns the relevant wisdom and distinctions; RDMS derives the learning requirement and model candidates; VTA performs the tailoring and generates the Tailor's Kit; WANGA-X emits Blueprint IR; Vitruvius Orchestrator manages lineage context and compatibility. These roles are connected but not identical.


---

## 19. VTA within a General AGI Infrastructure — Building Models Around Learning Requirements

### 19.1 Governing principle

Semantic 180 is specified here as an architectural infrastructure intended to support the development of **Artificial General Intelligence (AGI)**. It is not a single AI model, an improved chatbot, or merely a system that connects several existing models. It is a proposed general cognitive infrastructure intended to identify what must be learned, discern the kind of intelligence and knowledge required to understand a domain, derive suitable mathematical, semantic, and computational structures, and create or tailor the models and learning methods required.

The intended generality does not assume that every domain can be forced into one neural network or one representation. It depends on a higher-level capability to diagnose new domains and derive suitable learning structures and architectures for them, while coordinating those architectures and preserving sources, distinctions, and history.

### 19.2 Responsibility hierarchy

- **Semantic 180 Cognitive Core:** the general cognitive infrastructure for preserving sources, distinctions, relations, epistemic status, and UNKNOWN.
- **AoA — Architecture of Architectures:** the meta-framework for diagnosing, deriving, comparing, composing, validating, and coordinating distinct architectures.
- **Cognitive Kernel / precise wisdom discernment:** identifies the object of learning, the wisdom or discipline authoritative for understanding it, the essential distinctions, and the required kind of knowledge. This discernment precedes the choice of formalism or model.
- **RDMS — Requirement-Derived Model Synthesis:** translates the diagnosis into learning, representation, processing, memory, validation, and compute requirements; it derives model requirements and candidates.
- **VTA — Vitruvian Tailors Architecture:** performs domain-specific architectural tailoring: deriving units and boundaries, producing a Pattern/Blueprint, and specifying a dedicated Tailor's Kit.
- **WANGA-X:** an existing Blueprint engine in the repository to which VTA/RDMS are intended to pass structured requirements through an adapter; do not attribute neural-weight training or AGI creation to it.
- **Tailor's Kit Generator:** produces a separate tool kit for each pattern, classifying tools for reuse, adaptation, construction, or blocking under explicit contracts, permissions, and tests.
- **Vitruvius Orchestrator:** manages lineage, architecture families, compatibility, and model-selection context; it does not replace the cognitive core.

### 19.3 Model-generation cycle

The proposed cycle is:

1. Receive a domain, problem, and sources.
2. Discern the learning object and the relevant form of wisdom.
3. Extract distinctions, intelligibles, relations, states, operations, and unknowns.
4. Derive learning requirements: what the model must represent, learn, remember, infer, validate, and do.
5. Select suitable formalisms and computational structures; do not assume one graph or neural network will suffice.
6. Generate an architectural Pattern/Blueprint and a dedicated Tailor's Kit specification.
7. Assemble a model/system from approved components, or design a new architecture where no suitable component exists.
8. Specify learning data, algorithm, training regime, memory, tools, compute resources, and evaluation metrics.
9. Test against counterexamples, requirements, sources, and baselines.
10. Integrate results into the general system under controlled lineage, versioning, and distinction preservation.

### 19.4 What VTA does—and does not do

VTA is neither AGI itself nor the wisdom-discernment engine. It is a tailoring layer within AoA, operating after discernment and the derivation of learning requirements. Its role is to produce an architectural pattern and tool-kit specification suited to a particular subject. The Tailor's Kit is not a fixed toolbox: it is generated for a specific pattern and may classify items as REUSE, ADAPT, BUILD, or BLOCK.

The system is intended to create different specialized models under one general cognitive infrastructure. A specialized model does not become the meta-system and has no authority to alter sources or axioms.

### 19.5 Evidence boundary and implementation status

Defining Semantic 180 as infrastructure intended for AGI is an architectural objective and specification, not a claim that operational AGI has been achieved. Keep separate:

- **SPECIFIED:** the principle and architectural flow are documented.
- **PROTOTYPED / BUILT:** a component exists in code, according to inspected evidence.
- **TESTED / VERIFIED:** a capability has been tested against defined acceptance criteria.
- **AGI demonstrated:** broad empirical evidence is required for general capability, learning in new domains, useful model generation, and transfer across domains.

A Blueprint or Tailor's Kit specification does not prove that a model was built, trained, or operated. UNKNOWN remains UNKNOWN; do not promote status without an artifact and test results.

**Concise definition:** VTA is the tailoring and tool-specification mechanism within AoA that allows the Semantic 180 infrastructure—intended for general AGI—to derive architectures and models according to the learning requirements of different domains, after wisdom discernment and before implementation and validation.


---

## 20. VTA within the foundational infrastructure for building AGI

VTA must be understood as one component within Semantic 180's meta-infrastructure, not as an independent solution to AGI. **AoA is the initial architecture for building the general-intelligence infrastructure; VTA is one of the derivation and realization layers governed by it.**

The governing principle is that a system must not begin by selecting an existing AI model and forcing every domain into it. It must first discern the wisdom required and the intelligible to be acquired; then derive the learning requirements and the appropriate cognitive and mathematical structure; only then should it build or adapt a model and its dedicated tool kit.

Responsibility boundaries:

1. **Semantic 180 / AoA:** the meta-infrastructure for identifying, deriving, coordinating, and testing distinct architectures. Within this project, this capacity is a foundational condition for building general AGI infrastructure.
2. **Cognitive Kernel:** wisdom-specific discernment — what must be known, which discipline or wisdom is authoritative for the distinction, what distinctions apply, and what remains UNKNOWN.
3. **RDMS:** derives learning and model requirements from that diagnosis.
4. **VTA:** performs domain-specific architectural tailoring — deriving a Pattern/Blueprint and producing a dedicated Tailor's Kit specification.
5. **Tailor's Kit Generator:** specifies REUSE / ADAPT / BUILD / BLOCK tools according to the derived pattern.
6. **WANGA-X and realization layers:** produce Blueprint IR and assemble only within verified implementation, permission, and testing boundaries.

VTA therefore contributes to the AGI infrastructure not by being "the AGI," but by turning a cognitive diagnosis and learning requirement into an architectural pattern and a tailored toolset. Without AoA and the cognitive kernel that precedes model selection, VTA tailoring would remain an engineering adaptation of existing solutions rather than a method derived from the wisdom required by the subject.

**Claim boundary:** This is a Semantic 180 foundational principle and an engineering target. It does not claim that operational AGI has already been achieved or that every VTA/RDMS capability has been implemented and verified.

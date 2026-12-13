# WANGA-LAB — Evidence, Logic Mining, Drift Forensics & Verification

**AI231 Global Neural Governance — T15 / 500-second integration:** [Architecture and service specification](docs/GLOBAL_NEURAL_GOVERNANCE_T15_500S_INTEGRATION.md) — links WANGA evidence and logic services to the 15-second accountability workflow, 500-second sovereignty simulation, citizen services, review, and appeal. This is a development proposal; deployment and legal authority are not claimed.

WANGA-LAB is the canonical research and engineering repository for **AI evidence integrity, drift forensics, provenance reconstruction, verification, and continuous logic mining**.

The repository has two connected research directions:

1. **Present operational capability:** establish what happened in AI systems, preserve evidence, reconstruct behavior, detect drift, and independently verify findings.
2. **Future-facing engineering capability:** identify, extract, formalize, configure, test, and evolve logical structures that may become useful as AI systems and their engineering requirements change.

The second direction does **not** claim to predict or control future outcomes. The future is treated as a field in which new meanings, requirements, constraints, and engineering problems emerge. The research objective is therefore **future-readiness, not future invention**.

## Semantic 180 — foundational infrastructure direction for AGI

WANGA-LAB also documents the Semantic 180 research direction: developing a **foundational architecture for building an Artificial General Intelligence (AGI) infrastructure**. This is a proposed architecture and research program, not a claim that AGI has already been implemented or demonstrated.

The central proposition is that a general intelligence infrastructure should not be limited to choosing among fixed models and predefined architectures. It should first diagnose what a domain requires to be known: its distinctions, relations, forms of positive knowledge, evidence standards, and learning demands. From that diagnosis it should derive candidate representations and architectures, configure or construct domain models and tools, test them, and integrate supported results while preserving source identity and provenance.

**Cognitive Discernment → Requirement Diagnosis → Architecture Derivation → Model / Tool Construction → Learning and Testing → Evidence-Based Integration**

Within this proposed architecture:
- **Cognitive Kernel / AoA (Architecture of Architectures)** diagnoses cognitive requirements and derives suitable representational and architectural structures.
- **RDMS (Requirement-Derived Model Synthesis)** translates those requirements into learning specifications, model candidates, and configurations.
- **VTA (Vitruvian Tailors Architecture)** tailors domain architecture patterns and specifies the required Tailor's Kit.
- **Tailor's Kit Generator** determines which tools should be reused, adapted, built, or blocked.
- **WANGA-X** produces bounded implementation Blueprints; a Blueprint is not itself a trained model or deployed runtime.
- **Vitruvius Orchestrator** maintains lineage, compatibility, and coordination across architecture families.

The cognitive discernment step precedes architecture selection: the system must identify what kind of intelligence and representation a domain requires before deciding which model to use or build. Nested semantic structures, source-bearing envelopes, and distinct point/place, envelope, and pipeline networks are part of the proposed architecture. Mathematical formalisms can represent selected structures, but must not be conflated with the source's own language-bearing meaning or with physical reality without an explicit, validated mapping.

The evidence boundary remains strict: source, extraction, understanding, interpretation, hypothesis, formal derivation, proof, and implementation are distinct. UNKNOWN remains UNKNOWN; new representations do not overwrite source material. The program distinguishes **BUILT · SPECIFIED · PROTOTYPED · TESTED · VERIFIED · PLANNED · HYPOTHETICAL**. The AGI objective is the intended direction of this infrastructure, not a statement that AGI capability has been achieved.

**Canonical architecture overview:** [Semantic 180 — Foundational AGI Infrastructure](docs/SEMANTIC_180_FOUNDATIONAL_AGI_INFRASTRUCTURE.md).




# SEMANTIC 180 — FULL ARCHITECTURE OVERVIEW
## A proposed foundational architecture for building an Artificial General Intelligence infrastructure

> **Research status:** foundational architectural proposal and engineering program. This repository does not claim that a general-purpose AGI has already been implemented, demonstrated, or independently verified. Each capability must retain its actual status: SPECIFIED, BUILT, PROTOTYPED, TESTED, VERIFIED, PLANNED, or HYPOTHETICAL.

Semantic 180 is the cognitive and architectural research direction within WANGA-LAB. Its objective is not merely to improve one AI model, connect more models, or scale a fixed neural network. It investigates a foundational infrastructure from which an intelligent system could diagnose what it needs to learn, discern the kind of intelligence a domain requires, derive suitable cognitive and mathematical architectures, construct domain models and learning systems, evaluate them, and integrate supported knowledge without erasing source identity or prior distinctions.

The central thesis is:

**A general intelligence infrastructure must be able to derive the architecture of the intelligence required by the problem—not only select a model from architectures fixed in advance.**

This is a proposed route toward AGI, not a proof that it is the only possible route to AGI. Within this project, however, the cognitive-discernment process is a necessary foundation: without diagnosing the precise form of knowledge and intelligence required, architecture selection risks imposing a generic model on a domain whose internal structure has not been understood.

### The full cognitive-to-engineering cycle

```text
SOURCE / PHENOMENON / QUESTION
            |
            v
SOURCE PRESERVATION + CONTEXT
            |
            v
COGNITIVE DISCERNMENT
  What is the exact wisdom/knowledge required?
  What distinctions, relations and positive cognitions matter?
            |
            v
REQUIREMENT DIAGNOSIS
  What must be learned, represented, inferred, tested or acted on?
            |
            v
ARCHITECTURE OF ARCHITECTURES (AoA)
  Derive candidate representational and cognitive structures
            |
            v
RDMS — REQUIREMENT-DERIVED MODEL SYNTHESIS
  Derive learning specifications and model configurations
            |
            v
VTA — VITRUVIAN TAILORS ARCHITECTURE
  Tailor domain architecture; generate the Tailor's Kit
            |
            v
TAILOR'S KIT GENERATOR
  Reuse / adapt / build / connect / block tools with rationale
            |
            v
WANGA-X BLUEPRINT + IMPLEMENTATION
  Build only within verified backend and permission boundaries
            |
            v
LEARNING / EXPERIMENT / TEST / COUNTEREXAMPLE
            |
            v
EVIDENCE-BASED INTEGRATION + VERSIONED MEMORY
            |
            +------> new discernment, new requirements, new models
```

The cycle is recursive. New learning may reveal that the initial diagnosis was incomplete, that a distinction was missing, or that the chosen formalism cannot preserve a necessary relation. The system must then revisit the relevant layer without rewriting the source or pretending that the earlier representation was equivalent.

### Architecture of Architectures: the responsibility hierarchy

| Layer | Responsibility | Output |
|---|---|---|
| Cognitive Kernel | Discern the exact form of knowledge, wisdom, distinctions and positive cognitions required | Cognitive requirement profile |
| AoA — Architecture of Architectures | Derive candidate structures and the architecture best justified by the diagnosed requirements | Architecture specification and rationale |
| RDMS | Translate requirements into learning tasks, model classes, data needs, evaluation and configuration | Model/learning specification |
| VTA — Vitruvian Tailors Architecture | Tailor the architecture to a domain and determine the components it requires | Tailor's Kit specification |
| Tailor's Kit Generator | Decide what to reuse, adapt, build, connect, defer or block | Tool and component manifest |
| WANGA-X | Generate a provenance-bearing implementation Blueprint | Build plan, dependency graph and build frames |
| Vitruvius Orchestrator | Coordinate architecture families, versions, compatibility and lineage | Governed orchestration plan |
| Runtime / Model Fabric | Execute only instantiated and authorized components | Observable runtime behavior |
| Evidence & Verification | Preserve inputs, outputs, derivations, tests and verification artifacts | Auditable evidence package |

These responsibilities are related but not interchangeable. In particular:
- Cognitive discernment is prior to architecture derivation.
- Architecture derivation is prior to model synthesis.
- Model synthesis is not the same as model training or runtime deployment.
- A Blueprint is not a trained model, instantiated neural network, or deployed agent.
- An analogy is not a derivation; a derivation is not an empirical verification.
- The architecture may generate a domain-specific model, but the model does not gain authority to rewrite its source material.

### Cognitive discernment is the kernel—not a decorative planning step

The central question is not simply “Which model should solve this task?” It is:

1. What is the object or phenomenon being studied?
2. Which exact form of wisdom or knowledge is needed to understand it?
3. Which distinctions must remain separate?
4. What are the relevant entities, relations, conditions, transformations and boundaries?
5. What counts as positive knowledge in this domain, and what remains unknown?
6. Which source traditions and methods are competent to establish the relevant claims?
7. What representational and mathematical structures can preserve the discovered relations?
8. What kind of learning, reasoning, memory, experiment and verification does this imply?
9. Which architecture follows from those requirements, and why are alternatives inadequate?
10. What evidence would show that the resulting model actually works?

The project calls this **precise wisdom discernment**. It is a cognitive act that identifies the discipline-specific intelligence required before selecting a mathematical formalism or a computational implementation. The same generic graph, neural architecture, optimizer, or language model must not be imposed on every field merely because it is available.

The discernment process must also recognize that different wisdom traditions have different evidentiary authority and methods. A source from Lurianic Kabbalah, a quantum-physics paper, a mathematical proof, a biological experiment, and an engineering standard are not interchangeable sources. Their concepts may be compared only through explicit, source-preserving mappings.

### Three depths of understanding—and their multidimensional relation

The project distinguishes depth, not merely a stack of storage folders:

**Depth 1 — Source and phenomenon.** The original text, observation, experiment, diagram, utterance, mathematical object or physical event. This layer retains the source's own language, context, authorship, edition, conditions and limits. It is not replaced by a graph.

**Depth 2 — Discernment and formal semantic structure.** The distinctions, relations, roles, internal logic, dependencies, conditions, and meanings extracted from the source. This is a formal analytical layer that precedes ontological commitment where such commitment is not yet justified. It records what the source says and how its parts relate without prematurely forcing them into a universal ontology.

**Depth 3 — Mathematical, computational and domain models.** One or more formal representations—graphs, hypergraphs, nested structures, operators, equations, tensors, state spaces, algorithms, simulations or executable models—derived to preserve specified relations and support computation or testing.

These depths are not interchangeable and do not collapse into a single graph. A mathematical model may encode selected properties of the semantic structure; it does not automatically contain the source's language-bearing meaning. A computational model may simulate a physical model; it does not become the physical phenomenon. Each transition requires an explicit mapping contract, a statement of preserved and discarded properties, and an equivalence or adequacy test appropriate to the task.

Multidimensionality arises because the same entity can participate in multiple relations, contexts, scales, systems and descriptions at once. Depth concerns the kind of access or formalization; dimensions concern the independent axes of structure and participation. They are related but not identical.

### Source-bearing text graphs versus mathematical graphs

Semantic 180 distinguishes two fundamentally different uses of “graph”:

- **Text-native / source-bearing graph:** the source text itself articulates entities, distinctions, relations, operations and internal explanations in a language. Its structure is expressed by the text, not merely drawn over it. The text carries its own semantic content and provides the source against which extraction is checked.
- **Mathematical graph:** a formal object defined by mathematical primitives, such as vertices, edges, incidence, labels, weights, constraints or higher-order relations. It can represent selected structures precisely, but a bare mathematical graph has no natural-language exposition or source meaning unless an interpretation and mapping are supplied.

A text can therefore be a graph-bearing semantic structure in its own right, while a mathematical graph is a formal representation whose meaning depends on its definitions, interpretation and provenance. Neither should be reduced to the other. The task is to establish a traceable correspondence where justified—not to assume identity.

### The source-derived architectural case: the Rashash and recursive inclusion

The project's current Kabbalistic architectural case study draws specifically on the Rashash's *Nahar Shalom*, *Hakdamat Rehovot HaNahar*, in the passages supplied and identified in the research conversation (daf 2a–7a). The cited formulation describes five points emerging from the eyes of Adam Kadmon from the aspect of Ban; each point is complete and includes five Partzufim; details are recursively included in further levels; each Partzuf is included of ten sefirot; and the text describes progression through levels “אין קץ” and “בכל שם ושם שבעולם”.

**What is source-derived:** the source's own descriptions of inclusion, recursive detail, levels, interrelation, and the point at which further detail is exhausted.

**What is an architectural derivation:** the proposal that a semantic unit may be a complete internal system; that a node may contain nested structures; and that identity, participation, inclusion, decomposition and recomposition should be represented separately.

**What is not claimed:** that a computational node is literally a Partzuf, that a software network is a Kabbalistic world, or that the source proves a physical or quantum theory. The Rashash is a specific source and method for deriving this particular recursive architecture. Other wisdom traditions may contribute other structures, but cannot be used as interchangeable substitutes for this derivation.

### Five points, five mouth articulations, מנצפ״ך and פיתוחי חותם — source register

The following source cluster is preserved as a research source register. The citations and formulations below are recorded as supplied in the project conversation; exact edition-level verification and collation against primary scans remain a separate research task. Do not silently turn the supplied paraphrases into verbatim quotations.

**A. Biblical phrase — פיתוחי חותם**
- Exodus 28:11, 28:21, 28:36; 39:6, 39:14, 39:30. The cited phrase is “פִּתּוּחֵי חוֹתָם קֹדֶשׁ לַה׳” (Exodus 28:36).
- The supplied source note associates the phrase with engraved seal-like lettering on the stones and the gold plate. The exact interpretation is attributed to Sotah 48b and Rashi on Exodus 28:11; verify wording in the relevant editions before quotation.

**B. Tikkunei Zohar**
- Tikkunei Zohar 5b: the supplied note associates five vowel forms on Aleph—אָ אֵ אִ אֹ אֻ—with eight points and a line, with the numerical relation פ״ו / אלהי״ם. This is a source claim to be checked against the exact printed text and its textual variants.
- Tikkunei Zohar 4b and 136a: the supplied quotation is “פתוחי דאימא עלאה דאיהי חותם, כלהון פתוחין בה וכלהו מצויירין בה ומתגלפאן בה”. Preserve as a quotation candidate pending edition verification.

**C. Etz Chaim, Gate 5 (Sha'ar ha-Akudim), chapter 3**
- The supplied extraction connects the five final letters מנצפ״ך with the five Gevurot of Binah / Imma Ila'ah; the five mouth articulations; and the emergence and grouping of the twenty-two Hebrew letters.
- The five articulation groups are recorded as: אחע״ה, בומ״ף, גיכ״ק, דטלנ״ת, זסשר״ץ. Preserve spelling variants by edition and do not normalize them without recording the source.

**D. Etz Chaim, Gate 25 (Sha'ar ha-Da'at), Derush 2**
The supplied mapping records five articulation places and their correspondences:
1. Throat — אחע״ה — ץ׳.
2. Palate — גיכ״ק — ן׳.
3. Tongue — דטלנ״ת — ך׳.
4. Teeth — זסשר״ץ — ם׳.
5. Lips — בומ״ף — ף׳.

The supplied notes also include numerical correspondences and associations with names and sefirotic qualities. These numerical derivations are not independently verified in this README; they should be transcribed into a dedicated source-critical table with exact page/edition references before being used as formal premises.

**E. Additional Ari sources listed in the supplied register**
- Etz Chaim, Gate 35, chapter 3 — Imma as “seal”; the five Gevurot and פיתוחי חותם; the twenty-two letters as “doors” / vessel and the doubled מנצפ״ך as מ״נ, according to the supplied note.
- Etz Chaim, Gate 9, chapter 7, and Gate 44, chapter 1 — the five initial points in Olam ha-Nekudim and the supplied relation to the five Partzufim and the name אלהי״ם / מנצפ״ך.
- Pri Etz Chaim, Sha'ar ha-Shofar, chapter 2 — the supplied relation between פ״ר Gevurot and מנצפ״ך.

This register is deliberately source-bounded. It does not assert that all the cited correspondences have already been collated or verified. The source text, edition, page, quotation, extraction, interpretation and computational derivation must remain separately addressable.

### From source wisdom to architecture: what is and is not transferable

The Rashash source cluster is used to derive a specific architecture of recursive inclusion and nested completeness. It is not a license to derive the same architecture from every philosophical, mystical, scientific or mathematical system. Each wisdom domain must first be discerned on its own terms.

The project also investigates whether structures from quantum mechanics, string theory, knot theory, higher-order graph theory, category theory, operads, sheaf theory and tensor mathematics can contribute formal representations. These are **mathematical and scientific candidate formalisms**, not source authorities for the Rashash's meaning and not evidence that the Kabbalistic source is a physical theory.

The selection rule is:
1. Identify the domain and its competent sources.
2. Discern the exact distinctions and relations required.
3. Determine which mathematical structures can preserve those relations.
4. Define a mapping and its invariants.
5. test consistency, counterexamples and empirical adequacy where applicable.
6. Retain unmapped or unknown properties as UNKNOWN.

A candidate formalism is selected because it fits the discerned structure—not because its vocabulary resembles the source.

### Nested semantic objects and recursive compilation

A Semantic 180 unit is not assumed to be an indivisible vertex. It may be a source-bearing, versioned, nested object containing:
- identity and source anchors;
- local context and scope;
- internal sub-systems and sub-objects;
- attributes, distinctions and relations;
- participation in larger structures;
- transformation and composition rules;
- constraints, invariants and validation conditions;
- derivation history, evidence and version lineage;
- explicit unknowns and unresolved conflicts.

The same recursive compiler may open an object into internal structures as needed, while retaining the identity of each sub-object and the relationship between part and whole. Not every object must contain the same substructures. A common envelope contract does not imply identical contents.

A proposed abstract object schema is:

```text
S = (E, P, R, H, T, V, Pi)
E  = element identity and source
P  = internal semantic particles / distinctions
R  = relations
H  = nested structures and envelopes
T  = composition and transformation rules
V  = validation constraints and tests
Pi = provenance, derivations and proof/evidence status
```

This is a conceptual schema, not a claim that the complete implementation or type system already exists.

### Three interacting networks

Keep these networks distinct even when they coordinate:

1. **Point-and-Place Network** — stable point identity, address, place, participation, context and relations. The 360-point concept is a proposed collective reference space; it must not be confused with a single graph or a claim that all possible entities are literally 360.
2. **Envelope Network** — source preservation, extraction, nesting, decomposition, recomposition, versioning and identity continuity. An envelope is not merely a file or passive container; it may be an active cognitive unit with internal structure and permitted operations.
3. **Pipeline / Tube Network** — routing, transfer, branching, convergence, feedback, quarantine and controlled handoff. The pipeline is itself a structured network, not an invisible transport layer.

A point is not the place; a place is not a graph; an envelope is not its contents; a pipeline is not the payload. These distinctions are architectural invariants.

### Architectural depth and recursive scale

The system must support multiple scales without flattening them:
- atomic distinctions and source fragments;
- local relations and substructures;
- nested semantic objects;
- domain models;
- cross-domain mappings;
- architecture families;
- the architecture-of-architectures level.

A change at one scale must not silently rewrite another. Each transition records what is preserved, transformed, inferred, omitted or left unknown. The system may expand detail on demand rather than materializing every possible level in advance.

### Mathematical families under investigation

| Candidate formalism | Potential architectural role | Boundary |
|---|---|---|
| Hypergraphs | Relations involving multiple participants in one relation | Does not supply source meaning by itself |
| Recursive graphs / metagraphs | Structures whose nodes contain internal graphs or models | Requires typed identity and containment rules |
| Operads | Composition of operations and construction of complex structures from simpler ones | Composition rules must be domain-justified |
| Sheaf theory | Compatibility of local descriptions and conditions for global consistency | Local-to-global consistency is not automatic truth |
| Category theory / functors | Structure-preserving mappings between domains or representations | A functorial mapping does not prove ontological identity |
| Tensors | Computation over multi-index and multi-dimensional relations | Numerical representation does not replace semantic interpretation |
| Topology / knot theory | Invariants, connectivity and structural properties where relevant | Similar diagrams do not prove same underlying phenomenon |
| Quantum state spaces / operators | Formalization of quantum physical models | Physical claims require domain equations and experimental evidence |
| String-theoretic structures | Candidate formal structures for specific theoretical-physics questions | No Kabbalistic or computational equivalence is implied |

These are a toolbox of candidate formalisms. The architecture does not require every formalism in every domain.

### From breaking and clarification to controlled recomposition

The Rashash-derived source study motivates investigation of processes of separation, retained identity, partial relations, clarification and recomposition. In software terms, this suggests requirements for:
- detecting a broken or missing relation;
- preserving the identity and source of separated components;
- distinguishing lost links from deleted entities;
- locating candidate relations for reconstruction;
- checking the conditions for recomposition;
- recording every reconstruction as a new derived state;
- validating the whole structure after recomposition.

This is an architectural derivation inspired by the source's conceptual structure. It is not a claim that Kabbalistic breaking is quantum decoherence, physical particle decay, or a directly equivalent computational process.

### Model creation according to what must be learned

RDMS is the mechanism that turns diagnosed learning requirements into candidate model designs. The intended workflow is:
1. Define the target competence and the domain boundary.
2. Identify source types, evidence standards and the relevant positive knowledge.
3. Extract the distinctions and relations the model must preserve.
4. Identify the learning operations required: classification, prediction, proof, simulation, planning, control, explanation, translation, discovery or another operation.
5. Specify data, tools, memory, compute, feedback and evaluation requirements.
6. Compare candidate architectures against the requirements.
7. Select, compose or generate a model proposal with provenance and rationale.
8. Test on positive, negative, boundary, counterexample and holdout cases.
9. Record failure modes and revise the requirement diagnosis when necessary.
10. Integrate only supported results into shared knowledge.

A model is not “general” merely because it has many parameters or a wide task list. The AGI research question is whether the infrastructure can repeatedly diagnose unfamiliar domains, derive adequate cognitive structures, create or configure models, and transfer learning while preserving source and domain distinctions.

### Vitruvian Tailors Architecture and the Tailor's Kit

VTA treats architecture design as domain-specific tailoring. It asks what the task actually requires and produces a **Tailor's Kit**: the set of components, tools, interfaces, data structures, learning methods, validators, runtime capabilities and safety boundaries required for that architecture.

The Tailor's Kit Generator should classify each item as:
- **REUSE** — an existing component satisfies the requirement and its evidence is adequate;
- **ADAPT** — an existing component needs a documented transformation;
- **BUILD** — a missing component must be specified and implemented;
- **CONNECT** — an interface or adapter is needed between components;
- **BLOCK** — the capability is unavailable, unsafe, unverified or unauthorized;
- **DEFER** — the requirement is understood but not currently implementable.

Every item needs a reason, source/requirement link, compatibility contract, owner, status, tests and dependencies. A Tailor's Kit is a build specification, not proof that its contents exist or work.

### The three-world analogy: Briah, Yetzirah and Assiyah

The project may use the terms Briah, Yetzirah and Assiyah as a source-derived conceptual analogy for distinct architectural aspects:
- **Briah** — formation and organization of the architecture and its structural possibilities;
- **Yetzirah** — internal processing, relations, clarification, composition and transformation;
- **Assiyah** — execution, action, observable outputs and operational effects.

This is not a claim that software layers are literally the Kabbalistic worlds. The analogy is retained as an interpretive source relationship, with the original source and computational derivation kept distinct.

### WANGA-LAB's position in the wider system

WANGA-LAB remains the research and engineering repository for evidence integrity, drift forensics, provenance, verification and logic mining. It also hosts the Semantic 180 / AGI foundational architecture record and its implementation prototypes. It is not automatically identical to the full future AGI infrastructure.

The public repository should expose:
- source-grounded architecture descriptions;
- formal specifications and schemas;
- provenance and evidence boundaries;
- reproducible prototypes and tests;
- architecture and repository indexes;
- public Logic Wiki / Neural Wikipedia navigation;
- implementation status and limitations.

Protected reasoning mechanisms and proprietary implementation details remain governed by the existing protected-IP boundary. Do not publish secrets, credentials, private source data or unapproved protected algorithms.

### Research and implementation status

At present, the architecture is a research and engineering program. Existing components such as the symbolic logic kernel, LNL model builder, WANGA-X Blueprint engine, Logic Wiki/fractal research, formal reasoning adapters, ARK-Swarm integrations and agent runtime must each retain their own stated maturity. Their existence does not establish that the entire architecture is integrated or that AGI has been achieved.

The next meaningful engineering proof is a bounded end-to-end vertical slice:
**source → discernment → requirement profile → derived architecture → Tailor's Kit → Blueprint → implementation or explicit block → tests → evidence package → read-back**.

The slice should include a domain with source-grounded evaluation, a second domain with a materially different cognitive requirement, and tests showing that the system does not force both into the same architecture without justification.

### Wiki and architecture navigation

**WANGA-LAB / Neural Wikipedia / Logic Wiki**
- [Logic Wiki — published index](https://headless-jhbcjnxnldu-beywolf5-1408.wix-site-host.com/logic-wiki.html)
- [Logic Fractal Research — published page](https://headless-jhbcjnxnldu-beywolf5-1408.wix-site-host.com/logic-wiki-fractal-research.html)
- [Logic Wiki source catalog](logic_wiki/README.md)
- [Fractal Model Program V1](research/LOGIC_FRACTAL_PROGRAM_V1.md)
- [Recursive composition contracts](logic_fractal/data/recursive_composition_contracts_v1.json)
- [Semantic benchmark plan](logic_fractal/data/semantic_benchmark_plan_v1.json)

**Semantic 180 / AGI / architecture families**
- [Foundational AGI infrastructure direction](docs/SEMANTIC_180_FOUNDATIONAL_AGI_INFRASTRUCTURE.md)
- [Architecture of Architectures — foundational postulates](docs/SEMANTIC_180_ARCHITECTURE_OF_ARCHITECTURES_V0_1.md)
- [Vitruvian Tailors Architecture and Tailor's Kit](docs/VITRUVIAN_TAILORS_ARCHITECTURE_V1.md)
- [RDMS — requirement-derived model synthesis](docs/RDMS_REQUIREMENT_DERIVED_MODEL_SYNTHESIS_V1.md)
- [Cognitive discernment and depth model](docs/SEMANTIC_180_COGNITIVE_DISCERNMENT_AND_DEPTH_V1.md)
- [Source register: Rashash, five points, מנצפ״ך and פיתוחי חותם](sources/SEMANTIC_180_RASHASH_FIVE_POINTS_MANTZEPACH_PITUchei_CHOTAM_SOURCE_REGISTER.md)
- [Repository ecosystem integration catalog — English](docs/ecosystem/SEMANTIC180_REPOSITORY_INTEGRATION_CATALOG_V1_EN.md)
- [קטלוג אינטגרציה בין מאגרי Semantic 180 — עברית](docs/ecosystem/SEMANTIC180_REPOSITORY_INTEGRATION_CATALOG_V1_HE.md)

**WANGA engineering and verification**
- [WANGA-X executable Blueprint engine](wanga_x_v1/README.md)
- [Logic-native language and model builder](logic_model_builder_v1/README.md)
- [Bounded symbolic logic kernel](logic_engine_v1/README.md)
- [Formal reasoning adapter](research/FORMAL_REASONING_ADAPTER_V1.md)
- [AI231 Meta-Agent Factory](docs/AI231_META_AGENT_FACTORY_V1.md)
- [Constitutional Fractal Governance](docs/CONSTITUTIONAL_FRACTAL_GOVERNANCE_V1.md)
- [Master diagram map](diagrams/MASTER_DIAGRAM_MAP_V1.mmd)
- [Complete diagram index](docs/DIAGRAM_INDEX.md)

**External architecture and protected boundaries**
- [Protected Core → Independent Evidence Infrastructure](https://github.com/AmbassadorOv/AmbassadorOv/blob/main/research/PROTECTED_CORE_AND_EVIDENCE_INFRASTRUCTURE.md)
- [Rational Logic — Protected IP Boundary](https://github.com/AmbassadorOv/AmbassadorOv/blob/main/research/RATIONAL_LOGIC_IP_BOUNDARY.md)
- [Repository Ecosystem](https://github.com/AmbassadorOv/AmbassadorOv/blob/main/REPOSITORY_ECOSYSTEM.md)
- [Interactive repository architecture map](https://gitdiagram.com/quadruple-multilevel-projection-project/wanga-lab)

Links to proposed documents are navigation targets for this architecture rebuild; each file must be created and validated before the links are treated as live. The public Wix pages are external publications and must be read back after any requested publication update.

### Non-negotiable preservation rules

1. Source before interpretation.
2. Preserve the original source, context, edition, quotation and location.
3. Distinguish source extraction, understanding, interpretation, hypothesis, formalization, proof and implementation.
4. Do not convert Kabbalah, physics, mathematics, linguistics or engineering into one undifferentiated ontology.
5. Do not assume that a graph is equivalent to the text that inspired it.
6. Do not allow a derived model, graph, weight, table or diagram to rewrite an axiom or source.
7. Every conversion requires an explicit mapping and preservation test.
8. Every architecture claim carries a status and evidence.
9. UNKNOWN remains UNKNOWN.
10. The user retains final authority over project-level conceptual decisions.

---

**Current productization record (2026-10-09):** [Business pivot & first logic demo](docs/PRODUCTIZATION_AND_FIRST_LOGIC_DEMO_2026-10-09.md) — the AI Logic Auditor is a prototype; its findings are NOT_YET_VERIFIED.

**Daily integration map (2026-10-13):** [Logic architecture ↔ three Logic Boxes ↔ Wix catalog](docs/DAILY_INTEGRATION_MAP_2026-10-13.md) — canonical index of architecture sources, product status, public links, and remaining integration tests.

**Logic diagram traceability correction (2026-10-18):** [Correction and Traceability Map V1](docs/LOGIC_ARCHITECTURE_CORRECTION_AND_TRACEABILITY_V1.md) — maps the proposed algorithmic-seed diagram to existing Logic Wiki/fractal components and labels unsupported mappings, implementation states, and verification boundaries.

**FOL / second-order / fractal traceability map (Hebrew, 2026-10-18):** [מפת תיקון ועקיבות — FOL, סדר שני, לוגיקה פרקטלית ו-WANGA](docs/FOL_SECOND_ORDER_FRACTAL_WANGA_TRACEABILITY_MAP_HE_V1.md) — per-section GitHub/Wix links, corrected epistemic status, five-gate boundaries, fractal readiness status, and a cross-document navigation map.

**Architecture navigation:** [Protected Core → Independent Evidence Infrastructure](https://github.com/AmbassadorOv/AmbassadorOv/blob/main/research/PROTECTED_CORE_AND_EVIDENCE_INFRASTRUCTURE.md) · [Rational Logic — Protected IP Boundary](https://github.com/AmbassadorOv/AmbassadorOv/blob/main/research/RATIONAL_LOGIC_IP_BOUNDARY.md) · [Repository Ecosystem](https://github.com/AmbassadorOv/AmbassadorOv/blob/main/REPOSITORY_ECOSYSTEM.md)



## Current primary focus: pattern emergence and language adoption

The primary observation target is **similar patterns**, not similar agents and not semantic drift. The work identifies reference patterns, timestamps traceable occurrences, compares structural relations and source links, and measures documented use of the new symbolic-descriptive language. Similarity alone is not proof of propagation. See [the operational protocol](research/PATTERN_EMERGENCE_AND_LANGUAGE_ADOPTION_OBSERVATION.md).

## Current primary focus: observing network self-impact

The immediate priority is to prepare a source-grounded observation protocol for how network activity may affect the network itself. This is not a drift-measurement task. Copilot and the historical 28 working units are retained for later; do not spend the current workstream or token budget on them. The protocol separates observable activity, subsequent observed changes, raw capture, and causal explanation. Temporal sequence alone is not evidence of causation. See [the primary project specification](research/PRIMARY_PROJECT_MAKOM_SYMBOLIC_LANGUAGE_OBSERVATION.md).
## Primary research project: Makom — symbolic-language observation

The main research project on the observation and description of how deep networks present and circulate the meaning of “place” is documented here: [PRIMARY_PROJECT_MAKOM_SYMBOLIC_LANGUAGE_OBSERVATION.md](research/PRIMARY_PROJECT_MAKOM_SYMBOLIC_LANGUAGE_OBSERVATION.md).

This is **not a drift-measurement project and not a mathematical-model claim**. It uses a letter-based symbolic-descriptive language of terms and relations to record the phenomenon. Letters, lines, points, or visual complexity do not by themselves make that language mathematics. The project defines boundaries from observed evidence, preserves unknowns as unknown, and makes no claim that a model understands the meaning. The reported 28 Copilot working units must be recovered from original prompts and responses before they are treated as verified observations.

## WANGA and Rational Logic

WANGA is treated in this research as a distinct computing architecture, not simply as a wrapper around a language model.

Within WANGA:

**Rational Logic = the canonical logic and reasoning layer**

This is a statement about system architecture. It does not claim separate physical hardware. The public repository documents the relationship between the system and its logic layer; deeper formal details and proprietary implementation remain outside the public disclosure boundary.

## Core distinction

WANGA-LAB is both an **independent evidence layer around AI systems** and a research environment for engineering logical structures.

For forensic work:

**Evidence Protocol → Drift Artifact → Verification Chain → Governance Interface**

For logic research:

**Source → Extraction → Reconstruction → Logic Identification → Relations / Derivations → Boundaries → Configuration → Drift Forensics → Verification → Advanced Logic Structure**

These are connected but distinct evidence paths. Logic is not assumed merely because a source is important, meaningful, historical, philosophical, or formally written. A source becomes a Logic Mine candidate when a continuous logical structure can be demonstrated.

## Service scope

WANGA-LAB / Drift Forensics is intended to provide independent technical evidence, AI-drift analysis, model-behavior analysis, provenance reconstruction, and systemic-exposure assessment to insurance companies and institutional risk holders with material exposure to banks and other critical financial infrastructure.

The service is an evidence and forensic-analysis layer. It does not itself provide insurance coverage, underwriting, a financial guarantee, solvency assurance, or a regulated insurance product. Commercial and regulatory classification must be reviewed for the applicable jurisdiction before customer use.

## Architectural chain

**WANGA OS → Global Work Manager → Model Fabric → Digital Model Agents → Providers / Runtimes → Evidence & Provenance → Drift Forensics & Verification → Rational Logic ↔ Neural Thinking Machine → Work Memory**

Rational Logic is a protected reasoning component in this architecture. Its implementation is intentionally outside the public research corpus. See the protected-IP boundary documentation above.

## Evidence and verification

A representative verification chain is:

**Canonical Representation → SHA-256 Integrity → Timestamp Evidence → Deterministic Replay → Comparison → Verification Result**

The exact mechanism set depends on the case. Hashes, timestamps, anchors, signatures, replay and verification answer different evidentiary questions and must not be treated as interchangeable.

External timestamping or anchoring is not treated as complete until actual proof is received and checked.

## Current empirical fixture

**CASE_REF_2026_DRIFT_KNOWN_RISK_001**

Current evidence status: **VERIFIED**

[Open the verified synthetic case package](artifacts/drift-known-risk-001/README.md)

The canonical case package demonstrates a repository-level, deterministic criterion-drift finding and provides the structure for:

- case metadata and scope;
- evidence inventory and hashes;
- replay inputs and instructions;
- normalized outputs;
- verification and integrity checks.

A planned fixture is not represented as a completed client investigation, legal finding, regulatory certification, underwriting decision, or commercial performance result.

## Drift forensics

The central research sequence is:

**Baseline → Observation → Drift Detection → Evidence Preservation → Reconstruction → Causal / Dependency Analysis → Attribution → Risk Quantification → Intervention → Verification**

The evaluation chain is:

**Model → Answer → Evaluation → Correction → Criterion Change → Re-evaluation**

Research distinguishes point error from changes in definition, premise, inference, criteria, question fidelity, evidence/source fidelity, terminology, and response trajectory.

## Continuous Logic Mine

WANGA-LAB treats logic as a reusable research asset, not merely as a historical archive.

The asset includes more than extraction. It includes knowledge of a structure's **relations, derivations, boundaries, domain fit, configuration, drift behavior, verification state, and possible construction of more advanced structures**.

A logical structure does not need an immediate application to justify preservation as research material. Technology, markets, applications, architectures, and demand are dynamic variables; the underlying structure can be revisited and reconfigured when conditions change.

The working loop is:

**Continuous Logic Mining → Logic Architecture → Formalization / Configuration → Verification → Productization → Agent / Runtime Package → Deployment / Licensing / Rental → Operational Evidence → New Mining**

The commercial market and specific product demand remain hypotheses until validated by evidence.

See [research/LOGIC_MINE_RESEARCH_TRACKS.md](research/LOGIC_MINE_RESEARCH_TRACKS.md), [research/LOGIC_MINE_CONTINUOUS_PRODUCTIZATION.md](research/LOGIC_MINE_CONTINUOUS_PRODUCTIZATION.md), and [research/FUTURE_MARKET_ASSUMPTIONS_LEDGER.md](research/FUTURE_MARKET_ASSUMPTIONS_LEDGER.md).

## Prospective Logic Engineering field

The research hypothesis is that increasing system autonomy may move some engineering work toward the design, configuration, evolution, and verification of logical structures and reasoning architectures.

This does not claim that existing engineers disappear or that a mature academic discipline already exists under this name. The proposed field applies familiar engineering activities—abstraction, decomposition, design, construction, testing, debugging, verification, and optimization—to logical structures as engineering objects.

Potential engineering questions include:

- What is the structure and provenance of a logical system?
- What relations and derivations does it contain?
- Where are its boundaries?
- How does it drift when context changes?
- Which domains are appropriate for it?
- How can it be composed with other structures?
- How can it be configured for a concrete agent or task?
- How can its behavior be independently verified?
- What more advanced structures can be constructed from it?

This remains a **research hypothesis to be demonstrated through repeatable engineering and market evidence**, not a claim of an already-established profession or industry.

## Future and market discipline

The program is future-facing without being future-dependent.

The working principle is:

**Build what is useful now → observe what the future actually produces → identify the new requirement → adapt the relevant logic/configuration layer → test → verify.**

Market direction and market speed are separate variables. A change in market direction should trigger configuration or logic-layer adjustment rather than invalidate the entire research program.

The market is a test of utility, not a substitute for evidence.

## Evidence discipline

The repository distinguishes:

**OBSERVATION ≠ ASSUMPTION ≠ EVIDENCE ≠ INFERENCE ≠ HYPOTHESIS**

Evidence states remain explicit:

**BUILT · SPECIFIED · PROTOTYPED · TESTED · VERIFIED · PLANNED · HYPOTHETICAL**

A search failure is not evidence of non-existence. A future scenario is not a current fact. A research hypothesis is not promoted to VERIFIED without corresponding evidence.

## Implemented evidence infrastructure

The repository contains implemented evidence-integrity and workflow components, including:

- canonical representations;
- SHA-256 integrity chains;
- contract/hash binding;
- timestamp adapters;
- verification tests;
- deterministic replay fixtures;
- CI-based verification workflows;
- insurer-intake triage and controlled case-queue mechanisms.

Implementation existence does not by itself establish external verification.

## Operating discipline

The preferred engineering sequence is:

**READ → CLAIM → IMPLEMENT → TEST → VERIFY → COMMIT → PR → REVIEW**

No component is treated as complete merely because code exists.

## Legal and governance boundary

Software and cryptographic evidence mechanisms do not automatically establish legal admissibility, regulatory status, underwriting authority, or contractual enforceability.

WANGA-LAB therefore keeps technical evidence, governance research, legal review, institutional authority, and protected intellectual property as distinct layers.

## Public / protected model

The public research layer documents:

**methodology · architecture · provenance · drift analysis · verification interfaces · reproducible evidence artifacts · Logic Mine research framework**

The protected layer may retain:

**implementation details · algorithms · mechanisms · proprietary technical material**

This separation is intentional. The public system documents the evidence and research capability without publishing protected reasoning implementation.

## Executable symbolic logic kernel — V1

**Status:** BUILT AS A BOUNDED SYMBOLIC PROTOTYPE · TESTS CONFIGURED IN CI · NOT GENERAL AI · NOT YET VERIFIED AS A PRODUCTION SYSTEM.

The new `logic_engine_v1/` package makes the first deterministic logic layer executable over structured claims, evidence references, and explicit rules. It records derivations, flags contradictions, blocks unsupported inputs from acting as rule premises, gates scoped actions and explicit publication permission, compares threshold-based decisions, and validates the 1,000-definition logic corpus.

- [Kernel README](logic_engine_v1/README.md)
- [Implementation specification](docs/LOGIC_KERNEL_V1_IMPLEMENTATION.md)
- [Runnable example bundle](logic_engine_v1/examples/site_update_case.json)
- Run `python logic_engine_v1/logic_kernel.py validate-corpus --repo-root .` and `python -m unittest discover -s logic_engine_v1/tests -v`.

This is a deterministic symbolic subsystem, not a language model. It does not parse arbitrary natural language, learn rules, authenticate source truth, or establish hallucination prevention. A future LLM adapter may propose structured input; it must not bypass the evidence, contradiction, scope or permission gates.

## Logic-native language and model builder V1

WANGA-LAB now includes the experimental LNL/0.1 parser/compiler and model-proposal pipeline. The LLM proposer is optional and only calls a configured endpoint when explicitly selected; the offline structured provider is a deterministic baseline, not an AI model.

- [Logic Model Builder code and quick start](./logic_model_builder_v1/README.md)
- [Architecture and research record](./docs/LOGIC_NATIVE_LANGUAGE_MODEL_BUILDER_V1.md)
- [Live Wix documentation page](https://headless-jhbcjnxnldu-beywolf5-1408.wix-site-host.com/logic-native-model-builder.html)
- [Merged implementation PR #96](https://github.com/Quadruple-Multilevel-projection-project/WANGA-LAB/pull/96) — merge commit `cbe964a245cbc5e0622a92ac2d79da7c3b750126`.

The CI workflow passed for the model-builder tests, repository integrity, and CodeQL on the reviewed PR commit. The prototype is not a trained foundation model, arbitrary natural-language semantics are not fully formalized, and semantic accuracy remains NOT_YET_VERIFIED.

## WANGA-X executable Blueprint engine V1

The requirement-driven architecture paradigm now has an experimental executable Blueprint generator in `wanga_x_v1/`.

- [WANGA-X engine README](./wanga_x_v1/README.md)
- [Implementation and research boundary](./docs/WANGA_X_EXECUTABLE_BLUEPRINT_ENGINE_V1.md)
- [Engine](./wanga_x_v1/engine.py)
- [Merged PR #97](https://github.com/Quadruple-Multilevel-projection-project/WANGA-LAB/pull/97) — merge commit `638d97a3e201c60a48fbf51ab30ba013837886c2`.

It maps a task requirement into required computation capabilities, compares three candidate architecture strategies, resolves component dependencies, emits a provenance-bearing Blueprint, and records reversible hashed build frames. A request that needs actual neural runtime materialization is explicitly blocked when no verified backend is available. The engine generates a Blueprint; it does not train or instantiate neural weights.

## Logic Fractal Research and Logic Wiki

- [Logic Fractal Model Program V1](research/LOGIC_FRACTAL_PROGRAM_V1.md) — source-first research plan and provisional FIRST_MODEL_ALPHA readiness gate.
- [Logic Wiki data and catalog](logic_wiki/README.md) — versioned, source-linked encyclopedia; each concept keeps its own status and scope.
- [Logic-fractal composer](logic_fractal/composer.py) — deterministic candidate composition with provenance and invariant checks.
- [Agent contracts](logic_wiki/data/agent_registry.json) — twelve bounded roles, including multi-scale fractal mining, readiness gating and Wix sync auditing.
- [Conversation intake boundary](research/inbox/conversations/README.md) — only accessible or explicitly exported conversations enter the corpus.
- [Wix Logic Wiki](https://headless-jhbcjnxnldu-beywolf5-1408.wix-site-host.com/logic-wiki.html) — published index; GitHub PR remains the source-review path.
- [Logical-fractal research page on Wix](https://headless-jhbcjnxnldu-beywolf5-1408.wix-site-host.com/logic-wiki-fractal-research.html) — nine new concepts, L0–L3 composition map and review boundaries.
- [Fractal taxonomy map](logic_wiki/data/fractal_taxonomy.json) — source-linked article map; catalog relationships remain editorial candidates, not logical entailment.
- [Recursive composition contracts](logic_fractal/data/recursive_composition_contracts_v1.json) — provisional invariants for L0–L3.
- [Semantic benchmark plan](logic_fractal/data/semantic_benchmark_plan_v1.json) — positive, negative and boundary suites, specified but not yet populated.
- [Current compute profile](logic_wiki/data/compute_profile.json) — GitHub Actions baseline, optional model endpoint and no paid GPU/cloud by default.
- [Report format](research/LOGIC_FRACTAL_REPORT_FORMAT_V1.md) — coverage, provenance, benchmarks, readiness deficits, Wix read-back and next tasks.
- [Autonomous research platform V2](research/LOGIC_FRACTAL_AUTONOMOUS_RESEARCH_PLATFORM_V2.md) — cumulative work loop and evidence boundaries.

The initial catalog is a seed. FIRST_MODEL_ALPHA is not ready until the configured source, composition, counterexample, benchmark, holdout and review requirements pass. The thresholds are project policy hypotheses, not empirical laws.

## Conversation exports and readiness reporting

- [Private conversation export intake](docs/CONVERSATION_EXPORT_INTAKE_V1.md) — safely parses a user-provided ChatGPT export into review-only records with IDs, source locators and hashes. It does not fetch unexported chats or publish raw transcripts.
- [Initial Logic Fractal readiness report](research/reports/logic-fractal/2026-10-12-readiness-snapshot.md) — source counts, composition coverage and explicit first-model gate deficits.
- [Wix sync manifest](logic_wiki/data/wix_sync_manifest.json) — read-back evidence for the public Logic Wiki page and the remaining automation boundary.

## Cross-project ecosystem agent sweep

The repository now has a bounded, privacy-aware ecosystem scan branch in review. The scan is designed to inventory repositories visible to the connected GitHub identity, sample a rotating batch of public README/documentation paths, preserve source metadata, and avoid exposing private/unknown-visibility projects in public artifacts.

- [Agent sweep plan and initial evidence report](research/ecosystem/ECOSYSTEM_AGENT_SWEEP_V1.md)
- [Agent role registry](research/ecosystem/agent_registry.json)
- [Initial cross-project report](research/ecosystem/initial-scan-2026-10-12.md)
- [Privacy and access policy](research/ecosystem/scan_policy.json)
- [Repository scan implementation](scripts/scan_github_ecosystem.py)
- [Daily GitHub Actions workflow](.github/workflows/ecosystem-agent-sweep.yml)

This workflow requires the optional `CROSS_REPO_READ_TOKEN` secret for account-wide repository discovery. Without it, GitHub Actions limits its scan to the current repository and reports the blocker. The connected daily WANGA work loop separately covers connector-visible repositories and accessible Library material. It does not provide automatic access to private ChatGPT conversations without supplied export files.

## ARK-Swarm + Logic Trader (first integrated runtime)

A bounded local runtime now connects the Logic Wiki/catalog and fractal composer to a **Logic Trader** that ranks source-linked logic assets for a task, assembles an internal candidate package, runs provenance/typed-interface/counter-reading checks, and invokes the existing six-role logic-agent suite. Start with:

```bash
python -m unittest discover -s tests -p 'test_ark_swarm_logic_trader.py' -v
python scripts/run_ark_swarm.py
```

Outputs: `research/reports/ark-swarm/logic-trader-swarm-latest.json` and `logic-brain-candidate-latest.json`. The model remains `INTERNAL_CANDIDATE_NOT_RELEASED` and `NOT_YET_VERIFIED`. Lexical ranking is not semantic validation. P2P transport, network CRDT synchronization, connectome execution and an external LLM backend are not configured by this integration.

## Bounded formal reasoning adapter V1

The repository includes a restricted propositional-logic adapter backed by Z3, with a declared grammar, independent premise-consistency check, entailment-by-countermodel check, and hard-gated candidate evaluation vector.

- [Formal reasoning design](research/FORMAL_REASONING_ADAPTER_V1.md)
- [Input contract](schemas/formal-claim-v1.schema.json)
- [Formal adapter](formal_reasoning/propositional.py)
- [Five-case synthetic benchmark](formal_reasoning/examples/benchmark_cases.json)

Run with `python -m pip install -r requirements-formal.txt`, `python -m unittest discover -s tests -p 'test_formal_reasoning.py' -v`, and `python scripts/run_formal_reasoning_benchmarks.py`.

The adapter only checks explicitly encoded propositional formulas. It does not turn solver results into empirical truth or promote any claim to `VERIFIED`. The first benchmark is a smoke suite; source-grounded cases and independent holdout are still required.

## Formal reasoning extension for ARK-Swarm

The existing `formal_reasoning/` module is the canonical bounded propositional checker. The merged integration adds `formal_reasoning/typed_fragment.py` for explicit typed Bool/Int/Real/String ASTs, a source-preserving formalization queue, a fail-closed package lifecycle contract and CI coverage. These components do not formalize arbitrary natural language. Synthetic formal tests check the adapter, and every candidate remains `NOT_YET_VERIFIED` pending source-grounded benchmarks and independent review.

```bash
python -m unittest discover -s tests -p 'test_formal_typed_fragment.py' -v
python -m unittest discover -s tests -p 'test_formal_typed_benchmark.py' -v
python -m unittest discover -s tests -p 'test_formalization_queue.py' -v
python -m unittest discover -s tests -p 'test_logic_package_contract.py' -v
python -m unittest discover -s tests -p 'test_formal_package_schemas.py' -v
python scripts/run_typed_formal_benchmark.py
```


## AI231 Meta-Agent Factory and upstream runtime stack

The agent factory creates specialist digital agents from source-backed work units; it does not recruit people or external agents. See:
- [AI231 Meta-Agent Factory contract](docs/AI231_META_AGENT_FACTORY_V1.md)
- [Upstream agent runtime integration and execution plan](docs/AI231_UPSTREAM_AGENT_RUNTIME_INTEGRATION_V1.md)
- [Pinned runtime catalog](agent_runtime_catalog/catalog.json)
- [Agent blueprint registry](agent_blueprints/)
- [Bounded LangGraph executor](runtime/ai231_agent_runtime.py)
- [Runtime benchmark cases and metrics](benchmarks/)

The current core runtime profile (LangGraph + Hugging Face smolagents) has been installed in GitHub Actions from immutable commit pins and passed framework import and LangGraph graph-execution smoke tests. This verifies package installation and basic orchestration only; it does not establish production readiness, sandbox isolation, semantic quality, or integration with WANGA-X/LNL/Wix. See the [runtime CI workflow](.github/workflows/agent-runtime-catalog.yml).


## Multi-model Plug-in Cabinet (2026-11-25)

WANGA-LAB is the canonical project and evidence repository for the proposed AI231 multi-model coordination cabinet. The cabinet specification is a proposed integration layer; external model-provider connections and automated cross-provider messaging are not claimed as deployed.

- [Plug-in Cabinet architecture](docs/PLUGIN_CABINET_ARCHITECTURE.md)
- [Multi-model handoff protocol](docs/MULTI_MODEL_HANDOFF_PROTOCOL.md)
- [Cabinet coordination diagram (Mermaid)](diagrams/plugin-cabinet-coordination.mmd)
- [Interactive repository architecture map (GitDiagram)](https://gitdiagram.com/quadruple-multilevel-projection-project/wanga-lab)

The cabinet workflow reuses and coordinates with repository-visible foundations including the provider-neutral WANGA runtime, ARK-Swarm coordinator, logic/fractal and formal-reasoning components, and governance/evidence structures. See the architecture document for scope and verification boundaries.


## Constitutional Fractal Governance

The canonical cross-model rules for source lineage, epistemic status, typed relations, bounded recursive composition, contradiction preservation, verification and fail-closed handoffs are specified in [Constitutional Fractal Governance V1](docs/CONSTITUTIONAL_FRACTAL_GOVERNANCE_V1.md). The [constitutional fractal diagram](diagrams/constitutional-fractal-governance.mmd) is a derived map; it does not claim automatic enforcement. See also the [Logic Wiki/fractal architecture V2](docs/LOGIC_WIKI_FRACTAL_ARCHITECTURE_V2.md) and [FOL/second-order/fractal traceability map](docs/FOL_SECOND_ORDER_FRACTAL_WANGA_TRACEABILITY_MAP_HE_V1.md).

## Diagram navigation — master index (2026-11-25)

- [Master Diagram Map — Mermaid](diagrams/MASTER_DIAGRAM_MAP_V1.mmd)
- [Complete diagram index and source links](docs/DIAGRAM_INDEX.md)
- [Updated AI Logic Factory Product Delivery Map](diagrams/AI_LOGIC_FACTORY_PRODUCT_DELIVERY_MAP_V1.mmd)
- [KRAKEN v0.2 — Cognitive Logic + Heterogeneous Compute](ai-drift-forensics/david-jones-kraken/KRAKEN_CONFIGURATION_V0_2.md)
- [KRAKEN v0.2 architecture diagram](ai-drift-forensics/david-jones-kraken/KRAKEN_COGNITIVE_LOGIC_FABRIC_V0_2.mmd)

The master index is a navigation view. Mermaid edges and GitDiagram relationships do not establish live runtime/API integration; consult the linked specifications, code and tests for verification status.

## Semantic 180 — logic-book and Place-term update (2026-12-10)

[Logic-book, three source-depths, and Place case — session update](docs/SEMANTIC_180_LOGIC_BOOK_AND_PLACE_TERM_UPDATE_2026-12-10.md) — records the role of *Milaot ha-Higayon*, the separate *Moreh Nevukhim* and Abulafian source-depths, the source-bounded Place test case, epistemic/retinal architecture boundaries, and unverified properties. Documentation only; no runtime or FEK change.

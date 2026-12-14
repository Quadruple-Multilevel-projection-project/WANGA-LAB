# Semantic 180 — International Research Collaboration Call
## Research brief and invitation to joint research for Milestone 001

**Document ID:** S180-IRC-001  
**Version:** 0.1 · 14 December 2026  
**Status:** Open invitation draft; proposed research scope, not a claim of implementation or confirmed partnership.  
**Related milestone:** [SEMANTIC180_FOUNDATION_MILESTONE_001.md](SEMANTIC180_FOUNDATION_MILESTONE_001.md)

---

## 1. Invitation

Semantic 180 invites universities, research institutes, laboratories, interdisciplinary research centres, and technology partners worldwide to explore **reciprocal research and development collaboration** toward the first integrated physical prototype of its proposed higher-order topological-neural and holographic projection architecture.

We seek partners who can contribute scientific methods, critical review, experimental facilities, engineering expertise, datasets, co-supervision, joint publications, prototype integration, or complementary funding. We are open to Israeli and international partnerships. No institution or researcher listed in this document is currently represented as a confirmed partner.

The immediate objective is not to build every future Semantic 180 application. It is to establish the scientific and engineering foundations, determine what is feasible, resolve key uncertainties, and produce one measurable physical demonstrator. Further projects remain gated until this prototype is built and validated.

## 2. What we want the research team to create

We want the team to design and test an integrated pipeline:

**source-grounded structured input → typed multi-order relations → mathematical state/combination model → adaptive or emergent computational network → hologram computation → physical optical display → measurement and validation.**

The central research question is whether these stages can be connected without collapsing distinctions in the input representation, while producing a reproducible and measurable physical output.

This is a research target, not a claim that a unified system already exists. The team is expected to challenge, refine, and where necessary reject proposed technical assumptions.

### Required distinctions

- A source, a representation, a model, a computation, and a physical phenomenon are not interchangeable.
- Epistemic status and ontological status must remain separately represented.
- An assigned computational relation must not silently become a claim that the relation is inherent in reality.
- Pairwise relations, group relations, and higher-order relations must not be flattened into one undifferentiated edge type.
- A simulated quantum state is not a physical quantum processor; a mathematically superposed representation is not automatically physical quantum superposition.
- A rendered image or software visualization is not a physical holographic demonstration.
- Unresolved questions—including the meaning and feasibility of the proposed sixth and seventh orders—must remain explicitly unresolved until formalized and tested.

## 3. Research questions and work packages

### WP1 — Formal model and requirements
1. Translate the current project definitions into a testable mathematical and engineering specification.
2. Define what counts as an order of representation, how orders compose, and how their identities and boundaries are preserved.
3. Formalize the proposed first-to-seventh-order hierarchy without assuming that all seven orders are mathematically well-defined or physically realizable.
4. Define the distinction between epistemic and ontological representations, their allowed relations, and the rules for mapping between them.
5. Produce a requirements traceability matrix linking each project claim to a formal definition, implementation, test, or UNKNOWN status.

**Deliverable:** formal model, glossary, assumptions register, unresolved-questions register, and testable system requirements.

### WP2 — Higher-order relational topology
Investigate and compare:
- ordinary graphs and multilayer/multiplex graphs;
- hypergraphs and directed hypergraphs;
- simplicial complexes and cell complexes;
- topological data analysis and persistent homology;
- tensor representations of higher-order relations;
- dynamic graph models and graph-rewriting approaches.

Research questions:
- Which structures preserve group relations that cannot be reduced to pairwise edges?
- How can multiple projections of one source structure coexist without erasing their differences?
- What invariants or comparison methods can detect information loss during a transformation?
- Which structure is computationally tractable for the first demonstrator?

**Deliverable:** comparative architecture study, selected representation for the prototype, and a loss/distortion test suite.

### WP3 — Super-equation and combinatorial engine
1. Define the mathematical objects called equations/structures of orders one through seven.
2. Enumerate permitted combinations: e.g. order 1 with order 2; orders 1+2+3; and non-contiguous combinations where licensed by the formal rules.
3. Determine whether combinations are ordered, unordered, nested, weighted, constrained, or context-dependent.
4. Avoid assuming that a combinatorial enumeration is itself a superposition.
5. Estimate growth, computational complexity, pruning strategies, and limits.
6. Investigate whether tensor networks, factor graphs, category-theoretic constructions, or other formalisms provide useful implementations.

**Deliverable:** formal combinatorial specification, executable enumerator for a bounded test case, complexity analysis, and tests for preservation of distinctions.

### WP4 — State space and quantum-inspired modelling
Investigate candidate mathematical formalisms for representing multiple possible states and transitions, including tensor networks, quantum circuits/simulators, state vectors, density matrices, and relevant graph-dynamical models.

The team must answer:
- Which aspects are classical state-space computation?
- Which aspects genuinely require quantum formalism?
- What would require physical quantum hardware, and what can be tested on classical simulation?
- Is any Majorana-based/topological quantum implementation relevant to the first milestone, or is it a separate future research direction?
- How should the sixth/seventh-order boundary be formulated and tested?

**Deliverable:** state-space model, classical-versus-quantum boundary report, simulator demonstrator where justified, and explicit limits.

### WP5 — Adaptive / emergent neural network
Investigate networks that can change connectivity, hierarchy, or internal organization under explicit update rules and constraints.

Research tasks:
- Compare dynamic graph neural networks, hypergraph neural networks, self-organizing maps/networks, differentiable architecture search, neural cellular automata, and other suitable methods.
- Define what “emergence” means operationally in this project: observable structural change, rule-governed adaptation, measurable function, and reproducibility.
- Determine how source identity, typed relations, provenance, and protected distinctions survive network updates.
- Record all structural changes and enable replay and comparison against fixed-structure baselines.
- Test whether learned reorganization improves a defined task rather than merely changing the visualization.

**Deliverable:** adaptive network prototype, logged evolution traces, baseline comparison, and reproducible experiments.

### WP6 — Computational and physical holography
Investigate computer-generated holography and candidate optical display architectures. The team should evaluate, rather than assume, the suitable hardware and optical configuration.

Research tasks:
- Select a first optical target and define what is meant by a successful holographic projection.
- Compare phase-only and amplitude/phase modulation, spatial light modulators, propagation models, calibration methods, and camera-in-the-loop optimization.
- Convert a defined state or network output into a hologram calculation.
- Display the calculated hologram through an optical setup and measure the reconstructed field/image.
- Quantify reconstruction error, stability, repeatability, resolution, latency, calibration drift, and operating constraints.
- Document laser safety and laboratory requirements.

**Deliverable:** physically displayed, system-generated hologram; measurement data; calibration and reconstruction pipeline; and independent test report.

### WP7 — Integration, validation, and prototype
Integrate the chosen methods into one reproducible demonstrator. Define APIs and data contracts between components; version source inputs, models, code, parameters, and experiments.

**End-to-end acceptance test:** a traceable structured input is processed through the formal representation and adaptive network; the resulting output generates a hologram computationally; an optical system displays it; an instrument/camera measures the result; and an independent reviewer can reproduce the experiment and inspect its source-to-output trace.

**Deliverable:** integrated prototype, source code, technical documentation, experiment records, measured results, limitations, and independent validation.

---

## 4. Existing research and potential research partners

The following work demonstrates relevant component methods. It does **not** demonstrate the complete Semantic 180 architecture. The named groups are suggested contacts for scientific exchange and possible collaboration, not confirmed participants or endorsers.

| Research area | Existing work / group | Institution and location | Relevance to this call |
|---|---|---|---|
| Neural holography | Yifan Peng, Suyeon Choi, Nitish Padmanaban, Jonghyun Kim, Gordon Wetzstein, “Neural Holography” (SIGGRAPH 2020); camera-in-the-loop training and learned optical propagation | Stanford University, USA; project materials hosted by Stanford Computational Imaging | Strong reference for computational hologram generation, physical calibration, and camera feedback. [Project](https://www.computationalimaging.org/publications/neuralholography/) · [NVIDIA Research](https://research.nvidia.com/publication/2020-08_Neural-Holography) |
| Hypergraph signal processing and learning | Arce Research Group; tensor-based and directed hypergraph signal processing; T-HGSP and T-HyperGNN research | University of Delaware, USA; Prof. Gonzalo R. Arce and collaborators | Higher-order/group relations, tensor representations, hypergraph neural networks, causal and signal-processing methods. [Group](https://www.eecis.udel.edu/~arce/) · [Hypergraph research](https://www.eecis.udel.edu/~arce/pages/research/hypergraph-signal-processing.html) |
| Quantum tensor networks | Quantum Group; Frank Verstraete, Jutho Haegeman, Nick Bultinck and colleagues | Ghent University, Belgium | State representation, entanglement structure, tensor-network algorithms, many-body simulation and quantum computing. [Group and researchers](https://www.ugent.be/we/physics-astronomy/en/research) |
| Emergent locality and dynamic graphs | Konopka, Markopoulou and Severini, “Quantum graphity: A model of emergent locality,” Physical Review D 77, 104029 (2008) | Authors' listed affiliations: Utrecht University, Perimeter Institute, University of Waterloo | A theoretical model of dynamical graphs and emergent locality/geometry. It is a conceptual research reference, not a ready-made engineering component. [APS paper](https://doi.org/10.1103/PhysRevD.77.104029) |
| Topological data analysis | Centre for Topological Data Analysis | University of Oxford, UK; international collaboration with Max Planck Institute for Mathematics in the Sciences (Leipzig) and Max Planck Institute of Molecular Cell Biology and Genetics (Dresden), Germany | Algebraic/geometric topology, computational geometry, ML, biology and analysis of complex data. [Centre](https://www.maths.ox.ac.uk/groups/ml-and-ds/topological-data-analysis) |
| Neuromorphic computing and photonics | UK Multidisciplinary Centre for Neuromorphic Computing; Sergei Turitsyn, Rhein Parri, David Saad and interdisciplinary team | Aston University, UK, with Oxford, Cambridge, Southampton, Queen Mary University of London, Loughborough and Strathclyde | Adaptive neural systems, algorithms, photonics, devices, materials and hardware integration. [Centre](https://www.aston.ac.uk/research/eps/aipt/neuromorphic-computing-centre) |
| Neuromorphic intelligence | Centre for Neuromorphic Intelligence | Aston University, UK | Software, middleware, algorithms and applications for neuromorphic hardware. [Centre](https://www.aston.ac.uk/centre-for-neuromorphic-intelligence-cni) |

### Additional collaboration targets to identify
We also invite proposals from groups specializing in:
- optical engineering, photonics, spatial light modulators, computational imaging and metrology;
- graph theory, combinatorics, category theory and mathematical physics;
- dynamic and higher-order networks;
- scientific knowledge representation, provenance, epistemic logic and ontology engineering;
- crystallography, materials science and structural biology, to provide a rigorous first application dataset;
- systems engineering, embedded computing, GPU systems and reproducible research infrastructure.

Potential partners are welcome to recommend other groups where their expertise better fits the research questions.

## 5. What we need from collaborators

We welcome one or more of the following forms of reciprocal collaboration:

1. **Research partnership:** joint definition of research questions, methods, experiments and publications.
2. **Laboratory partnership:** access to optical, photonics, computing or measurement facilities.
3. **Technical work-package leadership:** responsibility for one or more WPs with named investigators and deliverables.
4. **Co-supervision and researcher exchange:** PhD/postdoctoral projects, visiting researchers, workshops and joint seminars.
5. **Datasets and benchmark partnership:** legally shareable datasets, test structures, baseline methods and independent benchmarks.
6. **Industry partnership:** components, SLMs, optics, cameras, GPU systems, engineering, manufacturing and integration.
7. **Independent review:** critical assessment of assumptions, formal definitions, reproducibility and prototype results.
8. **Funding partnership:** coordinated applications to appropriate national and international research and innovation programmes.

We are particularly interested in collaborations that are scientifically reciprocal: each party contributes expertise or facilities and receives defined research outputs, authorship/credit where appropriate, training, access to agreed results, and a clear treatment of intellectual property.

## 6. What an expression of interest should include

Interested groups are invited to provide:
- institution, laboratory and principal investigator;
- relevant publications, projects, and facilities;
- which work package(s) they can contribute to;
- proposed methods and specific research questions;
- available staff, equipment, datasets, and estimated effort;
- proposed collaboration format and funding route;
- constraints on data, confidentiality, publication, and intellectual property;
- a short proposal for a joint scoping meeting.

Initial expressions of interest should not include confidential unpublished material. A separate confidentiality and IP framework can be discussed before exchanging protected information.

## 7. Governance, source fidelity, and research integrity

The project distinguishes source-defined principles, formal mathematical proposals, implementation choices, hypotheses, experimental observations, and accepted results.

- No representation, graph, model, or optimization process may silently overwrite its source.
- Every assigned relation must record its purpose, scope, rule/source basis, limitations, status, and provenance.
- A representational assignment must not be promoted into an inherent ontological claim without separate justification.
- Preserve distinctions and uncertainty across transformations.
- Record failed experiments and negative results.
- UNKNOWN remains UNKNOWN until evidence or an explicit decision resolves it.
- All scientific claims must be linked to reproducible methods and evidence.
- No claim of physical quantum superposition, Majorana hardware, universal applicability, or emergent cognition is made unless separately demonstrated.

## 8. Milestone boundary

The active project ends only after the integrated physical holographic prototype passes agreed acceptance tests. Until then, derivative application areas remain a research roadmap, not parallel implementation commitments.

The purpose of this call is to find the people and institutions capable of helping define the right architecture, challenge its assumptions, implement the necessary components, and build and validate the first physical demonstrator.

---

## Short invitation text

**Semantic 180 is seeking international research collaborators.** We invite universities, laboratories, research centres and technology partners to join a multidisciplinary research effort on higher-order relational topology, combinatorial state models, adaptive neural structures and computational/physical holography. The first objective is a reproducible integrated prototype that transforms a traceable structured input through an adaptive computational network into a physically displayed and measured hologram. We welcome joint research, laboratory access, work-package leadership, researcher exchange, independent review and co-funded development. Existing research in neural holography, hypergraph learning, tensor networks, emergent graph geometry, topological data analysis and neuromorphic computing provides important component foundations; the integration proposed here remains to be investigated and validated. Expressions of interest should identify relevant expertise, facilities, proposed contribution and a contact investigator.


---

## Version and economic-consortium continuation

This original technical research call is retained as the historical technical brief. The current integrated invitation is [S180-IRC-002 — International Applied Research & Economic Consortium Call](../research-collaboration-calls/CALL_001_SEMANTIC180_APPLIED_RESEARCH_AND_ECONOMIC_CONSORTIUM.md). It extends the programme from theoretical research planning into applied academic R&D and physical-prototype creation, adds an institutional-sustainability work package, places candidate university research groups into proposed consortium nodes, and separates paid research work from any future negotiated licensing, revenue participation, equity, royalties, or dividends. The original technical scope and its source distinctions remain intact.

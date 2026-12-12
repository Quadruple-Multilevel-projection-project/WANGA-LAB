# Semantic 180 — Neurocognitive Architecture and Comparative Positioning

**Document ID:** SEM180-NCA-COMP-001  
**Version:** 1.0.0  
**Publication status:** Project architecture proposal; not an independently validated scientific result.  
**Repository:** [WANGA-LAB](https://github.com/Quadruple-Multilevel-projection-project/WANGA-LAB)

## 1. Purpose and status

Semantic 180 proposes a neurocognitive-style architecture for coordinating source-grounded semantic processing, logical relations, interpretation, learning, memory, validation, and controlled action.

“Neurocognitive” describes the intended organization of information-processing functions. It does not, by itself, establish that the system reproduces the human brain, possesses consciousness, or has achieved artificial general intelligence (AGI).

This document combines two project topics:
1. The neurocognitive architecture and its proposed differentiators.
2. The source/boundary/authority/anti-drift protocol, including the rule that academic status cannot replace examination of the source.

The current repository describes parts of Semantic 180 as specifications and prototypes. A design statement, registered component, or project-authored description is not equivalent to a deployed implementation or independent validation. Each capability must therefore be labelled **specified**, **implemented**, **tested**, or **independently validated** according to its actual evidence.

## 2. Governing epistemic principles

The architecture is governed by the following sequence:

> Boundary precedes explanation. Source precedes conclusion. Semantics precedes interpretation. The sign leads to the thing; it does not invent the thing. Interpretation is labelled. Unknown remains unknown.

### 2.1 Three project-level claim statuses

For source interpretation, the project uses three primary statuses:

| Status | Project definition |
|---|---|
| **SEMANTICS** | What the source itself defines or states within its boundaries. |
| **INTERPRETATION** | An inference, extension, hypothesis, or reading that goes beyond the source's explicit statement. |
| **FALSEHOOD** | A contradiction of the source, a concealed change of boundary, or presenting unsupported material as established knowledge. |

These are project-specific interpretive categories. They should not be confused with a complete general-purpose scientific taxonomy of truth, evidence, or uncertainty. Where evidence is insufficient, the system must explicitly preserve that insufficiency rather than manufacture a conclusion.

### 2.2 Source before institutional authority

A scholar, professor, institution, school, article, consensus, or formula does not own the meaning of a source by virtue of status.

For every academic claim:
1. State the claim accurately.
2. Identify the source on which it relies.
3. Separate the primary source from the scholar's account of it.
4. Check whether the source's definition and boundaries were preserved.
5. Identify additions, omissions, substitutions, and interpretive transitions.
6. Do not accept or reject the claim solely because of institutional status.

The test is source-based, not status-based. This rule does not mean that academic work is automatically unreliable; it means that authority cannot substitute for evidence.

### 2.3 Anti-drift controls

The system must pause and report drift when it detects:
- a term replaced by another without source support;
- unmarked expansion or narrowing of meaning;
- external assumptions inserted into a source;
- analogy presented as identity;
- interpretation presented as source fact;
- authority substituted for source;
- a summary that erases source distinctions;
- a table or diagram that invents a relation;
- a conclusion defended instead of being rechecked against its source.

The project’s “50/50” principle requires preservation of both supported knowledge and unresolved unknowns: possibility is not fact; absence of evidence is not evidence of the opposite.

## 3. Proposed neurocognitive architecture

The following is a functional architecture proposal. It is not a claim that all modules are already implemented or that the design has been empirically shown to outperform existing systems.

### Layer A — Immutable source and provenance

Stores original documents, observations, datasets, and other source records with stable identifiers, version information, and locators. Derived summaries and graphs must not overwrite the source.

**Invariant:** every material source-derived claim must be traceable to the source segment that supports it.

### Layer B — Operational axiom layer

Contains rules fixed before a processing run: source precedence, boundary preservation, status discipline, versioning, validation requirements, permission boundaries, and anti-drift procedures.

These axioms govern *how* the system operates. Content learning must not silently rewrite them. Changes require explicit, versioned governance.

### Layer C — Semantic extraction and learning layer

Extracts terms, definitions, claims, relations, and source boundaries from material being studied. It may propose new content axioms, but a proposed axiom is not automatically accepted.

Each candidate must retain:
- its originating source and exact location;
- the definition and scope from which it was derived;
- its status (source statement, interpretation, hypothesis, or contradiction);
- supporting and conflicting evidence;
- review and version history.

This layer is distinct from the operational axiom layer: it learns *what the sources support* without changing the rules that govern source examination.

### Layer D — Three proposed depths of language

The project identifies three source traditions as distinct language-depths:

1. **מילות ההיגיון (M ilot ha-Higayon / Words of Logic)**
2. **מורה נבוכים (Guide for the Perplexed)**
3. **אבולעפיה (Abulafia)**

Their detailed computational roles must be derived from the relevant primary texts and approved project definitions. At this stage they are project-level conceptual layers, not established neural modules or scientifically validated cognitive mechanisms. Similarity between terms across these sources must not be treated as semantic identity without source-based proof.

### Layer E — Johnson cognition axiom: two proposed renewal axes

The project proposes two open-ended axes for the renewal and discovery of candidate axioms:
- an axis described as the infinity of worlds;
- an axis described as the infinity of sefirot.

The project calls their proposed integration a cognition axiom of Johnson language. This is a project concept requiring operational definition. The architecture must specify what counts as a new candidate, how each candidate is sourced, how the two axes differ, and how candidates are tested before entering the accepted knowledge structure.

Neither axis may bypass the source and boundary controls.

### Layer F — Convergence / Merging Property

The project proposes a “Merging Property”: distinct representations may converge into a shared higher-order representation during a reasoning process.

This can be tested as a representational integration mechanism. It is not, by itself, proof of consciousness, self-awareness, or a new form of intelligence.

A valid merge must preserve:
- links to every contributing source and representation;
- the original distinctions and disagreements;
- the transformations applied;
- information that was lost or could not be reconciled;
- the reason for retaining, rejecting, or leaving alternatives unresolved.

If merging erases distinctions, the system must retain the pre-merge records and report the loss.

### Layer G — Typed semantic and logical network

Represents terms, claims, definitions, and relations as versioned nodes and typed edges. Candidate relations may include definition, entailment, contradiction, analogy, temporal relation, causal claim, and contextual association. The actual relation vocabulary must be fixed by the project's schema.

Similarity is not entailment. Analogy is not identity. Correlation is not causation. An edge is not accepted merely because two terms appear near one another in text or embeddings.

The project’s medusot / neural-node structures and logical-term catalogue should be treated as design artefacts until their exact inventories, definitions, code, and tests are linked to this specification.

### Layer H — Validation, oversight, and controlled action

Checks source fidelity, status transitions, relation types, unresolved alternatives, drift, and authorization. The validator itself must be tested against independent and held-out cases; a system cannot establish its own correctness merely by reusing its own conclusions.

Analysis, recommendation, approval, and execution remain separate. Consequential actions require the relevant explicit authorization.

## 4. Operational cycle

1. Ingest and preserve the source record.
2. Extract candidate terms, definitions, claims, and boundaries.
3. Link every candidate to source locations.
4. Classify each statement as SEMANTICS, INTERPRETATION, or FALSEHOOD under the project protocol; preserve unresolved evidence as unresolved.
5. Build typed relations without converting similarity into logical identity.
6. Generate candidate content axioms, keeping them separate from operational axioms.
7. Validate candidates against source boundaries and counterexamples.
8. Run drift, merge-loss, and regression checks.
9. Version and publish only approved changes.
10. Keep action authorization separate from semantic validation.

## 5. Non-linear growth and degradation risk

As the number of nodes and relations grows, the number of possible interactions can grow faster than the number of nodes. The precise growth rate depends on graph structure, relation constraints, sparsity, and implementation; it must be measured rather than assumed.

The principal risks are:
- validation coverage falling behind graph growth;
- relation proliferation without evidence;
- loss of distinctions during merging;
- circular validation, where the system checks its own output using the same lossy representation;
- hidden definition changes across versions.

Required controls include immutable source records, provenance on every material edge, versioned schemas, independent audit paths, counterexample tests, regression suites, and an explicit UNKNOWN/ABSTAIN outcome.

## 6. How Semantic 180 differs from other system families

The comparisons below identify documented characteristics of existing approaches and the *proposed emphasis* of Semantic 180. They do not prove that Semantic 180 is unique, superior, or already implements every listed feature. A feature not identified in the reviewed description is labelled “not established here,” not “absent from the external system.”

| Existing approach | What its public source documents | Semantic 180's proposed distinction | Evidence boundary |
|---|---|---|---|
| **Retrieval-Augmented Generation (RAG)** | Combines a language model with retrieved documents/passages to support generation and knowledge access. | Adds an explicit project-level protocol for source boundaries, claim status, interpretation labelling, and drift review. | RAG is a broad family; implementations vary. Do not claim that all RAG systems lack provenance or validation. |
| **Neuro-symbolic AI** | Research combines neural learning with symbolic representations, rules, or reasoning. | Emphasizes source-first semantic governance and separation of fixed operational axioms from source-derived candidate axioms. | Hybrid neural/symbolic integration is not unique to Semantic 180. |
| **ACT-R** | A cognitive architecture modelling human cognition through components such as declarative and procedural memory and production rules. | Semantic 180 is framed primarily as source-governed semantic and epistemic coordination, not as a validated cognitive model of human performance. | ACT-R's scope is not reducible to a simple “memory system”; compare specific implementations and tasks. |
| **Soar** | A general cognitive architecture with problem-space search, working memory, long-term knowledge, and learning mechanisms. | Semantic 180 proposes explicit source-boundary, claim-status, and semantic-drift controls as first-class governance requirements. | Cognitive architecture and epistemic-governance architecture are not identical categories. |
| **Knowledge graphs** | Represent entities and relations in structured graph form; some systems include provenance and reasoning. | Semantic 180 requires relation typing plus source-boundary checks and explicit distinction between source statement and interpretation. | Provenance and validation already exist in parts of the knowledge-graph literature; no blanket absence claim is made. |

### 6.1 External reference links

These links are included so readers can inspect the comparison sources directly:

- Lewis et al., *Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks* (2020): https://arxiv.org/abs/2005.11401
- Survey, *Neuro-Symbolic Artificial Intelligence: The State of the Art* (2021): https://arxiv.org/abs/2005.08303
- ACT-R official project site: http://act-r.psy.cmu.edu/
- Soar official project site: https://soar.eecs.umich.edu/
- W3C, *PROV-O: The PROV Ontology*: https://www.w3.org/TR/prov-o/

The links support the descriptions of the external approaches. They do not independently verify Semantic 180's claimed distinctions. Those distinctions require a published implementation, explicit specifications, and comparative tests.

## 7. What must be demonstrated

A comparative advantage should be claimed only after controlled evaluation against suitable baselines, using the same tasks, data, model conditions, and resource limits.

| Test area | Required evidence |
|---|---|
| Source fidelity | Traceable claims; correct source boundaries; low rate of unsupported assertions. |
| Unknown preservation | Correct abstention when evidence is missing or conflicting. |
| Semantic status | No silent promotion of interpretation to source statement. |
| Relation correctness | Precision and recall measured separately for each relation type. |
| Drift resistance | Repeated/versioned tests showing whether definitions and boundaries remain stable. |
| Merge integrity | Measured information loss and preservation of source distinctions. |
| Axiom governance | Evidence that content learning cannot silently rewrite operational axioms. |
| Independent oversight | Validator performance on held-out and adversarial examples. |
| Scaling | Validation coverage, latency, error rates, and cost as the graph grows. |
| Reproducibility | Public test cases, configurations, results, failure examples, and version history. |

No performance percentages, AGI claims, or superiority claims should be published without the corresponding measured evidence.

## 8. Current limitations and unknowns

At publication time, this document records an architecture proposal and a comparison framework. It does not establish:
- that Semantic 180 is AGI;
- that the system has consciousness or self-awareness;
- that the proposed two renewal axes are implemented as executable mechanisms;
- that the three language-depths have been fully operationalized;
- that Merging Property is a new or unique cognitive phenomenon;
- that the architecture outperforms RAG, neuro-symbolic systems, ACT-R, Soar, or knowledge graphs;
- that all medusot, nodes, and logical terms are implemented, tested, or independently validated.

These remain open until the repository contains the relevant source definitions, code, test suites, and independently reviewable results.

## 9. Relationship to existing Semantic 180 specifications

This document supplements, and does not replace, the project's global/local epistemic architecture:

- [Global and Local Epistemic Architecture v1](GLOBAL_AND_LOCAL_EPISTEMIC_ARCHITECTURE_v1.md)
- [Semantic 180 AGI-oriented site content package](../../site/SEMANTIC180_AGI_WIX_SITE_PACKAGE_V1.md)
- [Connected Source Register](../../site/SEMANTIC180_CONNECTED_SOURCES_V1.md)

The global/local architecture defines the relationship between global invariants and system-specific implementations. This document adds the proposed neurocognitive organization and comparative positioning. Any conflict must be resolved against the primary project specifications and source records, not by silently changing terms.

## 10. Publication and change control

This file is a versioned project document committed to the public WANGA-LAB repository. It is not a peer-reviewed publication and is not independent evidence of the truth of its claims.

Future changes must:
1. preserve this version's history;
2. cite the source or test supporting each material change;
3. label additions as specification, implementation, test result, or independent validation;
4. record unresolved disagreements and unknowns;
5. avoid converting project hypotheses into established facts.

---

**Canonical project repository:** https://github.com/Quadruple-Multilevel-projection-project/WANGA-LAB  
**Document status:** Architecture proposal — version 1.0.0

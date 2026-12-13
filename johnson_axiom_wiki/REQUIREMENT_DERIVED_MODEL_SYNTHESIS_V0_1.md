# Semantic 180 — Requirement-Derived Model Synthesis
## A cognitive subsystem of the Architecture of Architectures

**Document ID:** S180-AOA-REQ-MODEL-001  
**Version:** 0.1.0  
**Date:** 13 December 2026  
**Status:** FOUNDATIONAL DESIGN / PROPOSED CAPABILITY / IMPLEMENTATION NOT ESTABLISHED  
**Parent framework:** Semantic 180 — Architecture of Architectures (AoA)  
**Related:** [Cognitive Kernel and AoA axioms](ARCHITECTURE_OF_ARCHITECTURES_COGNITIVE_KERNEL_V0_1.md); [Dynamic Architecture Cycle Protocol](DYNAMIC_ARCHITECTURE_CYCLE_PROTOCOL.md); [Logic-Native Language and Model Builder V1](../docs/LOGIC_NATIVE_LANGUAGE_MODEL_BUILDER_V1.md).

> **Status boundary:** This article specifies a proposed cognitive and engineering capability. It does not claim that Semantic 180 currently autonomously invents, trains, validates, or deploys arbitrary new AI models. The existing Logic-Native Language Model Builder is a bounded experimental prototype; its documented compile and review gates do not establish this larger capability.

---

## 1. Purpose: build the model that the learning requirement calls for

The proposed subsystem is a **Requirement-Derived Model Synthesizer (RDMS)**.

Its task is not merely to select the best model from a fixed catalogue. It begins by determining what must be learned, understood, distinguished, predicted, explained, or acted upon. It then derives the model capabilities and structural form required by that task.

The governing direction is:

`learning requirement → cognitive diagnosis → model requirements → candidate architecture → formal model → evaluation → controlled realization`

The model is therefore downstream of the cognitive diagnosis. A familiar architecture must not be selected first and then treated as the definition of the problem.

The synthesizer is a subsystem of the Architecture of Architectures (AoA), and it depends on the cognitive kernel described in `ARCHITECTURE_OF_ARCHITECTURES_COGNITIVE_KERNEL_V0_1.md`.

## 2. The governing distinction: learning need before model choice

A request to learn something is not yet a model specification. The system must first determine the structure of the learning problem.

It must distinguish at least:

1. **Object of learning:** the source, phenomenon, domain, process, relation, or class of objects.
2. **Intended intelligible:** what is to become known or understood, including the positive intelligibles to be acquired.
3. **Required distinctions:** differences that must remain visible and must not be merged.
4. **Relations to be learned:** causal, logical, temporal, spatial, topological, compositional, statistical, or other relations, each with its own evidential status.
5. **Learning operation:** recognition, extraction, explanation, inference, prediction, planning, translation, construction, control, or another specified operation.
6. **Evidence regime:** source texts, observations, measurements, demonstrations, labels, interaction, simulation, or formal derivation.
7. **Success conditions:** what observable or formally checkable result would count as adequate learning.
8. **Failure conditions:** likely confusions, counterexamples, distribution shifts, ambiguity, missing evidence, and prohibited collapses.
9. **Operating constraints:** latency, compute, memory, energy, privacy, safety, interpretability, and deployment environment.
10. **Unknowns:** requirements or facts not yet established. UNKNOWN must remain explicit rather than being filled by a convenient assumption.

The output of this stage is a **Learning Requirement Envelope**, not a model.

## 3. The Learning Requirement Envelope

Each learning requirement is preserved in a nested envelope with these fields:

- **Source envelope:** original documents, observations, data, editions, provenance, exact locations, and versions.
- **Domain envelope:** what domain is being studied and which discipline or source has authority over each question.
- **Intelligible envelope:** the specific knowledge or understanding sought.
- **Distinction envelope:** identities, contrasts, boundaries, categories, and non-equivalence rules.
- **Relation envelope:** the relations that must be represented, with direction, scope, conditions, and evidence.
- **Task envelope:** the operations the model must perform.
- **Evaluation envelope:** positive, negative, boundary, ambiguous, contradictory, and out-of-distribution cases.
- **Constraint envelope:** computational, operational, ethical, and governance constraints.
- **Uncertainty envelope:** disputed, inferred, missing, and UNKNOWN elements.
- **Lineage envelope:** all transformations, model versions, decisions, and derived artifacts.

The envelopes may be nested. Extracting a subproblem must not detach it from the source and context that make it intelligible.

## 4. Cognitive diagnosis: determine what kind of model is needed

The cognitive kernel diagnoses the requirement before choosing a formalism. It asks:

- Is the target primarily a sequence, a state, a process, a relation, a structured object, a system of systems, or a phenomenon with several coupled aspects?
- Does the task require discrete symbols, continuous variables, probabilistic states, geometric structure, topology, temporal dynamics, or combinations of these?
- Are relations pairwise, multi-participant, recursive, context-dependent, or local-to-global?
- Must the system preserve exact source language, infer latent structure, learn from examples, reason under constraints, or combine these operations?
- Does the task require one model, several cooperating models, or a new composite architecture?
- Which parts can be handled by an existing validated component, and which requirements remain unmet?

The diagnosis must be specific to the relevant wisdom and source domain. The Rashash-derived principle of recursive inclusion supplies the project's method for representing complete units with internal structure; it does not authorize importing that structure into every domain without a source-grounded mapping.

## 5. Architecture derivation: choose structures from required distinctions

Only after diagnosis does the synthesizer derive a candidate architecture.

Possible formal families include, where appropriate:

- ordinary and typed graphs for pairwise relations;
- hypergraphs for relations involving several participants together;
- recursive graphs and meta-graphs for internally structured units;
- state spaces and operators for state-based or transition-based models;
- topological and knot-theoretic structures where invariants and transformations are relevant;
- compositional formalisms such as operads where operations themselves must be composed;
- sheaf-like local-to-global structures where local descriptions must be checked for compatibility;
- neural sequence, recurrent, state-space, attention, diffusion, world-model, or other machine-learning architectures when the task and evidence justify them;
- symbolic, logical, probabilistic, causal, retrieval, memory, agentic, or hybrid components where their distinct roles are required.

These are candidate families, not a predetermined stack. Quantum mechanics, string theory, and knot theory contribute different formal descriptions; their use in one architecture requires explicit mappings and does not establish that the domains are identical.

**Admissibility rule:** a candidate architecture is admissible only if it can preserve the distinctions, relations, boundaries, dependencies, internal composition, and evidence conditions identified in the Learning Requirement Envelope.

The project’s stronger uniqueness thesis — that only one graph or architecture can satisfy all such constraints for a given source-derived problem — remains a conjecture and proof obligation until formalized and tested against alternatives. In practice, several non-equivalent architectures may satisfy the current requirements; the system must compare them rather than declare uniqueness by assertion.

## 6. Model synthesis: from requirements to a buildable candidate

The synthesizer produces a versioned **Model Blueprint**. It specifies:

- target capability and explicit non-goals;
- component inventory and each component's responsibility;
- formal data and relation schemas;
- internal and external interfaces;
- state, memory, and update rules;
- learning objective and training signals;
- inference, search, retrieval, and tool-use strategy;
- provenance and explanation requirements;
- resource and hardware assumptions;
- evaluation suite and acceptance thresholds;
- known limitations and unresolved questions.

The blueprint may describe a single model, a modular ensemble, a multi-network system, or a new architecture composed from smaller models and formal operators.

Model architecture, learning algorithm, training data, optimization procedure, inference strategy, memory, agent orchestration, and hardware are separate design dimensions. A change in one does not automatically imply a change in the others.

## 7. The synthesis and learning cycle

The proposed cycle is iterative and evidence-gated:

1. **Receive the learning requirement.** Preserve the user's objective and the original source material.
2. **Diagnose the domain.** Identify the appropriate wisdom, source authority, distinctions, and unknowns.
3. **Extract the learning structure.** Build the Learning Requirement Envelope and its relation map.
4. **Identify capability gaps.** Compare the requirement with existing models and components; record what is already supported and what is missing.
5. **Derive candidate architectures.** Generate one or more candidate structures that satisfy the required distinctions.
6. **Compile a Model Blueprint.** Specify interfaces, formal semantics, learning regime, inference method, constraints, and evaluation.
7. **Construct in a sandbox.** Generate candidate code, symbolic structures, or model configurations without changing production systems.
8. **Run formal and empirical tests.** Check schema validity, source fidelity, invariants, counterexamples, task performance, calibration, robustness, and resource use.
9. **Critique and revise.** Feed explicit diagnostic failures into a bounded candidate–critique–refine loop. Preserve all candidate versions and reasons for rejection.
10. **Compare alternatives.** Select only against the stated learning requirements and measured trade-offs.
11. **Request authorization for consequential adoption.** A candidate does not authorize its own promotion, publication, training run, external action, or deployment.
12. **Monitor and learn from outcomes.** Record real performance, failure modes, drift, and new requirements; reopen the diagnosis when the target changes.

The cycle can return to any earlier depth. New evidence may alter the diagnosis, but it must not silently rewrite the source or erase the earlier model state.

## 8. Evaluation: test whether the model learned the intended thing

Evaluation must measure more than a scalar score. The test suite should include:

- source reconstruction and exact-span checks where source fidelity is required;
- distinction preservation and non-collapse tests;
- positive examples and negative examples;
- boundary and counterexample cases;
- ambiguity and contradiction handling;
- compositional and recursive cases;
- generalization to new instances and contexts;
- calibration, uncertainty, abstention, and UNKNOWN behavior;
- robustness under distribution shift;
- latency, memory, compute, energy, and cost;
- reproducibility and regression against prior accepted versions.

A model that produces the expected answer while losing a defining distinction has not passed a source-preserving learning requirement. A model that reaches a formal goal proves only that the goal follows under the supplied premises and rules; it does not authenticate those premises or establish unrestricted real-world truth.

## 9. Relationship to existing Semantic 180 components

### 9.1 Cognitive kernel

The cognitive kernel determines what kind of wisdom and distinctions are required. RDMS operationalizes the next question: what model structure is needed to learn and preserve them?

### 9.2 Recursive Semantic Object and envelopes

The model blueprint and its components are represented as recursive semantic objects. Each component can have internal structure, but identity, source lineage, and context remain traceable.

### 9.3 Point, place, and envelope networks

The point-and-place network provides identity and participation; the envelope network preserves source and internal composition; the pipeline network routes candidate structures, evidence, critiques, and results. These networks cooperate without being collapsed into one graph.

### 9.4 Dynamic Architecture Cycle Protocol

The existing dynamic cycle protocol governs discovery, extraction, verification, build, regression, publication, snapshots, and rollback for the Neural Wikipedia research catalogue. RDMS is a related but distinct capability: it synthesizes a candidate model for a specified learning requirement. The catalogue's update cycle must not be mistaken for autonomous model invention.

### 9.5 Logic-Native Language Model Builder V1

The existing LNL prototype demonstrates a bounded candidate → compile/critic → retry → symbolic execution workflow. It can serve as one possible formalization and verification component inside a larger RDMS pipeline. Its documented scope is limited: it does not by itself perform wisdom selection, unrestricted architecture derivation, large-scale model training, or autonomous deployment.

## 10. Governance: candidate generation is not self-authorization

The synthesizer may propose models and provide evidence for their suitability. It must not:

- rewrite source axioms to make a candidate pass;
- convert a hypothesis or analogy into an established fact;
- merge distinct source domains without an explicit mapping;
- mark UNKNOWN as known merely to complete a schema;
- promote its own candidate to an accepted architecture;
- change production weights, permissions, policies, or external-action authority without the required approval;
- publish failed or partially validated outputs as complete.

Accepted architectures retain their source envelope, blueprint, code and model versions, test results, decision record, and rollback path. The user remains the final authority for project-level acceptance.

## 11. What this capability opens

If implemented and validated, RDMS could support:

1. **Task-specific model construction:** build a model around a newly identified learning problem rather than forcing every problem into a fixed architecture.
2. **Architecture composition:** combine neural, symbolic, geometric, topological, probabilistic, retrieval, and memory components when the task requires them.
3. **Model gap diagnosis:** identify whether a failure arises from missing knowledge, unsuitable representation, insufficient training, inference strategy, memory, or evaluation.
4. **Research-model generation:** turn a new scientific or textual question into a formal candidate model and a test plan.
5. **Adaptive specialization:** create bounded specialist models for distinct subproblems while preserving shared source and semantic constraints.
6. **Architecture comparison:** compare alternative structures against the same explicit learning requirement.
7. **Controlled architecture evolution:** revise a model when requirements or evidence change without overwriting prior versions or losing the reason for each change.

These are potential capabilities, not claims of current AGI or proven autonomous self-improvement.

## 12. The core principle

**Do not ask first which model can be used. Ask what must be learned, what distinctions make that learning possible, and what architecture can preserve and explain those distinctions.**

The cognitive kernel diagnoses the need. The Architecture of Architectures supplies the space of structural possibilities. The Requirement-Derived Model Synthesizer constructs and tests candidates. The source and evidence contracts govern acceptance. Implementation follows only after the candidate has passed the required gates.

This is the proposed transition from selecting models to deriving models from learning requirements.

---

## Related pages

- [Architecture of Architectures — Cognitive Kernel and Rashash Derivation](ARCHITECTURE_OF_ARCHITECTURES_COGNITIVE_KERNEL_V0_1.md)
- [Dynamic Architecture Cycle Protocol](DYNAMIC_ARCHITECTURE_CYCLE_PROTOCOL.md)
- [Logic-Native Language and Model Builder V1](../docs/LOGIC_NATIVE_LANGUAGE_MODEL_BUILDER_V1.md)
- [Neural Wikipedia Index](NEURAL_WIKIPEDIA_INDEX.md)


---

## 13. RDMS as a necessary model-generation subsystem of the AGI infrastructure

RDMS is not a stand-alone model picker and is not itself the general intelligence. It is a necessary subsystem in the Semantic 180 design because the intended infrastructure must be able to derive models from what needs to be learned rather than force every new subject into a fixed model family.

The dependency is explicit:

`AoA Cognitive Kernel → Learning Requirement Envelope → RDMS → candidate model architecture → VTA tailoring / Tailor's Kit → Blueprint and realization → validation`

RDMS receives the result of wisdom-specific discernment. It must not independently decide that a convenient model, graph, or dataset defines the subject. It translates the diagnosed learning need into requirements for representation, memory, processing, learning signals, inference, evaluation, and resources.

**Project-level axiom:** within Semantic 180, the capacity to derive and construct models according to newly diagnosed learning requirements is a foundational condition for the intended general-intelligence infrastructure. Without this model-generation capability, the system remains dependent on a preselected catalogue of models and does not meet the project's definition of architecture-generating general intelligence.

RDMS therefore must support:
- derivation of a model requirement where no existing model is adequate;
- comparison of multiple candidate architectures without presuming uniqueness;
- specification of learning methods and evaluation regimes, not only component selection;
- explicit identification of gaps that require new components, tools, data, or compute;
- feedback to the Cognitive Kernel when a candidate exposes a missing distinction or an incomplete diagnosis;
- preservation of rejected candidates, reasons, evidence, and prior accepted versions.

RDMS does not prove AGI by producing a Blueprint. Its outputs remain candidates until implemented, tested on new domains, and evaluated for transfer, robustness, and the acquisition of the intended intelligibles. This section strengthens the role of RDMS in the overall AGI infrastructure without changing its implementation status.

# RDMS — Requirement-Derived Model Synthesis

**Version:** 1.0  
**Status:** Research and architecture specification; general autonomous synthesis not established  
**Parent:** Semantic 180 Cognitive Kernel / AoA

## 1. Purpose

RDMS translates a diagnosed learning requirement into a model and learning specification. It addresses the question: given what must be learned and the distinctions that must be preserved, what model structure, data, operations, feedback and evaluation are required?

RDMS is not simply a model selector. It is intended to support the design, configuration, composition or proposal of a new model when existing models do not adequately meet the requirement.

## 2. Inputs

- source-grounded domain description;
- cognitive requirement profile from discernment/AoA;
- target competencies and task boundaries;
- typed entities, relations, invariants and unknowns;
- evidence and evaluation standards;
- available data, tools, models and compute;
- authorization and safety constraints.

## 3. Synthesis procedure

1. Translate domain understanding into explicit learning objectives.
2. Identify the operations required: recognition, classification, inference, proof, prediction, simulation, planning, control, explanation, translation, discovery, or combinations.
3. Identify the representation each operation requires.
4. Specify memory, context, update and provenance needs.
5. Specify learning signal, feedback, adaptation and correction requirements.
6. Identify available candidate models and reusable components.
7. Determine whether to select, adapt, compose, or propose a new model.
8. Define tests, counterexamples, holdouts and acceptance thresholds.
9. Emit a model proposal with traceable rationale and explicit limitations.
10. Evaluate results and feed failures back into the requirement diagnosis.

## 4. Model proposal contract

Each proposal should record:
- model identity and version;
- domain and intended competence;
- source and requirement references;
- representation and architecture;
- learning method and data assumptions;
- tools, interfaces and compute dependencies;
- expected behavior and non-goals;
- evaluation plan and benchmark status;
- failure modes and abstention conditions;
- implementation and verification state.

## 5. Model creation versus model use

Selecting a model uses an existing capability. Adapting changes an existing model under a documented procedure. Composing connects multiple components under explicit contracts. Creating a model proposes or constructs a new structure and learning process. These are distinct operations and must not be conflated.

## 6. Generality hypothesis

The AGI-oriented hypothesis is that an infrastructure can repeatedly derive suitable learning systems for unfamiliar domains, rather than relying exclusively on one fixed model architecture. Generality must be demonstrated across materially different domains, including cases where the required cognitive operations and representations differ.

## 7. Evaluation

Use source-grounded positive cases, negative cases, boundary cases, adversarial counterexamples, independent holdouts, transfer tests and reproducibility checks. Report failures and unknowns. A model proposal or successful benchmark run does not establish general intelligence.

## 8. Interface

RDMS emits learning and model specifications to VTA. VTA determines the Tailor's Kit; WANGA-X produces an implementation Blueprint. The evidence layer captures what was actually built and tested.

# Vitruvian Tailors Architecture (VTA) and the Tailor's Kit

**Version:** 1.0  
**Status:** Architecture proposal / specification; full autonomous implementation not established  
**Parent:** Semantic 180 AoA / RDMS

## 1. Purpose

Vitruvian Tailors Architecture (VTA) is the domain-tailoring layer. Given an architecture and requirement profile derived upstream, VTA determines the concrete set of capabilities, components, interfaces, learning methods, validators and operational constraints needed to realize that architecture.

The metaphor is deliberate: the system does not force every task into one prefabricated suit. It derives the pattern from the measured requirements and assembles a Tailor's Kit appropriate to that pattern.

## 2. Position in the hierarchy

Cognitive Discernment → AoA → RDMS → VTA → Tailor's Kit Generator → WANGA-X Blueprint → implementation/runtime → verification.

VTA does not replace cognitive discernment, prove a model's quality, or instantiate unavailable infrastructure.

## 3. Inputs

- AoA architecture specification and rationale;
- RDMS learning requirements and model candidates;
- domain scope and task contract;
- source and evidence requirements;
- available component registry;
- compute, data, runtime and interface constraints;
- safety, authorization and governance boundaries;
- explicit unknowns and unresolved dependencies.

## 4. Tailor's Kit

A Tailor's Kit is a provenance-bearing build manifest. It can include:
- data and source connectors;
- source-preserving memory and envelope structures;
- semantic and mathematical representations;
- model or algorithm components;
- training, adaptation or inference methods;
- tools, APIs and adapters;
- evaluators, validators and counterexample generators;
- execution environment and compute requirements;
- monitoring, logging and evidence capture;
- permissions, quarantine and rollback controls.

Each component is classified:

| Decision | Meaning |
|---|---|
| REUSE | Existing component satisfies the requirement with adequate evidence |
| ADAPT | Existing component requires a documented transformation |
| BUILD | A missing capability must be specified and implemented |
| CONNECT | An adapter or interface is required |
| BLOCK | Unavailable, unsafe, unauthorized or insufficiently verified |
| DEFER | Requirement is understood but not currently implementable |

Every decision records the requirement it serves, evidence, owner, status, dependencies, compatibility contract, tests and rationale.

## 5. Tailor's Kit generation

1. Read the requirement profile and architecture contract.
2. Decompose requirements into capabilities.
3. Search the component registry and existing project assets.
4. Evaluate fit, provenance, status and compatibility.
5. Select REUSE / ADAPT / BUILD / CONNECT / BLOCK / DEFER.
6. Resolve dependencies and conflicts.
7. Produce a kit manifest and a human-readable explanation.
8. Pass the manifest to WANGA-X for a bounded Blueprint.
9. Test the implemented result against the original requirements.

## 6. Architectural constraints

- A component is not selected merely because it is available.
- Lexical similarity is not semantic fit.
- A component's status is inherited from evidence, not from its inclusion in a plan.
- Missing compute or runtime must be reported, not simulated as successful execution.
- A Blueprint is not a deployed model.
- Proprietary or protected mechanisms must respect the repository's disclosure boundary.
- The user retains final authority over project-level decisions.

## 7. Outputs

- Tailor's Kit manifest;
- component selection rationale;
- dependency and interface map;
- blocked/deferred requirements;
- test and verification plan;
- WANGA-X Blueprint input;
- traceability from every component to its source requirement.

## 8. Evaluation

Measure requirement coverage, provenance completeness, dependency correctness, interface compatibility, reproducibility, test coverage, explicit handling of unavailable components, and whether the final build satisfies the original cognitive requirement profile.

## 9. Status

VTA and the Tailor's Kit Generator are architecture specifications and research targets unless a specific implementation is separately marked BUILT / TESTED / VERIFIED.

# Semantic 180 — Global and System-Adapted Epistemic Architecture
**Document ID:** SEM180-EPISTEMIC-HIERARCHY-001  
**Version:** 1.0.0  
**Status:** ARCHITECTURE SPECIFICATION — interfaces defined; runtime implementation pending

## 1. Governing distinction

The architecture contains two different epistemic scopes:

1. **Global / Upper Epistemic System (GES):** one cross-system authority framework that governs the validity conditions, source discipline, semantic invariants, epistemic status vocabulary, drift controls, evidence requirements, and escalation rules applicable across the entire ecosystem.
2. **Local / System-Adapted Epistemic System (LES):** a domain- and system-specific epistemic implementation, designed for one subordinate system. It translates the global invariants into that system's own objects, evidence types, operations, risk boundaries, tests, and decision gates.

They are neither duplicates nor competing authorities. The local system is specialized; the global system is integrative. The local system may add stricter domain controls, but it cannot weaken, overwrite, or reinterpret global invariants without a controlled constitutional change.

## 2. Relationship and authority

GES is the governing reference for cross-system consistency. Each LES is responsible for epistemic correctness within its own system boundary.

- GES defines **what must remain invariant across all systems**.
- LES defines **how those invariants are tested and enforced in a particular system**.
- The comparison layer tests whether each LES faithfully implements GES and whether two or more LESs can interoperate without semantic or epistemic contradiction.
- The Institute's Prime/constitutional frame governs institutional jurisdiction and change control; it does not replace source-based epistemic adjudication.
- Independent Oversight OR audits, reports and escalates; it is not a substitute for either GES adjudication or local system controls.

## 3. Three-stage comparison model

### Stage A — Local epistemic fit
For every subordinate system, build a local epistemic profile:
- system identity, purpose, scope and excluded scope;
- primary sources and source authority;
- domain ontology / object model;
- claim types and evidence types;
- local definitions and boundary conditions;
- inference and transformation rules;
- local unknown / conflict / contradiction states;
- local risks and sensitive actions;
- tests, acceptance criteria and audit events.

### Stage B — Global conformance comparison
Map the local profile against GES using a fixed comparison matrix:

| Comparison dimension | Global requirement | Local adaptation question | Result |
|---|---|---|---|
| Source precedence | Source before interpretation | What is the authoritative source for this system? | CONFORM / GAP / CONFLICT |
| Boundary discipline | Boundary before leading | How is scope represented and checked locally? | CONFORM / GAP / CONFLICT |
| Status integrity | Preserve SEMANTICS / INTERPRETATION / FALSEHOOD | How does the local system map its statuses without collapsing them? | CONFORM / GAP / CONFLICT |
| Unknown handling | Unknown is not falsehood | What local state represents missing or insufficient evidence? | CONFORM / GAP / CONFLICT |
| Relation discipline | Analogy/representation is not identity | How are local relations typed and prevented from becoming identity claims? | CONFORM / GAP / CONFLICT |
| Evidence lineage | Claims trace to sources | Can every material claim be traced to source and locator? | CONFORM / GAP / CONFLICT |
| Drift control | Cross-boundary drift must be detected | Which domain-specific drift tests exist? | CONFORM / GAP / CONFLICT |
| Authority | Execution does not grant truth authority | Who may adjudicate, approve, execute and audit locally? | CONFORM / GAP / CONFLICT |
| Change control | Global invariants change only through controlled revision | Can local configuration mutate global invariants? It must not. | CONFORM / GAP / CONFLICT |
| Action safety | Sensitive actions require explicit authorization | What local approval and audit gate is required? | CONFORM / GAP / CONFLICT |

### Stage C — Integrated global result
The comparison layer produces:
- a **Local Fit Report** for each system;
- a **Cross-System Compatibility Report** for every relevant pair or group of systems;
- a **Global Epistemic Integrity Report** aggregating all local reports;
- an exception register with owner, evidence, severity, mitigation and status.

The global result is not an average score that can hide a critical failure. A single critical conflict with a global invariant blocks conformance for the affected system or interface. Unknown evidence remains UNKNOWN; it is not silently scored as a pass.

## 4. Local adaptation is not local sovereignty

A local epistemic system may:
- define domain-specific evidence and source hierarchies;
- add specialized filters, validators and domain terminology;
- impose stricter thresholds or approval gates;
- define local operational states and domain-specific test suites;
- map its data model into the global semantic vocabulary.

A local epistemic system may not:
- redefine the global SEMANTICS / INTERPRETATION / FALSEHOOD categories;
- turn unknown into falsehood or absence into a negative fact;
- promote an analogy or assigned relation into identity;
- bypass source lineage or boundary checks;
- change FEK/global invariants at runtime;
- grant a model, agent, persona or tool authority merely because it performs a task.

## 5. The global system is composed from local evidence, not by flattening local systems

GES must not pretend that all domains use identical evidence, objects or operational tests. It integrates their conformance mappings while preserving each local system's native distinctions.

The aggregation process is:
1. register each local system and its version;
2. load its local epistemic profile and source register;
3. map local terms, statuses, relations, evidence and authorities to global equivalents;
4. mark mappings as EXACT, NARROWER, BROADER, PARTIAL, NON_EQUIVALENT or UNKNOWN;
5. run local conformance tests;
6. run cross-system compatibility tests;
7. resolve conflicts or keep interfaces blocked;
8. publish a versioned global report with full traceability.

No semantic equivalence is inferred from similar labels or shared numbering.

## 6. Required architecture objects

- `GlobalEpistemicProfile`: global invariants, FEK version, allowed status vocabulary, source rules, drift rules and change authority.
- `LocalEpistemicProfile`: system-specific sources, scope, ontology, evidence, validators, risks and approvals.
- `EpistemicMapping`: typed mapping between a local concept/status/relation and a global concept/status/relation, including evidence and mapping strength.
- `ConformanceTest`: test definition, inputs, expected result, actual result, evidence, version and status.
- `CompatibilityFinding`: cross-system mismatch, affected interface, severity, evidence and disposition.
- `GlobalIntegrityReport`: aggregated conformance findings; critical conflicts cannot be averaged away.
- `ChangeProposal`: requested change, scope, rationale, source evidence, impact analysis, approvals and migration plan.

## 7. Decision protocol

For each local system:
- **PASS / CONFORM:** required evidence and tests show alignment with global invariants.
- **ABSTAIN / UNKNOWN:** insufficient evidence to determine alignment.
- **LOCK / BLOCKED:** required mapping, configuration, authority or approval is absent.
- **FAIL / CONFLICT:** evidence demonstrates violation of a global invariant.

Keep semantic truth-status separate from operational gate state. A local result of UNKNOWN is not a semantic FALSEHOOD. A system can be operationally LOCKED without its claims being false.

## 8. System adaptation template

Every subordinate system architecture must contain a dedicated section titled **Local Epistemic Adaptation**, with:
1. local purpose and boundary;
2. local source hierarchy;
3. local objects, terms and relations;
4. local claim and evidence types;
5. local epistemic validators;
6. local drift and contradiction tests;
7. local decision/approval gates;
8. mapping to GES invariants;
9. incompatibilities and unresolved mappings;
10. version and audit trail.

The system architecture is not accepted as complete until this section and its conformance report exist.

## 9. Comparison output and global synthesis

The architecture workflow must always produce two views and one synthesis:

**View 1 — Local:** the epistemic system adapted to the specific subordinate system.

**View 2 — Global:** the upper epistemic system's requirements applied to that local design.

**Synthesis — Integrated:** the compatibility result showing what is shared, what is domain-specific, what is narrower or broader, what conflicts, and what remains unknown. This synthesis then updates the global map without erasing local distinctions.

## 10. Non-negotiable invariants

- One global epistemic governance framework; multiple local epistemic implementations.
- Local adaptation specializes global rules; it does not replace them.
- Global integration compares and composes local results; it does not flatten them.
- Source and boundary precede interpretation and leading.
- Unknown is not falsehood.
- Similarity is not identity.
- Every mapping is typed and evidence-backed.
- Critical conflicts cannot be averaged away.
- No local system may mutate global FEK at runtime.
- Every change is versioned, attributable and auditable.

## 11. Implementation sequence

1. Instantiate the GlobalEpistemicProfile from approved primary axioms (do not infer missing axioms).
2. Create a LocalEpistemicProfile for each subordinate system being architected.
3. Build the local-to-global mapping register.
4. Implement local conformance tests.
5. Implement cross-system compatibility tests.
6. Implement report aggregation with critical-conflict blocking.
7. Add the Local Epistemic Adaptation section to each system architecture.
8. Require a passing or explicitly approved exception report before enabling inter-system execution.

**Current implementation status:** This document defines the architecture and contracts. It does not claim that GES, LES adapters, comparison engines or runtime gates are deployed.

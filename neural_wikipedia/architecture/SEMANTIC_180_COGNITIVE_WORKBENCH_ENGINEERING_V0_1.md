# Semantic 180 Cognitive Workbench — Engineering Specification v0.1

**Status:** Engineering baseline / proposed implementation contract. This document does not claim that the workbench is implemented, tested, or cognitively capable.
**Date:** 2026-12-13
**Repository:** WANGA-LAB / Neural Wikipedia
**Change type:** Additive specification. Existing architecture, source documents, graphs, diagrams, and axioms remain unchanged.

## 1. Engineering decision

Semantic 180 is not being developed as a memory store with a visualization layer. The target is an operable cognitive workbench: a system in which a user or bounded computational process can work *through* structured knowledge using explicit cognitive tools.

Memory and provenance are necessary infrastructure, but they are not the product's cognitive capability. The workbench must expose operations that let an operator inspect, distinguish, relate, project, transform, test, compare, navigate, and restore structures while preserving source authority and uncertainty.

The workbench is intended to support intelligence-like operations. This specification does not claim human-like understanding, consciousness, AGI, or independently validated cognition.

## 2. Source-grounded constraints inherited from existing project documents

This specification extends, and does not replace:

- `docs/semantic-180/dynamic-cognition-and-evolving-graph.md`: evolving understanding states; 360 abstract points; source, extraction, understanding state and illustration kept distinct; diagrams are versioned projections; existing diagrams are adopted as initial working representations; projection may become dynamic and spatial.
- `neural_wikipedia/architecture/SEMANTIC_180_RECURSIVE_COGNITIVE_ENVELOPES_V0_1.md`: abstract apprehension is distinct from representation; logical/analytical relations precede ontological commitment; nested envelopes preserve earlier envelopes; cognition is separate from control/correction.
- `neural_wikipedia/graphs/JOHNSON_NEURAL_GRAPH_V0_1.md`: representation, reduction and execution maps remain distinct; catalog association is not semantic entailment; unresolved mappings remain unresolved.
- Repository architecture overview: Point-and-Place Network, Envelope Network, and Pipeline/Tube Network are distinct operational networks and must not be collapsed.

Inherited invariants:

1. Source authority is not delegated to a graph, projection, score, model, or generated output.
2. A representation is not the source, phenomenon, or abstract structure it represents.
3. A projection is a versioned view derived from a declared state; it cannot silently rewrite that state or its sources.
4. Source statement, extraction, apprehension, interpretation, hypothesis, proposal, decision, and UNKNOWN remain distinguishable.
5. UNKNOWN remains UNKNOWN until sufficient evidence and authorized review resolve it.
6. Transformations are additive and reversible where possible; prior versions and failure states remain available.
7. A new representation must be checked against the structure and source from which it was derived.

## 3. Product definition: cognitive workbench, not passive archive

The workbench provides a set of explicit operations. Each operation has typed inputs, outputs, preconditions, provenance, and tests.

### 3.1 Cognitive operations

| Operation ID | Operation | Purpose | Output |
|---|---|---|---|
| COG-01 | OBSERVE | Inspect a source, structure, diagram, or current state without changing it | Observation record with source anchors |
| COG-02 | DISTINGUISH | Identify and preserve differences, boundaries, and non-equivalences | Distinction set; unresolved pairs remain UNKNOWN |
| COG-03 | RELATE | Propose or record a typed relation between structures | Relation record with evidence/status |
| COG-04 | APPREHEND | Build a provisional account of the abstract/logical structure supported by observations and relations | Apprehension envelope, explicitly separate from interpretation |
| COG-05 | PROJECT | Produce a view of a declared structure into a selected representational space | Projection artifact plus projection lineage |
| COG-06 | TRANSFORM | Apply a declared operation to a structure or projection | New version, transformation trace, equivalence obligations |
| COG-07 | COMPARE | Compare two structures, states, or projections without assuming equivalence | Difference map and preserved disagreements |
| COG-08 | TEST | Run invariants, source-conformance checks, and transformation-specific tests | Test report; pass/fail/undetermined per assertion |
| COG-09 | NAVIGATE | Traverse structures by typed relations, region, envelope, dimension, or source | Navigation trace; no implicit semantic inference |
| COG-10 | RESTORE | Reopen a prior valid state while retaining the failed/intermediate history | Restored branch and audit trail |

These operation names are engineering handles, not claims that the underlying cognitive functions have been fully defined. Each requires its own versioned contract and test suite.

### 3.2 Cognitive operation is not control/correction

The cognitive workbench performs observation, distinction, relation discovery, apprehension, projection, transformation, comparison and navigation.

A separate control and correction service enforces permissions, source authority, invariants, halt conditions, versioning, audit, and restoration. A failed validation does not itself constitute understanding. A cognitive proposal does not authorize itself to alter a source or axiom.

## 4. Structural substrate: preserve non-equivalent structures

The implementation must not force all content into one universal node-edge graph.

The initial substrate must support distinct, linked structure types:

- **Source structure:** exact source objects, spans, editions, context and source-defined organization.
- **Point-and-Place structure:** abstract points, total/particular place, participation and version-specific positions.
- **Envelope structure:** containment, nesting, extraction, splitting, recombination, scope and lineage.
- **Pipeline/Tube structure:** routes, branches, convergence, feedback, quarantine and transfer.
- **Relational structure:** typed relations, direction, arity, conditions, scope and evidence.
- **Projection structure:** a derived view into a declared space, including 2D, 3D and candidate higher-dimensional representations.
- **Apprehension structure:** a provisional account of abstract/logical relations, with explicit open questions and alternatives.

A structure may participate in more than one network without being reduced to any of them. Cross-network links require an explicit typed bridge and must retain both endpoint identities and source lineage.

## 5. Projection and semantic demonstration

The system must distinguish at least three different artifacts:

1. **Diagram:** a 2D or otherwise conventional depiction of selected elements and relations.
2. **Multidimensional projection:** a transform of a declared structure into a coordinate/visual/interactive space. It may expose relations or combinations not visible in the original 2D view.
3. **Semantic demonstration:** an executable or inspectable demonstration in which a declared structural operation makes a semantic relation, constraint, or formation observable.

A semantic demonstration is not merely an interpretation written beside a diagram. It must expose:
- the input structure and its version;
- the operation or projection applied;
- the relations and invariants that govern the operation;
- the resulting structure/view;
- what became observable that was not observable in the prior view;
- what information is lost, hidden, or ambiguous in the projection;
- the source and apprehension records that justify the demonstration.

### 5.1 Projection contract

Every projection must declare:

- `projection_id`, version and parent structure/state;
- source and evidence references;
- target space/dimensionality and coordinate convention;
- transformation/operator identifier and version;
- preserved invariants;
- known information loss or non-injective behavior;
- reversibility status and inverse operation, if one exists;
- visibility/occlusion rules;
- epistemic status of each displayed relation;
- validation results.

No claim that a higher-dimensional projection is semantically faithful may be made solely because it is visually compelling. Fidelity is a testable obligation against declared invariants and source-grounded structure.

### 5.2 Projection as an active cognitive tool

A projection must be manipulable as an object of inquiry, not just rendered as an image. The operator should be able to:
- select a region, point, relation, envelope, or route;
- change viewpoint or projection parameters;
- inspect the structure before and after a transform;
- follow a relation across views;
- compare multiple projections of the same parent structure;
- reveal occluded or collapsed relations where the transform permits;
- record an observation or a new hypothesis without changing the source;
- restore the previous view and operation state.

The first implementation may use a conventional 3D interactive scene. Higher-dimensional support must be represented through explicit parameterization, slicing, projection families, or other declared methods; it must not be advertised as literal visualization of arbitrary dimensions.

## 6. Initial executable vertical slice

Build one narrow end-to-end slice before attempting a full cognitive system.

### Input

A source-linked structure containing:
- a small set of identified points/elements;
- typed relations;
- at least one envelope or region;
- explicit source anchors;
- at least one unresolved relation marked UNKNOWN.

The first fixture may be a synthetic engineering fixture. A separate source-grounded fixture based on a user-selected existing diagram must follow; do not invent kabbalistic source relations.

### Required workflow

1. Load the immutable source/structure fixture.
2. OBSERVE it and display its provenance.
3. DISTINGUISH two elements or relations that are similar but not equivalent.
4. APPREHEND a provisional relational structure without converting it into ontology.
5. PROJECT the structure into 2D and 3D views.
6. Apply one reversible TRANSFORM or viewpoint/projection change.
7. COMPARE the before/after states and expose preserved, hidden, changed, and UNKNOWN relations.
8. TEST declared invariants and source lineage.
9. RESTORE the prior state and verify that the original structure and audit trail remain intact.

### Acceptance criteria

The vertical slice is accepted only if:

- source records are immutable through all cognitive operations;
- each derived artifact has stable identity and parent lineage;
- two non-equivalent relations remain distinguishable after projection;
- UNKNOWN is visible and is not silently filled;
- a 2D view and a 3D view can be compared against the same parent structure;
- a transform records its operator, parameters and effects;
- any information loss or occlusion is reported;
- the previous state can be restored without deleting the failed/intermediate state;
- tests can reproduce the same result from the same fixture and versioned parameters;
- the UI supports inspection and manipulation, not merely a static exported picture.

A passing synthetic fixture demonstrates software behavior only. It does not validate the interpretation of any primary wisdom source or establish general cognitive capability.

## 7. Minimal implementation components

Initial service boundaries:

- **Structure Registry:** typed structures, stable IDs, versions and links between non-equivalent structure types.
- **Source/Provenance Store:** immutable source objects, spans, citations and lineage.
- **Cognitive Operations Runtime:** executes versioned operation contracts.
- **Projection Runtime:** 2D/3D projection operators and later higher-dimensional projection methods.
- **Invariant & Equivalence Tester:** validates declared invariants and reports unknown/unverified equivalence.
- **Control/Restore Service:** authorization, HALT, audit, branch, rollback/restore.
- **Workbench UI:** inspect, manipulate, compare, navigate and record observations.

These are proposed implementation boundaries, not existing deployed services.

## 8. Initial data contracts

Use versioned JSON Schema or equivalent typed contracts. The following conceptual records are required; exact schema files are a next implementation task.

### StructureRecord
`id, type, version, elements[], relations[], regions[], source_refs[], epistemic_status, parent_refs[], created_by_operation`

### RelationRecord
`id, source_endpoint[], target_endpoint[], relation_type, direction, arity, conditions[], scope, evidence_refs[], status, confidence_if_applicable, version`

Confidence must never replace evidence or epistemic status. UNKNOWN is not a low confidence score.

### OperationRecord
`id, operation_type, operator_version, input_refs[], parameters, preconditions[], output_refs[], trace[], validation_refs[], status`

### ProjectionRecord
Fields specified in §5.1.

### ApprehensionEnvelope
`id, parent_refs[], observations[], distinctions[], proposed_relations[], alternatives[], open_questions[], source_refs[], status, version`

An ApprehensionEnvelope is provisional. It is not a source, final interpretation, or ontology.

### Audit/RestoreRecord
`id, prior_state_ref, attempted_state_ref, reason, validation_results[], restore_target, restored_state_ref, timestamp, actor`

## 9. Test strategy

Create a test suite with separate classes:

- **Source integrity:** source bytes/spans and references remain unchanged.
- **Structural integrity:** IDs, endpoints, arity, direction, containment and relation types remain valid.
- **Distinction preservation:** similar but non-equivalent relations are not merged.
- **Projection fidelity:** declared invariants survive or their violation/loss is reported.
- **Dimensional comparison:** 2D/3D views remain traceable to the same parent structure.
- **Transformation reversibility:** reversible operations restore the exact prior state; non-reversible operations declare their loss.
- **Epistemic integrity:** UNKNOWN and competing alternatives remain explicit.
- **Cognitive-tool usability:** an operator can perform the vertical-slice workflow without editing source data.
- **Restore integrity:** restore creates a new branch/state and preserves the failed history.

Do not use one aggregate score as a substitute for these independent results.

## 10. Build sequence

**B0 — Contracts and fixture**
- Define typed records and IDs.
- Create one synthetic fixture with source anchors and UNKNOWN.
- Define invariants and golden expected results.

**B1 — Structural runtime**
- Load, inspect, navigate and compare structures.
- Implement immutable source/provenance references.
- Implement versioned operation traces.

**B2 — Projection workbench**
- Implement 2D and interactive 3D projections from the same parent structure.
- Implement selection, viewpoint changes, relation highlighting and projection comparison.
- Report occlusion and information loss.

**B3 — Cognitive operations**
- Implement OBSERVE, DISTINGUISH, RELATE, APPREHEND and TEST as explicit, inspectable operations.
- Keep proposed relations separate from source assertions.

**B4 — Transform and restore**
- Implement one reversible structural/view transform.
- Implement branch-based restore and audit verification.

**B5 — Source-grounded demonstration**
- Select one existing diagram and its exact primary source.
- Extract the diagram's elements and relations without filling source gaps.
- Build a source-grounded fixture and repeat B0–B4.
- Only then evaluate whether the demonstration reveals structural semantics beyond the original 2D diagram.

## 11. Non-goals for this first build

- No claim of AGI, consciousness, human-equivalent understanding, or autonomous cognition.
- No forced unification of Point-and-Place, Envelope, Pipeline/Tube, source, relational and projection structures.
- No automatic ontological commitment from a projection or relation.
- No use of visual complexity as a proxy for semantic depth.
- No reconstruction of missing source relations from analogy.
- No replacement of existing graphs, diagrams, axioms, or architecture documents.
- No claim that arbitrary higher dimensions are directly visualized by a 3D screen.

## 12. Immediate engineering tasks

1. Add machine-readable schemas for StructureRecord, RelationRecord, OperationRecord, ProjectionRecord and ApprehensionEnvelope.
2. Add the synthetic fixture and golden tests.
3. Build a minimal interactive 2D/3D projection workbench.
4. Implement operation tracing and source immutability.
5. Demonstrate one reversible transform and verified restore.
6. Create a source-grounded diagram fixture only after selecting and extracting its exact source.

**Completion rule:** mark each task BUILT only after code exists; TESTED only after repeatable tests pass; VERIFIED only after the relevant source and acceptance criteria have been reviewed. This document alone does not change any implementation status.

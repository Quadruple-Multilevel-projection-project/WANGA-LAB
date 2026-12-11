# Johnson Abstract Points — Source-Grounded Catalog v1

Date: 2026-12-11  
Repository: WANGA-LAB / Logic Wiki  
Status: Initial project vocabulary; not an externally validated scientific ontology.

## Purpose

This note records the first catalog of the project's term **Johnson abstract point** and related concepts. The entries were added to `logic_wiki/data/articles.json` with explicit project-proposal or architecture-contract statuses. They should not be presented as established scientific facts.

## Source basis and limitations

1. The project conversation supplied the framing: abstract points, a total place and particular places, a 360-degree representational map, semantic clouds, possible superposition, and a Johnson mapping processor.
2. The Recall card **“2. שש מישורי האחריות”** contains the available Magma X / Semantic 180 architecture baseline. It defines source-preserving segmentation (R0–R8), typed relations (REL), the need to preserve UNKNOWN and conflicts, provenance, and a distinction between semantic truth status and operational state.
3. The Recall architecture explicitly says that REL assignments are representational relations and do not, by themselves, establish an ontological relation in reality. It also says that the canonical list of 175 receptors and the identity of the 14 “medusot” remain blocked pending source extraction.
4. Previously uploaded source files are no longer available to reopen in this session. Consequently, this is a first-pass extraction from the accessible conversation and Recall architecture card, not a complete scan of every project document.
5. The origin of the name “Johnson,” including the proposed attribution to Johnson Wang, has not been independently verified. It is recorded as a user-supplied project naming convention, not as a biographical or historical fact.

## Initial catalog entries

| ID | Term | Initial meaning | Status |
|---|---|---|---|
| `johnson-abstract-point` | Johnson abstract point | A typed semantic representation unit with stable ID, definition, scope, source, epistemic state and relations. | User-supplied project proposal; not empirically verified |
| `abstract-point-cloud` | Abstract point cloud | A set of points connected by explicitly typed relations; graph proximity alone does not establish semantic similarity. | Hypothesis requiring formal definition |
| `total-and-particular-place` | Total and particular place | A proposed distinction between an encompassing representational frame and a particular instance/context. | Hypothesis requiring formal definition |
| `360-degree-representation` | 360-degree representation map | A proposed index of perspectives or representational states. The meaning of “degree” must be specified before using it as a physical coordinate. | Specification required |
| `semantic-superposition` | Semantic superposition | Multiple unresolved representational alternatives preserved together pending evidence or a decision rule. | Hypothesis requiring formal definition |
| `semantic-relation-assignment` | REL assignment | A directed, typed relation between units, with purpose, scope, source/convention, evidence and review state. | Project architecture contract; review required |
| `johnson-mapping-processor` | Johnson mapping processor | A proposed mapping/processing system for points, relations, alternatives and representation layers. | Specification required |
| `point-provenance-and-epistemic-state` | Point provenance and epistemic state | Every point tracks source, scope, epistemic status and history; operational status is stored separately. | Project architecture contract; review required |
| `johnson-point-catalog` | Johnson point catalog | A canonical registry for point IDs, definitions, type, place/context, optional coordinates, relations, provenance and schema version. | Initial catalog in progress |

## Proposed canonical point record

The following is a **schema proposal**, not a claim that all fields already exist in the running system:

- `point_id`: immutable stable identifier.
- `label`: preferred name.
- `definition`: bounded definition, avoiding implicit expansion.
- `unit_type`: concept, claim, place, relation, perspective, rule or unresolved question.
- `context_id`: the representational place/context to which the point belongs.
- `parent_context_id`: optional total/enclosing context, only when an explicit containment relation is justified.
- `angle_index`: optional 0–359 index; must be declared as a semantic index unless physical coordinates are actually defined.
- `coordinates`: optional typed coordinate object, not inferred from a drawing.
- `relations`: typed, directed REL assignments with source/evidence and review state.
- `epistemic_status`: source-supported, interpretation, hypothesis, contradicted, or unknown.
- `operational_state`: separate decision field, such as PASS, ABSTAIN, LOCK or FAIL.
- `source_refs`: stable references to the source and exact locator.
- `schema_version` and `change_log`: reproducibility and controlled evolution.

## Architectural deductions (explicitly labeled as interpretation)

### 1. A point is more than a coordinate

The strongest useful interpretation is that a Johnson point should be a **typed semantic unit**, not just a dot on a 360-degree circle. Its identity, definition, scope, source, epistemic status and relations are as important as its place in a visualization.

### 2. “Place” needs at least two distinct relation types

The project discussion suggests a distinction between:
- **representational containment**: a particular context is mapped within an encompassing context; and
- **cross-world correspondence**: two contexts are related for comparison without asserting that one literally occupies the other.

These should be separate typed relations. A diagram must not silently turn analogy, hierarchy or correspondence into physical containment.

### 3. Superposition should be typed by domain

At the semantic layer, “superposition” can mean preserving several unresolved interpretations. A physical quantum claim requires a separate formal model and evidence. The same word must not cause an automatic transition from a semantic representation to a physical claim.

### 4. The 360-degree model is an index until specified further

A complete circle can be a useful organizing convention, but it does not by itself prove that every possible state of reality is covered. The catalog needs rules for angular resolution, wrap-around at 0°/360°, missing sectors, overlap, and whether a degree is a label or a measurable coordinate.

### 5. Provenance is part of the point, not an optional footnote

The Semantic 180 architecture's source-first approach implies that a point without a locator and epistemic status cannot be promoted to a canonical fact. A project hypothesis can still be catalogued, but must remain visibly a hypothesis.

## What is new in this pass

- The project idea can be expressed as a **registry + typed relation graph + epistemic state machine**, rather than as a visual diagram alone.
- The distinction between total/particular place becomes operational only when containment and correspondence are separate relation types.
- “Semantic superposition” can be implemented as a set of unresolved alternatives with evidence and decision conditions, without claiming physical quantum behavior.
- The Logic Wiki already has a source-grounded data contract. Therefore these concepts belong in `articles.json` as proposal/contract entries with explicit status, not as unqualified encyclopedia facts.
- The existing architecture gives a practical safeguard: keep content status (source-supported / interpretation / hypothesis / unknown) separate from runtime state (PASS / ABSTAIN / LOCK / FAIL).

## Open questions / blockers

1. What primary source gives the canonical definition of a “Johnson abstract point”?
2. What is the verified origin of the name “Johnson”?
3. Is an angle a semantic perspective index, a geometric coordinate, or something else?
4. What exact relation types are permitted between total places, particular places and different “worlds”?
5. What is the canonical mapping between the 175 receptors, 14 gates and 14 medusot? The accessible architecture says this remains unresolved; no links should be fabricated.
6. Which original project files define the intended point inventory? They need to be uploaded again to complete source-by-source extraction.

## Repository integration

The following article IDs were added to `logic_wiki/data/articles.json`:
- `johnson-abstract-point`
- `abstract-point-cloud`
- `total-and-particular-place`
- `360-degree-representation`
- `semantic-superposition`
- `semantic-relation-assignment`
- `johnson-mapping-processor`
- `point-provenance-and-epistemic-state`
- `johnson-point-catalog`

The source registry also records the project conversation and the accessible Recall architecture card with limitations and statuses.

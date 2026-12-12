# Semantic 180 — 360° Abstract Point Field
Version: 0.1.0
Status: architecture proposal / implementation seed
Owner: Model 1 / KRAKEN
Integration target: Neural Johnson Repository Graph

## 1. Purpose

Define a universal *addressing and relation field* in which a 360° frame can describe:
- the circle as a complete angular field;
- any addressable point in its interior;
- nested regions and points at progressively finer resolutions;
- a point's state, source boundary, epistemic status and relations;
- links from each point to Neural Johnson graph nodes and source records.

The 360° field is not a claim that reality is literally a two-dimensional circle. It is a representational coordinate contract. Domain-specific coordinate frames may be attached without being collapsed into the base frame.

## 2. Critical distinction: 360° is coverage, not a count of 360 points

The base field has continuous angular coverage. It must not be implemented as only 360 fixed bins or 360 named points. A finite discretization may be generated for a chosen resolution, but it is a view/index over the field, not the field itself.

A point address is parameterized by:
- `theta_deg`: angular coordinate in [0, 360);
- `rho`: normalized radial coordinate in [0, 1];
- `depth`: optional nested coordinate frame / layer;
- `resolution`: requested precision or subdivision level;
- `state_ref`: optional state/context snapshot.

This is a polar addressing frame for a circular view. It does not imply that all semantic, temporal, logical or ontological dimensions are reducible to polar geometry. Such dimensions are attached as typed coordinate frames or descriptors.

## 3. Generative hierarchy

```text
360° FIELD
├── angular domain [0°, 360°)
├── radial domain [0, 1]
├── center / boundary / interior regions
├── resolution hierarchy
│   ├── coarse partition
│   ├── medium partition
│   ├── fine partition
│   └── arbitrary requested precision
├── nested coordinate frames
│   ├── domain frame
│   ├── source frame
│   ├── semantic frame
│   ├── logical frame
│   ├── epistemic frame
│   └── temporal / state frame
└── point addresses connected through Neural Johnson
```

The circle is the complete base field. Any interior point is addressed by its coordinates and frame; a point can itself open a nested field at a finer resolution. The system must not pre-enumerate an infinite set. It resolves addresses lazily at the requested precision.

## 4. Canonical point record

Each point record must include:
- stable `point_id`;
- `frame_id` and `parent_point_id` when nested;
- coordinate address and declared resolution;
- point kind (field, boundary, center, region, point, coordinate-frame, state);
- description and typed descriptors;
- source references and provenance;
- truth status: `SEMANTICS`, `INTERPRETATION`, `FALSEHOOD`, or `UNKNOWN` where no status is established;
- operational state: `PASS`, `ABSTAIN`, `LOCK`, `FAIL`;
- relation references to Neural Johnson graph edges;
- explicit limits and unresolved questions.

Unknown is retained as unknown; it is not silently converted to falsehood or absence.

## 5. Relation model and Neural Johnson connection

The 360° field owns point addresses and their coordinate frames. Neural Johnson owns the graph topology: nodes, typed edges, source links, repository compositions and traversal.

The integration contract is:
1. a point may reference one or more graph node IDs;
2. a graph node may be projected into one or more point frames;
3. every edge declares relation type, directionality, purpose, scope and provenance;
4. a representational relation is not automatically an inherent or ontological relation;
5. multiple projections may coexist; no projection overwrites the source record;
6. graph traversal never upgrades an unverified relation into a verified fact.

## 6. Resolution

Resolution is requested, not globally fixed. The implementation should support:
- coarse / medium / fine named presets;
- numeric precision or subdivision depth;
- adaptive refinement around a selected point;
- parent/child address lineage;
- stable identity for a point across view-resolution changes.

A resolution change creates a new view or child address; it must not mutate the identity or provenance of the underlying source point.

## 7. State and time

A point can have multiple state snapshots. A state is identified by `state_id`, timestamp, context and source set. State changes are append-only events or versioned snapshots; historical states remain addressable. A point's geometric address is not itself its state.

## 8. Projection and boundary safeguards

- Do not equate angle with meaning, radius with truth, center with authority, or boundary with nonexistence.
- Do not force unlike domains into one coordinate system. Attach a typed frame and explicit mapping rule.
- Keep source, claim, inference and interpretation separate.
- Preserve the FEK as fixed during a run; REL assignments are scoped, explicit and provenance-bearing.
- If a mapping rule is missing or a coordinate is ambiguous, return `ABSTAIN` and preserve the unresolved input.
- No automatic publishing, deployment or source mutation is authorized by this specification.

## 9. First implementation milestone

The first implementation should:
1. validate and normalize point addresses;
2. create stable deterministic IDs for frame/address/resolution tuples;
3. represent point-to-point and point-to-repository relations;
4. export a JSON graph that can be consumed by the Neural Johnson viewer;
5. test boundaries (0°/360°, center, circumference), precision, nested frames, unknown status and provenance preservation.

## 10. Status

This document is a new engineering proposal derived from the project direction and the reviewed architecture materials. It is not a source-verified metaphysical definition, not a completed ontology, and not evidence that the entire 360° field is already populated.

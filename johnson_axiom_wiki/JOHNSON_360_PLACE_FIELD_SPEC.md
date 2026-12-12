# Johnson Neural Wiki — 360° Place Field and Particle-Property Projection

**Status:** implementation specification / research hypothesis where marked  
**Target branch:** `feature/johnson-axiom-neural-wiki-v1`  
**Parent system:** Johnson Neural Wiki + Semantic 180  
**Purpose:** define a reproducible 3D computational model for the 360-point place field, its central axis, scientific-property lenses, and source-grounded links to particle physics.

## 1. Core model

The 360-point field is a computational coordinate system, not a claim that nature contains exactly 360 fundamental points or that each abstract point is a physical particle.

- **Place field:** the complete coordinate domain in which relations, projections and candidate configurations can be represented.
- **360 angular samples:** one complete azimuthal sweep around the field. Each sample is a stable address, not a preassigned scientific fact.
- **Depth coordinate:** separates layers, scales, source domains, or projection states without conflating them.
- **Central axis:** the common projection/transform spine through which each lens can inspect the same field under a different formalism.
- **Lenses:** typed transformations and views (particle properties, geometry, dynamics, information, computation, learning, hardware, etc.). A lens may expose, hide, aggregate or transform fields, but must retain source and transformation provenance.
- **Bat Ayin Core:** integration/orchestration point. It does not overwrite source facts or turn an inference into a source-established claim.
- **Iris / semantic field:** the surrounding domain of source-linked nodes and relations.
- **Pupil / center:** the central reference/axis, not an assertion that all scientific phenomena reduce to one physical object.
- **Semantic rays:** typed, directed or undirected relations between field points and the central axis / other points.

The 2D drawing is a projection: a ring with a central line/axis. The implementation is 3D and supports rotation, depth, layer toggles and lens switching.

## 2. Coordinate construction

For angular index i in {0,...,359}, depth layer z, and optional radius r:

- theta(i) = 2*pi*i/360
- x(i,r) = r*cos(theta(i))
- y(i,r) = r*sin(theta(i))
- z = explicit layer coordinate

Each point receives immutable ID `J360-P000` ... `J360-P359` for the base ring. Additional depth-layer instances use a composite key `(point_id, layer_id)`; do not silently create more base angular points.

The central axis is `J360-AXIS-001`, represented as a line/curve parameterized by z. It is not counted among the 360 points.

A point record must separate:
1. coordinates;
2. domain membership;
3. measured/scientific attributes;
4. relations;
5. provenance;
6. uncertainty and missingness;
7. lens projections;
8. version and snapshot metadata.

No arbitrary assignment of particle properties to points is permitted. Properties are attached through source-backed mappings or explicit research hypotheses. If a property does not apply, use `NOT_APPLICABLE`; if no evidence exists, use `UNKNOWN`; never fill either with zero.

## 3. Scientific-property vector and particle physics

Use a typed, extensible attribute registry. For particle-physics records, include only attributes supported by a source record, with units and uncertainty where available:

- identity: PDG identifier, canonical name, aliases, particle/antiparticle status;
- classification: Standard Model family, boson/fermion, quark/lepton/gauge/Higgs/hadron category where applicable;
- quantum numbers: electric charge, spin, parity, charge parity, isospin, flavour quantum numbers, baryon/lepton number where defined;
- measured properties: mass, width, lifetime, magnetic moment and other listed quantities where applicable;
- decay: decay modes, branching fractions and uncertainties;
- interactions / couplings: only where the referenced source provides a defined quantity;
- experimental context: measurement, confidence level, limit, experiment, collision/process, energy and publication;
- theoretical status: observed, established, candidate, hypothetical/search-only, excluded under stated conditions;
- source metadata: source URL/DOI, table/listing, edition, access date, record version and license.

A field can be numeric, categorical, structured, interval-valued, or a source-linked statement. Do not flatten all attributes into one untyped embedding. Embeddings may assist retrieval but never replace the structured record.

**Important boundary:** not every particle has every property, and some quantities are not defined or not measured for a given state. Missing, undefined, inapplicable, upper/lower limits and measured zero are distinct states.

## 4. Source repositories and data interfaces

Initial verified source/tool candidates:

1. Particle Data Group (PDG), current Review of Particle Physics and particle listings: https://pdg.lbl.gov/2026/
   - yearly-updated evaluated listings and summary tables;
   - record the edition and listing/table used;
   - preserve uncertainties, limits and source notes.
2. Scikit-HEP `particle`: https://github.com/scikit-hep/particle
   - Python interface to PDG particle data and PDG identifiers;
   - use its versioned data files and API as a structured ingestion interface, not as a replacement for citing PDG.
3. CERN Open Data Portal: https://opendata.cern.ch/
   - use for event-level datasets and experiment documentation where relevant;
   - preserve dataset DOI, experiment, release, format, selection and provenance.
4. Scikit-HEP ecosystem: https://github.com/scikit-hep
   - inspect `uproot`, `awkward`, `pyhf` and related repositories only for specific ingestion/analysis needs; pin versions and test reproducibility.

Repository discovery is not validation. Before ingestion, inspect each repository's license, release, schema, tests, update cadence and data provenance. Store a source manifest and checksum for each imported artifact.

## 5. Multi-lens architecture

Implement lenses as versioned transformation modules. Initial lens registry:

- `LENS-PARTICLE`: particle identity, quantum numbers, mass/width/lifetime, decays and experimental evidence.
- `LENS-GEOMETRY`: 3D coordinates, angular neighborhoods, radial/depth relations and projections.
- `LENS-DYNAMICS`: event/state transitions and time-dependent data; only when source data supports it.
- `LENS-FIELD`: field-theory concepts and mathematical relations; distinguish formal definitions from measured quantities.
- `LENS-INFORMATION`: entropy/information measures with explicit definitions, units and assumptions.
- `LENS-COMPUTATION`: algorithms, complexity, representations and simulation procedures.
- `LENS-COGNITION`: cognitive-science constructs and measured neural/behavioral evidence; never infer a brain mechanism from a visual analogy.
- `LENS-AI-ARCH`: model architectures, learning objectives, inference, memory, agents and evaluation.
- `LENS-HARDWARE`: chips, memory, interconnect, precision, power, compiler and measured workload.
- `LENS-SEMANTIC`: project vocabulary, source boundaries, definitions and epistemic state.

A lens is a view/transform, not a source of authority. Each output must record input node IDs, source IDs, transform name/version, parameters, timestamp, and whether it is a direct view, derived calculation, inference or hypothesis.

## 6. Graph model

Use typed nodes:
- `PlacePoint`, `Axis`, `Lens`, `ScientificEntity`, `Particle`, `Property`, `Measurement`, `Dataset`, `Source`, `Claim`, `Projection`, `ModelArchitecture`, `LearningMethod`, `Hardware`, `CognitivePhenomenon`.

Use typed edges, including:
- `LOCATED_AT`, `ANGULAR_NEIGHBOR_OF`, `PROJECTS_THROUGH`, `OBSERVED_IN`, `HAS_PROPERTY`, `MEASURED_BY`, `SUPPORTED_BY`, `CONSTRAINED_BY`, `DERIVED_FROM`, `RELATED_TO`, `ANALOGY_TO`, `CONTRADICTS`, `UNKNOWN_RELATION_TO`.

Every edge has scope, direction, evidence status and provenance. Similarity must not be represented as identity. `ANALOGY_TO` must never be silently upgraded to `SAME_AS`.

## 7. Epistemic and anti-drift contract

Use the project states:
- **SEMANTICS / SOURCE-ESTABLISHED:** the cited source explicitly defines or reports the content.
- **INTERPRETATION / INFERENCE:** a derived reading, model, analogy or hypothesis; label it.
- **FALSE / CONTRADICTED:** conflicts with a source or misrepresents a boundary.
- **UNKNOWN:** evidence is absent or inconclusive; it is not a fourth truth category, but the explicit preservation of non-knowledge required by the project.

For each scientific claim preserve: exact source, source edition/version, location, quotation or data path, extraction timestamp, units, uncertainty, scope and transformation history. Academic reputation, vendor claims, repository stars and model output do not replace the source.

Do not claim that the 360-point construction is already a discovered physical law, established cognitive architecture, or proof of a unified theory. It is a formal software model whose utility must be evaluated.

## 8. Projection and rendering

Required views:
- 2D plan view: 360-point circle plus central axis; labels appear on selection, not all at once.
- 3D view: ring/shell layers with depth, rotatable camera and selectable points.
- axis view: show how each lens maps a point/field onto the common central axis.
- lens comparison: same point under two or more lenses, with differences and missing fields visible.
- provenance view: click-through from rendered value to claim, source and dataset.
- uncertainty view: visually distinguish measured, bounded, inferred, unknown and not-applicable data.

The 2D circle is a projection of the 3D field, not the source of its geometry. Preserve the original coordinates and transform parameters.

## 9. Minimal technical proof of concept

Build a deterministic first slice before expanding to all scientific domains:

1. Generate exactly 360 base angular point IDs and coordinates.
2. Generate one central axis.
3. Register `LENS-GEOMETRY` and `LENS-PARTICLE`.
4. Ingest a small, explicitly selected PDG-backed sample (e.g. electron, photon, proton, neutron, Higgs boson) using the current `scikit-hep/particle` package and cross-check identity/properties against the selected PDG edition.
5. Map sample particle records to field points using a documented deterministic mapping (e.g. explicit fixture assignments for the demo); do not imply physical angular location.
6. Display absent/inapplicable fields explicitly.
7. Add a source panel and a lens-difference panel.
8. Add tests for 360 unique IDs, stable coordinates, axis independence, unit consistency, provenance completeness, uncertainty retention, missingness states and no unsupported equivalence edges.
9. Save a reproducible snapshot with package versions, PDG edition, source URLs, retrieval date and checksums.

Do not train a neural network or claim an AGI result as part of this POC. First prove the data model, projections, traceability and deterministic behavior.

## 10. Validation and evaluation

Acceptance tests:
- exactly 360 unique base points, no duplicates or missing indices;
- every point has valid finite coordinates and a unique stable ID;
- central axis is not counted as a point and remains independent of lens selection;
- every displayed scientific value resolves to a source record and unit;
- every missing value is tagged `UNKNOWN`, `NOT_APPLICABLE`, `NOT_MEASURED` or a bounded limit as appropriate;
- all transforms are deterministic and versioned;
- changing a lens cannot mutate canonical source data;
- no unsupported claim that each particle property applies to every point;
- 2D projection is reproducible from 3D coordinates;
- source edition changes create a new snapshot, never silently overwrite old evidence.

Measure retrieval precision, provenance completeness, projection stability, graph integrity, query latency and user task success. Optimization must improve these measured metrics without increasing unsupported claims or erasing uncertainty.

## 11. Work packages for engineering agents

**Agent A — Data and source ingestion**
- inspect PDG 2026 and scikit-hep/particle release/data schemas;
- produce source manifest, version pins, field mapping and a small verified particle fixture;
- no unverified scraping or mass import.

**Agent B — Geometry and graph**
- implement 360 base points, central axis, stable IDs, typed nodes/edges and graph validation;
- prove exact point count and deterministic 2D/3D projection.

**Agent C — Lenses and UI**
- implement versioned lens interface, 2D/3D views, lens comparison and provenance drill-down;
- show unknown/inapplicable states rather than filling gaps.

**Agent D — Verification**
- write independent tests for source traceability, units, uncertainty, geometry, transform determinism and anti-drift rules;
- reject unsupported physical interpretations.

**Integrator**
- merge only after all agent outputs pass tests;
- publish one shared snapshot stamp across all generated pages;
- preserve previous known-good snapshot and provide rollback.

## 12. Daily cycle

Use three bounded passes per day, not continuous unreviewed mutation:

1. **Discovery pass:** identify source/repository/standard changes; extract candidate records and source references.
2. **Independent verification pass:** check definitions, versions, units, uncertainty, licenses, mappings, graph endpoints and anti-drift.
3. **Build and evaluation pass:** regenerate geometry, projections, pages and snapshots; run tests; publish only if all gates pass.

Do not schedule duplicate workflows if the branch already has daily operations. First inspect current Actions schedules and consolidate. Trigger additional runs on source release or relevant code change. Optimize from measured coverage, provenance completeness, unresolved claims, regressions and latency—not from raw node count.

## 13. Relation to the Kabbalistic source layer

The project’s *Derushei Adam Kadmon* passage is a distinct source layer. Preserve its terms and relations in a separate source-scoped subgraph (place, makif, yosher, nekudim, vessels, BYA, parsa, face/back). The 360-point geometry may be used as a software visualization of a field of relations, but no physical or cognitive identity is implied. Keep the statement that the vessels of the nekudim are inferior to the place, and the statement that the place is greater than the world, attached to their exact textual source and scope. Do not translate these source claims into particle properties.

## 14. Current source references

- PDG 2026: https://pdg.lbl.gov/2026/
- PDG 2026 particle properties: https://pdg.lbl.gov/2026/listings/particle_properties.html
- PDG overview and review scope: https://pdg.lbl.gov/2026/html/about_pdg.html
- Scikit-HEP particle repository: https://github.com/scikit-hep/particle
- Scikit-HEP particle data files: https://github.com/scikit-hep/particle/tree/main/src/particle/data
- CERN Open Data: https://opendata.cern.ch/
- Existing wiki README: `johnson_axiom_wiki/README.md`
- Existing dynamic cycle protocol: `johnson_axiom_wiki/DYNAMIC_ARCHITECTURE_CYCLE_PROTOCOL.md`

---
**Status note:** this file is a specification committed to the research branch. It does not claim that the 360-point renderer, ingestion pipeline, lenses, tests or scheduled agent cycle have already been implemented or executed.

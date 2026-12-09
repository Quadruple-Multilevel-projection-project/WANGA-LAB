# Semantic 180 — Binocular Analytic/Logical → Semantic Eye / Bat Ayin

Status: proposed integration contract + deterministic interface simulation. This does not claim live model or canonical Medusot connectivity.

## Architecture requested

One persona has two input eyes and one emergent semantic eye:
- **Right eye — analytic**: observes particulars, evidence, distinctions, changes, and measured features in the object/context.
- **Left eye — logical**: observes definitions, categories, valid relations, inclusion/exclusion, and consistency boundaries.
- **Third eye — semantic projection**: a 3D representation formed from the joint analytic/logical observations. It is not a third independent source of evidence; it is a derived view.
- **Bat Ayin**: the integration/calculation layer associated with the semantic eye and connected to **Brain 2**. It receives both source streams, computes a joint projection, preserves provenance and uncertainty, and returns the semantic representation.
- **Lower/internal Medusot**: intended internal node layer to which the two eyes' subcomponents and the semantic projection connect. Actual node IDs, labels, and ownership must come from the canonical registry; this implementation therefore exposes typed ports and leaves canonical bindings UNRESOLVED.
- **Central AI manager**: supervises the persona, receives the semantic projection and status from Brain 2, coordinates other persona subsystems, and must not rewrite source observations.

## Data flow

`Analytic Right Eye + Logical Left Eye → Bat Ayin / Brain 2 → 3D Semantic Eye → Central AI Manager`

Both eye streams are retained independently. The projection is stored alongside, never instead of, the source streams.

## 3D projection contract (pseudo-coordinates)

The coordinate frame is a design-level representation, not physical coordinates:
- **X — analytic axis**: evidence/detail/observed change signal.
- **Y — logical axis**: definition/relational consistency signal.
- **Z — semantic integration axis**: degree to which the analytic and logical streams can be jointly interpreted without contradiction or missing-source substitution.

Each coordinate is normalized to [0,1]. A coordinate is null if required source data is missing. Contradiction does not get averaged away: the projection status becomes CONFLICT and Z is null. The projection is therefore not a truth score.

## Typed lower-node ports

Each eye exposes:
- `observation`
- `source_ref`
- `scope`
- `boundary`
- `confidence` (optional, source-defined only)
- `unknowns`

Semantic eye exposes:
- `projection_xyz`
- `projection_status`
- `input_refs`
- `unresolved_node_bindings`

Canonical 14 Medusot and 175 terms are not assigned invented IDs or meanings. A later binding file must map exact registry IDs to these ports, with source and verification status.

## Stress protocol

Run:
```bash
python semantic180/eye-place-stress-test/run_binocular_projection_stress.py
```

Cases:
1. Agreement: analytic observation and logical relation align.
2. Analytic movement: observation changes while logical boundary stays stable.
3. Logical boundary shift: classification changes while raw observation stays stable.
4. Contradiction: the two streams conflict; do not fabricate a midpoint.
5. Missing analytic source: X/Z remain null as required.
6. Missing logical source: Y/Z remain null as required.
7. Same persona / distinct eyes: both eye outputs remain separately inspectable.
8. Repeated update: projection changes only when a relevant input changes.

## Source boundaries

The current Makom source map states that T12-010 ("נמצאים במקום אחד") supports only a bounded claim about being together in one place and does not define the full essence of place. The Part 3 README explicitly marks the special/general relation as explanatory analogy only and Part 3 as definition-only / not yet verified. This architecture does not redefine either source.

## Acceptance and blockers

A passing test proves the interface rules and deterministic projection behavior only.
It does not prove that:
- live analytical and logical model instances are connected;
- the semantic eye is a live neural module;
- Brain 2 is actually executing the projection;
- lower Medusot node IDs are correctly mapped;
- the 14 Medusot or 175 terms are fully bound;
- a biological or human-like 3D perception has been achieved.

Before live binding: obtain canonical node registry, model ownership, exact term registry, Brain 2 interface, and source-defined mapping for each lower Medusa node.

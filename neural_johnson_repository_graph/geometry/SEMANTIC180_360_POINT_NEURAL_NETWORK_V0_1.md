# Semantic 180 — 360-point neural graph scaffold v0.1

**Status:** generated structural network scaffold; source review required  
**Field specification:** `neural_johnson_repository_graph/geometry/ABSTRACT_360_POINT_FIELD_SPEC_V0_1.md`

## What is built

- 360 stable base-ring addresses: `J360-P000` … `J360-P359`.
- One central axis `J360-AXIS-001`, kept outside the 360-point count.
- 360 directed angular-successor edges, including the wrap from P359 to P000.
- 360 point-to-axis projection edges.
- 360 expandable private-graph containers, one anchored at each base point.
- A neutral initial weight profile for each private graph and each base edge.

## Weight meaning

The initial value `1.0` is an engineering initializer for routing/processing. It is **not** a truth value, confidence score, semantic-similarity score, source-authority score, or trained synaptic weight. Learning is disabled as a claim until a dataset, objective, loss, evaluation protocol and approval are specified.

## Relationship to the continuous field

The 360 addresses are a one-degree base-ring view over the continuous 360-degree field. They do not exhaust the field. Additional radial, depth, semantic, logical, temporal, epistemic and source-frame addresses must be created lazily under explicit mapping rules. The central axis is separate from the 360 samples.

## What is deliberately not populated

The 360 points have no invented semantic labels. Each private graph is an empty expandable container. A private graph may receive nodes and typed edges only when a source, definition, scope and provenance are supplied. Missing information remains UNKNOWN/ABSTAIN.

## Build

```bash
python3 neural_johnson_repository_graph/scripts/build_360_point_neural_network.py
python3 -m unittest neural_johnson_repository_graph/tests/test_360_point_neural_network.py -v
```

The generated JSON is written to `neural_johnson_repository_graph/output/semantic180_360_point_neural_network.json`.

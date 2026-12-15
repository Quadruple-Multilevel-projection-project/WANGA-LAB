# Semantic 180 v4.5 — Source-Preserving Import Workspace

## Purpose

This directory is the first integration slice for the user-supplied `WIKI_S180_COMPLETE_v4.5.zip` archive and the proposed `[ARI-SRC] NEURAL_NODE_INDEX :: GATES_06_07` overlay.

The archive was extracted and inspected locally. It contains 16 files (120,442 bytes uncompressed). The archive's existing files are **not copied wholesale into this directory in this first commit**; the current commit records the crosswalk and validation boundary without overwriting existing canonical files. The original archive remains the import source until a complete file-by-file import can be committed and checked.

## Source and status separation

- Archive baseline: `WIKI_S180_COMPLETE_v4.5.zip`, versioned internally as v4.5.0.
- Proposed node overlay: `ARI_SRC_NODES_061_070.overlay.json`.
- Conflict and integration report: `INTEGRATION_AUDIT.md`.
- Validator: `validate_node_overlay.py`.

The overlay preserves the user's supplied terms, source labels, gates, and edges. It is an additive representation, not a silent rewrite of the archive's canonical 70-node graph.

## Required pipeline

`SOURCE → EXTRACTION → FORMALIZATION → DERIVATION → VERIFICATION → HYPOTHESIS`

Source wording, formal relations, proposed graph edges, and implementation status must remain distinguishable. A node's inclusion in the graph does not prove its textual attribution.

## Validation

Run:

```bash
python research/semantic180_v4_5_import/validate_node_overlay.py
python verification/epistemic_boundary_guard.py S180_UNIFIED_v4.5.json
```

The second command applies to the archive's original JSON after it has been placed at the repository root or invoked with its actual path. Do not mark the full import as complete until all 16 archive files have been committed and the pipeline has run against the committed paths.

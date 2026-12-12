# Johnson Graph Engine — prototype v0.1

This package is a deterministic directed knowledge-graph layer over the canonical
Johnson wiki JSON files. It is deliberately separate from the research catalog
and from the fixed epistemic authority.

## Implemented in this prototype

- Loads article records as nodes and typed relation records as directed edges.
- Preserves source/status fields as supplied; it does not reinterpret them.
- Supports node lookup, incoming/outgoing edge inspection, typed neighbor lookup,
  and directed shortest-path queries.
- Rejects proposed edges if either endpoint is absent or the relation type is not
  declared. It never creates placeholder nodes.
- Returns a new graph when a relation is proposed; it does not mutate canonical
  JSON or write to disk.
- Validates duplicate node IDs, dangling endpoints, undeclared relation types,
  missing edge status, duplicate directed edges, and snapshot consistency.
- Does not assign numeric weights, infer semantic relations, merge nodes, or
  implement a neural network.

## Run

From the repository root:

    python -m johnson_axiom_wiki.engine.validate --root .

The validator returns exit code 0 only when the graph and snapshot checks pass.
Known unresolved source/catalog defects are reported as failures, not silently
repaired.

## Status boundary

This is a first executable graph engine, not a trained neural graph and not a
runtime implementation of Retina, Pupil, Bat Ayin, the 175-node network, or the
Jellyfish network. Those components require their own source-backed interfaces
and tests before integration.

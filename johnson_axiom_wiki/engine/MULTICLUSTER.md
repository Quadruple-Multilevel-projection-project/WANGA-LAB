# Multi-cluster neural simulation — prototype v0.1

This is an executable sparse neural-network simulation, separate from the
source-bounded Johnson knowledge graph.

## Default topology

- 1,000 computational units, divided into 10 teams of 100.
- 100 directed trainable synapses leave every unit.
- Exactly 100,000 trainable scalar weights (one per directed synapse).
- Each unit has 90 intra-team connections and 10 inter-team connections.
- The resulting network has 90,000 intra-team and 10,000 inter-team synapses.
- A propagation step aggregates weighted signals at destination units and
  applies tanh activation.
- The supervised routing demonstration trains weights by gradient descent
  against a deterministic one-hot routing task.
- Traffic reports count actual messages and summarize source-team to
  destination-team flows.

## Run

From the repository root:

    python -m johnson_axiom_wiki.engine.multicluster

Run tests:

    python -m unittest tests.test_johnson_multicluster

## Boundary

This is a real, executable sparse neural-network simulation with trainable
weights and measurable signal propagation. It is not a large language model,
does not implement Semantic 180's semantic/epistemic authority, and does not
yet implement recurrent multi-step dynamics, adaptive team formation, or
training on the project's source corpus. The routing data is synthetic and
is used only to verify the learning and traffic mechanisms.

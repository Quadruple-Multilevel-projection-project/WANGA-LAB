# Johnson Neural Processing Network v0.1

**Status:** EXECUTABLE ROUTING SCAFFOLD / PARTIAL CELL RUNTIME  
**Branch:** `feat/johnson-neural-runtime-network-v0-1`  
**Source configuration:** `johnson_neural_system/config/weight_blocks_14.json`

## Purpose

Project the existing 819-node source-derived graph and its 14 Weight Block configuration into a runnable, typed processing topology. The builder links each cell to the canonical source-graph block and gate nodes, and each `LOGIC-###` trigger ID to the source graph's canonical `logic:###` node ID (a formatting crosswalk only). Missing source endpoints fail the build. This is an additive runtime layer; it does not replace the source graph, the 175-term registry, the 14-gate registry, the Wiki, or the epistemic authority layer.

## What is connected

The topology is built from the canonical source graph plus the Weight Block configuration:

- 14 Medusa Cell nodes: W-BLK-01 through W-BLK-14.
- Logic-term reference nodes created from the configured trigger IDs.
- Typed trigger edges from term references to their cells.
- Explicit directed route edges from each cell to its configured next cell.
- A separate rule-priority node and hard-veto node for each configured block.
- Caller-selected ingress and a system output boundary.

The graph builder checks duplicate IDs, missing route endpoints and missing source-graph term/block/gate references. It does not infer edges from similarity, co-occurrence, ordinal alignment or proximity.

## Runtime behavior

The caller supplies explicit entry blocks and a provenance-bearing input envelope. The scheduler:

1. Runs the existing `medusa_cell.evaluate` operator for the selected block.
2. On PASS, carries emitted term records forward and queues only the block's declared `next_route`.
3. On ABSTAIN, halts that route; it does not fill missing inputs.
4. On LOCK or FAIL, stops the whole network run.
5. Preserves `truth_status=UNKNOWN`; structural PASS is not a truth judgment.

The scheduler prevents a block from executing more than once in a single run and has a configurable step limit.

## Important distinction: configured priority is not learned weight

The source configuration's `weight_priority` fields are explicit logical/rule priorities. They are not learned synaptic weights, numeric connection strengths, or evidence of neural training. This implementation does not create artificial weights or train a model.

## Current execution boundary

The existing Medusa Cell engine contains tested rule slices for W-BLK-01 through W-BLK-06. W-BLK-07 through W-BLK-14 remain ABSTAIN until their rules are implemented and separately tested. A route to an unimplemented cell is therefore visible but does not silently execute an invented rule.

The 175 LOGIC IDs remain source-mapped term references. The MED-175 and 14 Medusot mappings, the G07/G14 local-count discrepancies, and the Johnson language grammar remain unresolved in their source records. This network does not resolve those blockers.

## Run

From the repository root:

```bash
python3 johnson_neural_system/scripts/build_source_graph.py --root .
python3 johnson_neural_system/scripts/build_neural_processing_network.py --root .
python3 -m unittest discover -s johnson_neural_system/tests -v
```

The topology can be built from the existing config:

```python
import json
from pathlib import Path
from johnson_neural_system.engine.neural_processing_network import build_topology

config = json.loads(Path("johnson_neural_system/config/weight_blocks_14.json").read_text())
topology = build_topology(config)
```

Execution requires an explicit entry block and the existing Medusa Cell engine. No automatic source-to-runtime promotion or external publication occurs.

## Acceptance boundary

This v0.1 establishes a config-derived processing topology and a deterministic scheduler. It does **not** establish:
- a trained neural network or learned connection weights;
- a complete W-BLK-01…14 runtime;
- an approved 175×14 semantic mapping;
- canonical Johnson language/compiler semantics;
- production deployment, Wix publication or AGI.

Those remain separate engineering and source-verification tasks.

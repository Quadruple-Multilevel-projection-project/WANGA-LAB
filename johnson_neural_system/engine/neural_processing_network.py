"""Config-driven Johnson Neural Processing Network.

This module turns the existing 14-block configuration into an executable,
typed routing network. It does not invent synaptic weights, train a model,
infer missing term mappings, or assign truth. Existing Medusa Cell rules are
the only executable operators; unsupported blocks remain ABSTAIN.
"""
from __future__ import annotations

from collections import deque
from copy import deepcopy
from typing import Any

SCHEMA_VERSION = "johnson-neural-processing-network/0.1.0"
IMPLEMENTED_BLOCKS = {
    "W-BLK-01", "W-BLK-02", "W-BLK-03",
    "W-BLK-04", "W-BLK-05", "W-BLK-06",
}


def build_topology(config: dict[str, Any], source_graph: dict[str, Any] | None = None) -> dict[str, Any]:
    """Project Weight Block configuration and optionally link its source graph nodes."""
    blocks = config.get("blocks")
    if not isinstance(blocks, list) or len(blocks) != 14:
        raise ValueError("EXPECTED_14_WEIGHT_BLOCKS")

    nodes: list[dict[str, Any]] = []
    edges: list[dict[str, Any]] = []
    node_ids: set[str] = set()
    edge_ids: set[str] = set()
    source_node_ids = {n.get("node_id") for n in (source_graph or {}).get("nodes", [])}

    def add_node(node_id: str, kind: str, **fields: Any) -> None:
        if node_id in node_ids:
            raise ValueError("DUPLICATE_NODE:" + node_id)
        node_ids.add(node_id)
        nodes.append({"id": node_id, "kind": kind, **fields})

    def add_edge(source: str, target: str, relation: str, status: str) -> None:
        if source not in node_ids or target not in node_ids:
            raise ValueError(f"EDGE_ENDPOINT_MISSING:{source}->{target}")
        edge_id = f"{relation}:{source}->{target}"
        if edge_id in edge_ids:
            raise ValueError("DUPLICATE_EDGE:" + edge_id)
        edge_ids.add(edge_id)
        edges.append({
            "id": edge_id, "source": source, "target": target,
            "relation": relation, "status": status,
        })

    add_node("system:input", "NETWORK_INPUT", contract="source_refs + terms + context")
    add_node("system:output", "NETWORK_OUTPUT", contract="verdict + trace + output_terms")
    add_node("system:SYSTEM_VERIFIED_OUTPUT", "DECLARED_VERIFIED_OUTPUT_GATE", status="CONFIGURED_GATE_RUNTIME_NOT_IMPLEMENTED")

    term_ids: set[str] = set()
    for block in blocks:
        block_id = block.get("block_id")
        if not block_id:
            raise ValueError("BLOCK_ID_REQUIRED")
        status = "EXECUTABLE_RULE_SLICE" if block_id in IMPLEMENTED_BLOCKS else "ABSTAIN_UNTIL_IMPLEMENTED"
        add_node(
            "cell:" + block_id, "MEDUSA_CELL",
            block_id=block_id,
            gate_id=block.get("gate_id"),
            execution_status=status,
            execution_rule=block.get("execution_rule"),
            source_locator=block.get("source_locator"),
        )
        if source_graph is not None:
            for source_id, source_kind in (
                ("block:" + block_id, "SOURCE_WEIGHT_BLOCK"),
                ("gate:" + str(block.get("gate_id")), "SOURCE_LOGIC_GATE"),
            ):
                if source_id not in source_node_ids:
                    raise ValueError("SOURCE_GRAPH_NODE_MISSING:" + source_id)
                ref_id = "source-ref:" + source_id
                if ref_id not in node_ids:
                    add_node(ref_id, "SOURCE_GRAPH_NODE_REF",
                             source_graph_node_id=source_id, source_kind=source_kind)
                add_edge("cell:" + block_id, ref_id, "DERIVED_FROM_SOURCE_GRAPH_NODE", "SOURCE_NODE_PRESENT")
        veto = block.get("hard_block_veto", {})
        if veto.get("code"):
            veto_id = "veto:" + veto["code"]
            if veto_id not in node_ids:
                add_node(veto_id, "HARD_VETO", action=veto.get("action"),
                         conditions=veto.get("conditions", []))
            add_edge("cell:" + block_id, veto_id, "HAS_VETO", "CONFIGURED")
        weight_id = "priority:" + block_id
        add_node(weight_id, "RULE_PRIORITY", rule=block.get("weight_priority", {}))
        add_edge("cell:" + block_id, weight_id, "USES_RULE_PRIORITY", "CONFIGURED")

        for term_id in block.get("trigger_term_ids", []):
            term_ids.add(term_id)
            source_term_id = "logic:" + term_id.removeprefix("LOGIC-")
            if source_graph is not None:
                if source_term_id not in source_node_ids:
                    raise ValueError("SOURCE_GRAPH_NODE_MISSING:" + source_term_id)
                term_node = "source-ref:" + source_term_id
                if term_node not in node_ids:
                    add_node(term_node, "SOURCE_GRAPH_NODE_REF",
                             source_graph_node_id=source_term_id, source_kind="SOURCE_LOGIC_TERM")
            else:
                term_node = "term:" + term_id
                if term_node not in node_ids:
                    add_node(term_node, "LOGIC_TERM_REFERENCE",
                             term_id=term_id, definition_status="SOURCE_MAPPING_ONLY")
            add_edge(term_node, "cell:" + block_id, "TRIGGERS", "SOURCE_GRAPH_LINKED" if source_graph is not None else "CONFIGURED")

    for block in blocks:
        source = "cell:" + block["block_id"]
        routes = block.get("next_route", [])
        for target_block in routes:
            target = "system:SYSTEM_VERIFIED_OUTPUT" if target_block == "SYSTEM_VERIFIED_OUTPUT" else "cell:" + target_block
            if target not in node_ids:
                raise ValueError(f"ROUTE_TARGET_MISSING:{block['block_id']}->{target_block}")
            add_edge(source, target, "ROUTES_TO", "CONFIGURED")
        if not routes:
            add_edge(source, "system:output", "EMITS_TO", "CONFIGURED")

    for block in blocks:
        if not any(e["source"] == "system:input" and e["target"] == "cell:" + block["block_id"] for e in edges):
            # Entry is caller-selected; this edge marks an allowed ingress, not an inferred route.
            add_edge("system:input", "cell:" + block["block_id"], "CALLER_SELECTED_ENTRY", "INTERFACE")

    return {
        "schema_version": SCHEMA_VERSION,
        "status": "SOURCE_GRAPH_LINKED_CONFIG_DERIVED_TOPOLOGY" if source_graph is not None else "CONFIG_DERIVED_EXECUTION_TOPOLOGY",
        "source_graph_node_count": len(source_node_ids),
        "weight_semantics": "RULE_PRIORITY_NOT_TRAINED_SYNAPTIC_WEIGHT",
        "truth_assignment": "NOT_PERFORMED",
        "block_count": len(blocks),
        "term_reference_count": len(term_ids),
        "nodes": nodes,
        "edges": edges,
        "limits": [
            "The topology is derived from the existing Weight Block configuration.",
            "Configured routes are not proof of semantic entailment.",
            "W-BLK-07 through W-BLK-14 remain ABSTAIN until separately implemented and tested.",
            "No neural training, learned parameters or biological-neuron claim is made.",
        ],
    }


def run_network(
    entry_blocks: list[str],
    envelope: dict[str, Any],
    config: dict[str, Any],
    cell_engine: Any,
    max_steps: int = 32,
) -> dict[str, Any]:
    """Execute caller-selected cells and only their explicitly configured routes."""
    if not entry_blocks:
        return {
            "verdict": "ABSTAIN", "reason": "ENTRY_BLOCKS_REQUIRED",
            "truth_status": "UNKNOWN", "operational_state": "ABSTAIN",
            "cell_runs": [], "trace": [],
        }
    if max_steps < 1:
        raise ValueError("MAX_STEPS_MUST_BE_POSITIVE")

    known = {b["block_id"] for b in config.get("blocks", [])}
    unknown = [block for block in entry_blocks if block not in known]
    if unknown:
        return {
            "verdict": "FAIL", "reason": "UNKNOWN_ENTRY_BLOCK",
            "unknown_blocks": unknown, "truth_status": "UNKNOWN",
            "operational_state": "FAIL", "cell_runs": [], "trace": [],
        }

    queue = deque(entry_blocks)
    visited: set[str] = set()
    working = deepcopy(envelope)
    runs: list[dict[str, Any]] = []
    trace: list[dict[str, Any]] = []

    while queue:
        block_id = queue.popleft()
        if block_id in visited:
            trace.append({"event": "ROUTE_SKIPPED_ALREADY_VISITED", "block_id": block_id})
            continue
        if len(runs) >= max_steps:
            trace.append({"event": "NETWORK_STEP_LIMIT", "max_steps": max_steps})
            return {
                "verdict": "ABSTAIN", "reason": "NETWORK_STEP_LIMIT",
                "truth_status": "UNKNOWN", "operational_state": "ABSTAIN",
                "cell_runs": runs, "trace": trace,
            }

        visited.add(block_id)
        result = cell_engine.evaluate(block_id, working, config)
        runs.append({"block_id": block_id, "result": result})
        trace.append({"event": "CELL_RESULT", "block_id": block_id,
                      "verdict": result.get("verdict"), "reason": result.get("reason")})

        if result.get("verdict") == "PASS":
            terms = {item["term_id"]: item for item in working.get("terms", [])}
            for item in result.get("output_terms", []):
                terms[item["term_id"]] = item
            working["terms"] = list(terms.values())
            for target in result.get("next_route", []):
                if target == "SYSTEM_VERIFIED_OUTPUT":
                    trace.append({"event": "SYSTEM_OUTPUT_GATE_REACHED", "from": block_id})
                    continue
                if target not in known:
                    trace.append({"event": "INVALID_CONFIGURED_ROUTE",
                                  "from": block_id, "to": target})
                    return {
                        "verdict": "FAIL", "reason": "INVALID_CONFIGURED_ROUTE",
                        "truth_status": "UNKNOWN", "operational_state": "FAIL",
                        "cell_runs": runs, "trace": trace,
                    }
                if target not in visited:
                    queue.append(target)
        elif result.get("verdict") in {"LOCK", "FAIL"}:
            # A veto or execution failure stops the complete network run.
            return {
                "verdict": result["verdict"], "reason": result.get("reason"),
                "truth_status": "UNKNOWN", "operational_state": result.get("operational_state"),
                "cell_runs": runs, "trace": trace,
            }
        else:
            # ABSTAIN stops this route; no unsupported downstream inference is attempted.
            trace.append({"event": "ROUTE_HALTED_ON_ABSTAIN", "block_id": block_id})

    verdicts = [run["result"].get("verdict") for run in runs]
    overall = "ABSTAIN" if "ABSTAIN" in verdicts else "PASS"
    return {
        "verdict": overall,
        "reason": "NETWORK_RUN_FINISHED_WITH_ABSTENTIONS" if overall == "ABSTAIN" else "NETWORK_RUN_FINISHED",
        "truth_status": "UNKNOWN",
        "operational_state": overall,
        "entry_blocks": list(entry_blocks),
        "visited_blocks": [run["block_id"] for run in runs],
        "cell_runs": runs,
        "trace": trace,
        "output_terms": working.get("terms", []),
        "limits": [
            "PASS is structural execution only and never assigns proposition truth.",
            "ABSTAIN halts the affected route without guessing missing inputs.",
            "Configured rule priority is not a learned neural weight.",
        ],
    }

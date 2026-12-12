"""Independent, extensible private graphs with graph-local parameter namespaces.

This layer deliberately separates structural priority, source support, runtime
attention and learned parameters. A numeric routing coefficient is never
presented as semantic truth or source confidence.
"""
from __future__ import annotations

from copy import deepcopy
from typing import Any

SCHEMA_VERSION = "semantic180-private-neural-graphs/0.1.0"


def _require_id(value: Any, label: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(label + "_REQUIRED")
    return value


def build_private_graph(spec: dict[str, Any]) -> dict[str, Any]:
    graph_id = _require_id(spec.get("graph_id"), "GRAPH_ID")
    nodes = spec.get("nodes", [])
    edges = spec.get("edges", [])
    if not isinstance(nodes, list) or not isinstance(edges, list):
        raise ValueError("NODES_AND_EDGES_MUST_BE_LISTS")

    node_ids: set[str] = set()
    built_nodes = []
    for node in nodes:
        node_id = _require_id(node.get("node_id"), "NODE_ID")
        if node_id in node_ids:
            raise ValueError("DUPLICATE_NODE:" + node_id)
        node_ids.add(node_id)
        built_nodes.append({
            **deepcopy(node),
            "graph_id": graph_id,
            "scope": "PRIVATE_GRAPH_LOCAL",
        })

    edge_ids: set[str] = set()
    built_edges = []
    local_parameters: dict[str, dict[str, Any]] = {}
    for edge in edges:
        edge_id = _require_id(edge.get("edge_id"), "EDGE_ID")
        if edge_id in edge_ids:
            raise ValueError("DUPLICATE_EDGE:" + edge_id)
        edge_ids.add(edge_id)
        source = _require_id(edge.get("source"), "EDGE_SOURCE")
        target = _require_id(edge.get("target"), "EDGE_TARGET")
        if source not in node_ids or target not in node_ids:
            raise ValueError(f"EDGE_ENDPOINT_MISSING:{edge_id}")
        relation = _require_id(edge.get("relation"), "RELATION_TYPE")

        # Independent per-graph initialization. This is a neutral computational
        # coefficient, not a learned synaptic weight or semantic confidence.
        parameter_id = f"{graph_id}::{edge_id}::routing"
        parameter = {
            "parameter_id": parameter_id,
            "graph_id": graph_id,
            "edge_id": edge_id,
            "channel": "ROUTING_COEFFICIENT",
            "value": 1.0,
            "status": "NEUTRAL_UNTRAINED_INITIALIZATION",
            "interpretation": "neutral routing coefficient only",
            "trainable": False,
        }
        local_parameters[parameter_id] = parameter
        built_edges.append({
            **deepcopy(edge),
            "graph_id": graph_id,
            "scope": "PRIVATE_GRAPH_LOCAL",
            "weight_ref": parameter_id,
            "source_support": {
                "status": edge.get("source_status", "NOT_ASSESSED"),
                "source_refs": deepcopy(edge.get("source_refs", [])),
                "semantic_confidence": None,
            },
            "rule_priority": deepcopy(edge.get("rule_priority")),
        })

    return {
        "schema_version": SCHEMA_VERSION,
        "graph_id": graph_id,
        "graph_scope": "PRIVATE",
        "status": "STRUCTURE_BUILT_WEIGHTS_NEUTRAL_UNTRAINED",
        "nodes": built_nodes,
        "edges": built_edges,
        "local_parameters": local_parameters,
        "weight_channels": {
            "routing_coefficient": "Initialized to 1.0 per edge and per graph; neutral only.",
            "source_support": "Must be established from exact source spans; never inferred from routing.",
            "semantic_confidence": "NULL until a documented evaluation protocol exists.",
            "rule_priority": "Categorical/ordered source rule; stored separately from numeric weights.",
            "learned_parameter": "Not initialized as learned; requires training data, objective and validation.",
        },
    }


def build_graph_forest(specs: list[dict[str, Any]]) -> dict[str, Any]:
    """Build any finite number of independently namespaced private graphs."""
    if not isinstance(specs, list):
        raise ValueError("GRAPH_SPECS_MUST_BE_LIST")
    graphs = {}
    for spec in specs:
        graph = build_private_graph(spec)
        graph_id = graph["graph_id"]
        if graph_id in graphs:
            raise ValueError("DUPLICATE_GRAPH:" + graph_id)
        graphs[graph_id] = graph

    return {
        "schema_version": SCHEMA_VERSION,
        "status": "PRIVATE_GRAPH_FOREST_BUILT",
        "graph_count": len(graphs),
        "graphs": graphs,
        "intergraph_links": [],
        "intergraph_link_policy": (
            "No graph is connected to another by default. A bridge requires "
            "an explicit typed relation, source references, scope, direction "
            "and approval record. Graph IDs and parameter namespaces never merge."
        ),
    }


def add_approved_intergraph_link(
    forest: dict[str, Any],
    source_graph_id: str,
    source_node_id: str,
    target_graph_id: str,
    target_node_id: str,
    relation: str,
    source_refs: list[str],
    approval_ref: str,
) -> dict[str, Any]:
    """Return a copied forest with one explicitly approved cross-graph bridge."""
    for value, label in [
        (source_graph_id, "SOURCE_GRAPH"),
        (target_graph_id, "TARGET_GRAPH"),
        (source_node_id, "SOURCE_NODE"),
        (target_node_id, "TARGET_NODE"),
        (relation, "RELATION"),
        (approval_ref, "APPROVAL_REF"),
    ]:
        _require_id(value, label)
    if source_graph_id == target_graph_id:
        raise ValueError("INTERGRAPH_LINK_REQUIRES_DISTINCT_GRAPHS")
    if not source_refs:
        raise ValueError("INTERGRAPH_LINK_SOURCE_REFS_REQUIRED")

    result = deepcopy(forest)
    source_graph = result["graphs"].get(source_graph_id)
    target_graph = result["graphs"].get(target_graph_id)
    if source_graph is None or target_graph is None:
        raise ValueError("GRAPH_NOT_FOUND")
    if source_node_id not in {n["node_id"] for n in source_graph["nodes"]}:
        raise ValueError("SOURCE_NODE_NOT_FOUND")
    if target_node_id not in {n["node_id"] for n in target_graph["nodes"]}:
        raise ValueError("TARGET_NODE_NOT_FOUND")

    result["intergraph_links"].append({
        "link_id": f"{source_graph_id}:{source_node_id}->{target_graph_id}:{target_node_id}",
        "source_graph_id": source_graph_id,
        "source_node_id": source_node_id,
        "target_graph_id": target_graph_id,
        "target_node_id": target_node_id,
        "relation": relation,
        "source_refs": list(source_refs),
        "approval_ref": approval_ref,
        "status": "EXPLICITLY_APPROVED_BRIDGE",
        "weight_namespace": "NONE_CROSS_GRAPH_PARAMETERS_REMAIN_LOCAL",
    })
    return result

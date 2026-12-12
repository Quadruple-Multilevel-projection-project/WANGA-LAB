"""Build the finite 360-address view over the continuous Semantic 180 field.

The 360 addresses are a stable one-degree base-ring discretization, not the
entire field. Every address owns an expandable private-graph slot. Weights
are neutral, untrained routing initializers, never truth/confidence scores.
"""
from __future__ import annotations
import argparse
import json
import math
from pathlib import Path

SCHEMA = "semantic180-360-point-neural-network/0.1"
FIELD_ID = "semantic180:field:360"
AXIS_ID = "J360-AXIS-001"
SOURCE_SPEC = "neural_johnson_repository_graph/geometry/ABSTRACT_360_POINT_FIELD_SPEC_V0_1.md"
WEIGHT_INIT = 1.0


def build_network():
    points = []
    private_graphs = []
    edges = []
    for i in range(360):
        point_id = f"J360-P{i:03d}"
        theta = float(i)
        radians = math.radians(theta)
        points.append({
            "point_id": point_id,
            "field_id": FIELD_ID,
            "frame_id": "semantic180:frame:angular-base",
            "address": {
                "theta_deg": theta,
                "rho": 1.0,
                "depth": 0,
                "resolution": "1-degree-base-ring"
            },
            "coordinates_2d": {
                "x": round(math.cos(radians), 12),
                "y": round(math.sin(radians), 12)
            },
            "truth_status": "UNKNOWN",
            "operational_state": "ABSTAIN",
            "source_refs": [SOURCE_SPEC],
            "epistemic_status": "ARCHITECTURAL_ADDRESS_NOT_SEMANTIC_ASSIGNMENT"
        })
        private_graphs.append({
            "network_id": f"J360-NET-{i:03d}",
            "anchor_point_id": point_id,
            "nodes": [],
            "edges": [],
            "status": "EMPTY_EXPANDABLE_PRIVATE_GRAPH",
            "weight_profile": {
                "initializer": WEIGHT_INIT,
                "semantics": "NEUTRAL_UNTRAINED_ROUTING_INITIALIZER",
                "trainable": True,
                "trained": False,
                "confidence_score": False,
                "truth_score": False
            },
            "growth_policy": "ADD_ONLY_WITH_TYPED_RELATION_AND_PROVENANCE"
        })
        next_id = f"J360-P{(i + 1) % 360:03d}"
        edges.append({
            "edge_id": f"J360-E-ADJ-{i:03d}",
            "source": point_id,
            "target": next_id,
            "relation": "ANGULAR_SUCCESSOR",
            "direction": "DIRECTED",
            "weight": WEIGHT_INIT,
            "weight_status": "INITIAL_UNTRAINED",
            "scope": "BASE_RING_VIEW",
            "provenance": SOURCE_SPEC
        })
        edges.append({
            "edge_id": f"J360-E-AXIS-{i:03d}",
            "source": point_id,
            "target": AXIS_ID,
            "relation": "PROJECTS_TO_AXIS",
            "direction": "DIRECTED",
            "weight": WEIGHT_INIT,
            "weight_status": "INITIAL_UNTRAINED",
            "scope": "BASE_RING_VIEW",
            "provenance": SOURCE_SPEC
        })

    return {
        "schema_version": SCHEMA,
        "field_id": FIELD_ID,
        "status": "BUILT_STRUCTURAL_NEURAL_GRAPH_SCAFFOLD",
        "field_semantics": "CONTINUOUS_360_DEGREE_FIELD",
        "discretization": {
            "kind": "BASE_RING_VIEW",
            "point_count": 360,
            "step_degrees": 1,
            "not_the_complete_field": True,
            "refinement": "LAZY_NESTED_ADDRESSES"
        },
        "axis": {
            "axis_id": AXIS_ID,
            "kind": "CENTRAL_TRANSFORM_AXIS",
            "counted_among_360_points": False,
            "depth_parameterized": True
        },
        "points": points,
        "edges": edges,
        "private_graphs": private_graphs,
        "weight_policy": {
            "initial_value": WEIGHT_INIT,
            "meaning": "NEUTRAL_ROUTING_INITIALIZER_ONLY",
            "not_meaning": ["truth", "confidence", "semantic_similarity", "source_authority"],
            "learning": "PARAMETERS_MAY_BE_TRAINED_ONLY_AFTER_DATASET_AND_OBJECTIVE_APPROVAL"
        },
        "validation_contract": {
            "expected_points": 360,
            "expected_private_graphs": 360,
            "expected_angular_edges": 360,
            "expected_axis_edges": 360,
            "unknown_is_preserved": True
        },
        "limitations": [
            "The base addresses have no source-backed domain-specific semantic labels yet.",
            "Private graph slots are initialized but contain no invented contents.",
            "Weights are initializers, not learned synaptic parameters.",
            "The graph is a structural processing scaffold, not a validated biological neural network."
        ]
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="neural_johnson_repository_graph/output/semantic180_360_point_neural_network.json")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[2]
    output = (root / args.output).resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    network = build_network()
    output.write_text(json.dumps(network, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "status": network["status"],
        "points": len(network["points"]),
        "edges": len(network["edges"]),
        "private_graphs": len(network["private_graphs"]),
        "output": str(output)
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

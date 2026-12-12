import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MODULE_PATH = ROOT / "johnson_neural_system/engine/private_graph_networks.py"
spec = importlib.util.spec_from_file_location("private_graph_networks", MODULE_PATH)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class PrivateGraphNetworkTests(unittest.TestCase):
    def graph(self, graph_id, node_prefix):
        return {
            "graph_id": graph_id,
            "nodes": [
                {"node_id": node_prefix + "-a", "kind": "CONCEPT"},
                {"node_id": node_prefix + "-b", "kind": "CONCEPT"},
            ],
            "edges": [{
                "edge_id": "e1",
                "source": node_prefix + "-a",
                "target": node_prefix + "-b",
                "relation": "SOURCE_DEFINED_RELATION",
                "source_refs": ["book:p.10"],
                "source_status": "EXTRACTED_NOT_REVIEWED",
                "rule_priority": {"kind": "ordered", "rank": 1},
            }],
        }

    def test_private_graph_gets_its_own_neutral_weight_namespace(self):
        a = mod.build_private_graph(self.graph("chapter-01", "a"))
        b = mod.build_private_graph(self.graph("chapter-02", "b"))
        pa = next(iter(a["local_parameters"].values()))
        pb = next(iter(b["local_parameters"].values()))
        self.assertEqual(pa["value"], 1.0)
        self.assertEqual(pb["value"], 1.0)
        self.assertNotEqual(pa["parameter_id"], pb["parameter_id"])
        self.assertEqual(pa["status"], "NEUTRAL_UNTRAINED_INITIALIZATION")
        self.assertIsNone(a["edges"][0]["source_support"]["semantic_confidence"])

    def test_forest_accepts_open_ended_number_of_independent_graphs(self):
        specs = [self.graph(f"chapter-{i:02}", f"n{i}") for i in range(1, 31)]
        forest = mod.build_graph_forest(specs)
        self.assertEqual(forest["graph_count"], 30)
        self.assertEqual(forest["intergraph_links"], [])
        self.assertEqual(len(forest["graphs"]), 30)

    def test_graph_local_endpoint_validation(self):
        bad = self.graph("bad", "x")
        bad["edges"][0]["target"] = "not-in-this-graph"
        with self.assertRaisesRegex(ValueError, "EDGE_ENDPOINT_MISSING"):
            mod.build_private_graph(bad)

    def test_cross_graph_bridge_requires_explicit_source_and_approval(self):
        forest = mod.build_graph_forest([
            self.graph("chapter-01", "a"),
            self.graph("chapter-02", "b"),
        ])
        with self.assertRaisesRegex(ValueError, "INTERGRAPH_LINK_SOURCE_REFS_REQUIRED"):
            mod.add_approved_intergraph_link(
                forest, "chapter-01", "a-a", "chapter-02", "b-a",
                "CANDIDATE_RELATION", [], "approval-1",
            )
        linked = mod.add_approved_intergraph_link(
            forest, "chapter-01", "a-a", "chapter-02", "b-a",
            "SOURCE_SUPPORTED_RELATION", ["book:p.10"], "review-2026-12-12",
        )
        self.assertEqual(len(linked["intergraph_links"]), 1)
        self.assertEqual(linked["intergraph_links"][0]["weight_namespace"],
                         "NONE_CROSS_GRAPH_PARAMETERS_REMAIN_LOCAL")
        self.assertEqual(forest["intergraph_links"], [])

    def test_duplicate_graph_ids_rejected(self):
        spec = self.graph("same", "x")
        with self.assertRaisesRegex(ValueError, "DUPLICATE_GRAPH"):
            mod.build_graph_forest([spec, spec])


if __name__ == "__main__":
    unittest.main()

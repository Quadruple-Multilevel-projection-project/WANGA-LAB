import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PACKAGE = ROOT / "johnson_neural_system"


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class FakeCellEngine:
    def __init__(self, results):
        self.results = results

    def evaluate(self, block_id, envelope, config):
        return self.results[block_id]


class NeuralProcessingNetworkTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.network = load_module(
            "neural_processing_network",
            PACKAGE / "engine/neural_processing_network.py",
        )
        cls.config = json.loads(
            (PACKAGE / "config/weight_blocks_14.json").read_text(encoding="utf-8")
        )

    def test_topology_is_derived_from_all_14_configured_blocks(self):
        graph = self.network.build_topology(self.config)
        cells = [n for n in graph["nodes"] if n["kind"] == "MEDUSA_CELL"]
        routes = [e for e in graph["edges"] if e["relation"] == "ROUTES_TO"]
        self.assertEqual(len(cells), 14)
        self.assertEqual(len(routes), 25)
        self.assertEqual(graph["block_count"], 14)
        self.assertEqual(graph["weight_semantics"], "RULE_PRIORITY_NOT_TRAINED_SYNAPTIC_WEIGHT")
        self.assertIn("system:SYSTEM_VERIFIED_OUTPUT", {n["id"] for n in graph["nodes"]})
        self.assertTrue(all(e["source"] and e["target"] for e in graph["edges"]))

    def test_pass_routes_only_to_declared_next_block_and_merges_outputs(self):
        engine = FakeCellEngine({
            "W-BLK-01": {
                "verdict": "PASS", "reason": "TEST_PASS",
                "operational_state": "PASS", "truth_status": "UNKNOWN",
                "output_terms": [{"term_id": "LOGIC-003", "value": "formed"}],
                "next_route": ["W-BLK-02"],
            },
            "W-BLK-02": {
                "verdict": "ABSTAIN", "reason": "MISSING_INPUT",
                "operational_state": "ABSTAIN", "truth_status": "UNKNOWN",
                "output_terms": [], "next_route": ["W-BLK-04"],
            },
        })
        source = {"source_refs": ["test:source"], "terms": []}
        result = self.network.run_network(["W-BLK-01"], source, self.config, engine)
        self.assertEqual(result["verdict"], "ABSTAIN")
        self.assertEqual(result["visited_blocks"], ["W-BLK-01", "W-BLK-02"])
        self.assertEqual(result["output_terms"][0]["term_id"], "LOGIC-003")
        self.assertEqual(source["terms"], [])

    def test_lock_stops_the_entire_run(self):
        engine = FakeCellEngine({
            "W-BLK-01": {
                "verdict": "LOCK", "reason": "VETO",
                "operational_state": "LOCK", "truth_status": "UNKNOWN",
                "output_terms": [], "next_route": ["W-BLK-02"],
            }
        })
        result = self.network.run_network(
            ["W-BLK-01"], {"source_refs": ["test:source"], "terms": []},
            self.config, engine,
        )
        self.assertEqual(result["verdict"], "LOCK")
        self.assertEqual([run["block_id"] for run in result["cell_runs"]], ["W-BLK-01"])
        self.assertEqual(len(result["cell_runs"]), 1)


    def test_declared_verified_output_gate_is_terminal(self):
        engine = FakeCellEngine({
            "W-BLK-14": {
                "verdict": "PASS", "reason": "TEST_TERMINAL",
                "operational_state": "PASS", "truth_status": "UNKNOWN",
                "output_terms": [], "next_route": ["SYSTEM_VERIFIED_OUTPUT"],
            }
        })
        result = self.network.run_network(
            ["W-BLK-14"], {"source_refs": ["test:source"], "terms": []},
            self.config, engine,
        )
        self.assertEqual(result["verdict"], "PASS")
        self.assertTrue(any(event["event"] == "SYSTEM_OUTPUT_GATE_REACHED" for event in result["trace"]))

    def test_unknown_entry_block_fails_closed(self):
        engine = FakeCellEngine({})
        result = self.network.run_network(
            ["W-BLK-99"], {"source_refs": ["test:source"], "terms": []},
            self.config, engine,
        )
        self.assertEqual(result["verdict"], "FAIL")
        self.assertEqual(result["reason"], "UNKNOWN_ENTRY_BLOCK")

    def test_real_cell_engine_preserves_abstention_and_unknown_truth(self):
        engine = load_module("medusa_cell", PACKAGE / "engine/medusa_cell.py")
        result = self.network.run_network(
            ["W-BLK-01"],
            {
                "source_refs": ["test:source"],
                "assertive": True,
                "terms": [
                    {"term_id": "LOGIC-001", "value": "subject"},
                    {"term_id": "LOGIC-002", "value": "predicate"},
                ],
            },
            self.config,
            engine,
        )
        self.assertEqual(result["verdict"], "ABSTAIN")
        self.assertEqual(result["truth_status"], "UNKNOWN")
        self.assertEqual(result["visited_blocks"][0], "W-BLK-01")
        self.assertIn("LOGIC-003", [t["term_id"] for t in result["output_terms"]])
        self.assertTrue(any(r["result"]["verdict"] == "ABSTAIN" for r in result["cell_runs"]))


if __name__ == "__main__":
    unittest.main()

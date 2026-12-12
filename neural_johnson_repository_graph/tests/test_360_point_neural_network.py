import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "neural_johnson_repository_graph/scripts/build_360_point_neural_network.py"
spec = importlib.util.spec_from_file_location("build_360", SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class Point360NetworkTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.network = module.build_network()

    def test_exactly_360_stable_base_addresses(self):
        points = self.network["points"]
        self.assertEqual(len(points), 360)
        self.assertEqual(points[0]["point_id"], "J360-P000")
        self.assertEqual(points[-1]["point_id"], "J360-P359")
        self.assertEqual(len({p["point_id"] for p in points}), 360)

    def test_ring_closes_and_axis_is_separate(self):
        edges = self.network["edges"]
        angular = [e for e in edges if e["relation"] == "ANGULAR_SUCCESSOR"]
        axis = [e for e in edges if e["relation"] == "PROJECTS_TO_AXIS"]
        self.assertEqual(len(angular), 360)
        self.assertEqual(len(axis), 360)
        self.assertEqual(angular[-1]["target"], "J360-P000")
        self.assertEqual(axis[0]["target"], "J360-AXIS-001")
        self.assertFalse(self.network["axis"]["counted_among_360_points"])

    def test_every_point_has_expandable_private_graph_and_weight_profile(self):
        graphs = self.network["private_graphs"]
        self.assertEqual(len(graphs), 360)
        self.assertEqual(len({g["network_id"] for g in graphs}), 360)
        self.assertTrue(all(g["weight_profile"]["initializer"] == 1.0 for g in graphs))
        self.assertTrue(all(g["weight_profile"]["trained"] is False for g in graphs))
        self.assertTrue(all(g["nodes"] == [] and g["edges"] == [] for g in graphs))

    def test_weights_are_not_truth_or_confidence(self):
        self.assertEqual(self.network["weight_policy"]["meaning"], "NEUTRAL_ROUTING_INITIALIZER_ONLY")
        self.assertIn("truth", self.network["weight_policy"]["not_meaning"])
        self.assertIn("confidence", self.network["weight_policy"]["not_meaning"])

    def test_unknown_is_preserved(self):
        self.assertTrue(all(p["truth_status"] == "UNKNOWN" for p in self.network["points"]))


if __name__ == "__main__":
    unittest.main()

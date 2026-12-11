import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CONFIG = ROOT / "neural_wikipedia" / "configs" / "JOHNSON_SIX_ARCHITECTURES_DUAL_TOPOLOGY_V0_1.json"

class ConfigurationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cfg = json.loads(CONFIG.read_text(encoding="utf-8"))

    def test_six_distinct_architecture_roles(self):
        rows = self.cfg["six_architectures"]
        self.assertEqual(len(rows), 6)
        self.assertEqual(len({x["partzuf"] for x in rows}), 6)
        self.assertEqual(rows[0]["id"], "SEM180")

    def test_two_topologies_are_distinct(self):
        self.assertNotEqual(self.cfg["dual_topology"]["circular"]["id"], self.cfg["dual_topology"]["yosher"]["id"])
        self.assertIn("shared_anchor_id", self.cfg["dual_topology"]["meet"]["requires"])

    def test_four_profiles_are_bounded_and_abstain(self):
        profiles = self.cfg["runtime_profiles"]
        self.assertEqual(len(profiles), 4)
        for profile in profiles.values():
            self.assertGreaterEqual(profile["max_depth"], 1)
            self.assertLessEqual(profile["max_depth"], 7)
            self.assertTrue(profile["abstain_on_unknown"])

    def test_only_three_graph_maps_are_currently_registered(self):
        projection = self.cfg["johnson_projection"]
        self.assertEqual(projection["registered_maps"], ["Representation", "Reduction", "Execution"])
        self.assertIn("Logic_175", projection["conditional_targets"])

    def test_quantum_boundary_is_explicit(self):
        self.assertEqual(self.cfg["quantum_interface"]["status"], "ANALOGY_ONLY")

if __name__ == "__main__":
    unittest.main()

import json
import tempfile
import unittest
from pathlib import Path

from scripts.patient0_cognitive_optimizer import evaluate, markdown_report


class CognitiveOptimizerTests(unittest.TestCase):
    def setUp(self):
        self.config = json.loads(Path("config/patient0_cognitive_optimization.json").read_text())

    def test_empty_dataset_preserves_unknown(self):
        result = evaluate(self.config, {"observations": []})
        self.assertEqual(result["decision"], "NO_AUTOMATIC_CHANGE")
        self.assertTrue(all(v["status"] == "UNKNOWN" for v in result["domains"].values()))
        self.assertIn("UNKNOWN", markdown_report(result))

    def test_unqualified_observation_is_not_used(self):
        row = {
            "observation_id": "O-1",
            "domain": "intelligence_optimization",
            "metric": "held_out_task_success",
            "value": 0.9,
            "unit": "ratio",
            "task_set_id": "SET-A",
            "resource_budget": "1000 tokens",
            "source_ref": "run://example",
            "evidence_status": "HYPOTHESIS"
        }
        result = evaluate(self.config, {"observations": [row]})
        self.assertEqual(len(result["invalid_observations"]), 1)
        self.assertEqual(result["domains"]["intelligence_optimization"]["status"], "UNKNOWN")

    def test_qualified_measurement_is_scoped(self):
        row = {
            "observation_id": "O-2",
            "domain": "cognitive_optimization",
            "metric": "source_provenance_completeness",
            "value": 0.98,
            "unit": "ratio",
            "task_set_id": "SET-A",
            "resource_budget": "1000 tokens",
            "source_ref": "artifact://evaluation-2",
            "evidence_status": "MEASURED"
        }
        result = evaluate(self.config, {"observations": [row]})
        self.assertEqual(result["domains"]["cognitive_optimization"]["status"], "MEASURED_PARTIAL")
        self.assertEqual(result["domains"]["self_preservation"]["status"], "UNKNOWN")
        self.assertFalse(result["governance"]["auto_apply"])


if __name__ == "__main__":
    unittest.main()

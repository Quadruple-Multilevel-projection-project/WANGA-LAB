import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PACKAGE = ROOT / "johnson_neural_system"

def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

class MedusaCellTests(unittest.TestCase):
    def test_weight_block_config_has_14_blocks_and_175_term_coverage(self):
        validator = load_module("validate_weight_blocks", PACKAGE / "scripts/validate_weight_blocks.py")
        report = validator.validate(ROOT)
        self.assertEqual(report["block_count"], 14)
        self.assertEqual(report["term_coverage"], 175)
        self.assertEqual(report["veto_count"], 14)

    def test_wblk01_forms_assertive_proposition_without_claiming_truth(self):
        engine = load_module("medusa_cell", PACKAGE / "engine/medusa_cell.py")
        config = engine.load_config(ROOT)
        result = engine.evaluate("W-BLK-01", {
            "cell_id":"test-cell-001",
            "source_refs":["test-source:row-1"],
            "assertive":True,
            "terms":[
                {"term_id":"LOGIC-001","value":"subject"},
                {"term_id":"LOGIC-002","value":"predicate"}
            ]
        }, config)
        self.assertEqual(result["verdict"], "PASS")
        self.assertEqual(result["truth_status"], "UNKNOWN")
        self.assertEqual([x["term_id"] for x in result["output_terms"]], ["LOGIC-003","LOGIC-004"])

    def test_wblk01_vetoes_missing_subject_or_predicate(self):
        engine = load_module("medusa_cell", PACKAGE / "engine/medusa_cell.py")
        config = engine.load_config(ROOT)
        result = engine.evaluate("W-BLK-01", {
            "cell_id":"test-cell-002",
            "source_refs":["test-source:row-2"],
            "assertive":True,
            "terms":[{"term_id":"LOGIC-001","value":"subject"}]
        }, config)
        self.assertEqual(result["verdict"], "LOCK")
        self.assertEqual(result["reason"], "REJECT_NON_ASSERTIVE")

    def test_unimplemented_blocks_abstain_instead_of_passing(self):
        engine = load_module("medusa_cell", PACKAGE / "engine/medusa_cell.py")
        config = engine.load_config(ROOT)
        result = engine.evaluate("W-BLK-02", {
            "cell_id":"test-cell-003",
            "source_refs":["test-source:row-3"],
            "assertive":True,
            "terms":[{"term_id":"LOGIC-003","value":"sample"}]
        }, config)
        self.assertEqual(result["verdict"], "ABSTAIN")
        self.assertEqual(result["operational_state"], "ABSTAIN")

if __name__ == "__main__":
    unittest.main()

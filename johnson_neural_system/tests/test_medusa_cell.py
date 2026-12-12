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

    def test_wblk02_reduces_unspecified_to_particular(self):
        engine = load_module("medusa_cell", PACKAGE / "engine/medusa_cell.py")
        config = engine.load_config(ROOT)
        result = engine.evaluate("W-BLK-02", {
            "cell_id":"test-cell-004","source_refs":["test-source:row-4"],"assertive":True,
            "terms":[{"term_id":"LOGIC-017","value":"UNSPECIFIED"},{"term_id":"LOGIC-018","value":"AFFIRMATIVE"}]
        }, config)
        self.assertEqual(result["verdict"], "PASS")
        self.assertEqual(result["output_terms"][0]["term_id"], "LOGIC-008")
        self.assertEqual(result["output_terms"][0]["value"]["quantity"], "PARTICULAR")
        self.assertEqual(result["truth_status"], "UNKNOWN")

    def test_wblk02_vetoes_universalization_of_unspecified(self):
        engine = load_module("medusa_cell", PACKAGE / "engine/medusa_cell.py")
        config = engine.load_config(ROOT)
        result = engine.evaluate("W-BLK-02", {
            "cell_id":"test-cell-005","source_refs":["test-source:row-5"],"assertive":True,
            "context":{"requested_quantity":"UNIVERSAL"},
            "terms":[{"term_id":"LOGIC-017","value":"UNSPECIFIED"},{"term_id":"LOGIC-018","value":"NEGATIVE"}]
        }, config)
        self.assertEqual(result["verdict"], "LOCK")
        self.assertEqual(result["reason"], "UNSPECIFIED_SCOPE_CANNOT_BE_UNIVERSALIZED")

    def test_wblk03_classifies_verb_as_two_term(self):
        engine = load_module("medusa_cell", PACKAGE / "engine/medusa_cell.py")
        config = engine.load_config(ROOT)
        result = engine.evaluate("W-BLK-03", {
            "cell_id":"test-cell-006","source_refs":["test-source:row-6"],
            "terms":[{"term_id":"LOGIC-001","value":"subject"},{"term_id":"LOGIC-002","value":"runs"},{"term_id":"LOGIC-023","value":"VERB"}]
        }, config)
        self.assertEqual(result["verdict"], "PASS")
        self.assertEqual(result["output_terms"][0]["term_id"], "LOGIC-019")
        self.assertEqual(result["output_terms"][0]["value"]["form"], "TWO_TERM")

    def test_wblk03_classifies_noun_as_three_term_with_explicit_copula(self):
        engine = load_module("medusa_cell", PACKAGE / "engine/medusa_cell.py")
        config = engine.load_config(ROOT)
        result = engine.evaluate("W-BLK-03", {
            "cell_id":"test-cell-007","source_refs":["test-source:row-7"],
            "terms":[{"term_id":"LOGIC-001","value":"subject"},{"term_id":"LOGIC-002","value":"wise"},{"term_id":"LOGIC-023","value":"NOUN"}],
            "context":{"copula_time":"PRESENT"}
        }, config)
        self.assertEqual(result["verdict"], "PASS")
        self.assertEqual(result["output_terms"][0]["term_id"], "LOGIC-020")
        self.assertEqual(result["output_terms"][0]["value"]["copula_time"], "PRESENT")

    def test_wblk03_abstains_instead_of_inventing_copula(self):
        engine = load_module("medusa_cell", PACKAGE / "engine/medusa_cell.py")
        config = engine.load_config(ROOT)
        result = engine.evaluate("W-BLK-03", {
            "cell_id":"test-cell-008","source_refs":["test-source:row-8"],
            "terms":[{"term_id":"LOGIC-001","value":"subject"},{"term_id":"LOGIC-002","value":"wise"},{"term_id":"LOGIC-023","value":"NOUN"}]
        }, config)
        self.assertEqual(result["verdict"], "ABSTAIN")
        self.assertEqual(result["reason"], "COPULA_TIME_REQUIRED_FOR_NOMINAL_PREDICATE")

    def test_wblk04_classifies_contradictories_and_preserves_unknown_truth(self):
        engine = load_module("medusa_cell", PACKAGE / "engine/medusa_cell.py")
        config = engine.load_config(ROOT)
        result = engine.evaluate("W-BLK-04", {
            "cell_id":"test-cell-009","source_refs":["test-source:row-9"],
            "relation_kind":"CONTRADICTORY","contradiction_kind":"FIRST",
            "propositions":[
                {"subject":"S","predicate":"P","truth_value":True},
                {"subject":"S","predicate":"P","truth_value":False}
            ]
        }, config)
        self.assertEqual(result["verdict"], "PASS")
        self.assertEqual(result["output_terms"][0]["term_id"], "LOGIC-030")
        self.assertEqual(result["truth_status"], "UNKNOWN")

    def test_wblk04_vetoes_both_true_contradictories(self):
        engine = load_module("medusa_cell", PACKAGE / "engine/medusa_cell.py")
        config = engine.load_config(ROOT)
        result = engine.evaluate("W-BLK-04", {
            "cell_id":"test-cell-010","source_refs":["test-source:row-10"],
            "relation_kind":"CONTRADICTORY","contradiction_kind":"SECOND",
            "propositions":[
                {"subject":"S","predicate":"P","truth_value":True},
                {"subject":"S","predicate":"P","truth_value":True}
            ]
        }, config)
        self.assertEqual(result["verdict"], "LOCK")
        self.assertEqual(result["reason"], "CONTRADICTORIES_MUST_SATISFY_XOR")

    def test_wblk05_universal_affirmative_converts_only_to_particular(self):
        engine = load_module("medusa_cell", PACKAGE / "engine/medusa_cell.py")
        config = engine.load_config(ROOT)
        result = engine.evaluate("W-BLK-05", {
            "cell_id":"test-cell-011","source_refs":["test-source:row-11"],
            "proposition_type":"LOGIC-007","subject":"S","predicate":"P"
        }, config)
        self.assertEqual(result["verdict"], "PASS")
        self.assertEqual(result["output_terms"][0]["term_id"], "LOGIC-008")
        self.assertEqual(result["output_terms"][0]["value"]["subject"], "P")

    def test_wblk05_vetoes_particular_negative_conversion(self):
        engine = load_module("test_medusa_cell", PACKAGE / "engine/medusa_cell.py")
        config = engine.load_config(ROOT)
        result = engine.evaluate("W-BLK-05", {
            "cell_id":"test-cell-012","source_refs":["test-source:row-12"],
            "proposition_type":"LOGIC-010","subject":"S","predicate":"P"
        }, config)
        self.assertEqual(result["verdict"], "LOCK")
        self.assertEqual(result["reason"], "PARTICULAR_NEGATIVE_IS_NOT_CONVERTIBLE")

    def test_wblk06_assembles_conclusion_after_middle_term_elimination(self):
        engine = load_module("medusa_cell", PACKAGE / "engine/medusa_cell.py")
        config = engine.load_config(ROOT)
        result = engine.evaluate("W-BLK-06", {
            "cell_id":"test-cell-013","source_refs":["test-source:row-13"],
            "major_term":"P","minor_term":"S","middle_term":"M","figure":"FIRST",
            "major_premise":{"subject":"M","predicate":"P","quantity":"UNIVERSAL","quality":"AFFIRMATIVE"},
            "minor_premise":{"subject":"S","predicate":"M","quantity":"UNIVERSAL","quality":"AFFIRMATIVE"}
        }, config)
        self.assertEqual(result["verdict"], "PASS")
        self.assertEqual(result["output_terms"][0]["term_id"], "LOGIC-043")
        self.assertEqual(result["output_terms"][0]["value"]["subject"], "S")
        self.assertEqual(result["output_terms"][0]["value"]["predicate"], "P")

    def test_wblk06_conclusion_inherits_negative_quality(self):
        engine = load_module("medusa_cell", PACKAGE / "engine/medusa_cell.py")
        config = engine.load_config(ROOT)
        result = engine.evaluate("W-BLK-06", {
            "cell_id":"test-cell-014","source_refs":["test-source:row-14"],
            "major_term":"P","minor_term":"S","middle_term":"M","figure":"SECOND",
            "major_premise":{"subject":"M","predicate":"P","quantity":"UNIVERSAL","quality":"NEGATIVE"},
            "minor_premise":{"subject":"S","predicate":"M","quantity":"UNIVERSAL","quality":"AFFIRMATIVE"}
        }, config)
        self.assertEqual(result["verdict"], "PASS")
        self.assertEqual(result["output_terms"][0]["value"]["quality"], "NEGATIVE")

    def test_wblk06_vetoes_two_negative_premises(self):
        engine = load_module("medusa_cell", PACKAGE / "engine/medusa_cell.py")
        config = engine.load_config(ROOT)
        result = engine.evaluate("W-BLK-06", {
            "cell_id":"test-cell-015","source_refs":["test-source:row-15"],
            "major_term":"P","minor_term":"S","middle_term":"M","figure":"SECOND",
            "major_premise":{"subject":"M","predicate":"P","quantity":"UNIVERSAL","quality":"NEGATIVE"},
            "minor_premise":{"subject":"S","predicate":"M","quantity":"UNIVERSAL","quality":"NEGATIVE"}
        }, config)
        self.assertEqual(result["verdict"], "LOCK")
        self.assertEqual(result["reason"], "BOTH_PREMISES_NEGATIVE")

    def test_wblk06_vetoes_two_particular_premises(self):
        engine = load_module("medusa_cell", PACKAGE / "engine/medusa_cell.py")
        config = engine.load_config(ROOT)
        result = engine.evaluate("W-BLK-06", {
            "cell_id":"test-cell-016","source_refs":["test-source:row-16"],
            "major_term":"P","minor_term":"S","middle_term":"M","figure":"SECOND",
            "major_premise":{"subject":"M","predicate":"P","quantity":"PARTICULAR","quality":"AFFIRMATIVE"},
            "minor_premise":{"subject":"S","predicate":"M","quantity":"PARTICULAR","quality":"AFFIRMATIVE"}
        }, config)
        self.assertEqual(result["verdict"], "LOCK")
        self.assertEqual(result["reason"], "BOTH_PREMISES_PARTICULAR")

    def test_wblk06_abstains_when_middle_term_is_not_shared(self):
        engine = load_module("medusa_cell", PACKAGE / "engine/medusa_cell.py")
        config = engine.load_config(ROOT)
        result = engine.evaluate("W-BLK-06", {
            "cell_id":"test-cell-017","source_refs":["test-source:row-17"],
            "major_term":"P","minor_term":"S","middle_term":"M","figure":"SECOND",
            "major_premise":{"subject":"X","predicate":"P","quantity":"UNIVERSAL","quality":"AFFIRMATIVE"},
            "minor_premise":{"subject":"S","predicate":"M","quantity":"UNIVERSAL","quality":"AFFIRMATIVE"}
        }, config)
        self.assertEqual(result["verdict"], "ABSTAIN")
        self.assertEqual(result["reason"], "MIDDLE_TERM_NOT_COMMON_TO_BOTH_PREMISES")

    def test_wblk06_vetoes_negative_minor_premise_in_first_figure(self):
        engine = load_module("medusa_cell", PACKAGE / "engine/medusa_cell.py")
        config = engine.load_config(ROOT)
        result = engine.evaluate("W-BLK-06", {
            "cell_id":"test-cell-018","source_refs":["test-source:row-18"],
            "major_term":"P","minor_term":"S","middle_term":"M","figure":"FIRST",
            "major_premise":{"subject":"M","predicate":"P","quantity":"UNIVERSAL","quality":"AFFIRMATIVE"},
            "minor_premise":{"subject":"S","predicate":"M","quantity":"UNIVERSAL","quality":"NEGATIVE"}
        }, config)
        self.assertEqual(result["verdict"], "LOCK")
        self.assertEqual(result["reason"], "FIRST_FIGURE_PREMISE_RESTRICTION_VIOLATED")

    def test_wblk06_vetoes_middle_term_in_conclusion_extremes(self):
        engine = load_module("medusa_cell", PACKAGE / "engine/medusa_cell.py")
        config = engine.load_config(ROOT)
        result = engine.evaluate("W-BLK-06", {
            "cell_id":"test-cell-019","source_refs":["test-source:row-19"],
            "major_term":"M","minor_term":"S","middle_term":"M","figure":"SECOND",
            "major_premise":{"subject":"M","predicate":"P","quantity":"UNIVERSAL","quality":"AFFIRMATIVE"},
            "minor_premise":{"subject":"S","predicate":"M","quantity":"UNIVERSAL","quality":"AFFIRMATIVE"}
        }, config)
        self.assertEqual(result["verdict"], "LOCK")
        self.assertEqual(result["reason"], "MIDDLE_TERM_CANNOT_APPEAR_IN_CONCLUSION")

    def test_unimplemented_blocks_abstain_instead_of_passing(self):
        engine = load_module("medusa_cell", PACKAGE / "engine/medusa_cell.py")
        config = engine.load_config(ROOT)
        result = engine.evaluate("W-BLK-07", {
            "cell_id":"test-cell-003",
            "source_refs":["test-source:row-3"],
            "assertive":True,
            "terms":[{"term_id":"LOGIC-003","value":"sample"}]
        }, config)
        self.assertEqual(result["verdict"], "ABSTAIN")
        self.assertEqual(result["operational_state"], "ABSTAIN")

if __name__ == "__main__":
    unittest.main()

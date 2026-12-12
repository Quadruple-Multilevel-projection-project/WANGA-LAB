import tempfile
import unittest
from pathlib import Path

from semantic180.self_cognition import (
    AppendOnlyCheckpointStore, assess_envelope_sufficiency, process_turn,
)


def reflection(request):
    source_id = request["source_envelope"]["source_ids"][0]
    return {
        "source_observations": [{"statement": "A source-grounded observation", "source_ids": [source_id], "status": "SOURCE_SUPPORTED"}],
        "representation": {"kind": "diagram", "elements": ["node-a", "node-b"], "is_source": False},
        "logical_analytic_relations": [{
            "relation_id": "rel-1", "from": "node-a", "relation": "related_to", "to": "node-b",
            "basis_source_ids": [source_id], "status": "ESTABLISHED",
        }],
        "relations_status": "ESTABLISHED",
        "abstract_understanding": [{"structure": "A relation between differentiated elements", "relation_ids": ["rel-1"]}],
        "ontology_layer": {"status": "CANDIDATES_ONLY", "candidates": ["candidate-class"], "basis_relation_ids": ["rel-1"]},
        "observations": ["source and interpretation separated"],
        "gaps": ["UNKNOWN: no second source supplied"],
        "distinctions_to_preserve": ["analogy is not identity"],
        "relations_and_boundaries": ["scope limited to supplied source"],
        "next_questions": ["obtain a second primary source"],
        "learning_delta": ["retain source/representation distinction"],
        "completion_status": "DEPTH_REACHED",
    }


class SelfCognitionEnvelopeTests(unittest.TestCase):
    def setUp(self):
        self.context = {
            "topic_id": "topic-a",
            "source_material": [{"source_id": "src-a", "content": "Original source wording", "version": "v1"}],
            "unknowns": ["not yet established"],
            "representation": {"kind": "initial sketch"},
        }

    def test_no_escalation_when_current_envelope_suffices(self):
        gate = assess_envelope_sufficiency({"confidence": 0.9})
        self.assertFalse(gate["activate"])
        self.assertEqual(gate["status"], "CURRENT_ENVELOPE_SUFFICIENT")

    def test_hard_trigger_escalates_immediately(self):
        gate = assess_envelope_sufficiency({"unresolved_contradiction": True})
        self.assertTrue(gate["activate"])
        self.assertIn("unresolved_contradiction", gate["hard_triggers"])

    def test_two_soft_triggers_escalate(self):
        gate = assess_envelope_sufficiency({"repeated_nonprogress": 2, "open_question_count": 3})
        self.assertTrue(gate["activate"])

    def test_single_soft_trigger_does_not_escalate(self):
        self.assertFalse(assess_envelope_sufficiency({"confidence": 0.4})["activate"])

    def test_pending_without_provider_does_not_claim_reflection_or_persistence(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = process_turn(self.context, {"semantic_boundary_unresolved": True},
                                  AppendOnlyCheckpointStore(Path(tmp) / "checkpoints.jsonl"))
            self.assertEqual(result["self_cognition"]["status"], "ACTIVATED_PENDING_REFLECTION_ENGINE")
            self.assertFalse(result["self_cognition"]["persisted"])

    def test_nested_envelopes_are_created_and_source_is_preserved(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = process_turn(self.context, {"analogy_identity_risk": True},
                                  AppendOnlyCheckpointStore(Path(tmp) / "checkpoints.jsonl"), reflection)
            checkpoint = result["self_cognition"]["checkpoint"]
            nested = checkpoint["nested_envelopes"]
            self.assertEqual(nested["source_content"]["items"][0]["content"], "Original source wording")
            self.assertEqual(nested["layer_order"], [
                "source_content", "representation", "logical_analytic_relations",
                "abstract_understanding", "ontology",
            ])
            self.assertEqual(nested["logical_analytic_relations"]["status"], "ESTABLISHED")
            self.assertEqual(nested["ontology"]["status"], "CANDIDATES_ONLY")
            self.assertEqual(checkpoint["unknowns"], ["not yet established"])

    def test_ontology_stays_deferred_when_relations_are_not_established(self):
        def partial(request):
            result = reflection(request)
            result["relations_status"] = "PARTIAL"
            result["ontology_layer"] = {"status": "DEFERRED", "candidates": [], "basis_relation_ids": []}
            result["completion_status"] = "PARTIAL"
            return result
        with tempfile.TemporaryDirectory() as tmp:
            result = process_turn(self.context, {"unresolved_contradiction": True},
                                  AppendOnlyCheckpointStore(Path(tmp) / "checkpoints.jsonl"), partial)
            self.assertEqual(result["self_cognition"]["checkpoint"]["nested_envelopes"]["ontology"]["status"], "DEFERRED")

    def test_ontology_candidates_fail_closed_without_established_relations(self):
        def invalid(request):
            result = reflection(request)
            result["relations_status"] = "UNKNOWN"
            return result
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaisesRegex(ValueError, "ontology must remain DEFERRED"):
                process_turn(self.context, {"unresolved_contradiction": True},
                             AppendOnlyCheckpointStore(Path(tmp) / "checkpoints.jsonl"), invalid)

    def test_unknown_source_references_fail_closed(self):
        def invalid(request):
            result = reflection(request)
            result["source_observations"][0]["source_ids"] = ["invented-source"]
            return result
        with tempfile.TemporaryDirectory() as tmp:
            store = AppendOnlyCheckpointStore(Path(tmp) / "checkpoints.jsonl")
            with self.assertRaisesRegex(ValueError, "unknown source identifiers"):
                process_turn(self.context, {"unresolved_contradiction": True}, store, invalid)
            self.assertEqual(store.records(), [])

    def test_source_mutation_during_reflection_fails_closed(self):
        def mutating(request):
            self.context["source_material"][0]["content"] = "changed"
            return reflection(request)
        with tempfile.TemporaryDirectory() as tmp:
            store = AppendOnlyCheckpointStore(Path(tmp) / "checkpoints.jsonl")
            with self.assertRaisesRegex(ValueError, "source material changed"):
                process_turn(self.context, {"unresolved_contradiction": True}, store, mutating)
            self.assertEqual(store.records(), [])

    def test_prior_checkpoint_is_linked_not_overwritten(self):
        with tempfile.TemporaryDirectory() as tmp:
            store = AppendOnlyCheckpointStore(Path(tmp) / "checkpoints.jsonl")
            process_turn(self.context, {"source_integrity_lost": True}, store, reflection)
            process_turn(self.context, {"source_integrity_lost": True}, store, reflection)
            records = store.records()
            self.assertEqual(len(records), 2)
            self.assertEqual(records[1]["prior_checkpoint_id"], records[0]["checkpoint_id"])

    def test_reflection_cycles_are_bounded(self):
        calls = []
        def incomplete(request):
            calls.append(request["cycle"])
            result = reflection(request)
            result["completion_status"] = "PARTIAL"
            return result
        with tempfile.TemporaryDirectory() as tmp:
            result = process_turn(self.context, {"unresolved_contradiction": True},
                                  AppendOnlyCheckpointStore(Path(tmp) / "checkpoints.jsonl"), incomplete)
            self.assertEqual(calls, [1, 2, 3])
            self.assertEqual(result["self_cognition"]["cycles_used"], 3)
            self.assertEqual(result["self_cognition"]["checkpoint"]["completion_status"], "PARTIAL")

    def test_missing_reflection_fields_fail_closed(self):
        with tempfile.TemporaryDirectory() as tmp:
            store = AppendOnlyCheckpointStore(Path(tmp) / "checkpoints.jsonl")
            with self.assertRaisesRegex(ValueError, "missing required fields"):
                process_turn(self.context, {"unresolved_contradiction": True}, store, lambda request: {})
            self.assertEqual(store.records(), [])


if __name__ == "__main__":
    unittest.main()

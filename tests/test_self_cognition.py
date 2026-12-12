import tempfile
import unittest
from pathlib import Path

from semantic180.self_cognition import AppendOnlyCheckpointStore, assess_envelope_sufficiency, process_turn


def reflection(request):
    return {
        "observations": ["source and interpretation separated"],
        "gaps": ["UNKNOWN: no primary source supplied"],
        "distinctions_to_preserve": ["analogy is not identity"],
        "relations_and_boundaries": ["scope limited to supplied source"],
        "next_questions": ["obtain primary source"],
        "learning_delta": ["retain source/interpretation distinction"],
        "completion_status": "DEPTH_REACHED",
    }


class SelfCognitionEnvelopeTests(unittest.TestCase):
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

    def test_unknowns_are_preserved(self):
        gate = assess_envelope_sufficiency({"unknowns": ["source unresolved"], "source_integrity_lost": True})
        self.assertEqual(gate["unknowns_preserved"], ["source unresolved"])

    def test_auto_activation_without_engine_is_pending_not_falsely_complete(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = process_turn({"topic_id": "topic-a", "source_material": ["src-1"]},
                                  {"semantic_boundary_unresolved": True},
                                  AppendOnlyCheckpointStore(Path(tmp) / "checkpoints.jsonl"))
            self.assertEqual(result["status"], "AUTO_ESCALATED")
            self.assertEqual(result["self_cognition"]["status"], "ACTIVATED_PENDING_REFLECTION_ENGINE")
            self.assertFalse(result["self_cognition"]["persisted"])

    def test_engine_runs_and_checkpoint_persists(self):
        with tempfile.TemporaryDirectory() as tmp:
            store = AppendOnlyCheckpointStore(Path(tmp) / "checkpoints.jsonl")
            result = process_turn({"topic_id": "topic-a", "source_material": ["src-1"], "unknowns": ["not sourced"]},
                                  {"analogy_identity_risk": True}, store, reflection)
            self.assertEqual(result["self_cognition"]["status"], "SELF_COGNITION_COMPLETED")
            self.assertTrue(result["self_cognition"]["persisted"])
            saved = store.latest_for_topic("topic-a")
            self.assertEqual(saved["unknowns"], ["not sourced"])
            self.assertEqual(saved["completion_status"], "DEPTH_REACHED")

    def test_prior_checkpoint_is_linked_not_overwritten(self):
        with tempfile.TemporaryDirectory() as tmp:
            store = AppendOnlyCheckpointStore(Path(tmp) / "checkpoints.jsonl")
            context = {"topic_id": "topic-a", "source_material": ["src-1"]}
            process_turn(context, {"source_integrity_lost": True}, store, reflection)
            process_turn(context, {"source_integrity_lost": True}, store, reflection)
            records = store.records()
            self.assertEqual(len(records), 2)
            self.assertEqual(records[1]["prior_checkpoint_id"], records[0]["checkpoint_id"])

    def test_missing_reflection_fields_fail_closed(self):
        with tempfile.TemporaryDirectory() as tmp:
            store = AppendOnlyCheckpointStore(Path(tmp) / "checkpoints.jsonl")
            with self.assertRaises(ValueError):
                process_turn({"topic_id": "topic-a"}, {"unresolved_contradiction": True},
                             store, lambda request: {"observations": []})
            self.assertEqual(store.records(), [])

    def test_reflection_cycles_are_bounded(self):
        calls = []
        def incomplete(request):
            calls.append(request["cycle"])
            return {"observations": [], "gaps": ["open"], "distinctions_to_preserve": [],
                    "relations_and_boundaries": [], "next_questions": ["more evidence"],
                    "learning_delta": [], "completion_status": "PARTIAL"}
        with tempfile.TemporaryDirectory() as tmp:
            result = process_turn({"topic_id": "topic-a"}, {"unresolved_contradiction": True},
                                  AppendOnlyCheckpointStore(Path(tmp) / "checkpoints.jsonl"), incomplete)
            self.assertEqual(calls, [1, 2, 3])
            self.assertEqual(result["self_cognition"]["cycles_used"], 3)
            self.assertEqual(result["self_cognition"]["checkpoint"]["completion_status"], "PARTIAL")


if __name__ == "__main__":
    unittest.main()

import json
import tempfile
import unittest
from pathlib import Path

from semantic180.crash_recovery import (
    CrashRecoveryEnvelope, CrashRecoveryStore, detect_crash,
)
from semantic180.self_cognition import AppendOnlyCheckpointStore, process_turn


class CrashRecoveryTests(unittest.TestCase):
    def setUp(self):
        self.context = {
            "topic_id": "place-definition",
            "active_stage": "SOURCE_REVIEW_COMPLETE",
            "active_envelope": "SOURCE_ENVELOPE",
            "source_material": [{"source_id": "s1", "content": "Original wording"}],
            "representation": {"kind": "pre-investigation sketch"},
            "unknowns": ["not established"],
            "nested_envelopes": {"source": {"id": "s1"}},
        }

    def test_one_soft_signal_does_not_recover(self):
        self.assertFalse(detect_crash({"repeated_nonprogress": True})["activate"])

    def test_hard_signal_recovers_to_pre_investigation_state(self):
        with tempfile.TemporaryDirectory() as tmp:
            store = CrashRecoveryStore(Path(tmp) / "recovery.jsonl")
            controller = CrashRecoveryEnvelope(store)
            controller.capture_before_investigation(self.context)
            failed = dict(self.context)
            failed["active_stage"] = "RECURSIVE_ENVELOPE_3"
            failed["source_material"] = [{"source_id": "s1", "content": "corrupted rewrite"}]
            result = controller.recover(failed, {"terminal_envelope_failure": True})
            self.assertEqual(result["status"], "RECOVERED_TO_PRE_INVESTIGATION_STATE")
            self.assertEqual(result["restored_context"], self.context)
            self.assertTrue(result["failed_state_preserved"])
            self.assertTrue(result["source_restored"])
            events = store.records()
            self.assertEqual(len(events), 2)
            self.assertEqual(events[1]["failed_state"]["context"]["active_stage"], "RECURSIVE_ENVELOPE_3")

    def test_two_soft_signals_trigger_recovery(self):
        self.assertTrue(detect_crash({
            "contradictions_accumulating": True,
            "scope_boundary_lost": True,
        })["activate"])

    def test_missing_baseline_fails_closed(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = CrashRecoveryEnvelope(CrashRecoveryStore(Path(tmp) / "recovery.jsonl")).recover(
                self.context, {"provenance_chain_broken": True}
            )
            self.assertEqual(result["status"], "RECOVERY_BLOCKED_NO_STABLE_CHECKPOINT")
            self.assertTrue(result["failed_state_preserved"])

    def test_log_tampering_is_detected(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "recovery.jsonl"
            store = CrashRecoveryStore(path)
            CrashRecoveryEnvelope(store).capture_before_investigation(self.context)
            record = json.loads(path.read_text())
            record["stable_state"]["active_stage"] = "tampered"
            path.write_text(json.dumps(record) + "\n")
            with self.assertRaisesRegex(ValueError, "integrity failure"):
                store.records()

    def test_runtime_auto_recovers_after_three_identical_partial_cycles(self):
        def incomplete(request):
            source_id = request["source_envelope"]["source_ids"][0]
            return {
                "source_observations": [{"statement": "same", "source_ids": [source_id], "status": "SOURCE_SUPPORTED"}],
                "representation": {"kind": "diagram"},
                "logical_analytic_relations": [{"relation_id": "r1", "from": "a", "relation": "related", "to": "b", "basis_source_ids": [source_id], "status": "CANDIDATE"}],
                "relations_status": "PARTIAL",
                "abstract_understanding": [{"structure": "same", "relation_ids": ["r1"]}],
                "ontology_layer": {"status": "DEFERRED", "candidates": [], "basis_relation_ids": []},
                "observations": ["no progress"],
                "gaps": ["same unresolved gap"],
                "distinctions_to_preserve": ["same distinction"],
                "relations_and_boundaries": ["same boundary"],
                "next_questions": ["same question"],
                "learning_delta": ["none"],
                "completion_status": "PARTIAL",
            }
        with tempfile.TemporaryDirectory() as tmp:
            recovery_store = CrashRecoveryStore(Path(tmp) / "recovery.jsonl")
            controller = CrashRecoveryEnvelope(recovery_store)
            active = dict(self.context, active_stage="DEEP_INVESTIGATION")
            result = process_turn(
                active, {"semantic_boundary_unresolved": True},
                AppendOnlyCheckpointStore(Path(tmp) / "cognition.jsonl"),
                incomplete, recovery_envelope=controller,
                recovery_baseline_context=self.context,
            )
            self.assertEqual(result["status"], "AUTO_RECOVERED")
            self.assertEqual(result["recovery"]["restored_context"]["active_stage"], "SOURCE_REVIEW_COMPLETE")
            self.assertTrue(result["recovery"]["failed_state_preserved"])

    def test_baseline_is_not_overwritten_by_recovery(self):
        with tempfile.TemporaryDirectory() as tmp:
            store = CrashRecoveryStore(Path(tmp) / "recovery.jsonl")
            controller = CrashRecoveryEnvelope(store)
            baseline = controller.capture_before_investigation(self.context)
            failed = dict(self.context, active_stage="CRASHED")
            controller.recover(failed, {"state_invariant_violation": True})
            events = store.records()
            self.assertEqual(events[0]["checkpoint_id"], baseline["checkpoint_id"])
            self.assertEqual(events[0]["stable_state"]["active_stage"], "SOURCE_REVIEW_COMPLETE")
            self.assertEqual(events[1]["record_type"], "CRASH_RECOVERY_EVENT")


if __name__ == "__main__":
    unittest.main()

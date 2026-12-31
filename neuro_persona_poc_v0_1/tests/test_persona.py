import unittest

from neuro_persona_poc_v0_1.persona import BatAyinObserver, NeuroPersona, RetinaGraph


def fixture_persona():
    retina = RetinaGraph(
        receptors=("input", "definition", "inference", "output"),
        connections=(
            ("input", "feeds", "definition"),
            ("definition", "routes_to", "inference"),
            ("inference", "emits", "output"),
        ),
    )
    return NeuroPersona("PERSONA-TEST-01", retina, vocabulary_ref="fixture://vocabulary")


class NeuroPersonaTests(unittest.TestCase):
    def test_worker_rotation_does_not_change_identity(self):
        persona = fixture_persona()
        first = persona.assign_worker("worker-A")
        second = persona.rotate_worker("worker-B")
        self.assertEqual(first, second)
        self.assertEqual(persona.worker_id, "worker-B")

    def test_bat_ayin_records_intent_result_divergence(self):
        persona = fixture_persona()
        persona.assign_worker("worker-A")
        event = persona.record_action(
            event_id="event-1", timestamp="2026-12-09T00:00:00Z",
            action="classify", target="fixture-input",
            source_ref="fixture://source/1", declared_intent="verified",
            observed_result="unverified",
        )
        record = BatAyinObserver().inspect(persona, event)
        self.assertEqual(record.status, "DRIFT_OR_EVIDENCE_GAP")
        self.assertIn("INTENT_RESULT_DIVERGENCE", record.issues)

    def test_missing_source_is_not_treated_as_proof(self):
        persona = fixture_persona()
        persona.assign_worker("worker-A")
        event = persona.record_action(
            event_id="event-2", timestamp="2026-12-09T00:00:00Z",
            action="summarize", target="fixture-input",
            source_ref=None, declared_intent="complete", observed_result="complete",
        )
        record = BatAyinObserver().inspect(persona, event)
        self.assertIn("MISSING_SOURCE_LINEAGE", record.issues)

    def test_invalid_retina_edge_is_rejected(self):
        retina = RetinaGraph(("input",), (("input", "links", "unknown"),))
        with self.assertRaises(ValueError):
            retina.validate()


if __name__ == "__main__":
    unittest.main()

import unittest

from semantic180_dual_eye import ContractError, DualEyeEpistemicRuntime, EvidenceItem


class DualEyeTests(unittest.TestCase):
    def setUp(self):
        self.runtime = DualEyeEpistemicRuntime()

    def test_two_verified_inputs_generate_interpretation_not_fact(self):
        result = self.runtime.execute([
            EvidenceItem("e1", "מקום הוא מושג בהקשר ראשון", "source/a", "INTELLECT", True),
            EvidenceItem("e2", "מקום נבחן בהקשר שני", "source/b", "TRUSTED_REPORT", True),
        ])
        self.assertEqual(result["answer"]["status"], "BOUNDED")
        self.assertEqual(result["epistemic"]["epistemic_status"], "INTERPRETATION_NOT_FACT")
        self.assertIn("מקום", result["epistemic"]["recurring_terms"])

    def test_unverified_input_never_becomes_known(self):
        result = self.runtime.execute([
            EvidenceItem("e1", "מקום הוא מושג", "unknown/source", "SENSORY_REPORT", False),
        ])
        self.assertEqual(result["answer"]["status"], "INSUFFICIENT")
        self.assertEqual(result["answer"]["known"], [])
        self.assertEqual(result["answer"]["unknown"][0]["reason"], "Source not verified")

    def test_single_verified_input_does_not_create_recurrence(self):
        result = self.runtime.execute([
            EvidenceItem("e1", "מקום הוא מושג", "source/a", "INTELLECT", True),
        ])
        self.assertEqual(result["epistemic"]["status"], "INSUFFICIENT_REPETITION")
        self.assertEqual(result["answer"]["interpretations"], [])

    def test_invalid_channel_is_rejected(self):
        with self.assertRaises(ContractError):
            self.runtime.execute([EvidenceItem("e1", "x", "source/a", "GUESSED", True)])

    def test_duplicate_evidence_id_is_rejected(self):
        item = EvidenceItem("same", "מקום", "source/a", "INTELLECT", True)
        with self.assertRaises(ContractError):
            self.runtime.execute([item, item])

    def test_contradiction_triggers_veto(self):
        result = self.runtime.execute([
            EvidenceItem("e1", "מקום קיים", "source/a", "INTELLECT", True),
            EvidenceItem("e2", "לא מקום קיים", "source/b", "TRUSTED_REPORT", True),
        ])
        self.assertEqual(result["logic"]["logic_status"], "VETO")
        self.assertEqual(result["answer"]["status"], "STOP")


if __name__ == "__main__":
    unittest.main()

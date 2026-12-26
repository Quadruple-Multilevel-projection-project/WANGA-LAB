from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from semantic180.medusa_runtime import ContractError, MedusaProbeRuntime


class MedusaRuntimeTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "milaot-hahigayon/terms").mkdir(parents=True)
        (self.root / "milaot-hahigayon/terms/001.md").write_text(
            "# 001 — הנושא\n\n- מונח: הנושא\n- שער: א\n- סטטוס: INDEXED\n",
            encoding="utf-8",
        )
        repo_root = Path(__file__).resolve().parents[1]
        self.registry = repo_root / "data/medusa_registry.v1.json"
        self.runtime = MedusaProbeRuntime(self.registry, self.root)

    def tearDown(self):
        self.tmp.cleanup()

    def request(self, **overrides):
        value = {
            "request_id": "test-001",
            "term_id": "TERM-001",
            "route": ["MEDUSA_001", "MEDUSA_002"],
            "context_id": "context-A",
            "center_hint": "MEDUSA_002",
            "candidate_priority": 0.6,
        }
        value.update(overrides)
        return value

    def test_registry_counts_and_status_boundaries(self):
        self.assertEqual(len(self.runtime.expanded), 175)
        self.assertEqual(len(self.runtime.term_records), 175)
        self.assertEqual(len(self.runtime.registry["baseline_14"]["shells"]), 14)
        self.assertEqual(
            self.runtime.registry["expanded_175"]["medusa_ids"][0],
            "MEDUSA_001",
        )
        self.assertEqual(
            self.runtime.registry["expanded_175"]["medusa_ids"][-1],
            "MEDUSA_175",
        )
        self.assertTrue(all(x["semantic_status"] == "UNRESOLVED" for x in self.runtime.expanded.values()))
        self.assertEqual(self.runtime.registry["mappings"]["baseline_to_expanded"], [])

    def test_source_bounded_two_medusa_probe_and_replay(self):
        request = self.request()
        result = self.runtime.execute(**request)
        self.assertEqual(result["route"], ["MEDUSA_001", "MEDUSA_002"])
        self.assertEqual(result["proposed_center"], "MEDUSA_002")
        self.assertEqual(result["semantic_interpretation"], "NOT_PERFORMED")
        self.assertEqual(result["source_ref"], "milaot-hahigayon/terms/001.md")
        self.assertEqual(
            [e["medusa_id"] for e in result["events"] if e["kind"] == "structural_handoff"],
            ["MEDUSA_001", "MEDUSA_002"],
        )
        self.assertTrue(MedusaProbeRuntime.replay(self.runtime, request, result))

    def test_center_candidate_changes_only_when_caller_hint_changes(self):
        first = self.runtime.execute(**self.request(center_hint="MEDUSA_001"))
        second = self.runtime.execute(**self.request(
            request_id="test-002", context_id="context-B", center_hint="MEDUSA_002"
        ))
        self.assertEqual(first["proposed_center"], "MEDUSA_001")
        self.assertEqual(second["proposed_center"], "MEDUSA_002")
        self.assertEqual(first["state_proposal"]["status"], "PROPOSED_NOT_PROMOTED")
        self.assertEqual(second["state_proposal"]["status"], "PROPOSED_NOT_PROMOTED")

    def test_candidate_state_is_proposed_and_reversible(self):
        result = self.runtime.execute(**self.request())
        proposal = result["state_proposal"]
        self.assertEqual(proposal["status"], "PROPOSED_NOT_PROMOTED")
        self.assertFalse(proposal["semantic_weighting_claim"])
        rollback = self.runtime.rollback(proposal)
        self.assertEqual(rollback["status"], "ROLLED_BACK")
        self.assertIsNone(rollback["center"])

    def test_rejects_unsupported_mapping_or_invalid_route(self):
        with self.assertRaises(ContractError):
            self.runtime.execute(**self.request(route=["MEDUSA_001", "MEDUSA_001"]))
        with self.assertRaises(ContractError):
            self.runtime.execute(**self.request(center_hint="MEDUSA_003"))

    def test_rejects_unknown_term_and_missing_source(self):
        with self.assertRaises(ContractError):
            self.runtime.execute(**self.request(term_id="TERM-999"))


if __name__ == "__main__":
    unittest.main()

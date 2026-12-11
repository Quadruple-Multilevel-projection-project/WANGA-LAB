import unittest
from neural_wikipedia.runtime.dual_topology_runtime import CircularWitness, YosherWitness, meet, observe, recursive_rounds

class DualTopologyTests(unittest.TestCase):
    def setUp(self):
        self.circular = [CircularWitness("c1","node-42","scope-A",2,"t1","outer")]
        self.yosher = [YosherWitness("y1","node-42","scope-A","path-A",1,"t1","forward","op-1")]

    def test_requires_both_topologies_and_shared_anchor(self):
        with self.assertRaisesRegex(ValueError,"MEET_REQUIRES_SHARED_TOPOLOGY_WITNESS"):
            meet(self.circular,[],context_id="ctx",scope_id="scope-A",valid_time="t1",source_refs=["src"])
        unrelated=[YosherWitness("y2","other-node","scope-A","path-A",1,"t1","forward","op-1")]
        with self.assertRaisesRegex(ValueError,"MEET_REQUIRES_SHARED_TOPOLOGY_WITNESS"):
            meet(self.circular,unrelated,context_id="ctx",scope_id="scope-A",valid_time="t1",source_refs=["src"])

    def test_requires_provenance(self):
        with self.assertRaisesRegex(ValueError,"PROVENANCE_REQUIRED"):
            meet(self.circular,self.yosher,context_id="ctx",scope_id="scope-A",valid_time="t1",source_refs=[])

    def test_meet_is_candidate_not_fact(self):
        candidate=meet(self.circular,self.yosher,context_id="ctx",scope_id="scope-A",valid_time="t1",source_refs=["src"])
        self.assertEqual(candidate.epistemic_status,"EVENT_CANDIDATE")

    def test_dual_eye_observer(self):
        candidate=meet(self.circular,self.yosher,context_id="ctx",scope_id="scope-A",valid_time="t1",source_refs=["src"])
        self.assertEqual(observe(candidate,logic_pass=True,evidence_pass=False)["epistemic_status"],"BLOCKED")
        self.assertEqual(observe(candidate,logic_pass=True,evidence_pass=True)["epistemic_status"],"OBSERVED")
        self.assertEqual(observe(candidate,logic_pass=True,evidence_pass=True,contradiction=True)["epistemic_status"],"DISPUTED")

    def test_recursive_stability_and_budget(self):
        stable=recursive_rounds({"a"},[{"b"},set(),set()],max_depth=5,stable_rounds=2)
        self.assertEqual(stable["stop_reason"],"INVARIANT_SET_STABLE")
        bounded=recursive_rounds(set(),[{"a"},{"b"},{"c"}],max_depth=2)
        self.assertEqual(bounded["stop_reason"],"DEPTH_OR_INPUT_BUDGET")
        self.assertEqual(bounded["rounds"],2)

if __name__ == "__main__":
    unittest.main()

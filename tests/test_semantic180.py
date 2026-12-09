import unittest
from semantic180.core import (Axiom, AxiomRegistry, Claim, EvidenceAuthority,
    Relation, RelationLedger, Status, TermDefinition, flatten_concept_tree, run_pipeline)


class Semantic180Tests(unittest.TestCase):
    def setUp(self):
        self.axioms = AxiomRegistry([Axiom("A1", "source precedes interpretation"),
                                    Axiom("A2", "unknown remains unresolved")])
        self.authority = EvidenceAuthority(self.axioms)

    def test_fek_axioms_are_immutable(self):
        before = self.axioms.fingerprint
        with self.assertRaises(PermissionError):
            self.axioms.add_axiom(Axiom("A3", "runtime mutation"))
        with self.assertRaises(AttributeError):
            self.axioms._axioms = ()
        self.assertEqual(before, self.axioms.fingerprint)

    def test_rel_adds_relation_without_changing_axioms(self):
        before = self.axioms.fingerprint
        ledger = RelationLedger()
        ledger.add(Relation("term-a", "related-to", "term-b", "SRC-17"))
        self.assertEqual(1, len(ledger.relations))
        self.assertEqual(before, self.axioms.fingerprint)

    def test_source_and_operational_meanings_are_separate_fields(self):
        term = TermDefinition("reflection", "source paragraph", "source meaning",
                              "operational mapping", "operation", ("not identity",))
        self.assertNotEqual(term.source_meaning, term.operational_meaning)
        self.assertIn("not identity", term.boundaries)

    def test_missing_source_preserves_unknown(self):
        d = self.authority.evaluate(Claim("x", "is", "y", None, "bounded"))
        self.assertEqual(Status.UNRESOLVED, d.status)

    def test_missing_boundary_preserves_unknown(self):
        d = self.authority.evaluate(Claim("x", "is", "y", "SRC-1", None))
        self.assertEqual(Status.UNRESOLVED, d.status)

    def test_contradiction_is_detected(self):
        first = Claim("water", "state", "liquid", "SRC-1", "at 20C")
        second = Claim("water", "state", "solid", "SRC-2", "at 20C")
        self.assertEqual(Status.ACCEPTED, self.authority.evaluate(first).status)
        self.assertEqual(Status.CONTRADICTION, self.authority.evaluate(second).status)

    def test_provenance_chain_is_retained(self):
        c = Claim("p", "supports", "q", "DOC#L10-L12", "section 2",
                  ("extract", "normalize", "derive"), "fixture-A")
        d = self.authority.evaluate(c)
        self.assertEqual(Status.ACCEPTED, d.status)
        self.assertEqual(["extract", "normalize", "derive"], d.provenance["inference_steps"])
        self.assertEqual("DOC#L10-L12", d.provenance["source_ref"])

    def test_recursive_depth_has_no_configured_cap(self):
        tree = "leaf"
        for _ in range(1500):
            tree = [tree]
        walked = flatten_concept_tree(tree)
        self.assertEqual(1501, len(walked))
        self.assertEqual(1500, walked[-1][0])

    def test_recursive_cycle_is_guarded(self):
        tree = []
        tree.append(tree)
        walked = flatten_concept_tree(tree)
        self.assertEqual("CYCLE", walked[-1][1])

    def test_candidate_generation_does_not_grant_authority(self):
        c = Claim("claim", "status", "candidate", None, None, candidate_model="mock-model")
        d = run_pipeline(c, self.authority)
        self.assertEqual(Status.UNRESOLVED, d.status)

    def test_scale_10000_supported_claims(self):
        for i in range(10_000):
            c = Claim(f"s{i}", "has-id", str(i), f"SRC-{i}", "synthetic benchmark")
            self.assertEqual(Status.ACCEPTED, self.authority.evaluate(c).status)


if __name__ == "__main__":
    unittest.main(verbosity=2)

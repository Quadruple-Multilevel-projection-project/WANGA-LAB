import unittest

from johnson_axiom_wiki.engine.graph import (
    Graph,
    GraphValidationError,
    RelationProposal,
)


def fixture():
    articles = {
        "schema_version": "test/1",
        "articles": [
            {"id": "a", "title": "A", "page_metadata": {
                "snapshot_id": "s1", "cycle_id": "c1", "catalog_version": "1",
                "terms_extracted_to_date": 2, "term_snapshot": ["a", "b"]}},
            {"id": "b", "title": "B", "page_metadata": {
                "snapshot_id": "s1", "cycle_id": "c1", "catalog_version": "1",
                "terms_extracted_to_date": 2, "term_snapshot": ["a", "b"]}},
        ],
    }
    relations = {
        "schema_version": "relations/1",
        "relation_types": [{"type": "PRECEDES", "definition": "A before B"}],
        "edges": [{"from": "a", "type": "PRECEDES", "to": "b", "status": "TEST"}],
    }
    return articles, relations


class GraphEngineTests(unittest.TestCase):
    def setUp(self):
        self.articles, self.relations = fixture()
        self.graph = Graph.from_documents(self.articles, self.relations)

    def test_valid_fixture_has_no_issues(self):
        self.assertEqual((), self.graph.validate())

    def test_directed_shortest_path(self):
        self.assertEqual(("a", "b"), self.graph.shortest_path("a", "b"))
        self.assertIsNone(self.graph.shortest_path("b", "a"))

    def test_relation_filter_is_respected(self):
        self.assertIsNone(self.graph.shortest_path("a", "b", {"OTHER"}))

    def test_proposal_requires_existing_endpoints(self):
        with self.assertRaises(GraphValidationError) as caught:
            self.graph.propose_relation(RelationProposal(
                source="a", relation_type="PRECEDES", target="missing",
                status="CANDIDATE",
            ))
        self.assertEqual("MISSING_TARGET_NODE", caught.exception.issues[0].code)

    def test_proposal_returns_new_graph_without_mutating_original(self):
        updated = self.graph.propose_relation(RelationProposal(
            source="b", relation_type="PRECEDES", target="a",
            status="EXPLICIT_TEST_PROPOSAL",
        ))
        self.assertEqual(1, len(self.graph.edges))
        self.assertEqual(2, len(updated.edges))

    def test_undeclared_relation_type_is_rejected(self):
        with self.assertRaises(GraphValidationError):
            self.graph.propose_relation(RelationProposal(
                source="a", relation_type="SIMILAR_TO", target="b",
                status="CANDIDATE",
            ))

    def test_dangling_existing_edge_is_reported(self):
        broken = dict(self.relations)
        broken["edges"] = list(self.relations["edges"]) + [
            {"from": "a", "type": "PRECEDES", "to": "missing", "status": "LEGACY"}
        ]
        issues = Graph.from_documents(self.articles, broken).validate()
        self.assertIn("DANGLING_TARGET", {issue.code for issue in issues})


if __name__ == "__main__":
    unittest.main()

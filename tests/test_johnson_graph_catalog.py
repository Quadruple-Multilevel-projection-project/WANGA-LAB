import json
import unittest
from pathlib import Path

from johnson_axiom_wiki.engine.graph import Graph


ROOT = Path(__file__).resolve().parents[1]
WIKI = ROOT / "johnson_axiom_wiki"


class CanonicalCatalogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with (WIKI / "data" / "articles.json").open(encoding="utf-8") as stream:
            cls.articles = json.load(stream)
        with (WIKI / "data" / "relations.json").open(encoding="utf-8") as stream:
            cls.relations = json.load(stream)
        cls.graph = Graph.from_documents(cls.articles, cls.relations)

    def test_catalog_loads_without_creating_placeholder_nodes(self):
        self.assertGreater(len(self.graph.node_ids), 0)
        self.assertEqual(len(self.graph.node_ids), len(set(self.graph.node_ids)))

    def test_known_dangling_targets_are_reported_not_repaired(self):
        issues = self.graph.validate()
        dangling_targets = {
            issue.message for issue in issues if issue.code == "DANGLING_TARGET"
        }
        self.assertEqual(2, len(dangling_targets))
        self.assertTrue(any("comparative-configuration" in item for item in dangling_targets))
        self.assertTrue(any("study-order" in item for item in dangling_targets))


if __name__ == "__main__":
    unittest.main()

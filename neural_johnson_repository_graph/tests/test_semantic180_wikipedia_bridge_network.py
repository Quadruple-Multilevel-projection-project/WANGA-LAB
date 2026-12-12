import json
import tempfile
import unittest
from pathlib import Path
import importlib.util

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "neural_johnson_repository_graph/scripts/build_semantic180_wikipedia_bridge_network.py"
spec = importlib.util.spec_from_file_location("build_wiki_bridge", SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class WikipediaBridgeNetworkTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "logic_wiki/data").mkdir(parents=True)
        catalog = {
            "schema_version": "test/1",
            "articles": [
                {"id": "alpha", "title": "Alpha", "category": "Test", "kind": "REFERENCE",
                 "status": "SOURCE_SUPPORTED", "definition": "A test concept.",
                 "scope_note": "Test only.", "sources": ["SRC-A"],
                 "relations": ["beta"]},
                {"id": "beta", "title": "Beta", "category": "Test", "kind": "REFERENCE",
                 "status": "SOURCE_SUPPORTED", "definition": "Another test concept.",
                 "scope_note": "Test only.", "sources": ["SRC-A"],
                 "relations": ["alpha"]}
            ]
        }
        taxonomy = {
            "schema_version": "taxonomy-test/1",
            "nodes": [
                {"id": "alpha", "relation_ids": ["beta"]},
                {"id": "beta", "relation_ids": ["alpha"]}
            ]
        }
        (self.root / "logic_wiki/data/articles.json").write_text(json.dumps(catalog), encoding="utf-8")
        (self.root / "logic_wiki/data/fractal_taxonomy.json").write_text(json.dumps(taxonomy), encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def test_builds_catalog_nodes_and_360_point_references(self):
        graph = module.build_network(self.root)
        self.assertEqual(graph["counts"]["articles"], 2)
        points = [n for n in graph["nodes"] if n["node_type"] == "ABSTRACT_POINT_REFERENCE"]
        self.assertEqual(len(points), 360)
        self.assertEqual(points[0]["node_id"], "J360-P000")
        self.assertEqual(points[-1]["node_id"], "J360-P359")

    def test_editorial_links_are_not_entailment(self):
        graph = module.build_network(self.root)
        rels = [e for e in graph["edges"] if e["relation"] == "EDITORIAL_RELATION_CANDIDATE"]
        self.assertEqual(len(rels), 2)
        self.assertTrue(all(e["epistemic_status"] == "CANDIDATE_NOT_ENTAILMENT" for e in rels))

    def test_each_edge_has_separate_untrained_weight_scope(self):
        graph = module.build_network(self.root)
        weights = [e["weight"] for e in graph["edges"]]
        self.assertTrue(all(w["value"] == 1.0 and not w["trained"] for w in weights))
        self.assertEqual(len({w["scope_id"] for w in weights}), len(weights))

    def test_article_to_point_mapping_is_not_invented(self):
        graph = module.build_network(self.root)
        self.assertTrue(all(x["status"] == "UNMAPPED_REQUIRES_SOURCE_BACKED_CROSSWALK"
                            for x in graph["unmapped_crosswalks"]))
        self.assertTrue(all(not x["candidate_point_ids"] for x in graph["unmapped_crosswalks"]))

    def test_dangling_relations_fail_closed(self):
        catalog_path = self.root / "logic_wiki/data/articles.json"
        data = json.loads(catalog_path.read_text(encoding="utf-8"))
        data["articles"][0]["relations"] = ["missing"]
        catalog_path.write_text(json.dumps(data), encoding="utf-8")
        with self.assertRaises(ValueError):
            module.build_network(self.root)


if __name__ == "__main__":
    unittest.main()

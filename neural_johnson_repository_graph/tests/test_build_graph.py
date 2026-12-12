import json, subprocess, sys, tempfile, unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "build_graph.py"

class BuildGraphTests(unittest.TestCase):
    def test_seed_build_preserves_wiki_article_ids_and_composition_profiles(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "neural_johnson_repository_graph/config").mkdir(parents=True)
            (root / "logic_wiki/data").mkdir(parents=True)
            (root / "neural_johnson_repository_graph/geometry").mkdir(parents=True)
            cfg = {
                "repositories":[{"full_name":"owner/repo","group":"SEMANTIC_CORE","role":"test","default_branch":"main","equivalence":"CANONICAL"}],
                "wix_sites":[{"url":"https://example.invalid/","role":"test","group":"SEMANTIC_CORE"}],
                "wiki_catalog":{"path":"logic_wiki/data/articles.json"},
                "topic_packs":{"TEST_PACK":["candidate term"]},
                "composition_profiles":{"SEMANTIC_CORE":{"groups":["SEMANTIC_CORE"],"topics":["test"]}}
            }
            (root / "neural_johnson_repository_graph/config/source_registry.json").write_text(json.dumps(cfg),encoding="utf-8")
            (root / "neural_johnson_repository_graph/geometry/point_field_seed.json").write_text(json.dumps({
                "schema_version":"semantic180-abstract-point-field/0.1",
                "field_id":"semantic180:field:360","title":"360-degree field",
                "status":"STRUCTURAL_SEED_ONLY","coordinate_contract":{"continuous_addressing":True},
                "anchors":[{"anchor_id":"semantic180:field:360:center","kind":"center","label":"Center","address":{"theta_deg":0,"rho":0},"status":"STRUCTURAL_ANCHOR_NOT_AUTHORITY"}],
                "domain_frames":[{"frame_id":"epistemic","status":"TO_BE_DEFINED_FROM_APPROVED_SOURCE"}]
            }),encoding="utf-8")
            (root / "logic_wiki/data/articles.json").write_text(json.dumps({"articles":[
                {"id":"article-1","title":"Article 1","sources":["SRC-1"],"relations":["article-2"]}
            ]}),encoding="utf-8")
            subprocess.run([sys.executable,str(SCRIPT),"--root",str(root),"--skip-network"],check=True,capture_output=True,text=True)
            out = root / "neural_johnson_repository_graph/output"
            graph = json.loads((out/"repository-graph.json").read_text(encoding="utf-8"))
            bridge = json.loads((out/"logic-wiki-bridge.json").read_text(encoding="utf-8"))
            self.assertTrue(any(n.get("metadata",{}).get("article_id")=="article-1" for n in graph["nodes"]))
            self.assertEqual(bridge["articles"][0]["article_id"],"article-1")
            self.assertEqual(graph["compositions"][0]["profile"],"SEMANTIC_CORE")
            self.assertTrue(any(e["type"]=="HAS_SOURCE_REFERENCE" for e in graph["edges"]))
            self.assertTrue(any(n["kind"]=="abstract_point_field" for n in graph["nodes"]))
            self.assertTrue(any(n["kind"]=="abstract_point_anchor" for n in graph["nodes"]))
            self.assertTrue(any(e["type"]=="DECLARES_COORDINATE_FRAME" for e in graph["edges"]))

if __name__ == "__main__":
    unittest.main()

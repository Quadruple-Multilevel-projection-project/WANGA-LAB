import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PACKAGE = ROOT / "johnson_neural_system"

class UnifiedSystemTests(unittest.TestCase):
    def test_three_motifs_are_explicitly_connected(self):
        manifest = json.loads((PACKAGE / "config/system_manifest.json").read_text(encoding="utf-8"))
        motifs = {item["id"] for item in manifest["architecture"]["three_motifs"]}
        self.assertEqual(motifs, {"ABSTRACT_360_POINT_FIELD", "NEURAL_JOHNSON_GRAPH", "JOHNSON_NEURAL_WIKIPEDIA"})
        interfaces = {item["id"] for item in manifest["architecture"]["interfaces"]}
        self.assertTrue({"POINT_FIELD_TO_GRAPH", "GRAPH_TO_WIKI", "WIKI_TO_SOURCE"}.issubset(interfaces))

    def test_unknowns_and_blockers_are_not_promoted(self):
        manifest = json.loads((PACKAGE / "config/system_manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["extraction_gates"]["receptors_175"], "BLOCKED_PRIMARY_SOURCE_EXTRACTION")
        self.assertEqual(manifest["johnson"]["language"]["status"], "GRAMMAR_PENDING")
        self.assertIn("UNKNOWN", manifest["epistemic_contract"]["truth_status"])
        self.assertIn("ABSTAIN", manifest["epistemic_contract"]["operational_state"])

    def test_wiki_build_is_derived_and_not_published(self):
        with tempfile.TemporaryDirectory() as tmp:
            # Build from a temporary copy of only the required config/catalog/seed/registry inputs.
            import shutil
            root = Path(tmp)
            shutil.copytree(PACKAGE, root / "johnson_neural_system")
            shutil.copytree(ROOT / "neural_johnson_repository_graph", root / "neural_johnson_repository_graph")
            subprocess.run([sys.executable, str(root / "johnson_neural_system/scripts/build_wiki.py"),
                            "--root", str(root)], check=True, capture_output=True, text=True)
            result = json.loads((root / "johnson_neural_system/output/wiki_catalog.json").read_text(encoding="utf-8"))
            self.assertEqual(result["publication_status"], "NOT_PUBLISHED")
            self.assertGreaterEqual(result["article_count"], 10)
            self.assertEqual(result["source_repository_count"], 8)
            self.assertEqual(result["priority_github_repository_count"], 15)
            self.assertEqual(result["priority_wix_site_count"], 39)
            self.assertEqual(result["wix_target_catalog_count"], 400)
            self.assertGreaterEqual(result["wix_surface_count"], 1)

if __name__ == "__main__":
    unittest.main()

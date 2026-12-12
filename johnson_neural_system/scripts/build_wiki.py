#!/usr/bin/env python3
"""Build a source-led Johnson Neural Wikipedia export from reviewed catalog seeds."""
from __future__ import annotations
import argparse, json
from pathlib import Path

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=".")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    base = root / "johnson_neural_system"
    catalog = json.loads((base / "wiki" / "articles.json").read_text(encoding="utf-8"))
    manifest = json.loads((base / "config" / "system_manifest.json").read_text(encoding="utf-8"))
    source_registry_path = root / manifest["source_connectors"]["github"]["registry_ref"]
    source_registry = json.loads(source_registry_path.read_text(encoding="utf-8"))
    priority_inventory = json.loads((base / "config" / "priority_inventory.json").read_text(encoding="utf-8"))
    point_seed_path = root / manifest["existing_point_field_ref"]
    point_seed = json.loads(point_seed_path.read_text(encoding="utf-8"))
    graph = []
    for article in catalog["articles"]:
        graph.append({
            "node_id": "wiki:" + article["id"],
            "node_type": "WIKI_ARTICLE",
            "title": article["title"],
            "status": article["status"],
            "source_refs": article.get("source_refs", []),
            "point_frame_refs": article.get("point_frame_refs", []),
            "graph_refs": article.get("graph_refs", []),
            "relations": article.get("relations", []),
            "limits": article.get("limits", [])
        })
    output = {
        "schema_version": "johnson-neural-wikipedia-export/0.1.0",
        "publication_status": "NOT_PUBLISHED",
        "article_count": len(graph),
        "source_registry_status": source_registry.get("status", "UNKNOWN"),
        "source_repository_count": len(source_registry.get("repositories", [])),
        "wix_surface_count": len(source_registry.get("wix_sites", [])),
        "priority_wix_site_count": priority_inventory["wix"]["listed_count"],
        "priority_github_repository_count": priority_inventory["github"]["listed_count"],
        "wix_target_catalog_count": priority_inventory["wix"]["claimed_target_catalog_count"],
        "point_field_status": point_seed.get("status", "UNKNOWN"),
        "field_id": point_seed.get("field_id"),
        "articles": graph,
        "generation_rules": [
            "This export is a derived index, not a canonical source.",
            "No candidate relation is promoted to SEMANTICS by generation.",
            "Source status and article status are preserved as declared.",
            "No Wix publication, FEK/REL mutation or repository write is performed."
        ]
    }
    out_dir = base / "output"
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "wiki_catalog.json").write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": "BUILT_NOT_PUBLISHED", "article_count": len(graph),
                      "repository_count": output["source_repository_count"],
                      "priority_repository_count": output["priority_github_repository_count"],
                      "priority_wix_site_count": output["priority_wix_site_count"],
                      "wix_surface_count": output["wix_surface_count"],
                      "output": str(out_dir / "wiki_catalog.json")}, ensure_ascii=False))

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Build a source-led Johnson Neural Wikipedia export from reviewed catalog seeds."""
from __future__ import annotations
import argparse, gzip, json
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
    source_scan = json.loads((base / "config" / "github_source_scan_2026-12-12.json").read_text(encoding="utf-8"))
    index_path = base / "source_indexes" / "etz_chaim_index_v0.1.json.gz"
    etz_index = json.loads(gzip.decompress(index_path.read_bytes()).decode("utf-8"))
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
    # Each ETZ entry is a source-index page only; blank definition fields remain blank.
    for record in etz_index["records"]:
        unit_id = record["מזהה רשומה"]
        unit_title = record.get("כותרת יחידה במקור") or record.get("שם שער במקור") or unit_id
        graph.append({
            "node_id": "wiki:etz:" + unit_id,
            "node_type": "SOURCE_UNIT_INDEX_PAGE",
            "title": unit_id + " — " + unit_title,
            "status": "SOURCE_INDEXED_DEFINITION_PENDING",
            "source_refs": ["johnson_neural_system/source_indexes/etz_chaim_index_v0.1.json.gz"],
            "source_record_id": unit_id,
            "source_locator": {
                "section": record.get("היכל / מדור"),
                "gate_number": record.get("מספר שער במקור"),
                "gate_title": record.get("שם שער במקור"),
                "unit_type": record.get("סוג יחידה"),
                "unit_number": record.get("מספר יחידה"),
                "unit_title": record.get("כותרת יחידה במקור"),
                "edition": record.get("מהדורה"),
                "source_note": record.get("הערת מקור")
            },
            "point_frame_refs": ["SOURCE"],
            "point_address_status": "PENDING_APPROVED_SOURCE_COORDINATE_MAPPING",
            "graph_refs": ["ETZ_CHAIM_SOURCE_INDEX", unit_id],
            "relations": [],
            "truth_status": "UNKNOWN",
            "operational_state": "ABSTAIN",
            "limits": ["Index title/location only; primary text not extracted here.", "No definition, chapter mapping or Johnson expression inferred."]
        })
    for source in source_scan["repositories"]:
        graph.append({
            "node_id": "wiki:repo:" + source["full_name"],
            "node_type": "SOURCE_REPOSITORY_PAGE",
            "title": source["full_name"],
            "status": source["status"],
            "source_refs": ["johnson_neural_system/config/github_source_scan_2026-12-12.json"],
            "repository_commit": source.get("commit"),
            "tree_sha": source.get("tree"),
            "tree_count": source.get("tree_count"),
            "visibility": source.get("visibility"),
            "integration_candidate": source.get("integration"),
            "limits": [source.get("observed", "No additional content observation recorded."), "Repository is indexed, not copied or modified."]
        })
    output = {
        "schema_version": "johnson-neural-wikipedia-export/0.1.0",
        "publication_status": "NOT_PUBLISHED",
        "article_count": len(graph),
        "base_article_count": len(catalog["articles"]),
        "etz_source_index_count": len(etz_index["records"]),
        "etz_source_index_sha256": etz_index.get("source_sha256"),
        "github_live_scan_count": len(source_scan["repositories"]),
        "github_tree_scanned_count": sum(1 for s in source_scan["repositories"] if s.get("tree")),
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
            "Etz Chaim entries are source-index pages only; no source definitions are inferred.",
            "Repository membership and integration candidates preserve observed identity conflicts.",
            "SOURCE frame references do not assign geometric coordinates or semantic meaning.",
            "No candidate relation is promoted to SEMANTICS by generation.",
            "Source status and article status are preserved as declared.",
            "No Wix publication, FEK/REL mutation or repository write is performed."
        ]
    }
    out_dir = base / "output"
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "wiki_catalog.json").write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": "BUILT_NOT_PUBLISHED", "article_count": len(graph),
                      "etz_source_index_count": output["etz_source_index_count"],
                      "github_live_scan_count": output["github_live_scan_count"],
                      "repository_count": output["source_repository_count"],
                      "priority_repository_count": output["priority_github_repository_count"],
                      "priority_wix_site_count": output["priority_wix_site_count"],
                      "wix_surface_count": output["wix_surface_count"],
                      "output": str(out_dir / "wiki_catalog.json")}, ensure_ascii=False))

if __name__ == "__main__":
    main()

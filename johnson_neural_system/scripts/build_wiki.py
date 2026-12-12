#!/usr/bin/env python3
"""Build a source-led Johnson Neural Wikipedia export from reviewed catalog seeds."""
from __future__ import annotations
import argparse, gzip, json, importlib.util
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
    source_graph = json.loads((base / "output" / "source_network.json").read_text(encoding="utf-8"))
    concept_index = json.loads((base / "source_indexes" / "meduzot_concept_index_48.snapshot.json").read_text(encoding="utf-8"))
    weight_config = json.loads((base / "config" / "weight_blocks_14.json").read_text(encoding="utf-8"))
    chapter_registry = (base / "source_indexes" / "meduzot_14_chapter_registry.snapshot.md").read_text(encoding="utf-8")
    unit_registry = (base / "source_indexes" / "med_175_unit_registry_template.snapshot.csv").read_text(encoding="utf-8")
    logic_spec = importlib.util.spec_from_file_location("load_logic_175_registry", base / "scripts/load_logic_175_registry.py")
    logic_loader = importlib.util.module_from_spec(logic_spec)
    logic_spec.loader.exec_module(logic_loader)
    logic_payload, logic_records, logic_report = logic_loader.load_registry(root)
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
    # Import the 48 initial Meduzot term records as candidates, not verified definitions.
    for term in concept_index.get("nodes", []):
        graph.append({
            "node_id": "wiki:meduzot:" + term["slug"],
            "node_type": "MEDUZOT_TERM_CANDIDATE_PAGE",
            "title": term["term_he"],
            "status": "USER_SUMMARY_DERIVED_SOURCE_VALIDATION_REQUIRED",
            "source_refs": ["johnson_neural_system/source_indexes/meduzot_concept_index_48.snapshot.json",
                            "https://github.com/tribal-archery/-logicl-neural-order/blob/6e286c1639b158a7b7b135f0408a0b4d823f2a2e/" + term["path"]],
            "source_record_id": term["slug"],
            "point_frame_refs": ["SOURCE", "SEMANTIC"],
            "point_address_status": "PENDING_SOURCE_BOUNDARY_AND_COORDINATE_MAPPING",
            "graph_refs": ["MEDUZOT_CONCEPT_INDEX", term["slug"]],
            "relations": [],
            "truth_status": "INTERPRETATION",
            "operational_state": "ABSTAIN",
            "limits": ["Index membership is verified; node content states it awaits word-for-word validation against the primary source.",
                       "Candidate relations and semantic text must not be promoted without source review."]
        })
    # The 14 chapter IDs are reserved, but titles and boundaries are explicitly blank.
    import re, csv, io
    chapter_ids = re.findall(r"CH-\d{2}", chapter_registry)
    for chapter_id in sorted(set(chapter_ids)):
        graph.append({
            "node_id": "wiki:medusot:" + chapter_id,
            "node_type": "MEDUSOT_CHAPTER_PLACEHOLDER",
            "title": chapter_id,
            "status": "AWAITING_AUTHORITATIVE_CHAPTER_MAP",
            "source_refs": ["johnson_neural_system/source_indexes/meduzot_14_chapter_registry.snapshot.md"],
            "point_frame_refs": ["SOURCE"],
            "point_address_status": "PENDING",
            "graph_refs": [chapter_id],
            "relations": [],
            "truth_status": "UNKNOWN",
            "operational_state": "ABSTAIN",
            "limits": ["Source title, boundary and term assignment are blank in the source registry."]
        })
    unit_rows = list(csv.DictReader(io.StringIO(unit_registry)))
    for unit in unit_rows:
        unit_id = unit["unit_id"]
        graph.append({
            "node_id": "wiki:meduzot:" + unit_id,
            "node_type": "MEDUSA_UNIT_PLACEHOLDER",
            "title": unit_id,
            "status": "AWAITING_SOURCE_VERIFIED_TERM",
            "source_refs": ["johnson_neural_system/source_indexes/med_175_unit_registry_template.snapshot.csv"],
            "point_frame_refs": ["SOURCE"],
            "point_address_status": "PENDING",
            "graph_refs": [unit_id],
            "relations": [],
            "truth_status": "UNKNOWN",
            "operational_state": "ABSTAIN",
            "limits": ["Term name, chapter, principal medusa, source ID and locator are blank in source template."]
        })
    # Project the 175 individually ported logic terms and their 14 source gates.
    for gate_id, gate_count in logic_report["gate_record_counts"].items():
        gate_record = next(r for r in logic_records if r["gate_id"] == gate_id)
        gate_label = gate_record["gate_label"]
        gate_status = "SOURCE_GATE_EXTRACTED_REVIEW_PENDING"
        if gate_id in {"G07", "G14"}:
            gate_status = "SOURCE_GATE_COUNT_MISMATCH_REVIEW_REQUIRED"
        graph.append({
            "node_id":"wiki:gate:"+gate_id,"node_type":"LOGIC_GATE_ARTICLE","title":gate_id+" — "+gate_label,
            "status":gate_status,"source_refs":["johnson_neural_system/source_indexes/logic_175_mapping_v0.1.json.gz"],
            "source_record_count":gate_count,"point_frame_refs":["SOURCE","LOGICAL"],
            "point_address_status":"PENDING_APPROVED_SEMANTIC_COORDINATE_MAPPING",
            "graph_refs":["gate:"+gate_id],"relations":["logic-term-membership"],
            "truth_status":"SEMANTICS","operational_state":"ABSTAIN",
            "limits":["Gate-local ID numbering must be reconciled against the named source workbooks."]
        })
    for record in logic_records:
        graph.append({
            "node_id":"wiki:logic:"+record["global_id"],"node_type":"LOGIC_TERM_ARTICLE",
            "title":record["global_id"]+" — "+record["term"],
            "status":"SOURCE_MAPPING_EXTRACTED_PRIMARY_TEXT_VALIDATION_PENDING",
            "source_refs":["johnson_neural_system/source_indexes/logic_175_mapping_v0.1.json.gz"],
            "source_record_id":record["global_id"],"gate_id":record["gate_id"],
            "gate_local_id_candidate":record["gate_local_id_candidate"],
            "registry_unit_id_candidate":record["registry_unit_id_candidate"],
            "registry_crosswalk_status":record["registry_crosswalk_status"],
            "input_port":record["input_port"],"output_port":record["output_port"],
            "boundary":record["boundary"],"input_refs_candidate":record["input_refs_candidate"],
            "output_refs_candidate":record["output_refs_candidate"],"source_locator":record["source_locator"],
            "point_frame_refs":["SOURCE","LOGICAL"],
            "point_address_status":"PENDING_APPROVED_SEMANTIC_COORDINATE_MAPPING",
            "graph_refs":["logic:"+record["global_id"],"gate:"+record["gate_id"]],
            "relations":["candidate-input-port-references","candidate-output-port-references"],
            "truth_status":"SEMANTICS","operational_state":"ABSTAIN",
            "limits":["This row is extracted from the project mapping PDF, not independently verified against the named original books.","Input/output reference edges are candidates until port-by-port review.","MED-### crosswalk remains unapproved."]
        })
    # Project the 14 weight blocks and their declared VETO/weight/route contracts.
    for block in weight_config["blocks"]:
        graph.append({
            "node_id":"wiki:block:"+block["block_id"],"node_type":"WEIGHT_BLOCK_ARTICLE",
            "title":block["block_id"]+" — "+block["title_he"],
            "status":"CONFIGURATION_EXTRACTED_RUNTIME_REVIEW_PENDING",
            "source_refs":["johnson_neural_system/config/weight_blocks_14.json"],
            "gate_id":block["gate_id"],"term_range":block["term_range"],
            "trigger_term_ids":block["trigger_term_ids"],
            "execution_rule":block["execution_rule"],
            "weight_priority":block["weight_priority"],
            "hard_block_veto":block["hard_block_veto"],
            "next_route":block["next_route"],
            "point_frame_refs":["SOURCE","LOGICAL","EPISTEMIC"],
            "point_address_status":"PENDING_APPROVED_SEMANTIC_COORDINATE_MAPPING",
            "graph_refs":["block:"+block["block_id"],"gate:"+block["gate_id"]],
            "relations":["block-contains-terms","has-veto","has-weight-priority","next-route"],
            "truth_status":"SEMANTICS","operational_state":"ABSTAIN",
            "limits":["Project configuration is imported; runtime behavior is not implied.","Source workbook and primary text validation remain pending."]
        })
    graph.append({
        "node_id":"wiki:medusa-cell-engine","node_type":"ENGINE_ARTICLE","title":"Johnson Neural Medusa Cell Engine",
        "status":"PARTIAL_RUNTIME_WBLK01_TO06",
        "source_refs":["johnson_neural_system/engine/medusa_cell.py","johnson_neural_system/config/weight_blocks_14.json"],
        "point_frame_refs":["SOURCE","LOGICAL","EPISTEMIC"],
        "graph_refs":["MEDUSA_CELL_ENGINE","NEURAL_JOHNSON_GRAPH"],
        "relations":["weight-blocks-14","johnson-processor"],
        "truth_status":"SEMANTICS","operational_state":"ABSTAIN",
        "limits":["W-BLK-01 proposition assembly; W-BLK-02 quantity/quality classification; W-BLK-03 two-term/three-term classification; W-BLK-04 opposition checks; W-BLK-05 conversion limits; and W-BLK-06 middle-term elimination/conclusion assembly are executable slices.","W-BLK-07 through W-BLK-14 return ABSTAIN pending atomic rule implementation and tests.","PASS means structure was classified or assembled, not proposition truth."]
    })
    output = {
        "schema_version": "johnson-neural-wikipedia-export/0.1.0",
        "publication_status": "NOT_PUBLISHED",
        "article_count": len(graph),
        "base_article_count": len(catalog["articles"]),
        "etz_source_index_count": len(etz_index["records"]),
        "etz_source_index_sha256": etz_index.get("source_sha256"),
        "github_live_scan_count": len(source_scan["repositories"]),
        "source_graph_node_count": len(source_graph["nodes"]),
        "source_graph_edge_count": len(source_graph["edges"]),
        "source_graph_candidate_edge_count": sum(1 for e in source_graph["edges"] if e.get("candidate_only")),
        "meduzot_concept_candidate_count": len(concept_index.get("nodes", [])),
        "meduzot_chapter_placeholder_count": len(set(chapter_ids)),
        "medusa_unit_placeholder_count": len(unit_rows),
        "logic_175_term_count": len(logic_records),
        "logic_gate_count": len(logic_report["gate_record_counts"]),
        "logic_port_reference_candidate_count": logic_report["total_port_reference_candidates"],
        "logic_med_registry_crosswalk_candidate_count": len(logic_records),
        "logic_chapter_gate_crosswalk_candidate_count": len(logic_report["gate_record_counts"]),
        "weight_block_count": len(weight_config["blocks"]),
        "weight_block_route_count": sum(len(b["next_route"]) for b in weight_config["blocks"]),
        "medusa_cell_runtime_implemented_blocks": ["W-BLK-01","W-BLK-02","W-BLK-03","W-BLK-04","W-BLK-05","W-BLK-06"],
        "logic_source_integrity_findings": logic_report["source_integrity_findings"],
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
        "source_graph": source_graph,
        "generation_rules": [
            "This export is a derived index, not a canonical source.",
            "Etz Chaim entries are source-index pages only; no source definitions are inferred.",
            "Repository membership and integration candidates preserve observed identity conflicts.",
            "SOURCE frame references do not assign geometric coordinates or semantic meaning.",
            "No candidate relation is promoted to SEMANTICS by generation.",
            "The 48 Meduzot terms are provisional source-review candidates, not verified definitions.",
            "The 14 chapter and 175 unit records are placeholders; blank source assignments remain blank.",
            "175 logic terms are mapped from a project PDF; the named original workbooks were not available for direct verification.",
            "Gate-local count inconsistencies and MED/LOGIC crosswalks remain unresolved/candidate.",
            "All 14 weight blocks are declarative; only W-BLK-01 has a minimal executable rule.",
            "Unimplemented Medusa Cell blocks return ABSTAIN; they do not silently PASS.",
            "Source graph candidate edges remain INTERPRETATION/ABSTAIN.",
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
                      "source_graph_edge_count": output["source_graph_edge_count"],
                      "meduzot_concept_candidate_count": output["meduzot_concept_candidate_count"],
                      "meduzot_chapter_placeholder_count": output["meduzot_chapter_placeholder_count"],
                      "medusa_unit_placeholder_count": output["medusa_unit_placeholder_count"],
                      "logic_175_term_count": output["logic_175_term_count"],
                      "logic_gate_count": output["logic_gate_count"],
                      "logic_port_reference_candidate_count": output["logic_port_reference_candidate_count"],
                      "weight_block_count": output["weight_block_count"],
                      "weight_block_route_count": output["weight_block_route_count"],
                      "repository_count": output["source_repository_count"],
                      "priority_repository_count": output["priority_github_repository_count"],
                      "priority_wix_site_count": output["priority_wix_site_count"],
                      "wix_surface_count": output["wix_surface_count"],
                      "output": str(out_dir / "wiki_catalog.json")}, ensure_ascii=False))

if __name__ == "__main__":
    main()

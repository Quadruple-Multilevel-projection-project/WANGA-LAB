#!/usr/bin/env python3
"""Build the provenance-first heterogeneous source graph for Johnson Neural System."""
from __future__ import annotations
import argparse, csv, gzip, json, re, io, importlib.util
from pathlib import Path

def add_edge(edges, source, target, relation, truth="SEMANTICS", state="PASS", candidate=False, source_ref=None, purpose=""):
    edges.append({
        "edge_id": f"{relation}:{source}->{target}",
        "source_id": source,
        "target_id": target,
        "relation_type": relation,
        "direction": "DIRECTED",
        "purpose": purpose or relation,
        "scope": {},
        "provenance": {"source_refs": [source_ref] if source_ref else [], "creation_method": "deterministic_source_index_builder"},
        "truth_status": truth,
        "operational_state": state,
        "candidate_only": candidate
    })

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=".")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    base = root / "johnson_neural_system"
    scan = json.loads((base / "config/github_source_scan_2026-12-12.json").read_text(encoding="utf-8"))
    seed = json.loads((base / "graph/source_network_seed.json").read_text(encoding="utf-8"))
    etz = json.loads(gzip.decompress((base / "source_indexes/etz_chaim_index_v0.1.json.gz").read_bytes()).decode("utf-8"))
    concepts = json.loads((base / "source_indexes/meduzot_concept_index_48.snapshot.json").read_text(encoding="utf-8"))
    weight_config = json.loads((base / "config/weight_blocks_14.json").read_text(encoding="utf-8"))
    chapters_text = (base / "source_indexes/meduzot_14_chapter_registry.snapshot.md").read_text(encoding="utf-8")
    units_text = (base / "source_indexes/med_175_unit_registry_template.snapshot.csv").read_text(encoding="utf-8")
    loader_spec = importlib.util.spec_from_file_location("load_logic_175_registry", base / "scripts/load_logic_175_registry.py")
    loader = importlib.util.module_from_spec(loader_spec)
    loader_spec.loader.exec_module(loader)
    logic_payload, logic_records, logic_report = loader.load_registry(root)
    nodes = list(seed["nodes"])
    edges = list(seed["edges"])
    node_ids = {n["node_id"] for n in nodes}
    # Materialize every file endpoint referenced by the live source-containment edges.
    for edge in edges:
        for endpoint in (edge["source_id"], edge["target_id"]):
            if endpoint.startswith("file:") and endpoint not in node_ids:
                _, repository_name, file_path = endpoint.split(":", 2)
                nodes.append({"node_id":endpoint,"node_type":"SOURCE_FILE","repository":repository_name,
                              "path":file_path,"status":"FILE_PRESENCE_OBSERVED","source_frame":"SOURCE",
                              "point_address_status":"PENDING_APPROVED_SOURCE_COORDINATE_MAPPING"})
                node_ids.add(endpoint)
    edge_ids = {e["edge_id"] for e in edges}

    def add_node(node):
        if node["node_id"] in node_ids:
            raise ValueError("duplicate graph node: " + node["node_id"])
        node_ids.add(node["node_id"])
        nodes.append(node)

    # Source artifacts imported into this integration repository.
    artifacts = [
        ("file:local:etz-index", "Etz Chaim 306-row source index", "johnson_neural_system/source_indexes/etz_chaim_index_v0.1.json.gz"),
        ("file:local:meduzot-48-index", "Meduzot 48-term candidate index", "johnson_neural_system/source_indexes/meduzot_concept_index_48.snapshot.json"),
        ("file:local:meduzot-14-registry", "14 chapter placeholder registry", "johnson_neural_system/source_indexes/meduzot_14_chapter_registry.snapshot.md"),
        ("file:local:med-175-template", "175 unit placeholder template", "johnson_neural_system/source_indexes/med_175_unit_registry_template.snapshot.csv"),
        ("file:local:logic-175-map", "175 logical terms and ports extracted from project mapping PDF", "johnson_neural_system/source_indexes/logic_175_mapping_v0.1.json.gz")
    ]
    for node_id, title, path in artifacts:
        add_node({"node_id":node_id,"node_type":"IMPORTED_SOURCE_ARTIFACT","title":title,"path":path,"source_frame":"SOURCE","point_address_status":"PENDING_APPROVED_SOURCE_COORDINATE_MAPPING","truth_status":"SEMANTICS","operational_state":"PASS"})
    for record in etz["records"]:
        rid = record["מזהה רשומה"]
        add_node({
            "node_id":"source:etz:"+rid,"node_type":"SOURCE_INDEX_RECORD","title":record.get("כותרת יחידה במקור") or record.get("שם שער במקור") or rid,
            "record_id":rid,"source_record":record,"source_frame":"SOURCE","point_address_status":"PENDING_APPROVED_SOURCE_COORDINATE_MAPPING",
            "truth_status":"UNKNOWN","operational_state":"ABSTAIN","status":"SOURCE_INDEXED_DEFINITION_PENDING"
        })
        add_edge(edges,"source:etz:"+rid,"file:local:etz-index","INDEXED_IN",source_ref="johnson_neural_system/source_indexes/etz_chaim_index_v0.1.json.gz",purpose="Record appears in the imported source index; not a semantic relation.")
    for term in concepts.get("nodes",[]):
        nid="source:meduzot:"+term["slug"]
        add_node({"node_id":nid,"node_type":"TERM_CANDIDATE","title":term["term_he"],"slug":term["slug"],"source_path":term["path"],
                  "source_frame":"SOURCE","point_address_status":"PENDING_SOURCE_BOUNDARY_AND_COORDINATE_MAPPING",
                  "truth_status":"INTERPRETATION","operational_state":"ABSTAIN","status":"PRIMARY_SOURCE_VALIDATION_REQUIRED"})
        add_edge(edges,nid,"file:local:meduzot-48-index","LISTED_IN",source_ref="johnson_neural_system/source_indexes/meduzot_concept_index_48.snapshot.json",purpose="Exact membership in the imported 48-term index; semantic candidate remains unverified.")
    # Import the 175 source-mapped logic terms as individual nodes with independent ports.
    for gate_id, gate_count in logic_report["gate_record_counts"].items():
        gate_label = next(r["gate_label"] for r in logic_records if r["gate_id"] == gate_id)
        add_node({"node_id":"gate:"+gate_id,"node_type":"LOGIC_GATE","title":gate_id,
                  "gate_label":gate_label,"term_count":gate_count,"source_frame":"SOURCE",
                  "point_address_status":"PENDING_APPROVED_SEMANTIC_COORDINATE_MAPPING",
                  "truth_status":"SEMANTICS","operational_state":"ABSTAIN",
                  "limits":["Source narrative has unresolved local-ID count inconsistencies."]})
    for record in logic_records:
        nid = "logic:" + record["global_id"]
        add_node({"node_id":nid,"node_type":"LOGIC_TERM","title":record["term"],
                  "global_id":record["global_id"],"gate_id":record["gate_id"],"gate_label":record["gate_label"],
                  "gate_local_id_candidate":record["gate_local_id_candidate"],
                  "registry_unit_id_candidate":record["registry_unit_id_candidate"],
                  "registry_crosswalk_status":record["registry_crosswalk_status"],
                  "input_port":record["input_port"],"output_port":record["output_port"],
                  "boundary":record["boundary"],"input_refs_candidate":record["input_refs_candidate"],
                  "output_refs_candidate":record["output_refs_candidate"],"source_locator":record["source_locator"],
                  "source_frame":"SOURCE","point_address_status":"PENDING_APPROVED_SEMANTIC_COORDINATE_MAPPING",
                  "truth_status":"SEMANTICS","operational_state":"ABSTAIN",
                  "primary_text_status":record["primary_text_status"]})
        add_edge(edges,nid,"gate:"+record["gate_id"],"BELONGS_TO_GATE",
                 source_ref="johnson_neural_system/source_indexes/logic_175_mapping_v0.1.json.gz",
                 purpose="Gate assignment stated in the project mapping table; original workbook verification pending.")
        for ref in record["input_refs_candidate"]:
            add_edge(edges,"logic:"+ref,nid,"INPUT_PORT_REFERENCE",truth="INTERPRETATION",state="ABSTAIN",candidate=True,
                     source_ref="johnson_neural_system/source_indexes/logic_175_mapping_v0.1.json.gz",
                     purpose="Candidate incoming port reference parsed from source table; relation semantics require review.")
        for ref in record["output_refs_candidate"]:
            add_edge(edges,nid,"logic:"+ref,"OUTPUT_PORT_REFERENCE",truth="INTERPRETATION",state="ABSTAIN",candidate=True,
                     source_ref="johnson_neural_system/source_indexes/logic_175_mapping_v0.1.json.gz",
                     purpose="Candidate outgoing port reference parsed from source table; relation semantics require review.")
        add_edge(edges,"source:meduzot:"+record["registry_unit_id_candidate"],nid,"MED_REGISTRY_CROSSWALK_CANDIDATE",
                 truth="INTERPRETATION",state="ABSTAIN",candidate=True,
                 source_ref="johnson_neural_system/source_indexes/med_175_unit_registry_template.snapshot.csv",
                 purpose="Provisional ordinal alignment between MED-### and LOGIC-###; not approved.")
    chapter_ids=sorted(set(re.findall(r"CH-\d{2}",chapters_text)))
    for cid in chapter_ids:
        nid="source:meduzot:"+cid
        add_node({"node_id":nid,"node_type":"CHAPTER_PLACEHOLDER","title":cid,"source_frame":"SOURCE","point_address_status":"PENDING",
                  "truth_status":"UNKNOWN","operational_state":"ABSTAIN","status":"AWAITING_AUTHORITATIVE_CHAPTER_MAP"})
        add_edge(edges,nid,"file:local:meduzot-14-registry","RESERVED_IN",source_ref="johnson_neural_system/source_indexes/meduzot_14_chapter_registry.snapshot.md",purpose="Reserved chapter ID only; no title or boundary assigned.")
    for index, gate_id in enumerate(sorted(logic_report["gate_record_counts"]), 1):
        chapter_id = f"CH-{index:02d}"
        add_edge(edges,"source:meduzot:"+chapter_id,"gate:"+gate_id,"CHAPTER_GATE_CROSSWALK_CANDIDATE",
                 truth="INTERPRETATION",state="ABSTAIN",candidate=True,
                 source_ref="johnson_neural_system/source_indexes/meduzot_14_chapter_registry.snapshot.md",
                 purpose="Provisional ordinal alignment between chapter placeholder and gate; not approved.")
    # Integrate the 14 declarative weight blocks, their VETO/weight rules and routes.
    add_node({"node_id":"system:SYSTEM_VERIFIED_OUTPUT","node_type":"SYSTEM_OUTPUT","title":"SYSTEM_VERIFIED_OUTPUT",
              "status":"OUTPUT_GATE_DECLARED_RUNTIME_NOT_IMPLEMENTED","source_frame":"SOURCE",
              "truth_status":"UNKNOWN","operational_state":"ABSTAIN"})
    route_edge_count = 0
    for block in weight_config["blocks"]:
        bid = block["block_id"]
        block_node = "block:" + bid
        veto_node = "veto:" + block["hard_block_veto"]["code"]
        weight_node = "weight:" + bid
        add_node({"node_id":block_node,"node_type":"WEIGHT_BLOCK","title":bid+" — "+block["title_he"],
                  "gate_id":block["gate_id"],"term_range":block["term_range"],
                  "execution_rule":block["execution_rule"],"weight_priority":block["weight_priority"],
                  "veto_code":block["hard_block_veto"]["code"],"next_route":block["next_route"],
                  "source_locator":block["source_locator"],"source_frame":"SOURCE",
                  "truth_status":"SEMANTICS","operational_state":"ABSTAIN",
                  "status":"PROJECT_CONFIGURATION_EXTRACTED_EXECUTION_REVIEW_PENDING"})
        add_node({"node_id":veto_node,"node_type":"HARD_VETO_RULE","title":block["hard_block_veto"]["code"],
                  "conditions":block["hard_block_veto"]["conditions"],"action":block["hard_block_veto"]["action"],
                  "source_locator":block["source_locator"],"truth_status":"SEMANTICS","operational_state":"ABSTAIN"})
        add_node({"node_id":weight_node,"node_type":"WEIGHT_PRIORITY_RULE","title":bid+" WEIGHT_PRIORITY",
                  "rule":block["weight_priority"],"source_locator":block["source_locator"],
                  "truth_status":"SEMANTICS","operational_state":"ABSTAIN"})
        add_edge(edges,block_node,"gate:"+block["gate_id"],"GOVERNS_GATE",
                 source_ref="johnson_neural_system/config/weight_blocks_14.json",
                 purpose="Explicit block-to-gate mapping in project configuration.")
        add_edge(edges,block_node,veto_node,"HAS_HARD_VETO",
                 source_ref="johnson_neural_system/config/weight_blocks_14.json",
                 purpose="Block declares this hard-veto rule.")
        add_edge(edges,block_node,weight_node,"HAS_WEIGHT_PRIORITY",
                 source_ref="johnson_neural_system/config/weight_blocks_14.json",
                 purpose="Block declares this priority rule.")
        for term_id in block["trigger_term_ids"]:
            add_edge(edges,block_node,"logic:"+term_id.replace("LOGIC-",""),"BLOCK_CONTAINS_TERM",
                     source_ref="johnson_neural_system/config/weight_blocks_14.json",
                     purpose="Term lies within the source-declared trigger range for this block.")
        for target in block["next_route"]:
            target_id = "system:SYSTEM_VERIFIED_OUTPUT" if target=="SYSTEM_VERIFIED_OUTPUT" else "block:"+target
            add_edge(edges,block_node,target_id,"NEXT_ROUTE",
                     source_ref="johnson_neural_system/config/weight_blocks_14.json",
                     purpose="Next-route declaration from the source project configuration.")
            route_edge_count += 1
    units=list(csv.DictReader(io.StringIO(units_text)))
    for unit in units:
        uid=unit["unit_id"]
        nid="source:meduzot:"+uid
        add_node({"node_id":nid,"node_type":"TERM_UNIT_PLACEHOLDER","title":uid,"source_frame":"SOURCE","point_address_status":"PENDING",
                  "truth_status":"UNKNOWN","operational_state":"ABSTAIN","status":"AWAITING_SOURCE_VERIFIED_TERM"})
        add_edge(edges,nid,"file:local:med-175-template","RESERVED_IN",source_ref="johnson_neural_system/source_indexes/med_175_unit_registry_template.snapshot.csv",purpose="Reserved unit ID only; term and source fields remain blank.")
    if len(etz["records"]) != 306 or len(concepts.get("nodes",[])) != 48 or len(chapter_ids) != 14 or len(units) != 175 or len(logic_records) != 175 or len(weight_config.get("blocks",[])) != 14:
        raise ValueError("Source registry counts do not match expected source snapshot.")
    if len(node_ids) != len(nodes) or len({e["edge_id"] for e in edges}) != len(edges):
        raise ValueError("Graph IDs are not unique.")
    output={
        "schema_version":"johnson-neural-source-graph/0.2.0",
        "status":"BUILT_SOURCE_BOUNDED_NOT_TRAINED",
        "node_count":len(nodes),"edge_count":len(edges),
        "verified_structural_edge_count":sum(1 for e in edges if not e.get("candidate_only")),
        "candidate_integration_edge_count":sum(1 for e in edges if e.get("candidate_only")),
        "counts":{"repositories":len(scan["repositories"]),"etz_source_records":len(etz["records"]),"meduzot_term_candidates":len(concepts.get("nodes",[])),"chapter_placeholders":len(chapter_ids),"unit_placeholders":len(units),"logic_terms":len(logic_records),"logic_gates":len(logic_report["gate_record_counts"]),"logic_port_reference_candidates":logic_report["total_port_reference_candidates"],"med_registry_crosswalk_candidates":len(logic_records),"chapter_gate_crosswalk_candidates":len(logic_report["gate_record_counts"]),"weight_blocks":len(weight_config["blocks"]),"veto_rules":len(weight_config["blocks"]),"weight_priority_rules":len(weight_config["blocks"]),"block_route_edges":route_edge_count},
        "nodes":nodes,"edges":edges,
        "invariants":["Source-index membership is not semantic meaning.","Term candidates remain INTERPRETATION/ABSTAIN until primary-source review.","Chapter and 175-unit placeholders retain blank fields.","No coordinates are invented; SOURCE-frame addresses remain pending.","Candidate integration edges are not runtime connections.","LOGIC-### to MED-### and CH-## to G## mappings remain candidate crosswalks.","Gate-local numbering inconsistencies are preserved and not normalized.","Weight-block rules are imported configuration; runtime behavior remains ABSTAIN unless implemented and tested."]
    }
    out=base/"output";out.mkdir(parents=True,exist_ok=True)
    target=out/"source_network.json"
    target.write_text(json.dumps(output,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({k:output[k] for k in ["status","node_count","edge_count","verified_structural_edge_count","candidate_integration_edge_count","counts"]}|{"output":str(target)},ensure_ascii=False,indent=2))

if __name__=="__main__":
    main()

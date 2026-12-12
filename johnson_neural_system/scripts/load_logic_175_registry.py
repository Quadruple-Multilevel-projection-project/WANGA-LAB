#!/usr/bin/env python3
"""Load and validate the 175-term project mapping PDF extraction."""
from __future__ import annotations
import argparse, gzip, json, re
from collections import Counter
from pathlib import Path

GATE_ORDER = ["א'", "ב'", "ג'", "ד'", "ה'", "ו'", "ז'", "ח'", "ט'", "י'", "י\"א", "י\"ב", "י\"ג", "י\"ד"]
GATE_IDS = {label: f"G{i:02d}" for i, label in enumerate(GATE_ORDER, 1)}

def load_registry(root: Path):
    path = root / "johnson_neural_system/source_indexes/logic_175_mapping_v0.1.json.gz"
    payload = json.loads(gzip.decompress(path.read_bytes()).decode("utf-8"))
    if payload.get("schema") != "logic-175-source-map-array-v0.1":
        raise ValueError("Unexpected logic-175 source-map schema")
    local = Counter()
    records = []
    seen = set()
    for row in payload.get("rows", []):
        if len(row) != 7:
            raise ValueError("Each source row must have seven columns")
        global_id, gate_label, term, input_port, output_port, boundary, page = row
        if global_id in seen:
            raise ValueError(f"Duplicate global term ID: {global_id}")
        seen.add(global_id)
        if gate_label not in GATE_IDS or not term:
            raise ValueError(f"Missing/unknown gate or term name for global ID {global_id}")
        gate_id = GATE_IDS[gate_label]
        local[gate_label] += 1
        records.append({
            "global_id": f"{global_id:03d}",
            "term_id": f"LOGIC-{global_id:03d}",
            "gate_id": gate_id,
            "gate_label": gate_label,
            "gate_local_index_derived": local[gate_label],
            "gate_local_id_candidate": f"{gate_id}-T{local[gate_label]:03d}",
            "gate_local_id_status": "DERIVED_FROM_TABLE_ORDER_NOT_SOURCE_CONFIRMED",
            "registry_unit_id_candidate": f"MED-{global_id:03d}",
            "registry_crosswalk_status": "UNCONFIRMED_ALIGNMENT_TO_175_UNIT_TEMPLATE",
            "term": term,
            "input_port": input_port,
            "output_port": output_port,
            "boundary": boundary,
            "input_refs_candidate": sorted(set(re.findall(r"(?<!\\d)(\\d{3})(?!\\d)", input_port))),
            "output_refs_candidate": sorted(set(re.findall(r"(?<!\\d)(\\d{3})(?!\\d)", output_port))),
            "source_locator": {"file": payload["source_file"], "sha256": payload["source_sha256"], "page": page},
            "truth_status": "SEMANTICS",
            "operational_state": "ABSTAIN",
            "primary_text_status": "NOT_INDEPENDENTLY_VERIFIED_AGAINST_ORIGINAL_BOOKS"
        })
    if len(records) != 175 or seen != set(range(1, 176)):
        raise ValueError("Global source IDs must cover exactly 001–175")
    counts = {GATE_IDS[g]: local[g] for g in GATE_ORDER}
    input_ref_count = sum(len(r["input_refs_candidate"]) for r in records)
    output_ref_count = sum(len(r["output_refs_candidate"]) for r in records)
    report = {
        "record_count": len(records),
        "gate_count": len(GATE_ORDER),
        "gate_record_counts": counts,
        "input_port_reference_candidates": input_ref_count,
        "output_port_reference_candidates": output_ref_count,
        "total_port_reference_candidates": input_ref_count + output_ref_count,
        "source_sha256": payload["source_sha256"],
        "source_integrity_findings": [
            {"id":"G07_LOCAL_COUNT_MISMATCH","source_claim":"G07-T001..G07-T011","table_rows":"global IDs 052..063 = 12 rows","status":"UNRESOLVED_SOURCE_INCONSISTENCY"},
            {"id":"G14_LOCAL_COUNT_MISMATCH","source_claim":"G14-T001..G14-T027","table_rows":"global IDs 150..175 = 26 rows","status":"UNRESOLVED_SOURCE_INCONSISTENCY"},
            {"id":"WORKBOOK_AVAILABILITY","source_claim":"four XLSX workbooks are cited in the PDF","observed":"the four workbooks were not found in the current Library or scanned GitHub repository trees","status":"PRIMARY_WORKBOOKS_NOT_AVAILABLE_FOR_DIRECT_VERIFICATION"}
        ]
    }
    return payload, records, report

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=".")
    args = parser.parse_args()
    payload, records, report = load_registry(Path(args.root).resolve())
    print(json.dumps(report, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Validate the immutable, compressed Etz Chaim source-index import."""
from __future__ import annotations
import argparse, gzip, hashlib, json
from pathlib import Path

def load_index(root: Path):
    path = root / "johnson_neural_system/source_indexes/etz_chaim_index_v0.1.json.gz"
    payload = json.loads(gzip.decompress(path.read_bytes()).decode("utf-8"))
    records = payload.get("records", [])
    ids = [r.get("מזהה רשומה") for r in records]
    if payload.get("record_count") != len(records):
        raise ValueError("record_count does not match decompressed records")
    if len(ids) != len(set(ids)) or any(not x for x in ids):
        raise ValueError("record IDs must be non-empty and unique")
    definition_count = sum(bool(r.get("הגדרה מילולית מאומתת")) for r in records)
    johnson_count = sum(bool(r.get("Johnson Expression")) for r in records)
    return payload, {
        "record_count": len(records),
        "unique_ids": len(set(ids)),
        "definitions_present": definition_count,
        "johnson_expressions_present": johnson_count,
        "source_sha256_recorded": payload.get("source_sha256"),
        "status": payload.get("extraction_status")
    }

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--root", default=".")
    args = p.parse_args()
    payload, report = load_index(Path(args.root).resolve())
    print(json.dumps(report, ensure_ascii=False, indent=2))
    if report["record_count"] != 306:
        raise SystemExit("Unexpected source-index size; review before proceeding.")
    if report["definitions_present"] or report["johnson_expressions_present"]:
        print("NOTE: Some definition/Johnson fields are populated; each requires source-level review.")

if __name__ == "__main__":
    main()

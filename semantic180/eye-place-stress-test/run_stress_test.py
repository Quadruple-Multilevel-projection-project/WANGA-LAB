#!/usr/bin/env python3
"""Deterministic source-boundary checks; not a live multi-model integration."""
from __future__ import annotations
import json
from pathlib import Path

FIXTURE = Path(__file__).with_name("case_place.json")

def main() -> int:
    case = json.loads(FIXTURE.read_text(encoding="utf-8"))
    claims = {item["claim_id"]: item for item in case["source_claims"]}
    place = claims["MAKOM-T12-010"]
    part3 = claims["MAKOM-PART3-RELATION"]
    models = case["composite_persona"]["models"]
    coords = case["eye_model"]["node_contract"]["proposed_coordinates"]
    checks = [
        ("T12-010 source phrase preserved", place["exact_source_phrase"] == "נמצאים במקום אחד" and place["state"] == "SEMANTICS"),
        ("No full essence-of-place overclaim", "does not provide a complete definition" in place["boundary"]),
        ("Part 3 analogy remains relational", part3["exact_source_phrase"] == "The analogy is relational only."),
        ("Four models form one composite identity", len(models) == 4 and case["composite_persona"]["identity"] == "ONE_COMPOSITE_DIGITAL_PERSONA"),
        ("Per-node model bindings remain unknown", all(m["node_bindings"] == "NOT_YET_VERIFIED" for m in models)),
        ("X/Y/Z remain unmeasured", all(coords[k] is None for k in ("x", "y", "z")) and coords["status"] == "UNKNOWN_NOT_MEASURED"),
        ("Observer passes are provisional workflow labels", len(case["observer_passes"]) == 8),
    ]
    result = {"case_id": case["case_id"], "fixture_status": case["status"],
              "checks_passed": sum(ok for _, ok in checks),
              "checks_failed": sum(not ok for _, ok in checks),
              "checks": [{"name": name, "status": "PASS" if ok else "FAIL"} for name, ok in checks],
              "live_multi_model_integration": "NOT_RUN"}
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 1 if any(not ok for _, ok in checks) else 0

if __name__ == "__main__":
    raise SystemExit(main())

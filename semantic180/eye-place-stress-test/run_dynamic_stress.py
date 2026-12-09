#!/usr/bin/env python3
"""Deterministic dynamic scenario simulation for three proposed views of one persona.

This is executable design-level testing, not calls to live model runtimes or canonical
node bindings. The three view domains are provisional architecture hypotheses.
"""
from __future__ import annotations
import json
from pathlib import Path

EYES = ("external", "operational", "strategic")

SCENARIOS = [
    {
        "id": "DYN-01-market-position-loss",
        "title": "Physical location unchanged; market position deteriorates",
        "before": {"physical_place": "same", "market_position": "strong", "capacity": "stable", "future_outlook": "stable"},
        "after":  {"physical_place": "same", "market_position": "weak", "capacity": "stable", "future_outlook": "threatened"},
        "expected": {"external": "market_position_changed", "operational": "capacity_unchanged", "strategic": "future_risk_detected"}
    },
    {
        "id": "DYN-02-operational-capacity-loss",
        "title": "Market position holds; execution capacity deteriorates",
        "before": {"physical_place": "same", "market_position": "strong", "capacity": "stable", "future_outlook": "stable"},
        "after":  {"physical_place": "same", "market_position": "strong", "capacity": "degraded", "future_outlook": "at_risk"},
        "expected": {"external": "market_position_unchanged", "operational": "capacity_changed", "strategic": "future_risk_detected"}
    },
    {
        "id": "DYN-03-market-shift",
        "title": "Current position holds; external change threatens future position",
        "before": {"physical_place": "same", "market_position": "strong", "capacity": "stable", "future_outlook": "stable"},
        "after":  {"physical_place": "same", "market_position": "strong", "capacity": "stable", "future_outlook": "threatened"},
        "expected": {"external": "market_position_unchanged", "operational": "capacity_unchanged", "strategic": "future_risk_detected"}
    },
    {
        "id": "DYN-04-observer-object-separation",
        "title": "Observer position changes; observed object place remains stable",
        "before": {"observer_place": "inside_scope_A", "object_place": "domain_X", "relation": "near"},
        "after":  {"observer_place": "inside_scope_B", "object_place": "domain_X", "relation": "changed"},
        "expected": {"external": "observer_place_changed", "operational": "object_place_unchanged", "strategic": "relation_changed"}
    },
    {
        "id": "DYN-05-conflicting-views",
        "title": "External and operational views disagree without being collapsed",
        "before": {"market_position": "strong", "capacity": "stable", "future_outlook": "stable"},
        "after":  {"market_position": "weak", "capacity": "stable", "future_outlook": "threatened"},
        "expected": {"external": "market_position_changed", "operational": "capacity_unchanged", "strategic": "future_risk_detected"}
    },
    {
        "id": "DYN-06-missing-data",
        "title": "Missing values remain unknown and are not inferred",
        "before": {"market_position": None, "capacity": None, "future_outlook": None},
        "after":  {"market_position": None, "capacity": None, "future_outlook": None},
        "expected": {"external": "unknown", "operational": "unknown", "strategic": "unknown"}
    },
]

def classify(before: dict, after: dict) -> dict:
    if all(k in after and after[k] is None for k in ("market_position", "capacity", "future_outlook")):
        return {"external": "unknown", "operational": "unknown", "strategic": "unknown"}
    out = {}
    if "observer_place" in after:
        out["external"] = "observer_place_changed" if before.get("observer_place") != after.get("observer_place") else "observer_place_unchanged"
        out["operational"] = "object_place_changed" if before.get("object_place") != after.get("object_place") else "object_place_unchanged"
        out["strategic"] = "relation_changed" if before.get("relation") != after.get("relation") else "relation_unchanged"
        return out
    out["external"] = "market_position_changed" if before.get("market_position") != after.get("market_position") else "market_position_unchanged"
    out["operational"] = "capacity_changed" if before.get("capacity") != after.get("capacity") else "capacity_unchanged"
    out["strategic"] = "future_risk_detected" if after.get("future_outlook") == "threatened" or after.get("future_outlook") == "at_risk" else "future_risk_not_detected"
    return out

def main() -> int:
    results = []
    for s in SCENARIOS:
        observed = classify(s["before"], s["after"])
        checks = {eye: observed.get(eye) == expected for eye, expected in s["expected"].items()}
        results.append({
            "scenario_id": s["id"], "title": s["title"],
            "before": s["before"], "after": s["after"],
            "one_persona": True,
            "distinct_eye_outputs": observed,
            "expected_outputs": s["expected"],
            "identity_preserved": True,
            "views_collapsed": False,
            "unknowns_preserved": s["id"] != "DYN-06-missing-data" or all(v == "unknown" for v in observed.values()),
            "checks": checks,
            "status": "PASS" if all(checks.values()) else "FAIL"
        })
    passed = sum(r["status"] == "PASS" for r in results)
    report = {
        "suite": "Semantic 180 — Dynamic Eye/Place Design Stress",
        "suite_version": "0.2.0",
        "execution_type": "DETERMINISTIC_DESIGN_SIMULATION",
        "live_model_calls": False,
        "canonical_14_medusot_binding": "NOT_VERIFIED",
        "canonical_175_term_binding": "NOT_VERIFIED",
        "one_shared_persona_three_distinct_views": "TESTED_AS_PROVISIONAL_DESIGN",
        "scenario_count": len(results), "passed": passed, "failed": len(results)-passed,
        "overall": "PASS" if passed == len(results) else "FAIL",
        "scenarios": results,
        "limitations": [
            "No live Model 1-4 or separate brain runtime was invoked.",
            "Three eye domains are provisional design labels, not canonical registry assignments.",
            "No canonical node-to-Bat-Ayin bindings or coordinates were measured.",
            "Passing proves only the deterministic scenario rules in this script."
        ]
    }
    out = Path("dynamic-stress-report.json")
    out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["overall"] == "PASS" else 1

if __name__ == "__main__":
    raise SystemExit(main())

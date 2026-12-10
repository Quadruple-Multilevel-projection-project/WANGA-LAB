#!/usr/bin/env python3
"""Structural validator for the Semantic 180 core contract (stdlib only)."""
from __future__ import annotations
import json
import sys
from pathlib import Path

REQUIRED_TOP_LEVEL = {
    "contract_id", "version", "status", "source_lineage", "epistemic_axes",
    "record_types", "authority_registry", "semantic_pipeline",
    "execution_gates", "sensitive_action_policy", "corpus_registry",
    "unresolved_register", "invariants", "validation_requirements",
}

def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)

def validate(path: Path) -> list[str]:
    data = json.loads(path.read_text(encoding="utf-8"))
    require(REQUIRED_TOP_LEVEL <= data.keys(),
            f"missing top-level keys: {sorted(REQUIRED_TOP_LEVEL - data.keys())}")

    axes = data["epistemic_axes"]
    require(set(axes["semantic_status"]) == {"SEMANTICS", "INTERPRETATION", "FALSEHOOD"},
            "semantic-status axis was changed")
    require(set(axes["operational_state"]) == {"PASS", "ABSTAIN", "LOCK", "FAIL"},
            "operational-state axis was changed")
    require(not (set(axes["semantic_status"]) & set(axes["operational_state"])),
            "semantic and operational axes overlap")

    for name, spec in data["record_types"].items():
        require(spec.get("required"), f"{name}: required fields missing")
        if "status" in spec:
            require(len(spec["status"]) == len(set(spec["status"])),
                    f"{name}: duplicate status values")

    authorities = data["authority_registry"]
    authority_ids = [item["authority_id"] for item in authorities]
    require(len(authority_ids) == len(set(authority_ids)), "duplicate authority_id")
    for item in authorities:
        require(item.get("jurisdiction"), f"{item['authority_id']}: jurisdiction missing")
        require(item.get("prohibited_actions"), f"{item['authority_id']}: prohibited actions missing")

    corpus = data["corpus_registry"]
    ranges = sorted(corpus["gate_ranges"], key=lambda item: item["first_term"])
    require(len(ranges) == 14, "expected 14 gate ranges")
    cursor = 1
    for gate in ranges:
        require(gate["first_term"] == cursor,
                f"gap/overlap before gate {gate['gate_id']}: expected {cursor}")
        require(gate["last_term"] >= gate["first_term"],
                f"invalid range for {gate['gate_id']}")
        cursor = gate["last_term"] + 1
    require(cursor - 1 == corpus["term_count"] == 175,
            "gate ranges do not cover exactly 175 term IDs")

    require(corpus["term_receptor_equivalence"] == "UNRESOLVED",
            "term/receptor equivalence must remain unresolved until sourced")
    require(corpus["chapter_gate_equivalence"] == "UNRESOLVED",
            "chapter/gate equivalence must remain unresolved until sourced")
    require(data["execution_gates"]["weights_status"] == "NOT_CREATED",
            "weights must not be invented")

    sensitive = data["sensitive_action_policy"]
    require(sensitive["default_without_approval"] == "LOCK",
            "sensitive actions must lock without human approval")
    require("EXPLICIT_HUMAN_APPROVAL" in sensitive["required"],
            "human approval requirement missing")

    unresolved_ids = [item["id"] for item in data["unresolved_register"]]
    require(len(unresolved_ids) == len(set(unresolved_ids)), "duplicate unresolved gap ID")
    require(any(item["authority_id"] == "AUTH-OR" for item in authorities),
            "independent oversight authority missing")
    require(any(item["authority_id"] == "AUTH-PRIME" for item in authorities),
            "Prime authority missing")

    return [
        f"PASS: {len(data['record_types'])} typed record families",
        f"PASS: {len(authorities)} authority records",
        f"PASS: {len(ranges)} contiguous gate ranges cover {corpus['term_count']} terms",
        f"PASS: {len(unresolved_ids)} unresolved gaps preserved",
        "PASS: truth/operation axes, human approval, source-boundary safeguards",
    ]

if __name__ == "__main__":
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("semantic180_core_contract.v1.json")
    try:
        for line in validate(target):
            print(line)
    except Exception as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        raise SystemExit(1)

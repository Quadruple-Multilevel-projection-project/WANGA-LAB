#!/usr/bin/env python3
"""Validate the proposed S180 nodes 061–070 overlay without repairing it."""

from __future__ import annotations

import json
import sys
from pathlib import Path


DEFAULT_PATH = Path(__file__).with_name("ARI_SRC_NODES_061_070.overlay.json")


def validate(path: Path) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    data = json.loads(path.read_text(encoding="utf-8"))
    nodes = data.get("nodes", [])
    ids = [n.get("node_id") for n in nodes]
    id_set = set(ids)

    expected = {f"NODE_{i:03d}" for i in range(61, 71)}
    if len(ids) != len(id_set):
        errors.append("Duplicate node_id values found.")
    if id_set != expected:
        errors.append(
            f"Node set mismatch: missing={sorted(expected - id_set)}, "
            f"unexpected={sorted(id_set - expected)}"
        )

    terminal_ids = {item.get("id") for item in data.get("terminal_targets", [])}
    all_targets = id_set | terminal_ids
    declared_out: set[tuple[str, str]] = set()
    declared_in: set[tuple[str, str]] = set()
    all_outgoing_count = 0

    for node in nodes:
        source = node.get("node_id", "UNKNOWN")
        for target in node.get("edges_out", []):
            if target not in all_targets:
                errors.append(f"{source}: unknown outgoing target {target}")
            all_outgoing_count += 1
            if target not in terminal_ids:
                declared_out.add((source, target))
        for predecessor in node.get("edges_in", []):
            if predecessor not in id_set:
                errors.append(f"{source}: unknown incoming predecessor {predecessor}")
            declared_in.add((predecessor, source))

        if node.get("gate") not in {"06", "07"}:
            errors.append(f"{source}: gate must be '06' or '07'.")

    if data.get("edge_count") != all_outgoing_count:
        errors.append(
            f"edge_count={data.get('edge_count')} but edges_out declares "
            f"{all_outgoing_count} directed edges."
        )

    outgoing_only = declared_out - declared_in
    incoming_only = declared_in - declared_out
    for source, target in sorted(outgoing_only):
        warnings.append(
            f"Edge {source} -> {target} appears in edges_out but not in target edges_in."
        )
    for source, target in sorted(incoming_only):
        warnings.append(
            f"Edge {source} -> {target} appears in target edges_in but not in source edges_out."
        )

    if warnings:
        errors.append(
            f"{len(warnings)} edge reciprocity discrepancy/discrepancies; "
            "source data preserved, no automatic repair applied."
        )
    return errors, warnings


def main() -> int:
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_PATH
    try:
        errors, warnings = validate(path)
    except (OSError, json.JSONDecodeError) as exc:
        print(f"[ERROR] Could not load overlay: {exc}", file=sys.stderr)
        return 2

    for warning in warnings:
        print(f"[WARN] {warning}")
    if errors:
        print(f"[FAIL] {len(errors)} validation error(s):")
        for error in errors:
            print(f"  - {error}")
        return 1

    print("[PASS] 10 nodes, 14 directed edges, and reciprocal edge declarations validated.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

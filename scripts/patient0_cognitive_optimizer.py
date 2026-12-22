#!/usr/bin/env python3
"""Patient 0: bounded, evidence-preserving cognitive optimization evaluator.

This first version observes and proposes. It never edits source code, changes
axioms, trains models, changes permissions, deploys, or merges pull requests.
Missing measurements remain UNKNOWN; domains are never collapsed into one score.
"""
from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


def load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def validate_observation(row: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    required = ("observation_id", "domain", "metric", "value", "unit",
                "task_set_id", "resource_budget", "source_ref", "evidence_status")
    for key in required:
        if key not in row:
            errors.append(f"missing:{key}")
    if row.get("domain") not in {
        "self_preservation", "cognitive_optimization", "intelligence_optimization"
    }:
        errors.append("invalid:domain")
    if not isinstance(row.get("value"), (int, float)) or isinstance(row.get("value"), bool):
        errors.append("invalid:value")
    if not row.get("source_ref"):
        errors.append("missing:source_ref")
    if row.get("evidence_status") not in {
        "IMPLEMENTATION_OBSERVED", "MEASURED", "SOURCE_ESTABLISHED"
    }:
        errors.append("unqualified:evidence_status")
    return errors


def evaluate(config: dict[str, Any], dataset: dict[str, Any]) -> dict[str, Any]:
    definitions = config["optimization_domains"]
    observations = dataset.get("observations", [])
    grouped: dict[str, list[dict[str, Any]]] = {k: [] for k in definitions}
    invalid: list[dict[str, Any]] = []

    for row in observations:
        errors = validate_observation(row)
        if errors:
            invalid.append({"observation_id": row.get("observation_id", "UNKNOWN"), "errors": errors})
            continue
        domain = row["domain"]
        metric_def = definitions[domain].get("metrics", {})
        if row["metric"] not in metric_def:
            invalid.append({"observation_id": row["observation_id"], "errors": ["metric_not_in_policy"]})
            continue
        if row["unit"] != metric_def[row["metric"]]["unit"]:
            invalid.append({"observation_id": row["observation_id"], "errors": ["unit_mismatch"]})
            continue
        grouped[domain].append(row)

    domain_reports: dict[str, Any] = {}
    for domain, spec in definitions.items():
        known_metrics = spec.get("metrics", {})
        present = {row["metric"] for row in grouped[domain]}
        missing = sorted(set(known_metrics) - present)
        domain_reports[domain] = {
            "purpose": spec["purpose"],
            "status": "MEASURED_PARTIAL" if present else "UNKNOWN",
            "observations": grouped[domain],
            "metrics_without_observations": missing,
            "interpretation": (
                "Partial evidence only; no overall capability claim."
                if present else "UNKNOWN: no qualified observations supplied."
            )
        }

    return {
        "schema_version": "0.1.0",
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "system": config["system"],
        "mode": config["governance"]["default_mode"],
        "domains": domain_reports,
        "invalid_observations": invalid,
        "decision": "NO_AUTOMATIC_CHANGE",
        "governance": {
            "auto_apply": False,
            "auto_merge": False,
            "human_approval_required": True,
            "unknown_policy": "PRESERVE_UNKNOWN_AND_ABSTAIN"
        }
    }


def markdown_report(report: dict[str, Any]) -> str:
    lines = [
        "# Patient 0 — Cognitive Optimization Cycle",
        "",
        f"- Generated (UTC): {report['generated_at_utc']}",
        f"- Mode: {report['mode']}",
        f"- Decision: **{report['decision']}**",
        "",
        "## Independent optimization domains",
        ""
    ]
    for name, data in report["domains"].items():
        lines += [
            f"### {name}",
            f"- Status: {data['status']}",
            f"- Interpretation: {data['interpretation']}",
            f"- Metrics without observations: {', '.join(data['metrics_without_observations']) or 'none'}",
            f"- Qualified observations: {len(data['observations'])}",
            ""
        ]
    lines += [
        "## Governance",
        "- No code, source, axiom, ontology, permission, or deployment change was made.",
        "- Missing evidence remains UNKNOWN; no zero or success value is inferred.",
        "- No composite intelligence score is calculated.",
        "- Any proposed change requires a separate reviewed branch/PR and human approval.",
        "",
        f"## Invalid or unqualified observations: {len(report['invalid_observations'])}",
    ]
    for item in report["invalid_observations"]:
        lines.append(f"- {item['observation_id']}: {', '.join(item['errors'])}")
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default="config/patient0_cognitive_optimization.json")
    parser.add_argument("--observations", default="data/patient0_cognitive_optimization_observations.json")
    parser.add_argument("--output", default="patient0-cognitive-optimization-report")
    args = parser.parse_args()

    config = load_json(Path(args.config))
    dataset = load_json(Path(args.observations))
    report = evaluate(config, dataset)

    out = Path(args.output)
    out.mkdir(parents=True, exist_ok=True)
    (out / "report.json").write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (out / "report.md").write_text(markdown_report(report), encoding="utf-8")
    print(json.dumps({
        "decision": report["decision"],
        "domains": {k: v["status"] for k, v in report["domains"].items()},
        "invalid_observations": len(report["invalid_observations"])
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

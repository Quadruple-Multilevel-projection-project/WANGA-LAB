#!/usr/bin/env python3
"""Static-only validation. No network calls, credentials or provider access."""
from pathlib import Path
import json
import sys
import yaml
from jsonschema import validate

ROOT = Path(__file__).resolve().parents[1]

def load_yaml(name):
    with (ROOT / "config" / name).open(encoding="utf-8") as handle:
        return yaml.safe_load(handle)

def main():
    registry = load_yaml("agents.yaml")
    schema = json.loads((ROOT / "schemas" / "agent-registry.schema.json").read_text(encoding="utf-8"))
    validate(instance=registry, schema=schema)

    persona_ids = [agent["persona_id"] for agent in registry["agents"]]
    if len(persona_ids) != len(set(persona_ids)):
        raise ValueError("duplicate persona_id")

    instances = load_yaml("instances.yaml")
    instance_ids = [item["instance_id"] for item in instances["instances"]]
    if len(instance_ids) != len(set(instance_ids)):
        raise ValueError("duplicate instance_id")

    connectors = load_yaml("connectors.yaml")
    if connectors["gmail"]["default_mode"] != "draft_only":
        raise ValueError("Gmail must remain draft-only")
    if connectors["agentmail"]["default_mode"] != "internal_only":
        raise ValueError("AgentMail must remain internal-only")

    policies = load_yaml("policies.yaml")
    if policies["email"]["automatic_send"] is not False:
        raise ValueError("automatic email sending must remain disabled")
    if policies["execution_gates"]["on_unknown"] != "ABSTAIN_AND_ESCALATE":
        raise ValueError("UNKNOWN must abstain and escalate")

    print(json.dumps({
        "status": "PASS",
        "agents": len(persona_ids),
        "instances": len(instance_ids),
        "external_actions": "disabled_by_default",
        "network_access": "none"
    }, indent=2))
    return 0

if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        raise SystemExit(1)

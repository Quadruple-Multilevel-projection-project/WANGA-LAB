#!/usr/bin/env python3
"""First Medusa mechanics POC. All routing/weights are DEMO_SYNTHETIC.

This prototype demonstrates deterministic event capture/replay only.
It does not claim to model or establish the semantics of מקום.
"""
from __future__ import annotations
import argparse, hashlib, json
from pathlib import Path

TERM = "מקום"
STATUS = "DEMO_SYNTHETIC"
INITIAL_WEIGHTS = {"core_to_relation": 0.5, "relation_to_boundary": 0.5}

def canonical(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"))

def build_run(term: str):
    weights = dict(INITIAL_WEIGHTS)
    events = []
    def emit(kind, **data):
        events.append({"seq": len(events) + 1, "kind": kind, **data})

    emit("run_started", input=term, evidence_status="UNRESOLVED")
    emit("node_activated", node="core", payload={"token": term}, status=STATUS)
    emit("route_selected", edge="core_to_relation", weight=weights["core_to_relation"], status=STATUS)
    emit("node_activated", node="relation", payload={"relations": []},
         semantic_status="UNRESOLVED", reason="No source-verified relation loaded")
    old = weights["core_to_relation"]
    weights["core_to_relation"] = round(old + 0.1, 3)
    emit("demo_weight_updated", edge="core_to_relation", before=old,
         after=weights["core_to_relation"], status=STATUS)
    emit("route_selected", edge="relation_to_boundary", weight=weights["relation_to_boundary"], status=STATUS)
    emit("node_activated", node="boundary", payload={"decision": "ABSTAIN"},
         semantic_status="UNRESOLVED", reason="Source boundary and contextual relation not established")
    emit("run_completed", outcome="ABSTAIN", weights=weights, status=STATUS)
    return events

def replay(events):
    expected = build_run(events[0]["input"])
    return events == expected

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", default=TERM)
    parser.add_argument("--log", default="run.jsonl")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    events = build_run(args.input)
    log = Path(args.log)
    log.parent.mkdir(parents=True, exist_ok=True)
    log.write_text("".join(canonical(e) + "\n" for e in events), encoding="utf-8")
    digest = hashlib.sha256(log.read_bytes()).hexdigest()
    stored_events = [json.loads(line) for line in log.read_text(encoding="utf-8").splitlines() if line.strip()]
    ok = replay(stored_events)
    print(f"INPUT={args.input}")
    print("TRACE=core -> relation -> boundary")
    print("RELATIONS=0 (source-verified)")
    print("WEIGHT_UPDATE=core_to_relation: 0.500 -> 0.600 [DEMO_SYNTHETIC]")
    print("OUTCOME=ABSTAIN (semantic content unresolved)")
    print(f"EVENTS={len(events)}")
    print(f"REPLAY={'PASS' if ok else 'FAIL'}")
    print(f"LOG={log.as_posix()}")
    print(f"SHA256={digest}")
    if args.self_test and not ok:
        raise SystemExit(1)

if __name__ == "__main__":
    main()

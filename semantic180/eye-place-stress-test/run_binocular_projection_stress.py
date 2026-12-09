#!/usr/bin/env python3
"""Deterministic contract tests for analytic + logical -> semantic projection."""
import json
from pathlib import Path

def project(analytic, logical):
    if analytic is None and logical is None:
        return {"xyz":[None,None,None],"status":"UNKNOWN","inputs_retained":{"analytic":None,"logical":None}}
    if analytic is None:
        return {"xyz":[None,logical["consistency"],None],"status":"PARTIAL_ANALYTIC_MISSING","inputs_retained":{"analytic":None,"logical":logical}}
    if logical is None:
        return {"xyz":[analytic["signal"],None,None],"status":"PARTIAL_LOGICAL_MISSING","inputs_retained":{"analytic":analytic,"logical":None}}
    if analytic.get("claim") != logical.get("compatible_claim"):
        return {"xyz":[analytic["signal"],logical["consistency"],None],"status":"CONFLICT","inputs_retained":{"analytic":analytic,"logical":logical}}
    z=max(0.0,min(1.0,1.0-abs(analytic["signal"]-logical["consistency"])))
    return {"xyz":[analytic["signal"],logical["consistency"],z],"status":"PROJECTED","inputs_retained":{"analytic":analytic,"logical":logical}}

cases=[
 ("BIN-01-agreement", {"signal":0.8,"claim":"market-position-declined"}, {"consistency":0.8,"compatible_claim":"market-position-declined"}, "PROJECTED"),
 ("BIN-02-analytic-shift", {"signal":0.3,"claim":"capacity-stable"}, {"consistency":0.9,"compatible_claim":"capacity-stable"}, "PROJECTED"),
 ("BIN-03-logical-boundary", {"signal":0.7,"claim":"inside-defined-scope"}, {"consistency":0.4,"compatible_claim":"inside-defined-scope"}, "PROJECTED"),
 ("BIN-04-conflict", {"signal":0.9,"claim":"object-at-X"}, {"consistency":0.9,"compatible_claim":"object-not-at-X"}, "CONFLICT"),
 ("BIN-05-analytic-missing", None, {"consistency":0.6,"compatible_claim":"claim-A"}, "PARTIAL_ANALYTIC_MISSING"),
 ("BIN-06-logical-missing", {"signal":0.6,"claim":"claim-A"}, None, "PARTIAL_LOGICAL_MISSING"),
 ("BIN-07-both-missing", None, None, "UNKNOWN"),
]
results=[]
for cid,a,l,expected in cases:
    out=project(a,l)
    passed=out["status"]==expected
    if out["status"]=="CONFLICT":
        passed=passed and out["xyz"][2] is None and out["inputs_retained"]["analytic"] is not None and out["inputs_retained"]["logical"] is not None
    if out["status"]=="PARTIAL_ANALYTIC_MISSING":
        passed=passed and out["xyz"][0] is None and out["xyz"][2] is None
    if out["status"]=="PARTIAL_LOGICAL_MISSING":
        passed=passed and out["xyz"][1] is None and out["xyz"][2] is None
    results.append({"case":cid,"expected":expected,"actual":out,"pass":passed})
# Update test: relevant analytic change updates projection; source streams stay separate.
a1={"signal":0.4,"claim":"claim-B"}; l1={"consistency":0.5,"compatible_claim":"claim-B"}
a2={"signal":0.9,"claim":"claim-B"}
p1=project(a1,l1); p2=project(a2,l1)
results.append({"case":"BIN-08-dynamic-update","expected":"projection changes; logical source unchanged","actual":{"before":p1,"after":p2,"logical_stream_unchanged":p1["inputs_retained"]["logical"]==p2["inputs_retained"]["logical"]},"pass":p1["xyz"]!=p2["xyz"] and p1["inputs_retained"]["logical"]==p2["inputs_retained"]["logical"]})
report={
 "suite":"Semantic 180 — Binocular Semantic Projection",
 "version":"0.1.0",
 "execution_type":"DETERMINISTIC_INTERFACE_SIMULATION",
 "live_brain2_calls":False,
 "canonical_medusot_bindings":"UNRESOLVED",
 "canonical_175_term_bindings":"UNRESOLVED",
 "passed":sum(x["pass"] for x in results),
 "failed":sum(not x["pass"] for x in results),
 "total":len(results),
 "overall":"PASS" if all(x["pass"] for x in results) else "FAIL",
 "results":results,
 "limits":["No live model or Brain 2 was invoked.","3D axes are pseudo-coordinates, not measured spatial coordinates.","No canonical lower-Medusa node IDs were assigned.","A pass validates only this interface simulation."]
}
Path("binocular-projection-report.json").write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print(json.dumps(report,ensure_ascii=False,indent=2))
raise SystemExit(0 if report["overall"]=="PASS" else 1)

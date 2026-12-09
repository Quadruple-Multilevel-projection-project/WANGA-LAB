#!/usr/bin/env python3
"""Deterministic contract tests for multi-persona collective semantics and epistemic layer."""
from copy import deepcopy
import json
from pathlib import Path

def integrate(projections, acceptance_rule=None):
    # Preserve each original projection as a first-class record.
    retained=deepcopy(projections)
    claims={}
    for p in projections:
        for c in p.get("claims",[]):
            slot=claims.setdefault(c["proposition"],{"supporters":[],"dissenters":[],"sources":[],"support_sources":[],"scopes":[]})
            (slot["supporters"] if c["stance"]=="supports" else slot["dissenters"]).append(p["persona_id"])
            slot["sources"].extend(c.get("source_refs",[]))\n            if c["stance"]=="supports": slot["support_sources"].extend(c.get("source_refs",[]))
            slot["scopes"].append(p.get("scope"))
    collective={
        "member_projection_ids":[p["projection_id"] for p in retained],
        "whole_perspective":{"propositions":sorted(claims)},
        "particular_perspectives":[{"persona_id":p["persona_id"],"local_place":p.get("local_place"),"scope":p.get("scope")} for p in retained],
        "conflicts":[k for k,v in claims.items() if v["supporters"] and v["dissenters"]],
        "unknowns":[u for p in retained for u in p.get("unknowns",[])],
        "claims":claims
    }
    epistemic=[]
    for proposition,entry in claims.items():
        unique_sources=sorted(set(entry["sources"]))
        agreement=bool(entry["supporters"]) and not entry["dissenters"]
        verified=bool(acceptance_rule) and agreement and bool(unique_sources)
        epistemic.append({
            "proposition":proposition,
            "supporting_personas":entry["supporters"],
            "dissenting_personas":entry["dissenters"],
            "source_refs":unique_sources,
            "independent_corroboration":len(set(entry["support_sources"]))>1,
            "verification_state":"ACCEPTED_BY_RULE" if verified else ("DISPUTED" if entry["dissenters"] else "AGREEMENT_NOT_PROOF"),
            "acceptance_rule_id":acceptance_rule
        })
    return {"retained_projections":retained,"collective_semantic":collective,"epistemic_layer":epistemic}

base=[
 {"persona_id":"P1","projection_id":"PRJ-1","scope":"market","local_place":"market-position","claims":[{"proposition":"place-has-market-aspect","stance":"supports","source_refs":["SRC-A"]}],"unknowns":["long-term market trend"]},
 {"persona_id":"P2","projection_id":"PRJ-2","scope":"operations","local_place":"operational-position","claims":[{"proposition":"place-has-market-aspect","stance":"supports","source_refs":["SRC-A"]}],"unknowns":[]},
 {"persona_id":"P3","projection_id":"PRJ-3","scope":"strategy","local_place":"strategic-position","claims":[{"proposition":"place-has-market-aspect","stance":"opposes","source_refs":["SRC-B"]}],"unknowns":["definition of overall place"]}
]
cases=[]
out=integrate(base)
cases.append(("EP-01-retain-all-projections",len(out["retained_projections"])==3 and [p["projection_id"] for p in out["retained_projections"]]==["PRJ-1","PRJ-2","PRJ-3"]))
cases.append(("EP-02-whole-and-particular",len(out["collective_semantic"]["whole_perspective"]["propositions"])==1 and len(out["collective_semantic"]["particular_perspectives"])==3))
cases.append(("EP-03-preserve-disagreement","place-has-market-aspect" in out["collective_semantic"]["conflicts"]))
cases.append(("EP-04-shared-source-not-independent",not out["epistemic_layer"][0]["independent_corroboration"]))
cases.append(("EP-05-unknowns-preserved",set(out["collective_semantic"]["unknowns"])=={"long-term market trend","definition of overall place"}))
cases.append(("EP-06-consensus-not-proof",out["epistemic_layer"][0]["verification_state"]=="DISPUTED"))
accepted=integrate(base[:2],acceptance_rule="RULE-EXPLICIT-001")
cases.append(("EP-07-explicit-rule-required",accepted["epistemic_layer"][0]["verification_state"]=="ACCEPTED_BY_RULE"))
changed=deepcopy(base); changed[0]["local_place"]="market-position-updated"
after=integrate(changed)
cases.append(("EP-08-persona-update-does-not-overwrite-others",after["retained_projections"][1:]==out["retained_projections"][1:] and after["retained_projections"][0]["local_place"]!=out["retained_projections"][0]["local_place"]))
cases.append(("EP-09-semantic-distinct-from-epistemic", "claims" in out["collective_semantic"] and "verification_state" in out["epistemic_layer"][0] and "verification_state" not in out["collective_semantic"]))
report={"suite":"Semantic 180 — Third Brain Collective Semantic/Epistemic Integration","version":"0.1.0","execution_type":"DETERMINISTIC_CONTRACT_SIMULATION","live_models_invoked":False,"canonical_14_medusot_mapping":"NOT_YET_VERIFIED","canonical_175_terms_mapping":"NOT_YET_VERIFIED","passed":sum(ok for _,ok in cases),"failed":sum(not ok for _,ok in cases),"total":len(cases),"results":[{"case":name,"pass":ok} for name,ok in cases],"overall":"PASS" if all(ok for _,ok in cases) else "FAIL","limits":["This validates only the data contract and test code.","No live persona models or Brain 2/Brain 3 runtimes were invoked.","The whole/particular Makom relation remains source-dependent and is not formally proven by this simulation."]}
Path("third-brain-epistemic-report.json").write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print(json.dumps(report,ensure_ascii=False,indent=2))
raise SystemExit(0 if report["overall"]=="PASS" else 1)

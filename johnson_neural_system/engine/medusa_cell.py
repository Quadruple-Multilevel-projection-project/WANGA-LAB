"""Minimal deterministic Medusa Cell dispatcher.

Only W-BLK-01 has an executable rule in this version. Other blocks return
ABSTAIN until their atomic conditions are separately specified and tested.
"""
from __future__ import annotations
import json
from pathlib import Path

def load_config(root: Path):
    return json.loads((root/"johnson_neural_system/config/weight_blocks_14.json").read_text(encoding="utf-8"))

def evaluate(block_id: str, envelope: dict, config: dict):
    blocks={b["block_id"]:b for b in config["blocks"]}
    if block_id not in blocks:
        return {"verdict":"FAIL","reason":"UNKNOWN_BLOCK","operational_state":"FAIL","truth_status":"UNKNOWN","trace":[]}
    block=blocks[block_id]
    trace=[{"event":"CELL_ENTER","block_id":block_id,"source_refs":envelope.get("source_refs",[])}]
    if not envelope.get("source_refs"):
        return {"verdict":"ABSTAIN","reason":"SOURCE_PROVENANCE_REQUIRED","operational_state":"ABSTAIN","truth_status":"UNKNOWN","trace":trace,"next_route":[]}
    if block_id!="W-BLK-01":
        trace.append({"event":"RULE_NOT_IMPLEMENTED","block_id":block_id})
        return {"verdict":"ABSTAIN","reason":"BLOCK_RULE_NOT_IMPLEMENTED","operational_state":"ABSTAIN","truth_status":"UNKNOWN","trace":trace,"next_route":block["next_route"],"limits":["Configuration is imported; execution rule is not yet compiled."]}
    terms={t["term_id"]:t.get("value") for t in envelope.get("terms",[])}
    missing=[tid for tid in ("LOGIC-001","LOGIC-002") if tid not in terms]
    if missing or envelope.get("assertive") is False:
        trace.append({"event":"VETO","veto_code":"REJECT_NON_ASSERTIVE","missing_terms":missing,"assertive":envelope.get("assertive")})
        return {"verdict":"LOCK","reason":"REJECT_NON_ASSERTIVE","operational_state":"LOCK","truth_status":"UNKNOWN","trace":trace,"next_route":[],"output_terms":[]}
    if envelope.get("assertive") is not True:
        trace.append({"event":"ABSTAIN","reason":"ASSERTIVE_STATUS_NOT_EXPLICIT"})
        return {"verdict":"ABSTAIN","reason":"ASSERTIVE_STATUS_NOT_EXPLICIT","operational_state":"ABSTAIN","truth_status":"UNKNOWN","trace":trace,"next_route":[],"output_terms":[]}
    proposition={"subject":terms["LOGIC-001"],"predicate":terms["LOGIC-002"]}
    trace.append({"event":"BIND","input_terms":["LOGIC-001","LOGIC-002"]})
    trace.append({"event":"EMIT","output_terms":["LOGIC-003","LOGIC-004"]})
    return {
        "verdict":"PASS","reason":"ASSERTIVE_PROPOSITION_FORMED","operational_state":"PASS","truth_status":"UNKNOWN",
        "trace":trace,"output_terms":[{"term_id":"LOGIC-003","value":proposition},{"term_id":"LOGIC-004","value":{"assertive":True,"proposition":proposition}}],
        "next_route":block["next_route"],
        "limits":["PASS means proposition form assembled; it does not mean the proposition is true.","No truth value is inferred by W-BLK-01."]
    }

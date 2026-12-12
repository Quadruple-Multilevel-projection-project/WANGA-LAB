"""Deterministic Medusa Cell dispatcher.

W-BLK-01..03 have narrow, typed execution slices. W-BLK-04..14 return
ABSTAIN until their atomic conditions are separately specified and tested.
A PASS is structural only and never assigns truth to a proposition.
"""
from __future__ import annotations
import json
from pathlib import Path

def load_config(root: Path):
    return json.loads((root/"johnson_neural_system/config/weight_blocks_14.json").read_text(encoding="utf-8"))

def _abstain(block_id, trace, reason, next_route=None):
    return {"verdict":"ABSTAIN","reason":reason,"operational_state":"ABSTAIN","truth_status":"UNKNOWN",
            "trace":trace,"next_route":next_route or [],"output_terms":[]}

def _lock(block_id, trace, reason, veto_code, next_route=None):
    trace.append({"event":"VETO","veto_code":veto_code})
    return {"verdict":"LOCK","reason":reason,"operational_state":"LOCK","truth_status":"UNKNOWN",
            "trace":trace,"next_route":next_route or [],"output_terms":[]}

def evaluate(block_id: str, envelope: dict, config: dict):
    blocks={b["block_id"]:b for b in config["blocks"]}
    if block_id not in blocks:
        return {"verdict":"FAIL","reason":"UNKNOWN_BLOCK","operational_state":"FAIL","truth_status":"UNKNOWN","trace":[]}
    block=blocks[block_id]
    trace=[{"event":"CELL_ENTER","block_id":block_id,"source_refs":envelope.get("source_refs",[])}]
    if not envelope.get("source_refs"):
        return _abstain(block_id,trace,"SOURCE_PROVENANCE_REQUIRED")
    terms={t["term_id"]:t.get("value") for t in envelope.get("terms",[])}
    context=envelope.get("context",{})

    if block_id=="W-BLK-01":
        missing=[tid for tid in ("LOGIC-001","LOGIC-002") if tid not in terms]
        if missing or envelope.get("assertive") is False:
            trace.append({"event":"VETO","veto_code":"REJECT_NON_ASSERTIVE","missing_terms":missing,"assertive":envelope.get("assertive")})
            return {"verdict":"LOCK","reason":"REJECT_NON_ASSERTIVE","operational_state":"LOCK","truth_status":"UNKNOWN","trace":trace,"next_route":[],"output_terms":[]}
        if envelope.get("assertive") is not True:
            return _abstain(block_id,trace,"ASSERTIVE_STATUS_NOT_EXPLICIT")
        proposition={"subject":terms["LOGIC-001"],"predicate":terms["LOGIC-002"]}
        trace.extend([{"event":"BIND","input_terms":["LOGIC-001","LOGIC-002"]},{"event":"EMIT","output_terms":["LOGIC-003","LOGIC-004"]}])
        return {"verdict":"PASS","reason":"ASSERTIVE_PROPOSITION_FORMED","operational_state":"PASS","truth_status":"UNKNOWN",
                "trace":trace,"output_terms":[{"term_id":"LOGIC-003","value":proposition},
                {"term_id":"LOGIC-004","value":{"assertive":True,"proposition":proposition}}],
                "next_route":block["next_route"],
                "limits":["PASS means proposition form assembled; it does not mean the proposition is true.","No truth value is inferred by W-BLK-01."]}

    if block_id=="W-BLK-02":
        if "LOGIC-017" not in terms or "LOGIC-018" not in terms:
            return _abstain(block_id,trace,"QUANTITY_AND_QUALITY_REQUIRED",block["next_route"])
        quantity=str(terms["LOGIC-017"]).strip().upper()
        quality=str(terms["LOGIC-018"]).strip().upper()
        requested=str(context.get("requested_quantity","")).strip().upper()
        if quantity in {"UNSPECIFIED","UNDEFINED","UNSPECIFIED_QUANTITY","011"} and requested=="UNIVERSAL":
            return _lock(block_id,trace,"UNSPECIFIED_SCOPE_CANNOT_BE_UNIVERSALIZED","UNSPECIFIED_SCOPE_GENERALIZATION_VETO")
        if quantity in {"UNSPECIFIED","UNDEFINED","UNSPECIFIED_QUANTITY","011"}:
            quantity="PARTICULAR"
            trace.append({"event":"SCOPE_REDUCTION","from":"UNSPECIFIED","to":"PARTICULAR","rule":"W-BLK-02"})
        if quantity in {"PRIVATE","INDIVIDUAL","SINGULAR"}:
            output_id="LOGIC-012"
        elif quantity in {"UNIVERSAL","ALL"} and quality in {"AFFIRMATIVE","POSITIVE"}:
            output_id="LOGIC-007"
        elif quantity in {"UNIVERSAL","ALL"} and quality in {"NEGATIVE"}:
            output_id="LOGIC-009"
        elif quantity in {"PARTICULAR","SOME"} and quality in {"AFFIRMATIVE","POSITIVE"}:
            output_id="LOGIC-008"
        elif quantity in {"PARTICULAR","SOME"} and quality=="NEGATIVE":
            output_id="LOGIC-010"
        else:
            return _abstain(block_id,trace,"QUANTITY_OR_QUALITY_VALUE_UNRECOGNIZED",block["next_route"])
        trace.append({"event":"CLASSIFY_PROPOSITION","quantity":quantity,"quality":quality,"output_term":output_id})
        return {"verdict":"PASS","reason":"PROPOSITION_SCOPE_AND_QUALITY_CLASSIFIED","operational_state":"PASS","truth_status":"UNKNOWN",
                "trace":trace,"output_terms":[{"term_id":output_id,"value":{"quantity":quantity,"quality":quality}}],
                "next_route":block["next_route"],"limits":["Classification is structural; proposition truth is not evaluated.","Unspecified scope is reduced to particular and never promoted to universal."]}

    if block_id=="W-BLK-03":
        missing=[tid for tid in ("LOGIC-001","LOGIC-002","LOGIC-023") if tid not in terms]
        if missing:
            return _abstain(block_id,trace,"SUBJECT_PREDICATE_AND_PREDICATE_KIND_REQUIRED",block["next_route"])
        predicate_kind=str(terms["LOGIC-023"]).strip().upper()
        proposition={"subject":terms["LOGIC-001"],"predicate":terms["LOGIC-002"]}
        output=[]
        if predicate_kind in {"VERB","VERBAL"}:
            output.append({"term_id":"LOGIC-019","value":{"form":"TWO_TERM","proposition":proposition}})
            trace.append({"event":"CLASSIFY_TWO_TERM","predicate_kind":"VERB"})
        elif predicate_kind in {"NOUN","NOMINAL"}:
            copula_time=terms.get("LOGIC-021",context.get("copula_time"))
            if copula_time is None:
                return _abstain(block_id,trace,"COPULA_TIME_REQUIRED_FOR_NOMINAL_PREDICATE",block["next_route"])
            output.append({"term_id":"LOGIC-020","value":{"form":"THREE_TERM","subject":terms["LOGIC-001"],
                          "copula_time":copula_time,"predicate":terms["LOGIC-002"]}})
            trace.append({"event":"INJECT_COPULA_TIME","copula_time":copula_time})
        else:
            return _abstain(block_id,trace,"PREDICATE_KIND_UNRECOGNIZED",block["next_route"])
        if "LOGIC-022" in terms:
            output.append({"term_id":"LOGIC-022","value":terms["LOGIC-022"]})
            trace.append({"event":"ATTACH_MODALITY","term_id":"LOGIC-022"})
        return {"verdict":"PASS","reason":"PROPOSITION_FORM_CLASSIFIED","operational_state":"PASS","truth_status":"UNKNOWN",
                "trace":trace,"output_terms":output,"next_route":block["next_route"],
                "limits":["PASS means form classification only; no truth value is inferred.","No copula/time value is invented; nominal form abstains without an explicit value."]}

    trace.append({"event":"RULE_NOT_IMPLEMENTED","block_id":block_id})
    return _abstain(block_id,trace,"BLOCK_RULE_NOT_IMPLEMENTED",block["next_route"])

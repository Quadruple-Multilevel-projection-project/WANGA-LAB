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

    if block_id=="W-BLK-04":
        propositions=envelope.get("propositions",[])
        if len(propositions)!=2:
            return _abstain(block_id,trace,"TWO_PROPOSITIONS_REQUIRED",block["next_route"])
        left,right=propositions
        if left.get("subject")!=right.get("subject") or left.get("predicate")!=right.get("predicate"):
            return _abstain(block_id,trace,"SUBJECT_PREDICATE_PAIR_MISMATCH",block["next_route"])
        relation_kind=str(envelope.get("relation_kind","")).strip().upper()
        left_truth=left.get("truth_value")
        right_truth=right.get("truth_value")
        output_id=None
        if relation_kind=="CONTRADICTORY":
            contradiction_kind=str(envelope.get("contradiction_kind","")).strip().upper()
            if contradiction_kind not in {"FIRST","SECOND"}:
                return _abstain(block_id,trace,"CONTRADICTION_KIND_REQUIRED",block["next_route"])
            if left_truth is not None and right_truth is not None and bool(left_truth)==bool(right_truth):
                return _lock(block_id,trace,"CONTRADICTORIES_MUST_SATISFY_XOR","CONTRADICTION_HALT",["W-BLK-07"])
            output_id="LOGIC-030" if contradiction_kind=="FIRST" else "LOGIC-031"
        elif relation_kind=="CONTRARY":
            if left_truth is True and right_truth is True:
                return _lock(block_id,trace,"CONTRARIES_CANNOT_BOTH_BE_TRUE","CONTRADICTION_HALT",["W-BLK-07"])
            output_id="LOGIC-025"
        elif relation_kind=="SUBCONTRARY":
            if left_truth is False and right_truth is False:
                return _lock(block_id,trace,"SUBCONTRARIES_CANNOT_BOTH_BE_FALSE","CONTRADICTION_HALT",["W-BLK-07"])
            output_id="LOGIC-028"
        else:
            return _abstain(block_id,trace,"RELATION_KIND_NOT_EXPLICIT",block["next_route"])
        trace.append({"event":"CLASSIFY_OPPOSITION","relation_kind":relation_kind,"output_term":output_id,
                      "truth_values_supplied":left_truth is not None and right_truth is not None})
        return {"verdict":"PASS","reason":"OPPOSITION_PAIR_CLASSIFIED","operational_state":"PASS","truth_status":"UNKNOWN",
                "trace":trace,"output_terms":[{"term_id":output_id,"value":{"left":left,"right":right,"relation_kind":relation_kind}}],
                "next_route":block["next_route"],
                "limits":["The relation kind is supplied by the caller; this slice does not infer it from natural language.",
                          "PASS classifies the relation only; it does not assert the truth of either proposition."]}

    if block_id=="W-BLK-06":
        major=envelope.get("major_premise",{})
        minor=envelope.get("minor_premise",{})
        middle=envelope.get("middle_term")
        major_term=envelope.get("major_term")
        minor_term=envelope.get("minor_term")
        figure=str(envelope.get("figure","")).strip().upper()
        if not all([major,minor,middle,major_term,minor_term,figure]):
            return _abstain(block_id,trace,"TWO_PREMISES_MIDDLE_AND_EXTREMES_REQUIRED",block["next_route"])
        major_terms={major.get("subject"),major.get("predicate")}
        minor_terms={minor.get("subject"),minor.get("predicate")}
        if middle not in major_terms or middle not in minor_terms:
            return _abstain(block_id,trace,"MIDDLE_TERM_NOT_COMMON_TO_BOTH_PREMISES",block["next_route"])
        if major_term not in major_terms or minor_term not in minor_terms:
            return _abstain(block_id,trace,"EXTREME_TERM_NOT_PRESENT_IN_EXPECTED_PREMISE",block["next_route"])
        if middle in {major_term,minor_term}:
            return _lock(block_id,trace,"MIDDLE_TERM_CANNOT_APPEAR_IN_CONCLUSION","SYLLOGISM_FORM_VETO")
        major_quality=str(major.get("quality","")).strip().upper()
        minor_quality=str(minor.get("quality","")).strip().upper()
        major_quantity=str(major.get("quantity","")).strip().upper()
        minor_quantity=str(minor.get("quantity","")).strip().upper()
        if major_quality not in {"AFFIRMATIVE","NEGATIVE"} or minor_quality not in {"AFFIRMATIVE","NEGATIVE"}:
            return _abstain(block_id,trace,"PREMISE_QUALITY_UNRECOGNIZED",block["next_route"])
        if major_quantity not in {"UNIVERSAL","PARTICULAR"} or minor_quantity not in {"UNIVERSAL","PARTICULAR"}:
            return _abstain(block_id,trace,"PREMISE_QUANTITY_UNRECOGNIZED",block["next_route"])
        if major_quality=="NEGATIVE" and minor_quality=="NEGATIVE":
            return _lock(block_id,trace,"BOTH_PREMISES_NEGATIVE","SYLLOGISM_FORM_VETO")
        if major_quantity=="PARTICULAR" and minor_quantity=="PARTICULAR":
            return _lock(block_id,trace,"BOTH_PREMISES_PARTICULAR","SYLLOGISM_FORM_VETO")
        if figure in {"FIRST","FIGURE_1","A"} and (minor_quality=="NEGATIVE" or major_quantity=="PARTICULAR"):
            return _lock(block_id,trace,"FIRST_FIGURE_PREMISE_RESTRICTION_VIOLATED","SYLLOGISM_FORM_VETO")
        conclusion_quality="NEGATIVE" if "NEGATIVE" in {major_quality,minor_quality} else "AFFIRMATIVE"
        conclusion_quantity="PARTICULAR" if "PARTICULAR" in {major_quantity,minor_quantity} else "UNIVERSAL"
        conclusion={"subject":minor_term,"predicate":major_term,"quantity":conclusion_quantity,"quality":conclusion_quality}
        trace.append({"event":"ELIMINATE_MIDDLE_TERM","middle_term":middle})
        trace.append({"event":"ASSEMBLE_CONCLUSION","subject_term":"LOGIC-048","predicate_term":"LOGIC-047",
                      "quantity":conclusion_quantity,"quality":conclusion_quality})
        return {"verdict":"PASS","reason":"SYLLOGISM_CONCLUSION_FORMED","operational_state":"PASS","truth_status":"UNKNOWN",
                "trace":trace,"output_terms":[{"term_id":"LOGIC-043","value":conclusion}],
                "next_route":block["next_route"],
                "limits":["This slice constructs the conclusion form only; W-BLK-07 mood validation remains separate.",
                          "No truth value or validity of an unvalidated mood is inferred."]}

    if block_id=="W-BLK-05":
        proposition_type=str(envelope.get("proposition_type","")).strip().upper()
        subject=envelope.get("subject")
        predicate=envelope.get("predicate")
        if proposition_type not in {"LOGIC-007","LOGIC-008","LOGIC-009","LOGIC-010"} or subject is None or predicate is None:
            return _abstain(block_id,trace,"PROPOSITION_TYPE_SUBJECT_AND_PREDICATE_REQUIRED",block["next_route"])
        if proposition_type=="LOGIC-010":
            return _lock(block_id,trace,"PARTICULAR_NEGATIVE_IS_NOT_CONVERTIBLE","NON_CONVERTIBLE_VETO")
        output_id="LOGIC-008" if proposition_type=="LOGIC-007" else proposition_type
        trace.append({"event":"CONVERT_PROPOSITION","input_type":proposition_type,"output_type":output_id,
                      "subject_predicate_swapped":True})
        return {"verdict":"PASS","reason":"PROPOSITION_CONVERTED_WITH_SOURCE_LIMITS","operational_state":"PASS","truth_status":"UNKNOWN",
                "trace":trace,"output_terms":[{"term_id":output_id,"value":{"subject":predicate,"predicate":subject,
                "conversion":"SIMPLE" if proposition_type in {"LOGIC-008","LOGIC-009"} else "PER_ACCIDENT"}}],
                "next_route":block["next_route"],
                "limits":["Universal affirmative converts only to particular affirmative.","Particular negative is blocked.","PASS describes the conversion form, not proposition truth."]}

    trace.append({"event":"RULE_NOT_IMPLEMENTED","block_id":block_id})
    return _abstain(block_id,trace,"BLOCK_RULE_NOT_IMPLEMENTED",block["next_route"])

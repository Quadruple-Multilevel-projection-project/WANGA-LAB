"""Semantic 180 recursive self-cognition runtime.

This module orchestrates bounded, source-grounded reflection. It does not claim
consciousness, autonomous cognition, or model-weight training. The host supplies
a reflection engine; the separate provider module can call an OpenAI-compatible
chat-completions endpoint.
"""
from __future__ import annotations

import copy
import hashlib
import json
import os
from pathlib import Path
from typing import Any, Callable

HARD_TRIGGERS = (
    "source_integrity_lost", "unresolved_contradiction",
    "semantic_boundary_unresolved", "analogy_identity_risk",
    "unknown_collapsed", "user_correction_requires_reconstruction",
)
MAX_COGNITION_CYCLES = 3
COMPLETION_STATUSES = ("PARTIAL", "DEPTH_REACHED", "COMPLETE_FOR_CURRENT_SCOPE")
RELATION_STATUSES = ("ESTABLISHED", "PARTIAL", "UNKNOWN")
ONTOLOGY_STATUSES = ("DEFERRED", "CANDIDATES_ONLY")
REQUIRED_OUTPUTS = (
    "source_observations", "representation", "logical_analytic_relations",
    "relations_status", "abstract_understanding", "ontology_layer",
    "observations", "gaps", "distinctions_to_preserve",
    "relations_and_boundaries", "next_questions", "learning_delta",
    "completion_status",
)


def _canonical(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def _sha256(value: Any) -> str:
    return hashlib.sha256(_canonical(value).encode("utf-8")).hexdigest()


def _stable_id(value: Any) -> str:
    return _sha256(value)[:20]


def _source_snapshot(context: dict[str, Any]) -> dict[str, Any]:
    """Freeze source material and identify it without rewriting source text."""
    material = copy.deepcopy(context.get("source_material", []))
    if not isinstance(material, list):
        raise ValueError("context.source_material must be a list")
    normalized = []
    for index, item in enumerate(material):
        if isinstance(item, str):
            normalized.append({"source_id": f"source-{index + 1}", "content": item})
        elif isinstance(item, dict):
            source_id = item.get("source_id") or item.get("id")
            if not source_id:
                raise ValueError(f"source_material[{index}] requires source_id or id")
            normalized.append(copy.deepcopy(item) | {"source_id": str(source_id)})
        else:
            raise ValueError(f"source_material[{index}] must be a string or object")
    ids = [item["source_id"] for item in normalized]
    if len(ids) != len(set(ids)):
        raise ValueError("source identifiers must be unique within a source envelope")
    return {"items": normalized, "sha256": _sha256(normalized), "source_ids": ids}


def assess_envelope_sufficiency(signals: dict[str, Any]) -> dict[str, Any]:
    """Envelope 1: detect insufficiency without inventing missing evidence."""
    hard = [key for key in HARD_TRIGGERS if bool(signals.get(key, False))]
    soft = []
    if int(signals.get("repeated_nonprogress", 0) or 0) >= 2:
        soft.append("repeated_nonprogress")
    if int(signals.get("open_question_count", 0) or 0) >= 2:
        soft.append("multiple_open_questions")
    confidence = signals.get("confidence")
    if confidence is not None and float(confidence) < 0.55:
        soft.append("low_confidence")
    if bool(signals.get("scope_overflow", False)):
        soft.append("scope_overflow")
    activate = bool(hard) or len(soft) >= 2
    return {
        "envelope": "INSUFFICIENCY_DETECTION_ENVELOPE",
        "status": "ESCALATE_TO_SELF_COGNITION" if activate else "CURRENT_ENVELOPE_SUFFICIENT",
        "activate": activate, "hard_triggers": hard, "soft_triggers": soft,
        "reason": "hard_trigger" if hard else ("multiple_soft_triggers" if activate else "no_escalation_threshold_met"),
        "unknowns_preserved": copy.deepcopy(signals.get("unknowns", []) or []),
    }


class AppendOnlyCheckpointStore:
    """Append-only JSONL store; each checkpoint links to its predecessor."""
    def __init__(self, path: str | Path):
        self.path = Path(path)

    def append(self, record: dict[str, Any]) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        payload = (_canonical(record) + "\n").encode("utf-8")
        fd = os.open(self.path, os.O_CREAT | os.O_APPEND | os.O_WRONLY, 0o600)
        try:
            view = memoryview(payload)
            while view:
                written = os.write(fd, view)
                if written <= 0:
                    raise OSError("checkpoint append made no forward progress")
                view = view[written:]
            os.fsync(fd)
        finally:
            os.close(fd)

    def records(self) -> list[dict[str, Any]]:
        if not self.path.exists():
            return []
        result = []
        for line_number, line in enumerate(self.path.read_text(encoding="utf-8").splitlines(), 1):
            if not line.strip():
                continue
            try:
                result.append(json.loads(line))
            except json.JSONDecodeError as exc:
                raise ValueError(f"checkpoint store is corrupt at line {line_number}") from exc
        return result

    def latest_for_topic(self, topic_id: str) -> dict[str, Any] | None:
        matches = [r for r in self.records() if r.get("topic_id") == topic_id]
        return matches[-1] if matches else None


def _reflection_contract(context: dict[str, Any], gate: dict[str, Any],
                         source: dict[str, Any], prior: dict[str, Any] | None,
                         cycle: int) -> dict[str, Any]:
    return {
        "task": "perform_source_bounded_recursive_self_cognition",
        "cycle": cycle, "cycle_limit": MAX_COGNITION_CYCLES,
        "topic_id": str(context["topic_id"]),
        "source_envelope": copy.deepcopy(source),
        "current_interpretation": copy.deepcopy(context.get("current_interpretation")),
        "representation_envelope": copy.deepcopy(context.get("representation")),
        "insufficiency": copy.deepcopy(gate),
        "prior_checkpoint": copy.deepcopy(prior),
        "required_outputs": list(REQUIRED_OUTPUTS),
        "output_contract": {
            "source_observations": "list of {statement, source_ids, status}; status is SOURCE_SUPPORTED, INTERPRETATION, or UNKNOWN",
            "representation": "object describing the current representation without treating it as the source",
            "logical_analytic_relations": "list of {relation_id, from, relation, to, basis_source_ids, status}; status is ESTABLISHED, CANDIDATE, or UNKNOWN",
            "relations_status": "ESTABLISHED only when the supplied sources and analysis warrant it; otherwise PARTIAL or UNKNOWN",
            "abstract_understanding": "list of abstract structures/relations, each with supporting relation_ids; do not merely redescribe the diagram",
            "ontology_layer": "object {status, candidates, basis_relation_ids}; DEFERRED unless relations_status is ESTABLISHED; candidates are never canonical ontology decisions",
            "completion_status": "PARTIAL, DEPTH_REACHED, or COMPLETE_FOR_CURRENT_SCOPE",
        },
        "rules": [
            "preserve source text and source identifiers exactly; do not rewrite the source envelope",
            "separate source-supported statements, interpretation, and UNKNOWN",
            "keep source, representation, logical/analytic relations, abstract understanding, and ontology in separate layers",
            "do not move directly from representation to ontology",
            "do not identify analogy with identity",
            "retain contradictions with provenance until resolved",
            "do not overwrite prior checkpoints; link to them",
            "if relations are not established, ontology_layer.status must be DEFERRED and candidates must be empty",
            "ontology candidates are provisional only and require human authority for acceptance",
            "state what additional evidence or reasoning is required",
        ],
    }


def _validate_response(response: dict[str, Any], source: dict[str, Any]) -> None:
    if not isinstance(response, dict):
        raise ValueError("reflection response must be a JSON object")
    missing = [key for key in REQUIRED_OUTPUTS if key not in response]
    if missing:
        raise ValueError(f"reflection response missing required fields: {missing}")
    if response["completion_status"] not in COMPLETION_STATUSES:
        raise ValueError("reflection response has an unsupported completion_status")
    if response["relations_status"] not in RELATION_STATUSES:
        raise ValueError("relations_status must be ESTABLISHED, PARTIAL, or UNKNOWN")
    if not isinstance(response["ontology_layer"], dict):
        raise ValueError("ontology_layer must be an object")
    ontology = response["ontology_layer"]
    if ontology.get("status") not in ONTOLOGY_STATUSES:
        raise ValueError("ontology_layer.status must be DEFERRED or CANDIDATES_ONLY")
    if not isinstance(ontology.get("candidates", []), list):
        raise ValueError("ontology_layer.candidates must be a list")
    if response["relations_status"] != "ESTABLISHED":
        if ontology.get("status") != "DEFERRED" or ontology.get("candidates"):
            raise ValueError("ontology must remain DEFERRED until logical/analytic relations are established")
    relation_ids = {
        str(item.get("relation_id")) for item in response["logical_analytic_relations"]
        if isinstance(item, dict) and item.get("relation_id") is not None
    }
    for relation in response["logical_analytic_relations"]:
        if not isinstance(relation, dict):
            raise ValueError("each logical_analytic_relations item must be an object")
        unknown_ids = set(map(str, relation.get("basis_source_ids", []))) - set(source["source_ids"])
        if unknown_ids:
            raise ValueError(f"relation cites unknown source identifiers: {sorted(unknown_ids)}")
    for observation in response["source_observations"]:
        if not isinstance(observation, dict):
            raise ValueError("each source_observations item must be an object")
        unknown_ids = set(map(str, observation.get("source_ids", []))) - set(source["source_ids"])
        if unknown_ids:
            raise ValueError(f"observation cites unknown source identifiers: {sorted(unknown_ids)}")
    if ontology.get("status") == "CANDIDATES_ONLY":
        if response["relations_status"] != "ESTABLISHED":
            raise ValueError("ontology candidates require established relations")
        basis = set(map(str, ontology.get("basis_relation_ids", [])))
        if not basis or not basis.issubset(relation_ids):
            raise ValueError("ontology candidates must cite existing logical relation identifiers")
    for item in response["abstract_understanding"]:
        if not isinstance(item, dict):
            raise ValueError("each abstract_understanding item must be an object")
        basis = set(map(str, item.get("relation_ids", [])))
        if basis - relation_ids:
            raise ValueError(f"abstract understanding cites unknown relation identifiers: {sorted(basis - relation_ids)}")


def _nested_envelopes(source: dict[str, Any], response: dict[str, Any]) -> dict[str, Any]:
    """Build nested, linked layers; never collapse source into its representation."""
    relations = copy.deepcopy(response["logical_analytic_relations"])
    relation_ids = {str(item.get("relation_id")) for item in relations if item.get("relation_id") is not None}
    abstract = [
        item for item in copy.deepcopy(response["abstract_understanding"])
        if set(map(str, item.get("relation_ids", []))).issubset(relation_ids)
    ]
    ontology = copy.deepcopy(response["ontology_layer"])
    return {
        "source_content": {"items": copy.deepcopy(source["items"]), "sha256": source["sha256"]},
        "representation": copy.deepcopy(response["representation"]),
        "logical_analytic_relations": {"status": response["relations_status"], "items": relations},
        "abstract_understanding": abstract,
        "ontology": ontology,
        "layer_order": [
            "source_content", "representation", "logical_analytic_relations",
            "abstract_understanding", "ontology",
        ],
    }


def run_self_cognition(context: dict[str, Any], gate: dict[str, Any],
                       store: AppendOnlyCheckpointStore,
                       reflection_engine: Callable[[dict[str, Any]], dict[str, Any]] | None = None,
                       max_cycles: int = MAX_COGNITION_CYCLES) -> dict[str, Any]:
    """Envelope 2: bounded reflection, layered abstraction, and append-only learning."""
    if not context.get("topic_id"):
        raise ValueError("context.topic_id is required for stable topic continuity")
    topic_id = str(context["topic_id"])
    source = _source_snapshot(context)
    prior = store.latest_for_topic(topic_id)
    if reflection_engine is None:
        return {
            "status": "ACTIVATED_PENDING_REFLECTION_ENGINE",
            "envelope": "SELF_COGNITION_LEARNING_ENVELOPE",
            "topic_id": topic_id, "prior_checkpoint_found": prior is not None,
            "source_sha256": source["sha256"],
            "reflection_contract": _reflection_contract(context, gate, source, prior, 1),
            "persisted": False,
        }
    limit = max(1, min(int(max_cycles), MAX_COGNITION_CYCLES))
    history, previous, final = [], prior, None
    previous_signature = None
    terminal_no_progress = False
    for cycle in range(1, limit + 1):
        request = _reflection_contract(context, gate, source, previous, cycle)
        response = reflection_engine(copy.deepcopy(request))
        if _source_snapshot(context)["sha256"] != source["sha256"]:
            raise ValueError("source material changed during reflection; refusing to persist")
        _validate_response(response, source)
        final = copy.deepcopy(response)
        signature = _sha256({
            "observations": response["observations"],
            "gaps": response["gaps"],
            "distinctions_to_preserve": response["distinctions_to_preserve"],
            "logical_analytic_relations": response["logical_analytic_relations"],
            "abstract_understanding": response["abstract_understanding"],
            "completion_status": response["completion_status"],
        })
        no_progress = previous_signature == signature
        history.append({
            "cycle": cycle,
            "completion_status": response["completion_status"],
            "relations_status": response["relations_status"],
            "gap_count": len(response["gaps"]),
            "response_signature": signature,
            "no_progress": no_progress,
        })
        if no_progress and cycle == limit and response["completion_status"] == "PARTIAL":
            terminal_no_progress = True
        previous_signature = signature
        if response["completion_status"] in ("DEPTH_REACHED", "COMPLETE_FOR_CURRENT_SCOPE"):
            break
        previous = {
            "topic_id": topic_id, "cycle": cycle,
            "observations": copy.deepcopy(response["observations"]),
            "gaps": copy.deepcopy(response["gaps"]),
            "distinctions_to_preserve": copy.deepcopy(response["distinctions_to_preserve"]),
            "unknowns": copy.deepcopy(context.get("unknowns", [])),
        }
    assert final is not None
    nested = _nested_envelopes(source, final)
    checkpoint = {
        "checkpoint_id": _stable_id({
            "topic_id": topic_id, "source_sha256": source["sha256"],
            "cycle_history": history, "final": final,
            "prior_checkpoint_id": prior.get("checkpoint_id") if prior else None,
        }),
        "record_type": "SELF_COGNITION_DEPTH_CHECKPOINT",
        "envelope": "SELF_COGNITION_LEARNING_ENVELOPE",
        "topic_id": topic_id, "source_sha256": source["sha256"],
        "source_material": copy.deepcopy(source["items"]),
        "nested_envelopes": nested,
        "cycle_history": history,
        "source_observations": copy.deepcopy(final["source_observations"]),
        "observations": copy.deepcopy(final["observations"]),
        "gaps": copy.deepcopy(final["gaps"]),
        "distinctions_to_preserve": copy.deepcopy(final["distinctions_to_preserve"]),
        "relations_and_boundaries": copy.deepcopy(final["relations_and_boundaries"]),
        "next_questions": copy.deepcopy(final["next_questions"]),
        "learning_delta": copy.deepcopy(final["learning_delta"]),
        "completion_status": final["completion_status"],
        "terminal_no_progress": terminal_no_progress,
        "unknowns": copy.deepcopy(context.get("unknowns", [])),
        "prior_checkpoint_id": prior.get("checkpoint_id") if prior else None,
        "append_only": True,
    }
    store.append(checkpoint)
    return {
        "status": "SELF_COGNITION_COMPLETED",
        "envelope": "SELF_COGNITION_LEARNING_ENVELOPE",
        "topic_id": topic_id, "cycles_used": len(history),
        "terminal_no_progress": terminal_no_progress,
        "checkpoint": checkpoint, "persisted": True,
    }


def process_turn(context: dict[str, Any], signals: dict[str, Any],
                 store: AppendOnlyCheckpointStore,
                 reflection_engine: Callable[[dict[str, Any]], dict[str, Any]] | None = None,
                 recovery_envelope: Any | None = None,
                 crash_signals: dict[str, Any] | None = None,
                 recovery_baseline_context: dict[str, Any] | None = None) -> dict[str, Any]:
    """Envelope 1 decides; Envelope 2 escalates; Envelope 3 restores on crash."""
    if not context.get("topic_id"):
        raise ValueError("context.topic_id is required for stable topic continuity")
    if recovery_envelope is not None:
        recovery_envelope.capture_before_investigation(
            recovery_baseline_context if recovery_baseline_context is not None else context
        )
    gate = assess_envelope_sufficiency(signals)
    if not gate["activate"]:
        if recovery_envelope is not None and crash_signals:
            recovery = recovery_envelope.recover(context, crash_signals)
            if recovery["status"] == "RECOVERED_TO_PRE_INVESTIGATION_STATE":
                return {"status": "AUTO_RECOVERED", "gate": gate, "recovery": recovery}
        return {"status": "CURRENT_ENVELOPE_SUFFICIENT", "gate": gate, "self_cognition": None}
    try:
        cognition = run_self_cognition(context, gate, store, reflection_engine)
    except Exception as exc:
        if recovery_envelope is None:
            raise
        recovery = recovery_envelope.recover(context, {
            "unrecoverable_provider_error": True,
            "failure_type": type(exc).__name__,
        })
        return {
            "status": "AUTO_RECOVERED" if recovery["status"] == "RECOVERED_TO_PRE_INVESTIGATION_STATE" else "COGNITION_FAILED_RECOVERY_BLOCKED",
            "gate": gate, "failure": {"type": type(exc).__name__, "message": str(exc)},
            "recovery": recovery,
        }
    recovery = None
    effective_crash_signals = copy.deepcopy(crash_signals or {})
    if cognition.get("terminal_no_progress"):
        effective_crash_signals["terminal_envelope_failure"] = True
    if recovery_envelope is not None and effective_crash_signals:
        recovery = recovery_envelope.recover(context, effective_crash_signals)
    if recovery and recovery["status"] == "RECOVERED_TO_PRE_INVESTIGATION_STATE":
        return {"status": "AUTO_RECOVERED", "gate": gate, "self_cognition": cognition, "recovery": recovery}
    return {
        "status": "AUTO_ESCALATED", "gate": gate,
        "self_cognition": cognition, "recovery": recovery,
    }

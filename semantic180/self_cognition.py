"""Semantic 180 Self-Cognition Envelopes.

Separate escalation-and-learning subsystem. Envelope 1 detects when the current
envelope is insufficient; Envelope 2 activates bounded self-cognition.
Operational orchestration, not consciousness or model-weight training.
"""
from __future__ import annotations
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


def _canonical(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def _stable_id(value: Any) -> str:
    return hashlib.sha256(_canonical(value).encode("utf-8")).hexdigest()[:20]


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
        "unknowns_preserved": list(signals.get("unknowns", []) or []),
    }


class AppendOnlyCheckpointStore:
    """Append-only JSONL store; prior checkpoints are never overwritten."""
    def __init__(self, path: str | Path):
        self.path = Path(path)

    def append(self, record: dict[str, Any]) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        line = (_canonical(record) + "\n").encode("utf-8")
        fd = os.open(self.path, os.O_CREAT | os.O_APPEND | os.O_WRONLY, 0o600)
        try:
            os.write(fd, line)
            os.fsync(fd)
        finally:
            os.close(fd)

    def records(self) -> list[dict[str, Any]]:
        if not self.path.exists():
            return []
        return [json.loads(line) for line in self.path.read_text(encoding="utf-8").splitlines() if line.strip()]

    def latest_for_topic(self, topic_id: str) -> dict[str, Any] | None:
        matches = [r for r in self.records() if r.get("topic_id") == topic_id]
        return matches[-1] if matches else None


def _reflection_contract(context: dict[str, Any], gate: dict[str, Any],
                         prior: dict[str, Any] | None, cycle: int) -> dict[str, Any]:
    return {
        "task": "perform_source_bounded_self_cognition",
        "cycle": cycle, "cycle_limit": MAX_COGNITION_CYCLES,
        "topic_id": context["topic_id"],
        "source_material": context.get("source_material", []),
        "current_interpretation": context.get("current_interpretation"),
        "insufficiency": gate, "prior_checkpoint": prior,
        "required_outputs": [
            "observations", "gaps", "distinctions_to_preserve",
            "relations_and_boundaries", "next_questions",
            "learning_delta", "completion_status",
        ],
        "rules": [
            "separate source facts from interpretation and hypothesis",
            "preserve UNKNOWN; never fill a gap by guessing",
            "do not equate analogy with identity",
            "retain contradictions with provenance until resolved",
            "do not overwrite prior checkpoints",
            "state what additional evidence or reasoning is required",
        ],
    }


def run_self_cognition(context: dict[str, Any], gate: dict[str, Any],
                       store: AppendOnlyCheckpointStore,
                       reflection_engine: Callable[[dict[str, Any]], dict[str, Any]] | None = None,
                       max_cycles: int = MAX_COGNITION_CYCLES) -> dict[str, Any]:
    """Envelope 2: bounded reflection, comparison, and append-only learning."""
    topic_id = str(context["topic_id"])
    prior = store.latest_for_topic(topic_id)
    if reflection_engine is None:
        return {
            "status": "ACTIVATED_PENDING_REFLECTION_ENGINE",
            "envelope": "SELF_COGNITION_LEARNING_ENVELOPE",
            "topic_id": topic_id, "prior_checkpoint_found": prior is not None,
            "reflection_contract": _reflection_contract(context, gate, prior, 1),
            "persisted": False,
        }
    limit = max(1, min(int(max_cycles), MAX_COGNITION_CYCLES))
    history, previous, final = [], prior, None
    for cycle in range(1, limit + 1):
        request = _reflection_contract(context, gate, previous, cycle)
        response = reflection_engine(request)
        missing = [key for key in request["required_outputs"] if key not in response]
        if missing:
            raise ValueError(f"reflection response missing required fields: {missing}")
        if response["completion_status"] not in ("PARTIAL", "DEPTH_REACHED", "COMPLETE_FOR_CURRENT_SCOPE"):
            raise ValueError("reflection response has an unsupported completion_status")
        final = response
        history.append({"cycle": cycle, "completion_status": response["completion_status"], "gaps": response["gaps"]})
        if response["completion_status"] in ("DEPTH_REACHED", "COMPLETE_FOR_CURRENT_SCOPE"):
            break
        previous = {
            "topic_id": topic_id, "cycle": cycle,
            "observations": response["observations"], "gaps": response["gaps"],
            "distinctions_to_preserve": response["distinctions_to_preserve"],
            "unknowns": context.get("unknowns", []),
        }
    checkpoint = {
        "checkpoint_id": _stable_id({"topic_id": topic_id, "source_material": context.get("source_material", []), "cycle_history": history, "final": final, "prior_checkpoint_id": prior.get("checkpoint_id") if prior else None}),
        "record_type": "SELF_COGNITION_DEPTH_CHECKPOINT",
        "envelope": "SELF_COGNITION_LEARNING_ENVELOPE",
        "topic_id": topic_id, "source_material": context.get("source_material", []),
        "cycle_history": history, "observations": final["observations"],
        "gaps": final["gaps"], "distinctions_to_preserve": final["distinctions_to_preserve"],
        "relations_and_boundaries": final["relations_and_boundaries"],
        "next_questions": final["next_questions"], "learning_delta": final["learning_delta"],
        "completion_status": final["completion_status"],
        "unknowns": context.get("unknowns", []),
        "prior_checkpoint_id": prior.get("checkpoint_id") if prior else None,
        "append_only": True,
    }
    store.append(checkpoint)
    return {"status": "SELF_COGNITION_COMPLETED", "envelope": "SELF_COGNITION_LEARNING_ENVELOPE",
            "topic_id": topic_id, "cycles_used": len(history), "checkpoint": checkpoint, "persisted": True}


def process_turn(context: dict[str, Any], signals: dict[str, Any],
                 store: AppendOnlyCheckpointStore,
                 reflection_engine: Callable[[dict[str, Any]], dict[str, Any]] | None = None) -> dict[str, Any]:
    """Automatic handoff: Envelope 1 decides; Envelope 2 activates on escalation."""
    if not context.get("topic_id"):
        raise ValueError("context.topic_id is required for stable topic continuity")
    gate = assess_envelope_sufficiency(signals)
    if not gate["activate"]:
        return {"status": "CURRENT_ENVELOPE_SUFFICIENT", "gate": gate, "self_cognition": None}
    return {"status": "AUTO_ESCALATED", "gate": gate,
            "self_cognition": run_self_cognition(context, gate, store, reflection_engine)}

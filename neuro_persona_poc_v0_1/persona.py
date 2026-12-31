"""Deterministic structural scaffold for the Neuro-Persona Retina PoC.

This is not a trained neural network. It makes identity, execution, and
observation boundaries explicit and testable.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from hashlib import sha256
import json
from typing import Any


def canonical_hash(value: Any) -> str:
    payload = json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return sha256(payload.encode("utf-8")).hexdigest()


@dataclass(frozen=True)
class RetinaGraph:
    """Explicit receptor topology supplied by a source-backed configuration."""
    receptors: tuple[str, ...]
    connections: tuple[tuple[str, str, str], ...]

    def validate(self) -> None:
        known = set(self.receptors)
        if not self.receptors or len(known) != len(self.receptors):
            raise ValueError("retina receptors must be non-empty and unique")
        for source, relation, target in self.connections:
            if source not in known or target not in known or not relation:
                raise ValueError("retina connection references an unknown receptor or empty relation")

    @property
    def fingerprint(self) -> str:
        self.validate()
        return canonical_hash({
            "receptors": sorted(self.receptors),
            "connections": sorted(self.connections),
        })


@dataclass
class SemanticEvent:
    event_id: str
    timestamp: str
    action: str
    target: str
    source_ref: str | None
    declared_intent: str | None
    observed_result: str
    worker_id: str


@dataclass
class BatAyinRecord:
    event_id: str
    persona_id: str
    retina_fingerprint: str
    semantic_representation: dict[str, Any]
    status: str
    issues: list[str] = field(default_factory=list)


class NeuroPersona:
    """Persistent identity with replaceable execution workers."""

    def __init__(self, persona_id: str, retina: RetinaGraph, vocabulary_ref: str | None = None):
        if not persona_id.strip():
            raise ValueError("persona_id is required")
        retina.validate()
        self.persona_id = persona_id
        self.retina = retina
        self.vocabulary_ref = vocabulary_ref
        self.worker_id: str | None = None
        self.events: list[SemanticEvent] = []
        self.observations: list[BatAyinRecord] = []

    @property
    def identity_fingerprint(self) -> str:
        return canonical_hash({
            "persona_id": self.persona_id,
            "retina_fingerprint": self.retina.fingerprint,
            "vocabulary_ref": self.vocabulary_ref,
        })

    def assign_worker(self, worker_id: str) -> str:
        if not worker_id.strip():
            raise ValueError("worker_id is required")
        self.worker_id = worker_id
        return self.identity_fingerprint

    def record_action(
        self, *, event_id: str, timestamp: str, action: str, target: str,
        source_ref: str | None, declared_intent: str | None, observed_result: str,
    ) -> SemanticEvent:
        if self.worker_id is None:
            raise RuntimeError("assign an execution worker before recording an action")
        event = SemanticEvent(
            event_id=event_id, timestamp=timestamp, action=action, target=target,
            source_ref=source_ref, declared_intent=declared_intent,
            observed_result=observed_result, worker_id=self.worker_id,
        )
        self.events.append(event)
        return event

    def rotate_worker(self, worker_id: str) -> str:
        """Replace execution worker without changing the persona's identity."""
        return self.assign_worker(worker_id)


class BatAyinObserver:
    """Read-only semantic observer; it cannot mutate persona identity or actions."""

    def inspect(self, persona: NeuroPersona, event: SemanticEvent) -> BatAyinRecord:
        issues: list[str] = []
        if not event.source_ref:
            issues.append("MISSING_SOURCE_LINEAGE")
        if event.declared_intent is None:
            issues.append("INTENT_NOT_DECLARED")
        elif event.declared_intent != event.observed_result:
            issues.append("INTENT_RESULT_DIVERGENCE")

        status = "OBSERVED"
        if issues:
            status = "DRIFT_OR_EVIDENCE_GAP"

        representation = {
            "persona_id": persona.persona_id,
            "event_id": event.event_id,
            "timestamp": event.timestamp,
            "action": event.action,
            "target": event.target,
            "declared_intent": event.declared_intent,
            "observed_result": event.observed_result,
            "source_ref": event.source_ref,
            "worker_id": event.worker_id,
            "identity_fingerprint": persona.identity_fingerprint,
            "classification": "STRUCTURED_OBSERVATION_NOT_SEMANTIC_TRUTH",
        }
        record = BatAyinRecord(
            event_id=event.event_id,
            persona_id=persona.persona_id,
            retina_fingerprint=persona.retina.fingerprint,
            semantic_representation=representation,
            status=status,
            issues=issues,
        )
        persona.observations.append(record)
        return record

"""Semantic 180 crash detection and nested-envelope recovery.

Recovery is a continuity mechanism, not another interpretation engine. It
preserves the failed investigation as evidence and restores the last verified
pre-investigation state without deleting or rewriting either record.
"""
from __future__ import annotations

import copy
import hashlib
import json
import os
from pathlib import Path
from typing import Any

HARD_CRASH_SIGNALS = (
    "terminal_envelope_failure",
    "source_representation_collapse",
    "provenance_chain_broken",
    "state_invariant_violation",
    "unrecoverable_provider_error",
    "user_reports_semantic_collapse",
)
SOFT_CRASH_SIGNALS = (
    "repeated_nonprogress",
    "contradictions_accumulating",
    "unknowns_collapsed",
    "scope_boundary_lost",
)


def _canonical(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def _digest(value: Any) -> str:
    return hashlib.sha256(_canonical(value).encode("utf-8")).hexdigest()


def detect_crash(signals: dict[str, Any]) -> dict[str, Any]:
    """Activate on any hard signal or at least two independent soft signals."""
    hard = [key for key in HARD_CRASH_SIGNALS if bool(signals.get(key, False))]
    soft = [key for key in SOFT_CRASH_SIGNALS if bool(signals.get(key, False))]
    # A repeated count is accepted as an explicit detector output.
    if int(signals.get("nonprogress_count", 0) or 0) >= 2 and "repeated_nonprogress" not in soft:
        soft.append("repeated_nonprogress")
    active = bool(hard) or len(soft) >= 2
    return {
        "envelope": "CRASH_DETECTION_ENVELOPE",
        "activate": active,
        "status": "CRASH_DETECTED" if active else "NO_CRASH_THRESHOLD_MET",
        "hard_signals": hard,
        "soft_signals": soft,
        "reason": "hard_signal" if hard else ("multiple_soft_signals" if active else "insufficient_signals"),
    }


class CrashRecoveryStore:
    """Append-only, hash-verified JSONL event log for stable states and recovery."""
    def __init__(self, path: str | Path):
        self.path = Path(path)

    def append(self, event: dict[str, Any]) -> dict[str, Any]:
        body = copy.deepcopy(event)
        body["event_sha256"] = _digest(body)
        payload = (_canonical(body) + "\n").encode("utf-8")
        self.path.parent.mkdir(parents=True, exist_ok=True)
        fd = os.open(self.path, os.O_CREAT | os.O_APPEND | os.O_WRONLY, 0o600)
        try:
            view = memoryview(payload)
            while view:
                count = os.write(fd, view)
                if count <= 0:
                    raise OSError("recovery log append made no progress")
                view = view[count:]
            os.fsync(fd)
        finally:
            os.close(fd)
        return body

    def records(self) -> list[dict[str, Any]]:
        if not self.path.exists():
            return []
        events = []
        for line_no, line in enumerate(self.path.read_text(encoding="utf-8").splitlines(), 1):
            if not line.strip():
                continue
            try:
                event = json.loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError(f"recovery log is corrupt at line {line_no}") from exc
            claimed = event.pop("event_sha256", None)
            if not claimed or claimed != _digest(event):
                raise ValueError(f"recovery event integrity failure at line {line_no}")
            event["event_sha256"] = claimed
            events.append(event)
        return events

    def latest_stable_baseline(self, topic_id: str) -> dict[str, Any] | None:
        candidates = [
            event for event in self.records()
            if event.get("record_type") == "PRE_INVESTIGATION_STABLE_CHECKPOINT"
            and event.get("topic_id") == topic_id
        ]
        return candidates[-1] if candidates else None


class CrashRecoveryEnvelope:
    """Captures the state before inquiry and restores it after a detected crash."""
    def __init__(self, store: CrashRecoveryStore):
        self.store = store

    def capture_before_investigation(self, context: dict[str, Any]) -> dict[str, Any]:
        if not context.get("topic_id"):
            raise ValueError("context.topic_id is required")
        snapshot = copy.deepcopy(context)
        stable_state = {
            "context": snapshot,
            "source_material": copy.deepcopy(snapshot.get("source_material", [])),
            "active_stage": snapshot.get("active_stage", "PRE_INVESTIGATION"),
            "active_envelope": snapshot.get("active_envelope", "SOURCE_AND_CONTEXT"),
            "nested_envelopes": copy.deepcopy(snapshot.get("nested_envelopes", {})),
            "unknowns": copy.deepcopy(snapshot.get("unknowns", [])),
        }
        event = {
            "record_type": "PRE_INVESTIGATION_STABLE_CHECKPOINT",
            "topic_id": str(context["topic_id"]),
            "stable_state": stable_state,
            "stable_state_sha256": _digest(stable_state),
            "append_only": True,
            "recovery_parent_id": None,
        }
        event["checkpoint_id"] = _digest(event)[:24]
        return self.store.append(event)

    def recover(self, context_at_failure: dict[str, Any],
                signals: dict[str, Any]) -> dict[str, Any]:
        detection = detect_crash(signals)
        topic_id = str(context_at_failure.get("topic_id", ""))
        if not detection["activate"]:
            return {"status": "NO_RECOVERY", "detection": detection, "restored_context": None}
        baseline = self.store.latest_stable_baseline(topic_id)
        if baseline is None:
            return {
                "status": "RECOVERY_BLOCKED_NO_STABLE_CHECKPOINT",
                "detection": detection,
                "restored_context": None,
                "failed_state_preserved": True,
            }
        stable_state = baseline["stable_state"]
        if _digest(stable_state) != baseline.get("stable_state_sha256"):
            raise ValueError("stable checkpoint integrity failure; refusing unsafe recovery")
        failed_state = copy.deepcopy(context_at_failure)
        restored = copy.deepcopy(stable_state["context"])
        failed_snapshot = {
            "context": failed_state,
            "context_sha256": _digest(failed_state),
            "crash_detection": detection,
        }
        recovery_event = {
            "record_type": "CRASH_RECOVERY_EVENT",
            "topic_id": topic_id,
            "recovered_from_checkpoint_id": baseline["checkpoint_id"],
            "restored_state": copy.deepcopy(stable_state),
            "restored_state_sha256": _digest(stable_state),
            "failed_state": failed_snapshot,
            "recovery_action": "RESTORE_PRE_INVESTIGATION_STABLE_STATE",
            "append_only": True,
        }
        saved = self.store.append(recovery_event)
        return {
            "status": "RECOVERED_TO_PRE_INVESTIGATION_STATE",
            "detection": detection,
            "restored_context": restored,
            "recovery_event_id": saved["event_sha256"][:24],
            "failed_state_preserved": True,
            "source_restored": restored.get("source_material") == stable_state["source_material"],
        }

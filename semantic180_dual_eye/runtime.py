"""Small, auditable dual-eye + epistemic recurrence proof of concept.

This is a symbolic software prototype, not a trained neural network, a sensory
device, or a historical reconstruction of Abulafia's method.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
import hashlib
import json
import re
from typing import Iterable


CHANNELS = {"SENSORY_REPORT", "INTELLECT", "NECESSITY", "TRUSTED_REPORT"}
STOPWORDS = {
    "את", "של", "על", "עם", "הוא", "היא", "זה", "זו", "גם", "כי",
    "the", "and", "of", "to", "in", "is", "a", "an",
}


class ContractError(ValueError):
    pass


@dataclass(frozen=True)
class EvidenceItem:
    evidence_id: str
    content: str
    source_ref: str
    channel: str
    source_verified: bool = False
    source_boundary: str = ""


class RightEye:
    """RSG-inspired evidence intake; preserves channel and source boundaries."""

    def inspect(self, items: Iterable[EvidenceItem]) -> list[dict]:
        result = []
        seen = set()
        for item in items:
            if not item.evidence_id or item.evidence_id in seen:
                raise ContractError("evidence IDs must be non-empty and unique")
            seen.add(item.evidence_id)
            if item.channel not in CHANNELS:
                raise ContractError(f"unknown evidence channel: {item.channel}")
            if not item.content.strip() or not item.source_ref.strip():
                raise ContractError("content and source_ref are required")
            result.append({
                **asdict(item),
                "intake_status": "SOURCE_VERIFIED" if item.source_verified else "UNVERIFIED",
                "knowledge_status": "CANDIDATE" if item.source_verified else "UNKNOWN",
            })
        return result


class LeftEye:
    """Logic eye: checks provenance, explicit contradiction and claim boundaries."""

    def inspect(self, evidence: list[dict]) -> dict:
        verified = [x for x in evidence if x["source_verified"]]
        unverified = [x for x in evidence if not x["source_verified"]]
        by_content: dict[str, set[str]] = {}
        for item in verified:
            normalized = re.sub(r"\s+", " ", item["content"].strip().lower())
            by_content.setdefault(normalized, set()).add(item["source_ref"])
        contradictions = []
        for item in verified:
            text = item["content"].lower()
            if text.startswith("not ") or text.startswith("לא "):
                positive = text[3:].strip() if text.startswith("not ") else text[3:].strip()
                for other in verified:
                    if other["evidence_id"] != item["evidence_id"] and other["content"].strip().lower() == positive:
                        contradictions.append([item["evidence_id"], other["evidence_id"]])
        return {
            "verified_evidence_ids": [x["evidence_id"] for x in verified],
            "unverified_evidence_ids": [x["evidence_id"] for x in unverified],
            "contradictions": contradictions,
            "logic_status": "VETO" if contradictions else ("BOUNDED" if verified else "INSUFFICIENT"),
            "source_groups": {k: sorted(v) for k, v in by_content.items()},
        }


class AbulafiaEpistemicLayer:
    """Experimental recurrence/combination layer; candidates never become facts."""

    @staticmethod
    def _terms(text: str) -> set[str]:
        words = re.findall(r"[\w\u0590-\u05FF'-]+", text.lower())
        return {w for w in words if len(w) > 1 and w not in STOPWORDS}

    def recur(self, verified_evidence: list[dict]) -> dict:
        if len(verified_evidence) < 2:
            return {
                "status": "INSUFFICIENT_REPETITION",
                "recurring_terms": [],
                "candidate": None,
                "epistemic_status": "UNKNOWN",
            }
        term_sources: dict[str, set[str]] = {}
        for item in verified_evidence:
            for term in self._terms(item["content"]):
                term_sources.setdefault(term, set()).add(item["evidence_id"])
        recurring = sorted(term for term, ids in term_sources.items() if len(ids) >= 2)
        if not recurring:
            return {
                "status": "NO_RECURRENT_TERMS",
                "recurring_terms": [],
                "candidate": None,
                "epistemic_status": "UNKNOWN",
            }
        candidate = {
            "kind": "RECURRENCE_CANDIDATE",
            "terms": recurring,
            "evidence_ids": sorted({eid for term in recurring for eid in term_sources[term]}),
            "statement": "Recurring terms detected across verified inputs: " + ", ".join(recurring),
        }
        return {
            "status": "CANDIDATE_GENERATED",
            "recurring_terms": recurring,
            "candidate": candidate,
            "epistemic_status": "INTERPRETATION_NOT_FACT",
        }


class DualEyeEpistemicRuntime:
    """Coordinates the two eyes and Abulafia-inspired epistemic candidate layer."""

    def __init__(self):
        self.right_eye = RightEye()
        self.left_eye = LeftEye()
        self.epistemic = AbulafiaEpistemicLayer()

    def execute(self, items: list[EvidenceItem]) -> dict:
        intake = self.right_eye.inspect(items)
        logic = self.left_eye.inspect(intake)
        verified = [x for x in intake if x["source_verified"]]
        recurrence = self.epistemic.recur(verified) if logic["logic_status"] != "VETO" else {
            "status": "BLOCKED_BY_LOGIC_VETO",
            "recurring_terms": [],
            "candidate": None,
            "epistemic_status": "UNKNOWN",
        }
        if logic["logic_status"] == "VETO":
            answer = {"status": "STOP", "known": [], "interpretations": [], "unknown": ["Contradictory verified inputs require source review."]}
        else:
            answer = {
                "status": "BOUNDED" if verified else "INSUFFICIENT",
                "known": [{"evidence_id": x["evidence_id"], "content": x["content"], "source_ref": x["source_ref"]} for x in verified],
                "interpretations": [recurrence["candidate"]] if recurrence["candidate"] else [],
                "unknown": [{"evidence_id": x["evidence_id"], "reason": "Source not verified"} for x in intake if not x["source_verified"]],
            }
        payload = {"intake": intake, "logic": logic, "epistemic": recurrence, "answer": answer}
        payload["trace_sha256"] = hashlib.sha256(json.dumps(payload, ensure_ascii=False, sort_keys=True).encode("utf-8")).hexdigest()
        return payload

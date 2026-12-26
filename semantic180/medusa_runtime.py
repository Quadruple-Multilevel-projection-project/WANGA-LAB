"""Source-bounded structural runtime for Semantic 180.

This is a software probe harness, not a trained neural network and not a semantic
interpreter. Expanded medusa identities remain PROPOSED/UNRESOLVED until sourced.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any

REGISTRY_DEFAULT = Path(__file__).resolve().parents[1] / "data" / "medusa_registry.v1.json"
ALLOWED_SERVERS = {
    "INGRESS_SERVER",
    "TERM_LOOKUP_SERVER",
    "EVIDENCE_SERVER",
    "ROUTER_SERVER",
    "CENTER_SELECTOR_SERVER",
    "STATE_LEDGER_SERVER",
    "EGRESS_SERVER",
}
MAX_ROUTE_LENGTH = 8


def canonical_json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def sha256_json(value: Any) -> str:
    return hashlib.sha256(canonical_json(value).encode("utf-8")).hexdigest()


class ContractError(ValueError):
    """Raised when a request violates the structural probe contract."""


class MedusaProbeRuntime:
    """Executes a deterministic, source-preserving structural probe."""

    def __init__(self, registry_path: Path = REGISTRY_DEFAULT, source_root: Path | None = None):
        self.registry_path = Path(registry_path)
        self.source_root = Path(source_root) if source_root else self.registry_path.resolve().parents[1]
        self.registry = json.loads(self.registry_path.read_text(encoding="utf-8"))
        defaults = self.registry["expanded_175"]["default_unit"]
        self.expanded = {
            medusa_id: {"medusa_id": medusa_id, **defaults}
            for medusa_id in self.registry["expanded_175"]["medusa_ids"]
        }
        source = self.registry["source_terms"]
        self.term_records = {}
        for number, term_id in enumerate(source["term_ids"], start=1):
            gate_id = next(
                item["gate_id"] for item in source["gate_ranges"]
                if item["first_term"] <= number <= item["last_term"]
            )
            self.term_records[term_id] = {
                "term_id": term_id,
                "source_ref": source["source_ref_pattern"].format(number=number),
                "gate_id": gate_id,
                "source_status": source["source_index_status"],
                "text_verification": source["text_verification"],
                "expanded_medusa_associations": [],
            }
        self._validate_registry()

    def _validate_registry(self) -> None:
        if len(self.expanded) != 175:
            raise ContractError("expanded registry must contain exactly 175 unique medusa IDs")
        expected = {f"MEDUSA_{n:03d}" for n in range(1, 176)}
        if set(self.expanded) != expected:
            raise ContractError("expanded medusa IDs must be MEDUSA_001 through MEDUSA_175")
        if len(self.term_records) != 175:
            raise ContractError("source layer must contain exactly 175 unique term IDs")
        if len(self.registry["baseline_14"]["shells"]) != 14:
            raise ContractError("preserved baseline must contain 14 gate shells")
        if self.registry["mappings"]["baseline_to_expanded"]:
            raise ContractError("no baseline-to-expanded mapping is source-authorized")
        if self.registry["mappings"]["term_to_expanded_medusa"]:
            raise ContractError("no term-to-expanded-medusa mapping is source-authorized")
        for item in self.expanded.values():
            if item["status"] != "PROPOSED" or item["semantic_status"] != "UNRESOLVED":
                raise ContractError("expanded units must remain explicitly unresolved")
            if item["purpose"] is not None or item["source_mappings"]:
                raise ContractError("expanded units must not contain invented semantic purposes/mappings")

    def _emit(self, events: list[dict[str, Any]], server_id: str, kind: str, **payload: Any) -> None:
        if server_id not in ALLOWED_SERVERS:
            raise ContractError(f"undeclared neural server: {server_id}")
        events.append({
            "seq": len(events) + 1,
            "server_id": server_id,
            "kind": kind,
            "status": "STRUCTURAL_PROBE_ONLY",
            **payload,
        })

    def execute(
        self,
        *,
        request_id: str,
        term_id: str,
        route: list[str],
        context_id: str,
        center_hint: str,
        candidate_priority: float,
    ) -> dict[str, Any]:
        """Run a non-semantic probe and stage a reversible routing-state proposal."""
        if not request_id or not context_id:
            raise ContractError("request_id and context_id are required")
        if term_id not in self.term_records:
            raise ContractError(f"unknown source term ID: {term_id}")
        if not route or len(route) > MAX_ROUTE_LENGTH:
            raise ContractError(f"route must contain 1..{MAX_ROUTE_LENGTH} medusae")
        if len(route) != len(set(route)):
            raise ContractError("route cycles/repeated medusa IDs are not allowed")
        if any(medusa_id not in self.expanded for medusa_id in route):
            raise ContractError("route contains an unregistered medusa ID")
        if center_hint not in route:
            raise ContractError("center_hint must be one of the explicitly supplied route candidates")
        if not 0.0 <= candidate_priority <= 1.0:
            raise ContractError("candidate_priority must be between 0 and 1")

        events: list[dict[str, Any]] = []
        self._emit(events, "INGRESS_SERVER", "request_accepted",
                   request_id=request_id, mode="STRUCTURAL_ONLY",
                   semantic_claims=False, term_id=term_id)
        term = self.term_records[term_id]
        source_path = self.source_root / term["source_ref"]
        if not source_path.is_file():
            raise ContractError(f"source record missing: {term['source_ref']}")
        source_text = source_path.read_text(encoding="utf-8")
        self._emit(events, "TERM_LOOKUP_SERVER", "source_record_loaded",
                   term_id=term_id, source_ref=term["source_ref"],
                   source_status=term["source_status"],
                   content_sha256=hashlib.sha256(source_text.encode("utf-8")).hexdigest())
        self._emit(events, "EVIDENCE_SERVER", "provenance_attached",
                   source_ref=term["source_ref"],
                   text_verification=term["text_verification"],
                   semantic_interpretation="NOT_PERFORMED")

        for medusa_id in route:
            unit = self.expanded[medusa_id]
            self._emit(events, "ROUTER_SERVER", "structural_handoff",
                       medusa_id=medusa_id,
                       medusa_status=unit["status"],
                       semantic_status=unit["semantic_status"],
                       payload_digest=sha256_json({"term_id": term_id, "context_id": context_id}))
        self._emit(events, "CENTER_SELECTOR_SERVER", "center_proposal_created",
                   context_id=context_id, candidate_medusa_ids=route,
                   proposed_center=center_hint,
                   selection_basis="EXPLICIT_CALLER_HINT_NOT_LEARNED")
        state_proposal = {
            "proposal_id": f"{request_id}:state-proposal:v1",
            "version": 1,
            "context_id": context_id,
            "route": route,
            "center_before": None,
            "center_candidate": center_hint,
            "weight_state": {
                "routing_priority": round(candidate_priority, 6),
                "interpretation": "EXPERIMENTAL_ROUTING_PARAMETER_ONLY",
            },
            "semantic_weighting_claim": False,
            "status": "PROPOSED_NOT_PROMOTED",
            "rollback_available": True,
        }
        self._emit(events, "STATE_LEDGER_SERVER", "candidate_state_persisted",
                   proposal=state_proposal,
                   rollback_snapshot={"version": 0, "center": None, "weight_state": None})
        result = {
            "request_id": request_id,
            "mode": "STRUCTURAL_ONLY",
            "term_id": term_id,
            "source_ref": term["source_ref"],
            "route": route,
            "proposed_center": center_hint,
            "state_proposal": state_proposal,
            "semantic_interpretation": "NOT_PERFORMED",
            "source_text_returned": False,
            "events": events,
        }
        snapshot_payload = {key: value for key, value in result.items() if key != "events"}
        result["snapshot_hash"] = sha256_json(snapshot_payload)
        self._emit(events, "EGRESS_SERVER", "response_emitted",
                   request_id=request_id, snapshot_hash=result["snapshot_hash"],
                   outcome="STRUCTURAL_PROBE_COMPLETE")
        return result

    @staticmethod
    def replay(runtime: "MedusaProbeRuntime", request: dict[str, Any], expected: dict[str, Any]) -> bool:
        actual = runtime.execute(**request)
        return canonical_json(actual) == canonical_json(expected)

    @staticmethod
    def rollback(proposal: dict[str, Any]) -> dict[str, Any]:
        """Return the explicit pre-proposal state; proposals are never auto-promoted."""
        if proposal.get("status") != "PROPOSED_NOT_PROMOTED":
            raise ContractError("only staged, unpromoted proposals can be rolled back")
        return {"version": 0, "center": None, "weight_state": None, "status": "ROLLED_BACK"}


def main() -> None:
    parser = argparse.ArgumentParser(description="Run a source-bounded Semantic 180 structural probe")
    parser.add_argument("--registry", type=Path, default=REGISTRY_DEFAULT)
    parser.add_argument("--source-root", type=Path, default=None)
    parser.add_argument("--request-id", default="probe-001")
    parser.add_argument("--term-id", default="TERM-001")
    parser.add_argument("--context-id", default="context-demo-001")
    parser.add_argument("--route", default="MEDUSA_001,MEDUSA_002")
    parser.add_argument("--center-hint", default="MEDUSA_002")
    parser.add_argument("--candidate-priority", type=float, default=0.6)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()

    runtime = MedusaProbeRuntime(args.registry, args.source_root)
    result = runtime.execute(
        request_id=args.request_id,
        term_id=args.term_id,
        route=[part.strip() for part in args.route.split(",") if part.strip()],
        context_id=args.context_id,
        center_hint=args.center_hint,
        candidate_priority=args.candidate_priority,
    )
    rendered = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered, end="")


if __name__ == "__main__":
    main()

"""Addressing primitives for the Semantic 180 continuous 360-degree field.

This module defines a representational coordinate system only. It does not
assert that semantic or ontological reality is intrinsically polar.
"""
from __future__ import annotations

from dataclasses import dataclass
import hashlib
import json
import math
from typing import Any


@dataclass(frozen=True)
class PointAddress:
    theta_deg: float
    rho: float
    depth: int = 0
    frame_id: str = "base-360"

    def normalized(self) -> "PointAddress":
        if not math.isfinite(self.theta_deg):
            raise ValueError("theta_deg must be finite")
        if not math.isfinite(self.rho) or not 0.0 <= self.rho <= 1.0:
            raise ValueError("rho must be finite and in [0, 1]")
        if self.depth < 0:
            raise ValueError("depth must be >= 0")
        if not self.frame_id:
            raise ValueError("frame_id must not be empty")
        theta = self.theta_deg % 360.0
        # Avoid representing 360 due to floating-point rounding.
        if theta >= 360.0:
            theta = 0.0
        return PointAddress(theta, self.rho, self.depth, self.frame_id)

    def stable_id(self, precision: int = 9) -> str:
        if precision < 0 or precision > 15:
            raise ValueError("precision must be between 0 and 15")
        p = self.normalized()
        payload = {
            "frame_id": p.frame_id,
            "theta_deg": round(p.theta_deg, precision),
            "rho": round(p.rho, precision),
            "depth": p.depth,
            "precision": precision,
        }
        digest = hashlib.sha256(
            json.dumps(payload, sort_keys=True, separators=(",", ":")).encode()
        ).hexdigest()[:20]
        return f"ap360:{digest}"

    def to_record(self, *, label: str = "", source_refs: list[str] | None = None,
                  graph_node_refs: list[str] | None = None,
                  truth_status: str = "UNKNOWN",
                  operational_state: str = "ABSTAIN",
                  resolution_level: str = "requested") -> dict[str, Any]:
        p = self.normalized()
        if truth_status not in {"SEMANTICS", "INTERPRETATION", "FALSEHOOD", "UNKNOWN"}:
            raise ValueError("invalid truth_status")
        if operational_state not in {"PASS", "ABSTAIN", "LOCK", "FAIL"}:
            raise ValueError("invalid operational_state")
        sources = list(source_refs or [])
        return {
            "point_id": p.stable_id(),
            "frame_id": p.frame_id,
            "kind": "point",
            "label": label,
            "address": {"theta_deg": p.theta_deg, "rho": p.rho, "depth": p.depth},
            "resolution": {"level": resolution_level, "precision": None,
                           "subdivision_depth": p.depth},
            "graph_node_refs": list(graph_node_refs or []),
            "relation_refs": [],
            "source_refs": sources,
            "truth_status": truth_status,
            "operational_state": operational_state,
            "provenance": {"source_refs": sources, "creation_method": "explicit-address",
                           "created_at": None, "version": "0.1.0"},
            "limits": ["Polar address is representational, not an ontological claim."],
            "unknowns": [],
        }


def polar_to_cartesian(address: PointAddress) -> tuple[float, float]:
    """Return a display projection; never use it to infer semantic relations."""
    p = address.normalized()
    radians = math.radians(p.theta_deg)
    return (p.rho * math.cos(radians), p.rho * math.sin(radians))

"""Minimal dual-topology event-candidate runtime.

This is a graph-logic prototype, not a physical or quantum simulator.
"""
from dataclasses import dataclass, asdict
from typing import Any

@dataclass(frozen=True)
class CircularWitness:
    witness_id: str
    anchor_id: str
    scope_id: str
    level: int
    valid_time: str
    container_id: str | None = None

@dataclass(frozen=True)
class YosherWitness:
    witness_id: str
    anchor_id: str
    scope_id: str
    path_id: str
    order_index: int
    valid_time: str
    direction: str
    operation_id: str

@dataclass(frozen=True)
class EventCandidate:
    event_id: str
    context_id: str
    scope_id: str
    valid_time: str
    circular_witness_ids: tuple[str, ...]
    yosher_witness_ids: tuple[str, ...]
    shared_anchor_ids: tuple[str, ...]
    source_refs: tuple[str, ...]
    epistemic_status: str = "EVENT_CANDIDATE"

def meet(circular, yosher, *, context_id, scope_id, valid_time, source_refs):
    """Create a candidate only if both topologies witness the same anchor, scope and time."""
    c = [x for x in circular if x.scope_id == scope_id and x.valid_time == valid_time]
    y = [x for x in yosher if x.scope_id == scope_id and x.valid_time == valid_time]
    shared = sorted({x.anchor_id for x in c} & {x.anchor_id for x in y})
    if not c or not y or not shared:
        raise ValueError("MEET_REQUIRES_SHARED_TOPOLOGY_WITNESS")
    if not context_id or not context_id.strip():
        raise ValueError("CONTEXT_REQUIRED")
    if not source_refs:
        raise ValueError("PROVENANCE_REQUIRED")
    return EventCandidate(
        event_id=f"event:{context_id}:{scope_id}:{valid_time}",
        context_id=context_id, scope_id=scope_id, valid_time=valid_time,
        circular_witness_ids=tuple(sorted(x.witness_id for x in c if x.anchor_id in shared)),
        yosher_witness_ids=tuple(sorted(x.witness_id for x in y if x.anchor_id in shared)),
        shared_anchor_ids=tuple(shared), source_refs=tuple(sorted(set(source_refs)))
    )

def observe(candidate: EventCandidate, *, logic_pass: bool, evidence_pass: bool, contradiction: bool = False) -> dict[str, Any]:
    """Observe a candidate; geometry alone cannot establish truth."""
    status = "DISPUTED" if contradiction else ("OBSERVED" if logic_pass and evidence_pass else "BLOCKED")
    return {
        "event": asdict(candidate),
        "observer": {"logic_eye":"PASS" if logic_pass else "FAIL",
                     "evidence_eye":"PASS" if evidence_pass else "FAIL",
                     "contradiction":contradiction},
        "epistemic_status":status,
        "promotion_note":"OBSERVED is not equivalent to primary-source or scientific verification."
    }

def recursive_rounds(initial_state: set[str], transforms: list[set[str]], *, max_depth: int = 5, stable_rounds: int = 2):
    """Bound recursive extraction and detect stable invariant sets."""
    if max_depth < 1 or stable_rounds < 1:
        raise ValueError("INVALID_RECURSION_LIMIT")
    state = set(initial_state)
    history = [sorted(state)]
    stable = 0
    for i, addition in enumerate(transforms[:max_depth], start=1):
        next_state = state | set(addition)
        stable = stable + 1 if next_state == state else 0
        state = next_state
        history.append(sorted(state))
        if stable >= stable_rounds:
            return {"state":sorted(state),"rounds":i,"stop_reason":"INVARIANT_SET_STABLE","history":history}
    return {"state":sorted(state),"rounds":len(history)-1,"stop_reason":"DEPTH_OR_INPUT_BUDGET","history":history}

"""Semantic 180 reference control layer. Standard-library only; deterministic prototype."""
from __future__ import annotations
from dataclasses import dataclass, field
from enum import Enum
from hashlib import sha256
import json
from typing import Iterable, Mapping


class Status(str, Enum):
    ACCEPTED = "ACCEPTED"
    CONTRADICTION = "CONTRADICTION"
    UNRESOLVED = "UNRESOLVED"
    ABSTAIN = "ABSTAIN"


@dataclass(frozen=True)
class Axiom:
    key: str
    statement: str


@dataclass(frozen=True)
class Relation:
    source: str
    relation: str
    target: str
    evidence_ref: str


class AxiomRegistry:
    """Immutable runtime axiom boundary. New relations live outside this registry."""
    __slots__ = ("_axioms", "_fingerprint", "_sealed")

    def __init__(self, axioms: Iterable[Axiom]):
        ordered = tuple(sorted(axioms, key=lambda a: a.key))
        if len({a.key for a in ordered}) != len(ordered):
            raise ValueError("duplicate axiom key")
        canonical = json.dumps([(a.key, a.statement) for a in ordered], ensure_ascii=False)
        object.__setattr__(self, "_axioms", ordered)
        object.__setattr__(self, "_fingerprint", sha256(canonical.encode()).hexdigest())
        object.__setattr__(self, "_sealed", True)

    def __setattr__(self, name: str, value: object) -> None:
        if getattr(self, "_sealed", False):
            raise AttributeError("FEK: axiom registry is immutable")
        object.__setattr__(self, name, value)

    @property
    def axioms(self) -> tuple[Axiom, ...]:
        return self._axioms

    @property
    def fingerprint(self) -> str:
        return self._fingerprint

    def add_axiom(self, axiom: Axiom) -> None:
        raise PermissionError("FEK: runtime axioms are immutable")


class RelationLedger:
    """Mutable knowledge extension that cannot mutate the axiom registry."""
    def __init__(self) -> None:
        self._relations: set[Relation] = set()

    def add(self, relation: Relation) -> None:
        if not relation.evidence_ref:
            raise ValueError("REL requires an evidence reference")
        self._relations.add(relation)

    @property
    def relations(self) -> tuple[Relation, ...]:
        return tuple(sorted(self._relations, key=lambda r: (r.source, r.relation, r.target)))


@dataclass(frozen=True)
class TermDefinition:
    term: str
    source_text: str
    source_meaning: str
    operational_meaning: str
    role: str
    boundaries: tuple[str, ...] = ()
    version: str = "0.1.0"


@dataclass(frozen=True)
class Claim:
    subject: str
    predicate: str
    value: str
    source_ref: str | None
    boundary: str | None
    inference_steps: tuple[str, ...] = ()
    candidate_model: str = "deterministic-fixture"


@dataclass(frozen=True)
class Decision:
    status: Status
    claim: Claim
    reasons: tuple[str, ...]
    provenance: Mapping[str, object] = field(default_factory=dict)


class EvidenceAuthority:
    """Checks candidates; it does not generate candidate claims."""
    def __init__(self, axioms: AxiomRegistry):
        self.axioms = axioms
        self._claims: list[Claim] = []

    def evaluate(self, claim: Claim) -> Decision:
        if not claim.source_ref or not claim.boundary:
            return Decision(Status.UNRESOLVED, claim,
                            ("Missing source reference or declared boundary; preserve unknown.",))
        conflicts = [c for c in self._claims
                     if c.subject == claim.subject and c.predicate == claim.predicate
                     and c.value != claim.value]
        provenance = {
            "source_ref": claim.source_ref,
            "boundary": claim.boundary,
            "inference_steps": list(claim.inference_steps),
            "candidate_model": claim.candidate_model,
            "axiom_fingerprint": self.axioms.fingerprint,
        }
        if conflicts:
            return Decision(Status.CONTRADICTION, claim,
                            (f"Conflicts with {len(conflicts)} previously recorded claim(s).",), provenance)
        self._claims.append(claim)
        return Decision(Status.ACCEPTED, claim, ("Source and boundary present; no recorded contradiction.",), provenance)


def flatten_concept_tree(root: object) -> list[tuple[int, object]]:
    """Iterative depth-first walk: no configured semantic depth cap; cycles are guarded."""
    output: list[tuple[int, object]] = []
    stack: list[tuple[int, object, frozenset[int]]] = [(0, root, frozenset())]
    while stack:
        depth, node, ancestors = stack.pop()
        output.append((depth, node if not isinstance(node, (list, tuple)) else type(node).__name__))
        if isinstance(node, (list, tuple)):
            ident = id(node)
            if ident in ancestors:
                output[-1] = (depth, "CYCLE")
                continue
            next_ancestors = ancestors | {ident}
            for child in reversed(node):
                stack.append((depth + 1, child, next_ancestors))
    return output


def run_pipeline(candidate: Claim, authority: EvidenceAuthority) -> Decision:
    """Candidate generation is external; this function only submits it for validation."""
    return authority.evaluate(candidate)

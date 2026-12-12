"""Deterministic, source-bounded directed graph over the canonical wiki JSON.

This module is a knowledge-graph engine. It does not implement a neural network,
assign weights, infer relations, or rewrite canonical source data.
"""
from __future__ import annotations

from collections import deque
from dataclasses import dataclass
from typing import Any, Iterable, Mapping, Optional


@dataclass(frozen=True)
class GraphIssue:
    code: str
    message: str
    object_id: Optional[str] = None
    severity: str = "ERROR"


@dataclass(frozen=True)
class RelationProposal:
    source: str
    relation_type: str
    target: str
    status: str
    source_refs: tuple[str, ...] = ()
    scope: Optional[str] = None
    limitations: Optional[str] = None


class GraphValidationError(ValueError):
    def __init__(self, issues: Iterable[GraphIssue]):
        self.issues = tuple(issues)
        super().__init__("; ".join(f"{x.code}: {x.message}" for x in self.issues))


class Graph:
    """Immutable-in-practice graph view; updates return a new Graph instance."""

    def __init__(
        self,
        articles_document: Mapping[str, Any],
        relations_document: Mapping[str, Any],
    ) -> None:
        self.articles_document = dict(articles_document)
        self.relations_document = dict(relations_document)
        self.articles = tuple(articles_document.get("articles", ()))
        self.edges = tuple(relations_document.get("edges", ()))
        self.relation_types = frozenset(
            item.get("type")
            for item in relations_document.get("relation_types", ())
            if isinstance(item, Mapping) and item.get("type")
        )
        self._nodes: dict[str, Mapping[str, Any]] = {}
        self._duplicate_node_ids: set[str] = set()
        for article in self.articles:
            if not isinstance(article, Mapping):
                continue
            node_id = article.get("id")
            if not isinstance(node_id, str) or not node_id:
                continue
            if node_id in self._nodes:
                self._duplicate_node_ids.add(node_id)
            else:
                self._nodes[node_id] = article

    @classmethod
    def from_documents(
        cls,
        articles_document: Mapping[str, Any],
        relations_document: Mapping[str, Any],
    ) -> "Graph":
        return cls(articles_document, relations_document)

    @property
    def node_ids(self) -> tuple[str, ...]:
        return tuple(self._nodes.keys())

    def get_node(self, node_id: str) -> Optional[Mapping[str, Any]]:
        return self._nodes.get(node_id)

    def outgoing(
        self, node_id: str, relation_type: Optional[str] = None
    ) -> tuple[Mapping[str, Any], ...]:
        return tuple(
            edge for edge in self.edges
            if edge.get("from") == node_id
            and (relation_type is None or edge.get("type") == relation_type)
        )

    def incoming(
        self, node_id: str, relation_type: Optional[str] = None
    ) -> tuple[Mapping[str, Any], ...]:
        return tuple(
            edge for edge in self.edges
            if edge.get("to") == node_id
            and (relation_type is None or edge.get("type") == relation_type)
        )

    def neighbors(
        self, node_id: str, relation_types: Optional[Iterable[str]] = None
    ) -> tuple[str, ...]:
        allowed = None if relation_types is None else frozenset(relation_types)
        found = []
        for edge in self.outgoing(node_id):
            if allowed is None or edge.get("type") in allowed:
                target = edge.get("to")
                if isinstance(target, str) and target not in found:
                    found.append(target)
        return tuple(found)

    def shortest_path(
        self,
        start: str,
        goal: str,
        relation_types: Optional[Iterable[str]] = None,
    ) -> Optional[tuple[str, ...]]:
        """Return a directed shortest path; never traverse an untyped relation."""
        if start not in self._nodes or goal not in self._nodes:
            return None
        if start == goal:
            return (start,)
        allowed = None if relation_types is None else frozenset(relation_types)
        queue = deque([(start,)])
        visited = {start}
        while queue:
            path = queue.popleft()
            for edge in self.outgoing(path[-1]):
                edge_type = edge.get("type")
                target = edge.get("to")
                if allowed is not None and edge_type not in allowed:
                    continue
                if target not in self._nodes or target in visited:
                    continue
                next_path = path + (target,)
                if target == goal:
                    return next_path
                visited.add(target)
                queue.append(next_path)
        return None

    def propose_relation(self, proposal: RelationProposal) -> "Graph":
        """Return a new graph with one explicitly proposed edge.

        No inference or endpoint creation occurs. A caller must provide both
        existing endpoints, a declared relation type and an explicit status.
        """
        issues = []
        if proposal.source not in self._nodes:
            issues.append(GraphIssue("MISSING_SOURCE_NODE", proposal.source))
        if proposal.target not in self._nodes:
            issues.append(GraphIssue("MISSING_TARGET_NODE", proposal.target))
        if proposal.relation_type not in self.relation_types:
            issues.append(GraphIssue("UNKNOWN_RELATION_TYPE", proposal.relation_type))
        if not proposal.status.strip():
            issues.append(GraphIssue("MISSING_RELATION_STATUS", "status is required"))
        if issues:
            raise GraphValidationError(issues)

        edge = {
            "from": proposal.source,
            "type": proposal.relation_type,
            "to": proposal.target,
            "status": proposal.status,
        }
        if proposal.source_refs:
            edge["source_refs"] = list(proposal.source_refs)
        if proposal.scope is not None:
            edge["scope"] = proposal.scope
        if proposal.limitations is not None:
            edge["limitations"] = proposal.limitations

        updated_relations = dict(self.relations_document)
        updated_relations["edges"] = list(self.edges) + [edge]
        return Graph(self.articles_document, updated_relations)

    def validate(self) -> tuple[GraphIssue, ...]:
        issues: list[GraphIssue] = []

        if self.articles_document.get("schema_version") is None:
            issues.append(GraphIssue("MISSING_ARTICLE_SCHEMA_VERSION",
                                     "articles.json has no schema_version"))
        if self.relations_document.get("schema_version") is None:
            issues.append(GraphIssue("MISSING_RELATION_SCHEMA_VERSION",
                                     "relations.json has no schema_version"))

        for node_id in sorted(self._duplicate_node_ids):
            issues.append(GraphIssue("DUPLICATE_NODE_ID",
                                     f"duplicate article id: {node_id}", node_id))

        seen_edges: set[tuple[Any, Any, Any]] = set()
        for index, edge in enumerate(self.edges):
            if not isinstance(edge, Mapping):
                issues.append(GraphIssue("INVALID_EDGE", f"edge {index} is not an object"))
                continue
            source = edge.get("from")
            target = edge.get("to")
            relation_type = edge.get("type")
            status = edge.get("status")
            edge_id = edge.get("id", f"edge[{index}]")

            if source not in self._nodes:
                issues.append(GraphIssue("DANGLING_SOURCE",
                                         f"{edge_id}: source node {source!r} does not exist",
                                         str(edge_id)))
            if target not in self._nodes:
                issues.append(GraphIssue("DANGLING_TARGET",
                                         f"{edge_id}: target node {target!r} does not exist",
                                         str(edge_id)))
            if relation_type not in self.relation_types:
                issues.append(GraphIssue("UNDECLARED_RELATION_TYPE",
                                         f"{edge_id}: relation type {relation_type!r} is undeclared",
                                         str(edge_id)))
            if not isinstance(status, str) or not status.strip():
                issues.append(GraphIssue("MISSING_EDGE_STATUS",
                                         f"{edge_id}: explicit status is required",
                                         str(edge_id)))

            key = (source, relation_type, target)
            if key in seen_edges:
                issues.append(GraphIssue("DUPLICATE_EDGE",
                                         f"duplicate directed edge {key!r}", str(edge_id)))
            seen_edges.add(key)

        issues.extend(self._validate_snapshot())
        return tuple(issues)

    def _validate_snapshot(self) -> list[GraphIssue]:
        issues: list[GraphIssue] = []
        metadata = [
            article.get("page_metadata")
            for article in self.articles
            if isinstance(article, Mapping)
        ]
        if not metadata:
            return [GraphIssue("MISSING_SNAPSHOT_METADATA",
                               "no article page_metadata records found")]

        required = (
            "snapshot_id",
            "cycle_id",
            "catalog_version",
            "terms_extracted_to_date",
            "term_snapshot",
        )
        baseline = metadata[0]
        for field in required:
            if field not in baseline:
                issues.append(GraphIssue("MISSING_SNAPSHOT_FIELD",
                                         f"page_metadata missing {field}", field))
        for index, item in enumerate(metadata[1:], start=1):
            for field in required:
                if item.get(field) != baseline.get(field):
                    issues.append(GraphIssue(
                        "SNAPSHOT_MISMATCH",
                        f"article metadata record {index} differs in {field}",
                        str(index),
                    ))
                    break

        term_ids = baseline.get("term_snapshot")
        if isinstance(term_ids, list):
            if len(term_ids) != baseline.get("terms_extracted_to_date"):
                issues.append(GraphIssue(
                    "SNAPSHOT_COUNT_MISMATCH",
                    "term_snapshot length differs from terms_extracted_to_date",
                ))
            article_ids = set(self._nodes)
            snapshot_ids = set(term_ids)
            if article_ids != snapshot_ids:
                missing = sorted(article_ids - snapshot_ids)
                extra = sorted(snapshot_ids - article_ids)
                issues.append(GraphIssue(
                    "SNAPSHOT_ID_MISMATCH",
                    f"snapshot/catalog IDs differ; absent from snapshot={missing}; "
                    f"absent from catalog={extra}",
                ))
        return issues

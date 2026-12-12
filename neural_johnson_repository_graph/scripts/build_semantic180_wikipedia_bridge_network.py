"""Build the third Semantic 180 network from the versioned Logic Wiki catalog.

Only catalog-declared article relations and source references are imported.
Article cross-links remain EDITORIAL_RELATION_CANDIDATE, never entailment.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path

SCHEMA = "semantic180-wikipedia-bridge-network/0.1"
NETWORK_ID = "semantic180:network:wikipedia-bridge:0.1"
FIELD_ID = "semantic180:field:360"
WIKI_CATALOG = "logic_wiki/data/articles.json"
TAXONOMY = "logic_wiki/data/fractal_taxonomy.json"
POINT_PREFIX = "J360-P"
WEIGHT_INITIALIZER = 1.0


def build_network(root: Path | str = ".") -> dict:
    root = Path(root)
    catalog = json.loads((root / WIKI_CATALOG).read_text(encoding="utf-8"))
    taxonomy_path = root / TAXONOMY
    taxonomy = json.loads(taxonomy_path.read_text(encoding="utf-8")) if taxonomy_path.exists() else {}
    articles = catalog.get("articles", [])
    article_by_id = {a["id"]: a for a in articles}
    if len(article_by_id) != len(articles):
        raise ValueError("Duplicate article IDs in Logic Wiki catalog")

    nodes = [{
        "node_id": NETWORK_ID,
        "node_type": "WIKIPEDIA_BRIDGE_NETWORK",
        "status": "BUILT_FROM_VERSIONED_LOCAL_WIKI_CATALOG"
    }, {
        "node_id": "semantic180:wiki:logic-catalog",
        "node_type": "WIKI_CATALOG",
        "catalog_path": WIKI_CATALOG,
        "catalog_schema": catalog.get("schema_version"),
        "article_count": len(articles)
    }, {
        "node_id": "semantic180:field:360",
        "node_type": "ABSTRACT_FIELD_INTERFACE",
        "field_id": FIELD_ID,
        "point_count": 360,
        "mapping_status": "SEMANTIC_ASSIGNMENTS_UNRESOLVED"
    }, {
        "node_id": "semantic180:private-graph-registry:360",
        "node_type": "PRIVATE_GRAPH_REGISTRY_INTERFACE",
        "graph_count": 360,
        "mapping_status": "ARTICLE_TO_PRIVATE_GRAPH_MAPPING_UNRESOLVED"
    }, {
        "node_id": "semantic180:weight-network:private-graphs",
        "node_type": "PRIVATE_GRAPH_WEIGHT_NETWORK_INTERFACE",
        "weight_scope": "PER_ARTICLE_RELATION_OCCURRENCE",
        "training_status": "NOT_TRAINED"
    }]

    for i in range(360):
        nodes.append({
            "node_id": f"{POINT_PREFIX}{i:03d}",
            "node_type": "ABSTRACT_POINT_REFERENCE",
            "field_id": FIELD_ID,
            "private_graph_id": f"J360-NET-{i:03d}",
            "semantic_mapping": "UNASSIGNED"
        })

    source_ids = sorted({sid for a in articles for sid in a.get("sources", [])})
    for sid in source_ids:
        nodes.append({
            "node_id": f"wiki-source:{sid}",
            "node_type": "SOURCE_REFERENCE",
            "source_key": sid,
            "resolution_status": "CATALOG_KEY_ONLY"
        })

    for article in articles:
        nodes.append({
            "node_id": f"wiki:{article['id']}",
            "node_type": "WIKI_CONCEPT",
            "title": article.get("title"),
            "category": article.get("category"),
            "kind": article.get("kind"),
            "epistemic_status": article.get("status"),
            "scope_note": article.get("scope_note"),
            "definition": article.get("definition"),
            "catalog_path": WIKI_CATALOG
        })

    edges = []
    seen = set()

    def add_edge(source, target, relation, evidence, status):
        key = (source, target, relation)
        if key in seen:
            return
        seen.add(key)
        edge_id = f"WBR-{len(edges):06d}"
        edges.append({
            "edge_id": edge_id,
            "source": source,
            "target": target,
            "relation": relation,
            "direction": "DIRECTED",
            "evidence_ref": evidence,
            "epistemic_status": status,
            "weight": {
                "value": WEIGHT_INITIALIZER,
                "meaning": "NEUTRAL_UNTRAINED_ROUTING_INITIALIZER",
                "status": "INITIALIZER",
                "trained": False,
                "scope_id": f"weight:{edge_id}"
            }
        })

    add_edge(NETWORK_ID, "semantic180:wiki:logic-catalog",
             "CONTAINS_CATALOG", WIKI_CATALOG, "STRUCTURAL")
    add_edge(NETWORK_ID, "semantic180:field:360",
             "INTERFACES_WITH_ABSTRACT_FIELD", "UPOS_V0_1", "ARCHITECTURAL_INTERFACE")
    add_edge(NETWORK_ID, "semantic180:private-graph-registry:360",
             "INTERFACES_WITH_PRIVATE_GRAPH_REGISTRY", "UPOS_V0_1", "ARCHITECTURAL_INTERFACE")
    add_edge(NETWORK_ID, "semantic180:weight-network:private-graphs",
             "INTERFACES_WITH_WEIGHT_NETWORK", "UPOS_V0_1", "ARCHITECTURAL_INTERFACE")
    add_edge("semantic180:wiki:logic-catalog", NETWORK_ID,
             "CATALOG_MEMBER_OF", WIKI_CATALOG, "STRUCTURAL")

    for article in articles:
        aid = f"wiki:{article['id']}"
        add_edge("semantic180:wiki:logic-catalog", aid,
                 "HAS_ARTICLE", WIKI_CATALOG, "STRUCTURAL")
        for sid in article.get("sources", []):
            add_edge(aid, f"wiki-source:{sid}", "REFERENCES_SOURCE_KEY",
                     WIKI_CATALOG, "SOURCE_REFERENCE_KEY_UNRESOLVED")
        for target_id in article.get("relations", []):
            if target_id in article_by_id:
                add_edge(aid, f"wiki:{target_id}",
                         "EDITORIAL_RELATION_CANDIDATE",
                         WIKI_CATALOG, "CANDIDATE_NOT_ENTAILMENT")
            else:
                raise ValueError(f"Dangling article relation: {article['id']} -> {target_id}")

    taxonomy_nodes = {n["id"]: n for n in taxonomy.get("nodes", [])}
    for source_id, record in taxonomy_nodes.items():
        for target_id in record.get("relation_ids", []):
            if target_id in article_by_id:
                add_edge(f"wiki:{source_id}", f"wiki:{target_id}",
                         "TAXONOMY_RELATION_CANDIDATE",
                         TAXONOMY, "CANDIDATE_NOT_ENTAILMENT")

    unresolved = [{
        "bridge_id": f"UNMAPPED-WIKI-{a['id']}",
        "wiki_node_id": f"wiki:{a['id']}",
        "candidate_point_ids": [],
        "candidate_private_graph_ids": [],
        "status": "UNMAPPED_REQUIRES_SOURCE_BACKED_CROSSWALK"
    } for a in articles]

    return {
        "schema_version": SCHEMA,
        "network_id": NETWORK_ID,
        "status": "BUILT_SPARSE_WIKI_BRIDGE_SCAFFOLD",
        "inputs": {
            "wiki_catalog": WIKI_CATALOG,
            "taxonomy": TAXONOMY if taxonomy else None,
            "catalog_schema": catalog.get("schema_version"),
            "taxonomy_schema": taxonomy.get("schema_version")
        },
        "integration": {
            "first_network": "semantic180:field:360",
            "second_network": "semantic180:weight-network:private-graphs",
            "private_graph_registry": "semantic180:private-graph-registry:360",
            "semantic_crosswalk_status": "UNRESOLVED"
        },
        "nodes": nodes,
        "edges": edges,
        "unmapped_crosswalks": unresolved,
        "weight_policy": {
            "initial_value": WEIGHT_INITIALIZER,
            "meaning": "NEUTRAL_UNTRAINED_ROUTING_INITIALIZER_ONLY",
            "learned_weights": False,
            "training_requires": [
                "approved_source_grounded_training_pairs",
                "explicit_relation_specific_objective",
                "loss_and_negative_examples",
                "held_out_evaluation",
                "review_and_versioned_approval"
            ]
        },
        "invariants": [
            "WIKI_CATALOG_LINKS_ARE_NOT_LOGICAL_ENTAILMENT",
            "NO_AUTOMATIC_ARTICLE_TO_POINT_ASSIGNMENT",
            "NO_AUTOMATIC_ARTICLE_TO_PRIVATE_GRAPH_ASSIGNMENT",
            "UNKNOWN_CROSSWALKS_REMAIN_UNMAPPED",
            "WEIGHT_SCOPE_IS_PER_EDGE_OCCURRENCE",
            "NO_ALL_TO_ALL_EDGES"
        ],
        "counts": {
            "articles": len(articles),
            "source_keys": len(source_ids),
            "abstract_point_references": 360,
            "edges": len(edges),
            "unmapped_article_crosswalks": len(unresolved)
        }
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=".")
    parser.add_argument("--output", default="neural_johnson_repository_graph/output/semantic180_wikipedia_bridge_network.json")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    network = build_network(root)
    output = (root / args.output).resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(network, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": network["status"], **network["counts"], "output": str(output)}, ensure_ascii=False))


if __name__ == "__main__":
    main()

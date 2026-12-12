"""CLI validator for the canonical Johnson graph JSON files."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .graph import Graph


def load_json(path: Path):
    with path.open("r", encoding="utf-8") as stream:
        return json.load(stream)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Validate the Johnson source-bounded graph.")
    parser.add_argument("--root", type=Path, default=Path.cwd())
    args = parser.parse_args(argv)

    wiki_root = args.root / "johnson_axiom_wiki"
    articles_path = wiki_root / "data" / "articles.json"
    relations_path = wiki_root / "data" / "relations.json"

    missing = [str(path) for path in (articles_path, relations_path) if not path.is_file()]
    if missing:
        print(json.dumps({"status": "FAIL", "missing_files": missing}, ensure_ascii=False, indent=2))
        return 2

    try:
        articles = load_json(articles_path)
        relations = load_json(relations_path)
    except (json.JSONDecodeError, OSError) as exc:
        print(json.dumps({"status": "FAIL", "error": str(exc)}, ensure_ascii=False, indent=2))
        return 2

    graph = Graph.from_documents(articles, relations)
    issues = graph.validate()
    report = {
        "status": "PASS" if not issues else "FAIL",
        "node_count": len(graph.node_ids),
        "edge_count": len(graph.edges),
        "declared_relation_type_count": len(graph.relation_types),
        "issues": [
            {
                "code": issue.code,
                "severity": issue.severity,
                "object_id": issue.object_id,
                "message": issue.message,
            }
            for issue in issues
        ],
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if not issues else 1


if __name__ == "__main__":
    sys.exit(main())

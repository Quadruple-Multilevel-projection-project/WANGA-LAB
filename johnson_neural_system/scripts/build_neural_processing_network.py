#!/usr/bin/env python3
"""Build the processing-network projection from canonical source graph output."""
from __future__ import annotations

import argparse
import importlib.util
import json
from pathlib import Path


def load_module(path: Path):
    spec = importlib.util.spec_from_file_location("neural_processing_network", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=".")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    base = root / "johnson_neural_system"
    config = json.loads((base / "config/weight_blocks_14.json").read_text(encoding="utf-8"))
    source_graph = json.loads((base / "output/source_network.json").read_text(encoding="utf-8"))
    engine = load_module(base / "engine/neural_processing_network.py")
    topology = engine.build_topology(config, source_graph)

    output_dir = base / "output"
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "neural_processing_network.json"
    output_path.write_text(json.dumps(topology, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    report = {
        "status": topology["status"],
        "block_count": topology["block_count"],
        "term_reference_count": topology["term_reference_count"],
        "node_count": len(topology["nodes"]),
        "edge_count": len(topology["edges"]),
        "source_graph_node_count": topology["source_graph_node_count"],
        "output": str(output_path),
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

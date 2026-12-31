"""Command-line runner for the Semantic 180 recursive cognition prototype."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from semantic180.self_cognition import AppendOnlyCheckpointStore, process_turn
from semantic180.reflection_provider import OpenAICompatibleReflectionEngine


def main() -> int:
    parser = argparse.ArgumentParser(description="Run a source-bounded Semantic 180 cognition turn.")
    parser.add_argument("--input", required=True, help="JSON file with context and signals")
    parser.add_argument("--store", default="semantic180_checkpoints.jsonl", help="append-only checkpoint JSONL path")
    args = parser.parse_args()

    payload = json.loads(Path(args.input).read_text(encoding="utf-8"))
    if not isinstance(payload, dict) or not isinstance(payload.get("context"), dict) or not isinstance(payload.get("signals"), dict):
        parser.error("input JSON must contain object fields: context and signals")
    engine = OpenAICompatibleReflectionEngine.from_env()
    result = process_turn(
        payload["context"], payload["signals"],
        AppendOnlyCheckpointStore(args.store), engine,
    )
    json.dump(result, sys.stdout, ensure_ascii=False, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

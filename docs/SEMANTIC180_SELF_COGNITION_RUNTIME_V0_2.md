# Semantic 180 Self-Cognition Runtime — implementation notes

Status: executable prototype implemented on `feature/semantic180-self-cognition-envelopes-v0-1`; not merged to main and not connected to the live ChatGPT conversation runtime.

## Runtime components

- `semantic180/self_cognition.py`: two-envelope orchestrator, source snapshot/hash, strict output validation, layered nested-envelope construction, bounded reflection loop, append-only checkpoints.
- `semantic180/reflection_provider.py`: configurable OpenAI-compatible Chat Completions adapter. The provider is host-configured; credentials are never stored in the repository.
- `semantic180/run_self_cognition.py`: command-line entry point.
- `tests/test_self_cognition.py` and `tests/test_reflection_provider.py`: deterministic contract and adapter tests.
- `.github/workflows/semantic180-self-cognition.yml`: CI test runner.

## What the runtime now produces

A completed checkpoint contains distinct nested layers, in this order:

1. `source_content`: source items and a SHA-256 fingerprint.
2. `representation`: the current graph, diagram, text, or other representation.
3. `logical_analytic_relations`: relations with source IDs and an explicit ESTABLISHED / PARTIAL / UNKNOWN status.
4. `abstract_understanding`: abstract structures linked to relation IDs.
5. `ontology`: DEFERRED until relations are established; even then only CANDIDATES_ONLY, never canonical ontology decisions.

The validator rejects unknown source IDs, invalid relation references, ontology candidates without established relations, missing output fields, and source mutation during a reflection cycle. UNKNOWN values are retained. A new checkpoint links to the prior checkpoint; it does not replace it. Reflection is bounded to three cycles.

## Run locally

Set a model and, for the OpenAI endpoint, an API key. A compatible local endpoint can be used by setting its base URL.

```bash
export SEMANTIC180_MODEL="your-model"
export SEMANTIC180_API_BASE_URL="https://api.openai.com/v1"
export SEMANTIC180_API_KEY="your-key"
python -m semantic180.run_self_cognition --input task.json --store data/checkpoints.jsonl
```

Example `task.json`:

```json
{
  "context": {
    "topic_id": "example-topic",
    "source_material": [
      {"source_id": "source-1", "content": "Paste the exact source text here", "version": "v1"}
    ],
    "representation": {"kind": "diagram", "description": "Describe the current representation"},
    "current_interpretation": "Separate interpretation from source",
    "unknowns": ["A detail not yet established"]
  },
  "signals": {
    "semantic_boundary_unresolved": true
  }
}
```

If `SEMANTIC180_MODEL` is absent, the CLI runs the insufficiency gate and returns `ACTIVATED_PENDING_REFLECTION_ENGINE` rather than pretending that reflection occurred. The checkpoint path is append-only JSONL; protect it as source-bearing project data.

## Boundaries

This is an executable orchestration and validation prototype. It does not itself establish that an LLM's abstract interpretation is correct, does not train model weights, and does not make this code execute inside ChatGPT automatically. A provider call plus passing tests demonstrates the software path, not proof of cognition. Human review remains required for ontology acceptance and any consequential action.

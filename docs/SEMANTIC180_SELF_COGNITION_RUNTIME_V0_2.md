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


## Crash detection and recovery envelope — v0.3 extension

A third, separate continuity envelope is implemented in `semantic180/crash_recovery.py`.

- Before a deep investigation, the caller captures an explicit stable context with `CrashRecoveryEnvelope.capture_before_investigation(context)`. If the runtime is already inside an investigation, pass the earlier state as `recovery_baseline_context`; do not snapshot the already-degraded state and call it the baseline.
- The baseline contains the exact source material, current stage, active envelope, representation, nested envelopes, and UNKNOWN values. It is stored as an append-only, hash-verified event.
- Crash detection activates on any hard signal (terminal envelope failure, source/representation collapse, broken provenance, invariant violation, unrecoverable provider error, or explicit user report of semantic collapse) or at least two soft signals.
- The runtime detects terminal recursive non-progress when the final two reflection cycles have identical signatures and the status remains PARTIAL.
- Recovery appends a separate event containing both the failed state and the stable state, then returns a copy of the pre-investigation context. It does not delete, overwrite, or continue reasoning from the failed state.
- If no stable baseline exists or the recovery log fails integrity verification, recovery fails closed. It must not guess a state to restore.

Example:
```python
from semantic180.crash_recovery import CrashRecoveryEnvelope, CrashRecoveryStore
from semantic180.self_cognition import AppendOnlyCheckpointStore, process_turn

recovery = CrashRecoveryEnvelope(CrashRecoveryStore("data/recovery.jsonl"))
result = process_turn(
    investigation_context,
    signals,
    AppendOnlyCheckpointStore("data/cognition.jsonl"),
    reflection_engine,
    recovery_envelope=recovery,
    recovery_baseline_context=pre_investigation_context,
)
```

## Two-eye / Rasag configuration boundary

Secondbrain's existing architecture records two distinct channels: the right eye is labelled Rasag and is described as four roots of cognition, source checking, and determination; the left eye is based on *M words of Logic* and checks term form, sentence structure, name-relations, and inference. Bat Ein observes the traces of both and has no authority to rewrite source material.

Important source limitation: the existing Secondbrain record for the Rasag eye (document 1009) says it was built from a Google Search/conversation PDF containing synthesis and diagrams, not from a verified primary edition. The four roots are not enumerated in the accessible record. The Library search did not locate a file with the exact recorded title `רסג - Google Search(1).pdf`; the similarly named `לוגיקה נוירונית - Google Search(1) (1).PDF` contains Abulafia material and is not substituted for the Rasag source. Therefore the Rasag four-root logic remains SOURCE_PENDING / UNKNOWN. No roots or decision rules are invented. The recovery envelope can protect a future Rasag extraction from collapse, but it does not certify the extraction itself.

## Verification boundary

The new recovery tests cover stable pre-investigation capture, hard and soft crash triggers, restoring the explicit earlier state, preservation of the failed state, append-only behavior, and tamper detection. Passing tests validates these software contracts only; it does not prove semantic correctness or connect the repository runtime to the live ChatGPT turn loop.

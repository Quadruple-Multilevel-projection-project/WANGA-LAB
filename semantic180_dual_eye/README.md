# Semantic 180 — Dual-Eye Epistemic Prototype v0.1

**Branch:** `model1/semantic-180-dual-eye-epistemic-poc-v0.1`  
**Parent:** `model2/semantic-180-architecture-v0.1`  
**Status:** experimental, non-canonical proof of concept.

## What was cloned

This branch starts from the existing Model 2 structural prototype without modifying its source files. It retains the 14 provisional gate shells, 175 term records, 175 unresolved medusa IDs, deterministic structural runtime, existing tests and audit records.

## New Model 1 experiment

- **Right eye:** RSG-inspired evidence intake. Preserves evidence channel, source reference, source verification state and source boundary.
- **Left eye:** logic checks provenance, insufficient evidence and a limited explicit contradiction pattern. A veto blocks epistemic candidate generation.
- **Abulafia-inspired epistemic layer:** repeats and combines terms across at least two verified inputs. It emits a candidate explicitly marked interpretation, never a source fact.
- **Answer boundary:** only source-verified input is listed as known. Unverified input remains unknown. Candidate recurrence is kept in a separate interpretation field.
- **Trace:** each result includes a SHA-256 trace digest.

## Important limits

This is a small symbolic software experiment, not a trained model, autonomous sensory system, complete Abulafia implementation, or proof of epistemic learning. `SENSORY_REPORT` is a declared input category; this software does not itself perceive the world or verify the truth of a user's observation. `source_verified=True` is an explicit caller assertion, not automatic source authentication. Contradiction detection is deliberately narrow and is not a general natural-language logic engine. Recurrence is lexical overlap, not proof that two passages mean the same thing.

The original Medusa registry remains unresolved: no invented mapping from the 175 terms to the 175 expanded medusa IDs is added.

## Run

```bash
python -m unittest discover -s tests -p 'test_semantic180_dual_eye.py' -v
```

## Acceptance target

All six tests should pass. Passing them establishes only the stated prototype contracts, not full Semantic 180 operation.

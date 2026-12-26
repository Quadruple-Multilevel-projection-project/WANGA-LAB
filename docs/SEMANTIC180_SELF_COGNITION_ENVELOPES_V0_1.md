# Semantic 180 — Self-Cognition Envelopes v0.1

Status: Implemented as a separate, testable subsystem on a feature branch.
Scope: Escalation from the existing epistemic envelope into a deeper self-cognition and learning-improvement process.

## Architectural correction

This subsystem is NOT a replacement for, duplicate of, or hidden extension inside the existing epistemic envelope. It is a separate two-envelope mechanism above the existing envelope as an escalation path.

1. Envelope 1 — Insufficiency Detection Envelope. It observes whether the current envelope can complete the cognitive task. A hard trigger immediately escalates. Two or more independent soft triggers escalate.
2. Envelope 2 — Self-Cognition Learning Envelope. On escalation, it re-examines the current representation, sources, boundaries, assumptions, relations, contradictions, gaps and UNKNOWNs. It performs a bounded reflection cycle, compares the previous topic checkpoint, records a learning delta and creates a new append-only checkpoint.

## Automatic handoff

The process_turn(context, signals, store, reflection_engine) function runs Envelope 1 first. If the existing envelope is sufficient, it returns without activating Envelope 2. If insufficient, it automatically calls Envelope 2. If no connected reflection engine is supplied, it returns ACTIVATED_PENDING_REFLECTION_ENGINE; it does not claim reflection or learning has happened.

## Escalation signals

Hard triggers: source integrity lost; unresolved contradiction; semantic boundary unresolved; analogy/identity risk; UNKNOWN collapsed; user correction requiring reconstruction.

Soft triggers: repeated non-progress (2+); multiple open questions (2+); confidence below 0.55; scope overflow. Two soft triggers are required.

## Learning cycle

The reflection provider must return observations, gaps, distinctions to preserve, relations and boundaries, next questions, learning delta, and completion status. The cycle is bounded to three iterations. DEPTH_REACHED and COMPLETE_FOR_CURRENT_SCOPE stop early; otherwise the record remains PARTIAL.

Checkpoints are append-only JSONL records. A new checkpoint links to the prior checkpoint rather than overwriting it. Source material, UNKNOWNs, unresolved gaps and prior distinctions remain explicit.

## Boundaries

- This is operational self-monitoring and model-mediated reflection, not a claim of consciousness or autonomous subjective experience.
- It does not update model weights. Learning improvement is a durable, auditable working-memory delta and better structured next-turn context.
- A live reflection engine must be connected by the host runtime. The module provides the interface and automatic handoff, not a model provider.
- Human authority remains final. The subsystem cannot authorize sensitive external actions.
- The mechanism does not alter the existing epistemic envelope or its PASS/FAIL/LOCK/ABSTAIN authority.

## Files

- semantic180/self_cognition.py — implementation.
- tests/test_self_cognition.py — deterministic tests.
- .github/workflows/semantic180-self-cognition.yml — CI verification.

## Verification acceptance

Tests cover no-escalation, hard and soft escalation, UNKNOWN preservation, automatic handoff, pending-provider state, checkpoint persistence, append-only lineage, fail-closed malformed reflections, and bounded cycles.

# Semantic 180 — Control Layer Prototype

**Status: PROTOTYPE / SIMULATED. Not a connected multi-provider runtime.**

This module implements a small, deterministic reference model for the proposed Semantic 180 control layer. It is deliberately separate from model generation: a model/agent proposes a `Claim`; `EvidenceAuthority` checks source, boundary and recorded contradictions.

## Implemented in this prototype

- **FEK:** immutable axiom registry with a stable SHA-256 fingerprint; runtime mutation raises `PermissionError`.
- **REL:** relation ledger can grow independently without changing the axiom fingerprint; each relation requires an evidence reference.
- **Recursive decomposition:** iterative traversal supports deep finite trees without a configured semantic depth ceiling and guards cycles. Actual runtime remains bounded by available memory/time.
- **Traceability:** accepted decisions retain source reference, boundary, inference steps, candidate identity and axiom fingerprint.
- **Contradiction detection:** opposite values for the same subject/predicate are flagged; this is a minimal fixture, not a complete theorem prover.
- **Candidate/authority separation:** the candidate is supplied to the authority; generation does not itself confer acceptance.
- **Two-channel model:** source meaning and operational meaning are distinct fields in `TermDefinition`, consistent with the uploaded Semantic 180 discussion summary.

## Not implemented / not verified

- No live GPT, Claude, Gemini or Brainbase connection.
- No provider credentials, API calls, model routing, or real multi-model consensus.
- No complete formal logic engine, proof calculus, ontology, or domain-wide contradiction solver.
- No production sandbox or security boundary.
- The prototype does not establish that the proposed architecture outperforms any commercial model.

## Run

```bash
python -m unittest discover -s tests -v
```

All tests use Python's standard library; no paid service or API key is required.

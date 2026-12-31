# Semantic 180 Control Layer — v0.1

**Status: PROTOTYPE / SIMULATED.** This implementation is a deterministic reference harness, not evidence of a connected or production-ready multi-model system.

## Source-grounded design constraints

The uploaded Semantic 180 discussion summary defines two separate but complementary vocabularies: *Sefer HaHigayon* as the language of logic and argument structure, and the Ari method as a structural vocabulary for describing persona parameters, operations, relations and configurations. It requires every term to keep source meaning separate from its operational definition. It also describes analytics and logic as two processing channels of one persona, while explicitly noting that reflection/mirroring mechanics and internal feedback remain incompletely specified.

The implementation therefore stores source and operational meanings separately and does not claim that the biological vision analogy is a technical implementation.

## Proposed control behaviors under test

| Behavior | Prototype implementation | Boundary |
|---|---|---|
| FEK | Immutable axiom registry and fingerprint | Does not yet implement a formal axiom calculus |
| REL | Independently extensible relation ledger | Requires evidence reference; no automatic learning model |
| Recursive decomposition | Iterative traversal of finite nested structures | No configured semantic depth ceiling; finite compute/memory |
| Traceability | Source, boundary, inference steps, candidate ID and axiom fingerprint | Source truth/quality is not independently authenticated |
| Contradiction check | Opposing values for same subject/predicate | Minimal pairwise fixture, not a general contradiction solver |
| Neural proposal / semantic authority | External candidate submitted to deterministic authority | No actual neural provider is connected |
| Multi-model routing | Not implemented | GPT/Claude/Gemini/Brainbase adapters remain future work |
| Forensic reconstruction | Provenance record for each accepted decision | Not a complete causal attribution engine |

## Test protocol

Run:

```bash
python -m unittest discover -s tests -v
```

The suite covers axiom immutability, relation growth without axiom mutation, source/operational separation, missing-source and missing-boundary abstention, contradiction detection, provenance retention, 1,500-level nested input, cyclic-input protection, candidate/authority separation, and 10,000 supported synthetic claims.

## Initial local result

- Tests: **11 passed / 0 failed**
- Synthetic claim throughput: **10,000 claims evaluated**
- Deep nesting: **1,500 levels traversed**
- API calls / paid model usage: **0**
- Result classification: **TESTED locally / SIMULATED**, not independently verified and not a performance comparison against commercial models.

GitHub Actions is configured to rerun the suite on relevant pushes, pull requests and manual dispatch. The hosted CI result must be checked separately after the branch is pushed.

## Acceptance gaps before a real multi-model stress test

1. Implement provider adapters with explicit credentials and owner-controlled secrets.
2. Define a common model-output schema and independent model invocation evidence.
3. Add blinded paired tasks: baseline model versus Semantic 180-mediated workflow.
4. Score evidence precision, provenance completeness, contradiction recall/precision, abstention correctness, latency, cost and recovery.
5. Test adversarial prompt injection, stale evidence, conflicting sources, provider outage and malformed outputs.
6. Add an independent verifier and preserve raw inputs, outputs, timestamps, model/version identifiers and hashes.

No claim of superiority over GPT, Claude, Gemini or other providers is justified by this prototype.

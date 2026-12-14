# 04.02 — Forensic drift auditor
**Lexicon:** 40, 52 · **Status:** proposal.

A drift audit compares versioned source/claim/graph states. Record baseline, transformation, changed nodes/edges, removed distinctions, unsupported relations, source-span differences and reviewer decisions. Rishimu and recursive feedback are project terms until a deterministic state-transition model is specified.

```mermaid
flowchart TD
 B[Baseline snapshot] --> T[Transformation]
 T --> C[Current snapshot]
 B --> DIFF[Structural diff]
 C --> DIFF
 DIFF --> AUD[Source/provenance audit]
 AUD --> R[Drift report + rollback candidate]
```

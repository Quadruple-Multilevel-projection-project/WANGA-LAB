# 00.02 — Three orthogonal planes
**Lexicon:** 34 · **Status:** architectural rule.

Keep three questions separate: ontology (what kind of entity?), analysis (what follows from definitions/structure?), logic (what is consistent, contradictory or undecidable?). A plane label is metadata, not an assertion that the planes are mathematically orthogonal vector subspaces.

Candidate record: (x=(o,a,l)), where each coordinate is a separately reviewed assessment. No plane may overwrite the source statement.

```mermaid
flowchart LR
 S[Source claim] --> O[Ontological typing]
 S --> A[Analytical consequences]
 S --> L[Logical admissibility]
 O --> R[Joint review]
 A --> R
 L --> R
 R --> D{PASS / LOCK / ABSTAIN}
```

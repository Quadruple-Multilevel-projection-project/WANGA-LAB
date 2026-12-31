# 01.3D — Action Guard E0
**Lexicon:** 11, 34, 37 · **Status:** specification only; not implemented.

Decision states:
- PASS: required source, type, scope and proof checks satisfied for the bounded claim.
- LOCK: explicit contradiction, prohibited transition or integrity violation found.
- ABSTAIN: insufficient evidence, missing source, incomplete formalization or unresolved ambiguity.

No score or model confidence may turn ABSTAIN into PASS. A contradiction is not silently deleted; both claims and their lineage remain available for review.

```mermaid
flowchart TD
 I[Candidate claim/action] --> P[Provenance complete?]
 P -->|No| A[ABSTAIN]
 P -->|Yes| T[Typed and scoped?]
 T -->|No| A
 T -->|Yes| C[Contradiction?]
 C -->|Yes| L[LOCK]
 C -->|No| V[Proof/test gates met?]
 V -->|Yes| PASS[PASS]
 V -->|No| A
```

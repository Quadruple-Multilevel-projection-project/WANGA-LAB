# 01.1D — Morphology and roots engine
**Lexicon:** 20–27 · **Status:** linguistic model specification; source audit open.

Represent a word form as a typed tuple: root, pattern, affixes/service letters, vocalization, latent/weak-letter behavior, assimilation, stress/prosody and syntactic relation. A root is not automatically a fixed three-letter vector in every linguistic case; weak, geminate, quadriliteral and irregular patterns require explicit treatment.

No generative engine should normalize away a latent letter, dagesh, vowel or construct relation. Store underlying and surface forms separately with transformation lineage.

```mermaid
flowchart TD
 R[Root / lexeme] --> P[Pattern]
 A[Affixes] --> W[Word form]
 P --> W
 V[Vocalization] --> W
 M[Morphological rules] --> W
 W --> S[Syntax / context]
```

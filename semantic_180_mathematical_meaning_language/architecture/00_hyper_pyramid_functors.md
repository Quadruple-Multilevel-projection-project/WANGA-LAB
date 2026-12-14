# 00.04 — Hyper-pyramid and F1–F4
**Lexicon:** 41–46 · **Status:** category/functor formalization open.

The hyper-pyramid is a project organization of scales and domains. The word *functor* has a strict mathematical meaning: (F:\mathcal C\to\mathcal D) must map objects and morphisms and preserve identities and composition. F1–F4 remain transition-map names until source/target categories and laws are supplied.

For each Fk define (Obj(\mathcal C)), (Mor(\mathcal C)), object map, morphism map, identity law, composition law and failure cases. A 6D→3D projection is not automatically invertible; record lost dimensions/invariants.

```mermaid
flowchart LR
 C[Source category] --> F1[F1]
 C --> F2[F2]
 C --> F3[F3]
 C --> F4[F4]
 F1 --> D[Target representation]
 F2 --> D
 F3 --> D
 F4 --> D
 D --> V[Preservation tests]
```

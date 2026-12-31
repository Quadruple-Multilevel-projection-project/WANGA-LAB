# 01.3A — Millot ha-Higayon / 14 gates
**Lexicon:** 35–36 · **Status:** edition and coverage audit open.

The logic layer examines terms, names, definitions, propositions, opposition and inference. The current 14-gate / 175-term count is recorded from the project compilation; it is not verified as the exact canonical table of contents of a particular edition. Do not invent missing gate names or term definitions.

For every term: lemma, source language, exact locator, context, category, definition/mention status, equivocation cases and related inference forms. For every inference: premises, rule, conclusion, scope and countermodel.

```mermaid
flowchart TD
 T[Term in context] --> EQ[Equivocation check]
 EQ --> DEF[Definition / description / mention]
 DEF --> PROP[Proposition parse]
 PROP --> INF[Inference with premises]
 INF --> C[Counterexample / consistency check]
```

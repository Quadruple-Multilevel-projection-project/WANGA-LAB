# 01.1B — Modular Libra and invariants
**Lexicon:** 5–11 · **Status:** arithmetic claims separable from source interpretation.

Congruence is (a\equiv b\pmod m) iff (m\mid(a-b)). Example: for every integer (n\ge1), (5^n\equiv5\pmod{10}) and (6^n\equiv6\pmod{10}). Every invariant claim must state transformation (T), object domain and property (I), then prove (I(T(x))=I(x)).

Midpoint bisection is (m=(a+b)/2); (10/2=5) and (22/2=11) are arithmetic facts. The source-specific interpretation of Libra, motion and content/link asymmetry remains separately sourced.

```mermaid
flowchart TD
 X[Input value] --> T[Transformation]
 X --> I0[Invariant before]
 T --> I1[Invariant after]
 I0 --> C[Compare]
 I1 --> C
 C --> R[Pass / counterexample]
```

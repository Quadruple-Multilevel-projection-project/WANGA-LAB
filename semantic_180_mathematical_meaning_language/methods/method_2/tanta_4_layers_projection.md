# 01.2C — TANTA four-layer projection
**Lexicon:** 39, 40, 48, 49 · **Status:** source terminology retained; software projection proposed.

Keep the source sequence טעמים → נקודות → תגין → אותיות in its own source context. A computational four-layer model may map to these labels only as a labelled projection. It must specify layer types, allowed transitions, retained information, and whether transitions are reversible. Claims about של״ג=333, ת״ג=403, phase jumps or Rishimu require exact conventions and reproducible derivations.

```mermaid
flowchart TD
 T1[טעמים] --> T2[נקודות]
 T2 --> T3[תגין]
 T3 --> T4[אותיות]
 T1 -. modern projection only .-> P[Computational layer model]
 T2 -.-> P
 T3 -.-> P
 T4 -.-> P
```

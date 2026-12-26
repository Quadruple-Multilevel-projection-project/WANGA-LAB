# Five-repository topology and index relationships

```mermaid
flowchart TB
  R0["R0 — S180-MASTER<br/>inclusive index + global graphs + governance"]
  L["R1 — S180-L<br/>shared logic / typed relations / validation"]
  Q["R2 — S180-Q<br/>quantum mathematical language"]
  S["R3 — S180-S<br/>string / topology mathematical language"]
  M["R4 — S180-M<br/>mathematical meaning language"]
  R0 --> L
  R0 --> Q
  R0 --> S
  R0 --> M
  L -. "shared formal contracts" .-> Q
  L -. "shared formal contracts" .-> S
  L -. "shared formal contracts" .-> M
  subgraph M_METHODS["Three historical method families inside M"]
    M1["M1 — Ibn Ezra / Saadia"]
    M2["M2 — Abulafia / Arizal"]
    M3["M3 — Rambam / Millot ha-Higgayon"]
    M1 <-->|"typed interaction graph"| M2
    M2 <-->|"typed interaction graph"| M3
    M1 <-->|"typed interaction graph"| M3
  end
  M --> M_METHODS
  Q -. "partial typed maps only" .-> S
  Q -. "partial typed maps only" .-> M
  S -. "partial typed maps only" .-> M
  R0 --> G["Global Q/S/M cross-language graph"]
  M --> I["Detailed recursive M1/M2/M3 index"]
  R0 --> I
```

**Reading rule:** Q/S/M are three mathematical-language domains. M1/M2/M3 are three historical method families inside M. L is the shared logical layer. R0 is the umbrella. These are different classification axes.

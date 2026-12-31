# Three-method recursive integration — diagrams

## Historical methods, operation channels and resolution levels are orthogonal

```mermaid
flowchart TB
  subgraph H[Historical/source method families]
    M1[M1 Ibn Ezra / Saadia]
    M2[M2 Abulafia / Arizal]
    M3[M3 Rambam / Logic]
  end
  subgraph O[Mathematical operation channels from the new compilation]
    C[Calc: arithmetic / algorithmic]
    G[Geom: geometric / projective]
    S[Sem: letter / combinatorial / semantic]
  end
  subgraph R[Resolution levels]
    R1[1 Raw forms / input]
    R2[2 Analytic parts / substructures]
    R3[3 Integrated whole]
    R4[4 Letter / meaning-form]
  end
  subgraph L[Logical type system]
    P[Five predicables: species, genus, difference, property, accident]
    K[Ten categories: substance, quantity, quality, relation, time, place, posture, possession, action, passion]
    T[Taxonomy: highest genus → subaltern genus/species → lowest species → individual]
  end
  M1 -. partial maps .-> C
  M1 -. partial maps .-> G
  M1 -. partial maps .-> S
  M2 -. partial maps .-> C
  M2 -. partial maps .-> G
  M2 -. partial maps .-> S
  M3 -. partial maps .-> C
  M3 -. partial maps .-> G
  M3 -. partial maps .-> S
  C --> R
  G --> R
  S --> R
  M3 --> P
  M3 --> K
  K --> T
  P -. role layer, not category tree .-> T
```

## Chapter X category hierarchy and predicable-role layer

```mermaid
flowchart TD
  K[Ten highest categories] --> K1[Substance]
  K --> K2[Quantity]
  K --> K3[Quality]
  K --> K4[Relation]
  K --> K5[Time]
  K --> K6[Place]
  K --> K7[Posture]
  K --> K8[Possession]
  K --> K9[Action]
  K --> K10[Passion]
  K1 --> G[Highest / subaltern genus]
  G --> SS[Subaltern genus/species]
  SS --> LS[Lowest species]
  LS --> I[Individuals]
  P[Five predicable roles] --> P1[Genus]
  P --> P2[Species]
  P --> P3[Difference]
  P --> P4[Property]
  P --> P5[Accident]
  P3 -. essential definition .-> LS
  P4 -. description .-> LS
  P5 -. description .-> LS
```

## PCE layer remains a projection, not a source ontology

```mermaid
flowchart LR
  SRC[Source envelopes and witnesses] --> EXT[Extraction with locators]
  EXT --> LOG[Typed logical distinctions]
  LOG --> MAT[Formal mathematical objects]
  MAT --> MAP[Explicit partial maps]
  MAP --> PCE[PCE: agents / wheels / gates / coordinates]
  PCE --> VAL[Validation, proof obligations, audit]
  VAL -->|return evidence| SRC
```

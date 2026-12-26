# 05 — DATA_FLOW_DIAGRAM
**Version:** v0.1 | **Status:** DRAFT

## A. Task flow
```mermaid
flowchart TD
  H[Human task + scope] --> M[Constellation Manager]
  M --> Q[Task queue / epoch manifest]
  Q --> A[Assign role + limits]
  A --> B[Collector task]
  A --> X[Extractor task]
  A --> V[Verifier task]
  B --> R[Execution receipt]
  X --> R
  V --> R
  R --> M
  M --> S[Run report]
```

## B. Data flow
```mermaid
flowchart LR
  U[Approved URL] --> C[Browser capture]
  C --> RAW[Raw artifact]
  RAW --> EXT[Extraction]
  EXT --> STRUCT[Structure mapper]
  STRUCT --> STAGE[Candidate staging]
```

## C. Evidence flow
```mermaid
flowchart TD
  SRC[SOURCE record] --> EV[EVIDENCE fragment + locator]
  EV --> CL[CLAIM candidate]
  EV --> REL[RELATION candidate]
  RAW[(Immutable raw object store)] -. backs .-> SRC
  RAW -. supports .-> EV
  EV --> AUD[Independent provenance/schema audit]
  AUD --> VER[Verification result]
```

## D. Approval flow
```mermaid
flowchart TD
  ST[Candidate staging] --> AU[Independent audit]
  AU -->|FAIL| QU[Quarantine]
  AU -->|PASS / REVIEW_REQUIRED| HR[Human review]
  HR -->|Reject| QU
  HR -->|Approve| CA[Separate authorized canonical gate]
  CA --> DB[(Canonical database)]
```

## Implementation truth labels
These diagrams specify intended interfaces. Except for creation of the Git branch and this document publication, the depicted components and links are not implemented or tested in this POC. In particular, no raw object store, task queue, browser runner, extractor, verifier service, or canonical gate is deployed here.

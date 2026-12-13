# Demonstration Architecture Catalog & Open Collaboration Call
## Vitruvian Tailors Architecture (VTA)

**Status:** Open proposals for demonstration projects and contributions. These specifications invite researchers, engineers, developers, domain specialists, and potential collaborators to contribute. They do not claim that the proposed components have already been implemented or validated.

## Purpose

VTA is a specialized sub-architecture within the Architecture of Architectures (AoA). It receives an understanding envelope and requirements established through the Cognitive Kernel and RDMS, performs controlled derivation through Johnson Scissors, produces a subject-specific Blueprint, and generates a Tailor's Kit dedicated to that pattern. WANGA-X remains the existing Blueprint IR engine; it must not be duplicated.

This catalog defines independently developable work packages governed by shared contracts, provenance, versioning, and explicit UNKNOWN states.

## Shared contribution requirements

Every proposal or implementation must provide:
1. A defined purpose and scope.
2. Sources and requirements on which the component depends.
3. Input/output contracts and data schemas.
4. Responsibility boundaries and dependencies.
5. Clear status labels: SPECIFIED, PROTOTYPED, BUILT, TESTED, VERIFIED.
6. Positive, negative, and boundary tests.
7. Preservation of source, context, relations, versions, and UNKNOWN.
8. Installation, operation, limitations, and security documentation.
9. A reproducible demonstration when an implementation exists.
10. Licensing, external dependencies, and rights-to-use disclosures.

A design proposal must not be represented as an implementation. Passing synthetic tests is not proof of semantic validity in a real-world domain.

## Open demonstration work packages

### VTA-D01 — Johnson Scissors: Controlled Derivation Engine
**Objective:** Derive units from a source while preserving semantic boundaries and context.

**Scope:** Span extraction; semantic units; boundary types; dependencies; derivation logs; source reconstruction.

**Deliverables:** Cut Manifest specification; Python or TypeScript library; internal API; tests for false merges, incorrect cuts, missing context, and cross-boundary relations.

**Acceptance:** Every derived unit is traceable to a source and location; similar but non-identical terms are not automatically merged; UNKNOWN is preserved.

### VTA-D02 — Dual Description & Typed Bridge
**Objective:** Keep the verbal manifestation description separate from the source-supported internal-mechanism description, and connect them through an explicit typed bridge.

**Scope:** Source Envelope; Manifest Graph; Mechanism Description; Typed Bridge; source for each relation; direction, type, status, and assumptions.

**Deliverables:** Data model, JSON schemas, inspection/comparison interface, and tests ensuring that a graph does not replace the phenomenon and that mechanisms are not invented beyond the source.

**Acceptance:** No equivalence or identity is asserted without a defined, supported relation; unresolved relations remain UNKNOWN.

### VTA-D03 — Tailor's Kit Generator
**Objective:** Generate a unique tool kit for each Blueprint instead of relying on a fixed toolbox.

**Scope:** Tool catalog; I/O contract matching; fit, licensing, security, and compatibility assessment; REUSE / ADAPT / BUILD / BLOCK decisions; manifest generation.

**Deliverables:** Matching engine; Kit Manifest schema; capability catalog; gap reports; fit test suite.

**Acceptance:** Every kit item maps to a Blueprint requirement; a tool that fails its contract cannot be selected as REUSE; tools not actually built are marked SPECIFIED_NOT_BUILT.

### VTA-D04 — WANGA-X Adapter & Blueprint Traceability
**Objective:** Transfer derived requirements and capabilities to WANGA-X without duplicating the Blueprint engine.

**Scope:** Mapping Cut Manifest and requirements to WANGA-X inputs; identifier preservation; conversion trace; input/output comparison; error handling.

**Deliverables:** Adapter, API contract, round-trip examples, compatibility tests, and limitations documentation.

**Acceptance:** Every Blueprint component can be traced to its source and requirement; conversion failures are surfaced, not swallowed.

### VTA-D05 — Architecture Fit & Validation Engine
**Objective:** Validate whether a Blueprint and Tailor's Kit fit the original requirements.

**Scope:** Requirement coverage; distinction and relation preservation; dependency checks; permissions; security; counterexamples; fit metrics.

**Deliverables:** Standard Validation Report; rules engine; test pack; configurable acceptance thresholds.

**Acceptance:** Failure at a mandatory gate stops the process; reports expose evidence, gaps, and UNKNOWN rather than only a generic score.

### VTA-D06 — Provenance, Versioning & Reversible Build Frames
**Objective:** Preserve the chain source → description → derivation → Blueprint → Kit → Build and support comparison, reconstruction, and rollback.

**Scope:** Stable identifiers; hashes; versions; snapshots; decision logs; requirement changes; lineage links.

**Deliverables:** Provenance schema; version store; lineage API; diff and recovery tools.

**Acceptance:** Every artifact is traceable to its predecessors; changes create new versions without erasing history; recovery never mutates the source.

### VTA-D07 — Application Coordination Demonstrator
**Objective:** Demonstrate requirement-derived architecture for coordination across multiple applications and APIs.

**Suggested scenario:** An organizational process spanning CRM, task management, documents, messaging, and reporting. Services may be substituted according to availability and permissions.

**Scope:** Entity and flow mapping; API contracts; field mapping; events; retries; idempotency; failure handling; permissions; observability.

**Deliverables:** Blueprint, adapter/connector kit, OpenAPI contracts, sandbox, end-to-end tests, and process documentation.

**Acceptance:** A reproducible demonstration covers the successful flow, partial failure, safe retry, duplicate prevention, and trace reconstruction.

### VTA-D08 — Neural Wikipedia Architecture Navigator
**Objective:** Connect Neural Wikipedia pages, architectures, sources, terms, requirements, and demonstration projects.

**Scope:** Linked index; relation schema; bidirectional links; search; source traceability; epistemic status; missing-link detection without automatic merging.

**Deliverables:** Data schema; link checker; navigation interface; coverage report; examples connecting VTA, AoA, RDMS, and WANGA-X pages.

**Acceptance:** Every relation declares its type and source; a link is not presented as proof; new pages are registered in the relevant indexes.

### VTA-D09 — Domain Demonstrator: Industrial Maintenance
**Objective:** Demonstrate requirement-derived architecture for predictive maintenance of one industrial machine.

**Scope:** Manifestation and mechanism descriptions; sensor data; time sequences; anomaly detection; fault catalog; uncertainty; technician-facing recommendation.

**Deliverables:** Synthetic or licensed dataset; Blueprint; tool kit; API; monitoring view; tests against known faults and boundary cases.

**Acceptance:** Anomaly detection, diagnosis, and prediction remain distinct; false-positive/false-negative rates are measured; no direct equipment control without separate safety approval.

### VTA-D10 — Recursive Envelopes & Multi-Network Contracts
**Objective:** Implement nested representations and distinct operational networks without flattening their relation types into one generic graph.

**Scope:** Envelope Network; Point-and-Place Network; Pipeline/Tube Network; nesting, splitting, recombination, routing, feedback, and quarantine.

**Deliverables:** Data contracts; nesting examples; relation validator; trace-preservation tests across levels.

**Acceptance:** Network families remain distinct; movement between levels preserves a traceable path to internal structure.

## Contributor profiles

- Software and distributed-systems architecture.
- Python / TypeScript, FastAPI, Pydantic, and OpenAPI.
- Knowledge graphs, ontologies, data modeling, and graph databases.
- NLP, information extraction, and semantic evaluation.
- API integration, event-driven systems, and workflow orchestration.
- Information security, sandboxing, permissions, and software supply-chain security.
- Software testing, property-based testing, benchmarking, and reproducibility.
- UX for knowledge systems, search, and navigation.
- Domain specialists proposing a real demonstration scenario and authorized sources.

## How to contribute

Anyone with a proposal, prototype, existing component, relevant expertise, or demonstration data is invited to open a GitHub Issue in WANGA-LAB titled:

**VTA Contribution Proposal — [Project ID / Topic]**

Include:
- Name and work package (VTA-D01 through VTA-D10, or a new proposal).
- Problem statement and technical value.
- What already exists and what remains proposed.
- Component, interface, and dependency design.
- Sources, licenses, and permissions.
- Test plan and acceptance criteria.
- Code, document, or prototype link, if available.
- Requested collaboration type.

A Pull Request containing a design document or small implementation is also welcome. Do not submit secrets, personal data, confidential data, or third-party intellectual property without authorization.

Proposals will be reviewed for architectural fit, source and distinction preservation, technical quality, testability, security, and compatibility with existing components. Opening an Issue or PR does not guarantee acceptance, funding, or partnership.

## Status boundaries

At this revision, VTA is SPECIFIED; Johnson Scissors is a DESIGN CONCEPT / NOT VERIFIED; Tailor's Kit Generator is SPECIFIED / NOT IMPLEMENTED; API contracts are PROPOSED / NOT DEPLOYED. The demonstration projects in this catalog remain OPEN PROPOSALS until an implementation is submitted and tested.

**Closing principle:** Each contributor develops a defined unit derived from the overall architecture; no isolated component may erase its source, parent relationship, dependencies, or responsibility boundaries.

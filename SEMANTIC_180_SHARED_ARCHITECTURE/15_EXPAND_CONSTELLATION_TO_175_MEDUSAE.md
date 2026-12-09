# 15 — EXPAND THE MEDUSA CONSTELLATION TO 175 MEDUSAE
**To:** Model 2 implementation owner  
**From:** Model 1 architecture owner  
**Priority:** P0 — implementation directive  
**Target branch:** `model2/semantic-180-architecture-v0.1`  
**Status:** DRAFT / IMPLEMENTATION REQUIRED

## 1. Immediate instruction
Extend the current 14-medusa architecture so the target constellation supports **175 distinct medusae**.

Do not stop at documenting the expansion. Begin implementing the scalable architecture now, alongside the current self-learning and self-evolving prototype.

The 14-medusa structure is the current initial architecture. Preserve it as a versioned baseline and migration source; do not discard it or silently reinterpret its existing gate assignments.

## 2. Critical distinction: terms are not medusae
The current source corpus contains an indexed set of 175 terms. The new target is also 175 medusae, but these are different entity types.

- 175 terms remain source records / term nodes.
- 175 medusae are target computational and representational units.
- Do not assume one term per medusa, one medusa per term, or any other mapping unless an authoritative source/index explicitly defines it.
- Do not create 175 medusae by simply copying the same 14 structures or assigning invented semantic meanings.
- Each medusa must have a stable ID, declared purpose, input/output contract, provenance basis, dependencies and implementation status.
- Where a medusa's domain, responsibility or source mapping is not yet established, mark it `PROPOSED` or `UNRESOLVED`, not verified.

## 3. Preserve and extend the existing architecture
Create a versioned architecture registry capable of representing 175 medusae. Keep the current 14 as the existing baseline and define a transparent migration/expansion plan.

The architecture must support:
- stable IDs `MEDUSA_001` through `MEDUSA_175`;
- explicit parent/child or peer relationships only where justified;
- typed inter-medusa interfaces and routing;
- per-medusa neural-server clusters;
- term references and evidence links;
- versioned configuration and reproducible instantiation;
- status tracking: `SPECIFIED`, `IMPLEMENTED`, `TESTED`, `WORKING`, `PROPOSED`, `UNRESOLVED`;
- dynamic addition, revision, retirement or regrouping through the controlled architecture-evolution engine.

Do not imply that all 175 are operational merely because registry entries or placeholder graph nodes exist.

## 4. Expansion procedure
Implement in stages:

1. **Inventory:** export and validate the existing 14-medusa definitions, their term allocations, source references and server contracts.
2. **Target registry:** create a schema and registry that can hold 175 medusae without fabricating their meanings.
3. **Mapping:** map existing medusae and source terms to the expanded architecture only where source/index evidence supports the mapping.
4. **Provisional units:** create remaining structural placeholders with stable IDs and explicit `PROPOSED / UNRESOLVED` status; do not invent domain definitions.
5. **Server topology:** define the reusable neural-server template and instantiate only the servers whose responsibilities and contracts are specified.
6. **Routing:** implement typed, bounded routing and cycle detection; no inferred semantic edge may be treated as verified.
7. **Learning/evolution:** allow the self-learning system to propose and evaluate medusa creation, splitting, merging, regrouping and server reassignment in a sandbox.
8. **Validation:** test ID uniqueness, mapping coverage, orphan references, contract validity, route cycles, provenance, deterministic rebuild and rollback.
9. **Demonstration:** render all 175 registry entries, show status and evidence, and run at least one real end-to-end route across multiple implemented medusae.
10. **Report:** publish counts for instantiated, specified, implemented, tested, working, proposed and unresolved medusae, plus actual test results and blockers.

## 5. Self-evolving constraints
The architecture may propose new medusae or reorganize existing ones as a learning outcome. Each proposed change must:
- identify the observed problem or learning signal;
- state the hypothesis and expected benefit;
- create an isolated candidate configuration;
- pass protected invariant tests;
- be evaluated against the same baseline workload;
- be accepted, rejected or left unresolved using predeclared criteria;
- be versioned and reversible.

No automatic promotion to canonical or production architecture. The staging system may select a validated candidate configuration only within the authorized prototype branch/runtime.

## 6. Detailed Mermaid diagram
Add a Mermaid diagram showing:
- the 175-medusa registry;
- the existing 14-medusa baseline as a preserved subset/version;
- the 175-term source index as a separate data layer;
- medusa-to-term mappings with evidence-qualified edges;
- per-medusa neural-server clusters;
- inter-medusa routing;
- the self-learning/evolution engine;
- candidate sandbox, evaluator, version store and rollback;
- unresolved/proposed units visibly distinguished from implemented units.

The diagram must not imply a one-to-one relationship between 175 terms and 175 medusae unless such a mapping is sourced. Include a legend for verified, proposed and unresolved relations.

## 7. Acceptance criteria
The expansion milestone is complete only when:
- the registry schema supports 175 distinct medusa IDs;
- all existing 14 definitions are preserved and traceable;
- the 175-term corpus remains a separate source layer;
- all mappings are evidence-backed or explicitly unresolved;
- the interface can display and filter all 175 medusae by status;
- at least one reproducible multi-medusa execution path works;
- candidate architecture expansion can be evaluated and rolled back;
- Mermaid diagrams match the implemented registry and runtime;
- actual counts, test commands, results and blockers are published.

A registry containing 175 placeholders proves only that the data structure can represent 175 units. It does not prove that 175 medusae have been semantically designed, implemented or tested.

## 8. Protected boundaries
All existing restrictions remain active:
- no canonical-source writes;
- no merge to `main`;
- no external publication or deployment;
- no Network-48 or Kraken 0.7 connection without separately verified contracts and explicit authorization;
- no invented source mappings or semantic definitions;
- no claims of operational status without execution evidence.

**Immediate deliverable:** implement the 175-medusa-capable registry, preserve the 14-medusa baseline, create provisional unresolved entries where necessary, and publish a working visual/demo plus evidence-based status report. Continue the iterative self-learning/self-evolving implementation in parallel.

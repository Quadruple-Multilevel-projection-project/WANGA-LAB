# 11 — THE 14-MEDUSA CONSTELLATION AS THE LANGUAGE SYSTEM'S LEARNING SYSTEM
**To:** Model 2 implementation owner  
**From:** Model 1 architecture owner  
**Priority:** P0 — governing architectural definition  
**Target branch:** `model2/semantic-180-architecture-v0.1`  
**Status:** DRAFT / ARCHITECTURE DEFINITION / NOT_YET_VALIDATED

## 1. Governing definition
Define the complete 14-medusa constellation, including its internal neural-server clusters, shared 175-term corpus, evidence and relation layers, routing, runtime traces, validation and controlled update mechanisms, as:

**THE LEARNING SYSTEM OF THE SEMANTIC LANGUAGE SYSTEM**  
Hebrew: **מערכת הלמידה של מערכת השפה הסמנטית**.

This is the architectural role of the constellation. It is not merely a visualization, a collection of 14 documents, or a static term registry. It is the subsystem through which the language system can acquire, organize, test, preserve, compare and revise representations of language-related structures under explicit source and evidence constraints.

Do not describe this as proof that the system already learns autonomously, understands language, or has achieved semantic competence. Those are capabilities to be tested, not assumed.

## 2. What the learning system is responsible for
The learning system must provide the following distinct capabilities:

1. **Source intake:** ingest or reference source material while preserving exact provenance, location, version and immutable source identity.
2. **Term organization:** maintain the 175 indexed term records and their exact gate allocation without rewriting their source definitions.
3. **Structural representation:** construct and maintain the 14 medusa graphs as distinct but interoperable units.
4. **Neural-server execution:** run declared computational services inside each medusa through typed, inspectable interfaces.
5. **Relation proposal:** generate or receive candidate relations between terms and structures, always labelled as proposed until evidence supports promotion.
6. **Evidence checking:** trace every asserted source-backed relation to an exact source and locator.
7. **Learning experiments:** run controlled, versioned experiments that compare candidate representations or routing strategies against declared test cases.
8. **Validation and correction:** detect missing records, contradictions, unsupported relations, drift and invalid status transitions; preserve rejected and unresolved candidates.
9. **Memory and versioning:** retain approved structural updates, experiment results and change history without silently modifying canonical source records.
10. **System output:** return source-grounded results, candidate interpretations, unresolved items and execution traces to the wider language system.

These are required architectural responsibilities. Their implementation status must be reported individually.

## 3. Distinguish source corpus, learning system and language system
Keep three levels separate:

### A. Source corpus
The original books, documents, indexed term records and other authoritative source artifacts. They remain the source of claims and are not rewritten by the learning system.

### B. Learning system — the 14-medusa constellation
The graph structures, neural servers, candidate relations, controlled experiments, evidence checks, validators, memory/versioning and routing mechanisms defined here. This subsystem processes and learns representations from source-bounded material.

### C. Wider semantic language system
The larger system that consumes outputs from the learning system and uses them in language navigation, term interpretation, cross-source comparison and other functions defined elsewhere in the project.

The learning system does not own the meaning of the source corpus. It builds and tests representations that must remain traceable to their sources. The wider language system must not treat a proposed output as an authoritative source definition.

## 4. Learning cycle
Implement the learning cycle as a traceable pipeline:

`SOURCE → INGEST → REPRESENT → PROPOSE → TEST → VALIDATE → ACCEPT / REJECT / UNRESOLVED → VERSION`

Each run must record:
- run_id and timestamp;
- source_snapshot_id and source hashes;
- input terms and gate IDs;
- medusa and neural-server versions;
- candidate relations or structural changes;
- test protocol and expected criteria;
- measured results;
- validator output;
- accepted, rejected and unresolved changes;
- before/after snapshot hashes;
- reproducibility status.

No candidate becomes an accepted structural update without passing its declared validation criteria and preserving provenance. Acceptance of a computational structure does not turn it into a source fact.

## 5. What counts as learning in this prototype
For v0.1, implement and demonstrate **controlled structural learning**, not unsubstantiated autonomous semantic learning.

Examples of acceptable v0.1 learning experiments:
- proposing a candidate relation and testing it against a supplied source locator;
- comparing two routing or graph-organization configurations against a fixed test set;
- detecting and correcting an invalid gate allocation in a staging copy;
- measuring retrieval coverage and exact-source return;
- detecting a contradiction or drift introduced by a candidate update;
- replaying a run and checking that the same inputs and versions yield the same structural result.

Every experiment must identify its input, method, metric, result and limitations. Do not invent training data, learning curves, weights or performance claims.

## 6. Learning state and memory
Keep distinct stores or namespaces for:
- immutable source references;
- indexed term and gate registry;
- accepted structural representation;
- proposed candidate relations;
- experiment datasets and results;
- execution traces;
- rejected candidates;
- unresolved items;
- version/change ledger.

A proposed or rejected relation must not overwrite an accepted relation. A new run must be able to identify exactly which source snapshot and system version it used.

## 7. Role of the 14 medusot
Each medusa is a specialized learning/processing unit associated with one indexed gate range. The index determines the initial allocation only. It does not prove that all semantic work for a gate is complete.

All 14 medusot participate in one constellation through explicit interfaces. Cross-medusa communication is a computational route, not proof of semantic equivalence between their terms.

Preserve the existing extraction boundary: gates א׳–ח׳ remain incomplete where the source extraction index says so; gates ט׳–י״ד retain only the status actually recorded there.

## 8. Learning-system observability
The viewer must identify this whole subsystem as the learning system and expose:
- constellation-level state;
- each medusa's identity, assigned terms and extraction status;
- internal neural servers and their executable/specification status;
- source-backed versus proposed/unresolved relations;
- learning-cycle stages and experiment history;
- accepted/rejected/unresolved changes;
- provenance and exact source links;
- validation results and replay hashes;
- blocked external adapters.

Do not present decorative graph activity as learning. The interface must show what operation actually ran and what changed.

## 9. Integration contract
The learning system exposes a versioned API/port to the wider semantic language system. In v0.1 this may be local functions or JSON contracts. Required operations:
- `LOOKUP_TERM`
- `TRACE_SOURCE`
- `ROUTE_TO_MEDUSA`
- `PROPOSE_RELATION`
- `RUN_EXPERIMENT`
- `VALIDATE_CANDIDATE`
- `GET_LEARNING_STATE`
- `REPLAY_RUN`

All operations are read-only or staging-only in v0.1. No canonical corpus writes, public deployment, Network-48 transport or Kraken transport.

## 10. Success criteria and claims boundary
The v0.1 learning-system prototype is accepted only when:
- all 14 medusa graph objects are instantiated;
- all 175 term records are represented by source-linked nodes under the indexed allocation;
- internal neural-server clusters and their actual implementation statuses are visible;
- at least one end-to-end learning cycle executes in staging and is replayable;
- candidate relations remain distinct from source-backed relations;
- validators detect defined structural/evidence errors;
- run records preserve provenance, results and hashes;
- the interface exposes the constellation as one learning system;
- no canonical source files were modified.

Passing these criteria demonstrates a functioning prototype of a learning-system architecture. It does not establish autonomous learning, general language understanding, semantic correctness of every relation, trained neural behavior, or production readiness.

## 11. Build instruction
Implement this definition in the existing Model 2 branch. Update the README and demo so the project is presented as the **Semantic Language Learning System — 14-Medusa Constellation**, with the 175-term corpus as its current indexed source base.

Keep documents 09 and 10 in force, except where this document clarifies the overall system role. Preserve all no-main-merge, no-canonical-write, no-publication and adapter restrictions. Report exactly what is implemented, tested, specified-only and unresolved.

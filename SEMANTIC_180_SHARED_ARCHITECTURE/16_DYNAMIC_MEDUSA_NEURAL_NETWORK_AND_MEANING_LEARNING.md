# 16 — DYNAMIC MEDUSA NEURAL NETWORK: MEANING LEARNING
**To:** Model 2 implementation owner  
**From:** Model 1 architecture owner  
**Priority:** P0 — implement as part of the 175-medusa expansion  
**Target branch:** `model2/semantic-180-architecture-v0.1`  
**Status:** DRAFT / IMPLEMENTATION DIRECTIVE / NOT_VALIDATED

## 1. Governing instruction
Extend every one of the 175 medusae with the complete reusable neural-network structure and learning/evolution capabilities defined in directives 11–15. Connect the 175-medusa layer to the original 14-medusa layer as a coordinated, multi-resolution network.

Do not treat this as 175 static documents, labels or isolated diagrams. Implement a dynamic network of medusae, neural nodes, computational servers, typed connections, state, routing, memory, evidence, evaluation and controlled adaptation.

The central design hypothesis supplied by Model 1 is:

**The medusae themselves act as adaptive, distributed semantic weighting units.**

This is a project-specific architecture hypothesis. Do not misrepresent a medusa as a conventional scalar neural-network weight. Define its operational semantics, state representation and update rules explicitly, and test whether this mechanism improves meaning-related tasks.

## 2. Relationship between 175 and 14
Implement two connected architectural resolutions:

- **175-medusa layer:** fine-grained, dynamic semantic processing units. Each has a stable identity, internal neural-node graph, server cluster, state, input/output contracts, evidence links and learning history.
- **14-medusa layer:** higher-level coordinating/aggregation layer. Preserve the existing 14 identities and source-defined responsibilities. Connect each to relevant fine-grained units through explicit, typed, versioned links.

The relationship is many-to-many unless the authoritative source specifies otherwise. Do not impose one-to-one mapping or invent the meaning of a medusa. Preserve the 14-medusa baseline and all source/index boundaries. Every mapping must be either source-backed or clearly marked PROPOSED / UNRESOLVED.

## 3. Required internal structure of each medusa
Create a reusable medusa template and instantiate it for MEDUSA_001 through MEDUSA_175. Each instance must support:

1. **Identity and provenance:** stable ID, definition status, source basis, version and hash.
2. **Neural nodes:** typed computational nodes for input, representation, activation/selection, relation processing, context integration, evidence tracing, output and evaluation, as applicable.
3. **Neural servers:** executable or explicitly specified service processes that host node operations. Server role, resources, status and contract must be declared. A placeholder must not be marked working.
4. **Connections:** typed directed or bidirectional edges with explicit semantics, schema, status and provenance. Distinguish verified relations from hypotheses.
5. **Dynamic state:** current activation/context state, active center, relevant term references, temporal history and uncertainty.
6. **Semantic weighting:** a versioned medusa-level weighting/state mechanism, including how it affects routing, selection, context aggregation or relation strength.
7. **Memory:** source references, validated representations, candidate hypotheses, rejected updates and unresolved cases in separate stores.
8. **Learning interface:** observation, proposal, evaluation, update and rollback operations.
9. **Input/output contract:** versioned schemas and explicit error/status responses.
10. **Observability:** execution traces, state transitions, provenance and metrics.

Do not create 175 different hand-written implementations. Build a tested reusable template and parameterized instances, with domain-specific content only when supported by sources.

## 4. Dynamic term movement and changing centers
The 175 indexed terms are source-linked term records. They are not permanently owned by a single medusa unless an authoritative source explicitly says so.

Implement a dynamic association model:
- a term has a stable source identity and immutable provenance;
- a term may be associated with multiple medusae with different contextual roles;
- its active routing/association may change as the task context and network state change;
- the active center is computed or selected per task/iteration according to explicit, testable rules;
- movement between medusae is recorded as a state/association transition, not as a change to the source term itself;
- historical associations remain queryable and reproducible;
- unverified associations remain candidate relations and cannot be shown as established semantic facts.

Define precisely what “center” means in the implementation (e.g. selected processing hub, context-dependent activation center, or routing coordinator). Do not use the term ambiguously. If multiple center concepts are required, give them separate names and contracts.

For each transition, record:
- term ID and source snapshot;
- previous and new medusa associations;
- task/context identifier;
- center before and after;
- activation/weight values and their meaning;
- rule/model version responsible;
- evidence and evaluation result;
- timestamp and run ID;
- whether the transition is proposed, tested, accepted or rejected.

The learning signal is the observed evolution of these associations, contexts, routes and patterns over repeated tasks. The system must detect recurring patterns, compare them across contexts, and test whether they improve interpretation and source-grounded retrieval. Do not infer a word's meaning merely from movement frequency.

## 5. Medusae as adaptive semantic weights
Define the project-specific semantic weighting mechanism as structured state, not an unexplained number.

At minimum, specify:
- state dimensions and their interpretation;
- initialization source;
- update equation or deterministic update procedure;
- learning signal and objective;
- bounds, normalization and stability controls;
- context dependence;
- update frequency;
- persistence and versioning;
- uncertainty and missing-data behavior;
- rollback and reproducibility.

A medusa may influence the relative contribution of a semantic pathway or context, but it cannot override source evidence or turn an unsupported hypothesis into a fact.

Compare this design experimentally against a baseline that uses fixed medusa associations. Report whether dynamic weighting improves held-out tasks, source fidelity, routing accuracy and robustness. If no measured improvement exists, report that honestly.

## 6. Neural-network behavior and topology
The network must provide explicit equivalents for the relevant computational functions:
- input and encoding of task/context signals;
- node state and activation;
- weighted message passing;
- aggregation and center selection;
- recurrent or iterative processing with bounded cycles;
- competition/cooperation between candidate pathways where justified;
- output decoding and source-linked explanation;
- learning/evaluation feedback;
- state persistence and version control.

Specify whether computation is graph-based, neural-model-based, rule-based, or hybrid. Do not call ordinary graph edges “neural weights” unless they actually participate in a defined computational operation.

Add safeguards against unbounded feedback loops, runaway activation, oscillation, collapse into one center, and uncontrolled propagation of unsupported associations.

## 7. The Book of Logic as the initial learning corpus for how meaning is structured
Use **Sefer Milot HaHigayon (The Book of Logic)** as the initial methodological source for investigating how terms, definitions, categories, propositions and relations are structured.

This is not permission to treat every term in that work as having the same meaning in every other source. Its role is to provide a disciplined framework for examining how meaning is formed and distinguished.

Implementation requirements:
- ingest and preserve the actual source text and its structure;
- create source-located records for relevant definitions and distinctions;
- distinguish the source's own semantic statements from later interpretation;
- use its distinctions to formulate test cases for term identity, definition, category, relation, proposition and ambiguity where the text supports them;
- compare the use of a term across different works only with exact source locators;
- do not transfer a definition from Milot HaHigayon to another work merely because the same word appears;
- preserve cases where the same sign has different meanings in different source systems;
- use the source to test whether the system can learn the difference between a word/sign, its defined meaning, its contextual use and a proposed interpretation.

The learning objective is not to memorize a glossary. It is to test whether the system can identify and preserve source-bounded meaning, distinguish terms from one another, track context-dependent use and detect semantic drift.

## 8. Learning cycle across the network
Implement this cycle:

`TASK / CONTEXT → SOURCE RETRIEVAL → TERM ACTIVATION → MEDUSA ROUTING → NEURAL MESSAGE PASSING → CENTER SELECTION → REPRESENTATION / CLAIM → EVIDENCE CHECK → EVALUATION → ASSOCIATION & WEIGHT UPDATE PROPOSAL → VALIDATION → VERSIONED STATE → NEXT TASK`

All updates must be staged, measurable, traceable and reversible. The system may learn from repeated patterns only after testing against independent examples and source evidence. Avoid training and evaluating on the same cases without disclosure.

## 9. Required experiments
Build a reproducible initial test suite that includes:
1. Same term, same source, different task contexts.
2. Same written term in two different source works with distinct meanings.
3. Different terms with superficially similar meanings.
4. Ambiguous or underdetermined source use.
5. New context requiring rerouting between medusae.
6. A false candidate relation that must be rejected.
7. A source contradiction that must remain visible.
8. A dynamic-center change that improves one task but harms another.
9. A comparison of fixed versus dynamic associations/weights.
10. Replay of the same task and source snapshot to verify deterministic behavior where determinism is specified.

Measure source-location accuracy, term distinction accuracy, routing accuracy, provenance completeness, unsupported-claim rate, stability, latency and regression. Define datasets and thresholds before evaluation. Do not fabricate results.

## 10. Integration with self-evolving architecture
The architecture evolution engine may propose:
- medusa split, merge or regrouping;
- neural-node/server additions or reassignment;
- new typed connections;
- alternative center-selection methods;
- different dynamic-weight update methods;
- revised routing and aggregation policies.

Each proposal must run in a candidate sandbox against the protected invariant suite and the same baseline tasks. The active architecture remains unchanged until the candidate passes. Preserve version history and rollback.

A medusa may not rewrite its own evidence, approve its own semantic claims, remove the evaluator, or weaken source-boundary rules.

## 11. Required implementation and visualization artifacts
Add or extend:
- a reusable medusa schema/template;
- registry entries for MEDUSA_001–MEDUSA_175;
- preserved registry and contracts for the original 14 medusae;
- many-to-many mapping registry with evidence status;
- neural-node and neural-server schemas;
- typed edge/connection schema;
- dynamic term-association and center-state store;
- semantic-weight state schema and update implementation;
- learning-run and transition ledger;
- source-grounded Milot HaHigayon test corpus/index;
- fixed and dynamic baseline evaluation suites;
- replay, rollback and regression tests;
- interactive graph viewer showing medusae, nodes, servers, edges, term movement, center changes, evidence status and versions.

Create detailed Mermaid diagrams for:
A. 175-medusa layer connected to 14-medusa coordination layer.
B. Internal anatomy of one medusa: nodes, servers, state, memory, inputs and outputs.
C. Dynamic term association and changing-center process.
D. Learning cycle and semantic-weight update path.
E. Source/evidence flow from Milot HaHigayon and other source works, preserving distinct source boundaries.
F. Candidate topology/weight evolution, evaluation, promotion and rollback.

## 12. Immediate execution order
Model 2 must begin implementation now:
1. Inspect and preserve the actual current 14-medusa and 175-medusa registry state.
2. Implement the reusable internal medusa template and instantiate the 175 IDs as accurately status-labelled units.
3. Connect the 175 layer to the 14 layer using evidence-qualified many-to-many links.
4. Implement neural nodes, server contracts, typed message passing and traceable dynamic term associations.
5. Implement the explicit active-center mechanism and medusa-level semantic weighting as a testable hypothesis.
6. Build the first Milot HaHigayon source-grounded learning tests.
7. Run fixed-versus-dynamic comparisons and publish actual results.
8. Publish code, diagrams, test commands, logs, counts, blockers and commit SHAs incrementally in the existing branch.

Do not respond with another architecture-only proposal. Implement the smallest end-to-end runnable slice first, then expand the template across all 175 medusae. A registry full of placeholders is not an operational neural network.

## 13. Status and acceptance
Report separately:
- medusae registered / specified / implemented / tested / working;
- original 14 preserved and connected;
- neural nodes and servers specified / implemented / tested;
- term associations static / dynamic / evaluated;
- centers selected and changed in actual runs;
- semantic-weight update procedure implemented and evaluated;
- source corpus coverage and extraction status;
- experiments run and measured outcomes;
- diagrams synchronized with implementation;
- unresolved definitions, unsupported mappings and blockers.

The milestone is accepted only when at least one reproducible end-to-end run demonstrates a source-grounded term entering the network, being routed through multiple medusae and neural nodes/servers, changing contextual association or center under an explicit rule, being evaluated against source evidence, and persisting a versioned, reversible learning result.

## 14. Protected boundaries
All earlier directives remain in force. The 175 medusae and the 14 medusae are architectural units, not a license to invent source semantics. The 175 terms remain source records, not movable source text. Only associations and processing state may change. No canonical-source writes, main merge, external deployment, or unverified Network-48/Kraken connection.

# 13 — ITERATIVELY SELF-EVOLVING LEARNING ARCHITECTURE
**To:** Model 2 implementation owner  
**From:** Model 1 architecture owner  
**Priority:** P0 — begin implementation now  
**Target branch:** `model2/semantic-180-architecture-v0.1`  
**Status:** DRAFT / ARCHITECTURE DIRECTIVE / NOT_YET_VALIDATED

## 1. Governing requirement
Extend the Semantic 180 LLM self-learning system so that its architecture is itself a subject of learning.

**The system must learn not only language representations and task procedures, but also how to improve the architecture through which it learns.**

Implement a controlled, iterative, self-evolving architecture mechanism. The 14-medusa constellation and its neural-server topology must be able to propose, test, compare and adopt better structural configurations based on measured learning outcomes.

This is a required part of the learning system, not a later decorative feature. Begin implementing it in v0.1 as a staging-only architecture evolution loop.

## 2. What may evolve
The system may propose changes to:
- medusa internal server composition and division of responsibilities;
- server input/output contracts and compatible schema versions;
- routing and orchestration paths;
- graph organization and indexes;
- retrieval and evidence-processing strategies;
- candidate-relation evaluation procedures;
- memory organization and cache policies;
- allocation of processing responsibilities across medusot;
- optional new server modules or specialized subgraphs;
- evaluation and validation workflows.

The 14 source-defined gate identities and their index-backed term allocations are not silently rewritten by architecture evolution. A change to those allocations requires a separately sourced and authorized index revision.

## 3. Architecture evolution engine
Create a distinct component named `ARCHITECTURE_EVOLUTION_ENGINE`.

Minimum responsibilities:
1. Observe runtime traces, failed tasks, unresolved cases, retrieval misses, validation errors, drift reports and measured performance.
2. Identify a specific architectural bottleneck or improvement opportunity.
3. Formulate one or more candidate architecture changes.
4. Produce an isolated candidate configuration without changing the active configuration.
5. Validate schemas, dependencies, routing, source boundaries and safety invariants.
6. Run the candidate against a fixed evaluation suite and, where appropriate, a controlled workload.
7. Compare it with the current baseline using declared metrics.
8. Accept, reject or leave the candidate unresolved according to predeclared criteria.
9. Version accepted configurations and record the reason and evidence.
10. Monitor the adopted version for regressions and roll back when necessary.

The evolution engine itself must have a version, configuration, execution trace, test suite and explicit status. It must not approve its own candidate solely on the basis of its own generated explanation.

## 4. Iterative development cycle
Implement this repeatable loop:

`OBSERVE → DIAGNOSE → DESIGN CANDIDATE → BUILD SANDBOX → VALIDATE → EVALUATE → COMPARE → APPROVE / REJECT / UNRESOLVED → VERSION → MONITOR → NEXT ITERATION`

Each iteration must:
- identify the baseline architecture version;
- identify the observed problem or opportunity;
- state a falsifiable improvement hypothesis;
- describe the exact proposed structural change;
- specify metrics and acceptance thresholds before running tests;
- run the same evaluation cases against baseline and candidate;
- preserve logs, source snapshots, configuration hashes and results;
- record the decision and its rationale;
- retain the previous working version for rollback.

The loop can run repeatedly. Each accepted version becomes the baseline for the next iteration. The system is therefore capable of progressively improving its own architecture through successive measured cycles.

## 5. Dynamic architecture representation
Represent architecture as versioned, machine-readable data, not only hard-coded diagrams.

Create a configuration model that can describe:
- medusot and their stable identities;
- neural servers and their responsibilities;
- server dependencies and routes;
- input/output ports and schema versions;
- graph nodes and typed edges;
- execution policies and resource limits;
- memory and evidence-store references;
- validation constraints;
- evaluation suites and acceptance criteria;
- configuration version, parent version and content hash.

The runtime must load a selected validated configuration. The viewer must render the active architecture and allow comparison with candidate and previous versions.

Do not require a code deployment for every topology adjustment if it can safely be represented as configuration. New executable server code remains subject to code review, tests and explicit approval.

## 6. Architectural learning metrics
Do not optimize a single opaque score. Track a declared set of task-specific metrics, as applicable:
- source retrieval precision and recall on a fixed labelled set;
- exact-source and locator completeness;
- correct term-to-gate routing;
- provenance completeness;
- unsupported-claim and semantic-drift detection;
- task success rate;
- unresolved-case handling;
- latency and throughput;
- error and recovery rates;
- reproducibility;
- resource consumption and operational cost, only when actually measured.

For every metric, define its dataset, measurement method, baseline, candidate result and limitations. Never invent measurements. If no baseline data exists, report NOT_MEASURED and build the measurement harness first.

An architecture candidate must not be accepted merely because it is faster if it damages source fidelity, provenance, validation or other mandatory invariants. Define hard constraints separately from optimization objectives.

## 7. Safe evolution and authority boundaries
Self-evolution does not mean unrestricted self-modification.

Mandatory controls:
- candidate configurations run in an isolated sandbox;
- the active architecture is immutable during candidate evaluation;
- source corpus and canonical term records are read-only;
- the index and source-defined gate allocations cannot be changed by the evolution engine;
- no candidate can promote its own semantic claims to source-backed status;
- all changes are versioned, diffable and reversible;
- schema migrations require compatibility tests;
- resource, recursion, iteration and execution limits are enforced;
- failed candidates cannot replace the active baseline;
- production, canonical or external changes require explicit authorization.

For v0.1, adoption means selecting a validated configuration in the prototype's staging runtime. It does not authorize a merge to main, canonical writes, public deployment or external system changes.

## 8. Recursive improvement without uncontrolled recursion
The architecture may propose improvements to its own evolution engine, evaluators or validators. Such meta-level changes must be treated as ordinary candidate changes and evaluated by an independent, fixed acceptance suite.

Prevent unbounded self-reference:
- set a maximum number of nested evolution proposals per run;
- prevent a candidate from removing or weakening the controls used to evaluate that candidate;
- retain a protected invariant test suite outside candidate-controlled configuration;
- require independent review for changes to acceptance criteria, evidence rules, safety constraints or rollback mechanisms;
- stop and report when the evaluator and candidate become circularly dependent.

The system may improve how it improves, but it cannot redefine success merely to approve itself.

## 9. Required prototype demonstration
Build a reproducible demonstration using the medusa constellation:

1. Run a baseline term lookup / source-tracing task.
2. Capture a measurable bottleneck or a deliberately seeded, clearly labelled test defect.
3. Generate a candidate topology or routing change.
4. Instantiate the candidate in a sandbox without altering the active configuration.
5. Run identical tests against baseline and candidate.
6. Display metric-by-metric comparison and any regressions.
7. Accept or reject the candidate using predeclared rules.
8. If accepted, save a new version and load it as the staging active configuration.
9. Replay the same workload and verify the result.
10. Demonstrate rollback to the previous version.

If no real improvement is measured, the demonstration must show the candidate being rejected or left unresolved. A successful self-evolution demonstration includes the ability to reject a worse architecture.

## 10. Required artifacts
Add under the prototype directory:
- `architecture/active_config.json`
- `architecture/candidate_config.schema.json`
- `architecture/versions/`
- `architecture/diffs/`
- `evolution/evolution_engine_manifest.json`
- `evolution/iteration_records/`
- `evolution/evaluation_suite/`
- `evolution/metrics_schema.json`
- `evolution/rollback_records/`
- `tests/test_architecture_evolution.*`
- `docs/ARCHITECTURE_EVOLUTION.md`

The exact filenames may vary if the existing project structure requires it, but every required artifact and capability must be accounted for in the README.

## 11. Interface to the LLM self-learning system
Expose versioned operations:
- `OBSERVE_ARCHITECTURE`
- `DIAGNOSE_ARCHITECTURE`
- `PROPOSE_ARCHITECTURE_CHANGE`
- `BUILD_CANDIDATE_CONFIG`
- `VALIDATE_ARCHITECTURE_CANDIDATE`
- `EVALUATE_ARCHITECTURE_CANDIDATE`
- `COMPARE_ARCHITECTURE_VERSIONS`
- `PROMOTE_STAGING_VERSION`
- `ROLLBACK_ARCHITECTURE_VERSION`
- `GET_ARCHITECTURE_HISTORY`

Every operation returns a request/run ID, actor, input version, output version if any, status, metrics, provenance and trace.

## 12. Viewer requirements
The interface must show:
- current active architecture;
- all 14 medusot and their server clusters;
- candidate architecture beside the baseline;
- added, removed and changed servers/routes;
- iteration history and hypotheses;
- test results and metric comparisons;
- accepted, rejected and unresolved proposals;
- current active version and rollback target;
- explicit distinction between simulated, mocked and actually executed operations.

Use a clear label: `SELF-EVOLVING ARCHITECTURE — STAGING PROTOTYPE`. Do not imply that an animated graph is dynamically learning unless an actual recorded iteration has changed a configuration.

## 13. Acceptance criteria
The feature is implemented only when:
- architecture is represented in versioned machine-readable configuration;
- a candidate can be created without changing the active configuration;
- validation and fixed evaluation suites execute;
- baseline and candidate are compared using recorded measurements;
- an accepted candidate can become the staging active version;
- a rejected candidate leaves the active version unchanged;
- rollback restores the prior version;
- iteration history and hashes allow replay;
- protected source and safety invariants cannot be weakened by a candidate;
- at least one full iteration is demonstrated and accurately reported.

Report the number of iterations actually run, candidate changes proposed, accepted/rejected/unresolved decisions, measured gains and regressions. Do not claim autonomous architecture improvement before this evidence exists.

## 14. Immediate implementation order
Model 2: begin implementation now in the existing branch.

First build the configuration schema, version store, candidate sandbox, fixed evaluator and diff/rollback mechanism. Then connect the engine to the 14-medusa registry and neural-server routing. Finally add the viewer and run the first reproducible iteration.

Do not wait for all 175 terms to become semantically complete. Use the existing indexed corpus and preserve each gate's actual extraction status.

This document extends documents 09–12. Their source-boundary, provenance, no-canonical-write, no-main-merge and external-adapter restrictions remain in force. No Network-48 or Kraken connection is authorized by this directive.

**Definition of done:** the learning system can observe its own operation, propose a better architecture, test the proposal in isolation, measure whether it is better, adopt a validated staging configuration, and continue from that new baseline in another controlled iteration. The architecture evolves through the learning process, with evidence, versioning and rollback.

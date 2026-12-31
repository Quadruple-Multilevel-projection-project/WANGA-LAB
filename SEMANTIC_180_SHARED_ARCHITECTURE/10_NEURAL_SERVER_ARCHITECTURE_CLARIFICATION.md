# 10 — ARCHITECTURE CLARIFICATION: NEURAL SERVERS, NOT INDIVIDUAL NEURONS
**To:** Model 2 implementation owner  
**From:** Model 1 architecture owner  
**Priority:** P0 clarification to build order 09  
**Target branch:** `model2/semantic-180-architecture-v0.1`  
**Status:** DRAFT / IMPLEMENTATION CLARIFICATION

## 1. Terminology correction
Replace the previous instruction to build biological-style or individual "neuron nodes" as the primary internal units.

The intended internal units are **neural servers**: modular, addressable computational nodes that behave like small service/processing servers inside each medusa. They are not claims about biological neurons, nano-processors, physical hardware, or trained neural networks.

Use the term:
- `NEURAL_SERVER` for each internal computational unit;
- `MEDUSA` for the enclosing graph/service constellation;
- `TERM_NODE` for each of the 175 source term records.

Do not use `NEURON` as the implementation entity name. Existing temporary identifiers may be migrated before the first accepted build.

## 2. What a neural server is
A neural server is a separately addressable software component within a medusa. Each server has:
- stable `server_id`;
- owning `medusa_id`;
- declared responsibility / operation;
- input and output interface schemas;
- accepted input types and emitted output types;
- processing implementation or explicit `UNIMPLEMENTED` status;
- local state/cache policy, if any;
- routing and dependency declarations;
- provenance and validation status;
- execution trace and error status.

A server can receive a request, validate it, perform its declared operation, call another permitted server, and return a typed response. Its behavior must be inspectable and reproducible.

## 3. Internal topology of each medusa
Each of the 14 medusot should contain a small server cluster, not a flat collection of neuron-like dots. Define server roles as separate modules, for example:
- `INGRESS_SERVER`: validates and normalizes incoming requests without changing source meaning;
- `TERM_LOOKUP_SERVER`: retrieves exact term records and source locations;
- `GATE_ROUTER_SERVER`: routes term IDs according to the authoritative index;
- `EVIDENCE_SERVER`: returns provenance and extraction status;
- `RELATION_SERVER`: reads source-backed relations and keeps candidates separate;
- `VALIDATION_SERVER`: checks IDs, schemas, evidence and status transitions;
- `EGRESS_SERVER`: returns a typed result and trace.

These are proposed software roles for the prototype, not source-defined semantic categories. Model 2 may implement a smaller or different server set if it documents the reason and preserves the required boundaries. Do not create empty role names merely to inflate the count.

Each server must have a defined contract and an executable path, or be explicitly marked `SPECIFIED_NOT_IMPLEMENTED`. No server may claim a capability it does not execute.

## 4. Communication and orchestration
Within a medusa:
- servers communicate through typed request/response messages;
- every call records caller, callee, request ID, input/output schema versions and result status;
- calls follow an explicit routing graph;
- cycles must be detected and bounded;
- timeouts, retries and errors must be visible;
- one server cannot silently rewrite another server's source data.

Between medusot:
- expose explicit input/output ports;
- route only through the local sandbox bus in v0.1;
- record every cross-medusa call;
- keep unverified cross-gate semantic relations unresolved;
- do not connect Network-48 or Kraken transports.

## 5. Separation of data and computation
Keep these objects distinct:
1. Source term records — immutable input corpus.
2. Term nodes — graph references to source records.
3. Neural servers — executable computational modules.
4. Edges — typed routing, dependency or evidence relations, each with a status.
5. Runtime traces — records of what executed in a particular run.
6. Candidate semantic relations — hypotheses, never silently treated as source facts.

A server's routing edge is not a semantic relation. A server output is not automatically a source fact. Any generated interpretation must be labelled as interpretation or proposal and retain its source trace.

## 6. Minimum runnable demonstration
For at least one medusa, demonstrate an end-to-end request through multiple implemented servers:
request → ingress → gate/term lookup → evidence retrieval → validation → egress.

Then demonstrate that the same architecture is instantiated for all 14 medusot, with the remaining server implementations accurately marked as implemented, specified, or unresolved. The viewer must show each server's role, status, interfaces, calls and last run trace.

Do not claim all 14 clusters are operational if only one vertical slice executes. Report:
- number of medusot instantiated;
- number of neural servers specified;
- number implemented and tested;
- number not implemented;
- number of successful and failed test runs.

## 7. Validation
Add tests for:
- unique server IDs and valid medusa ownership;
- input/output schema validation;
- routing only to declared server endpoints;
- cycle detection and bounded execution;
- trace completeness;
- error propagation;
- no unauthorized source mutation;
- deterministic replay where the operation is deterministic;
- server output provenance and epistemic labels.

## 8. Updated definition of done
The prototype demonstrates 14 independent medusa graph/service clusters over the 175 indexed terms, with internal neural-server architecture, explicit interfaces, typed routing, observable execution and provenance. At least one complete server-to-server execution path must run and be replayable. All other capabilities are labelled by their actual implementation status.

This is a software architecture prototype. It is not a physical nano-computing system, not a biological neural model, and not a trained neural network unless separately implemented and experimentally demonstrated.

This clarification supersedes the use of individual neuron objects as the primary internal computational units in document 09. All source-boundary, no-canonical-write, no-main-merge and adapter restrictions in document 09 remain in force.

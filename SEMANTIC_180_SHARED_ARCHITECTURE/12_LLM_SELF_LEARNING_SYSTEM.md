# 12 — SEMANTIC 180 AS A SELF-LEARNING SYSTEM FOR AN LLM
**To:** Model 2 implementation owner  
**From:** Model 1 architecture owner  
**Priority:** P0 — governing system-role clarification  
**Target branch:** `model2/semantic-180-architecture-v0.1`  
**Status:** DRAFT / ARCHITECTURE DEFINITION / NOT_YET_VALIDATED

## 1. Governing definition
Define the complete Semantic 180 learning architecture — the 14-medusa constellation, its neural-server clusters, the 175 indexed source terms, evidence and provenance layers, candidate-relation system, experiment engine, validation, memory/versioning and LLM interface — as:

**A SOURCE-GROUNDED SELF-LEARNING SYSTEM FOR AN LLM**  
Hebrew: **מערכת לימוד עצמי של מודל שפה גדול (LLM)**.

The purpose is to let an LLM improve its language-related representations, retrieval, reasoning procedures and source-grounded performance through a controlled cycle of observation, proposal, testing, validation, retention and later reuse.

This is a system-level learning architecture surrounding and interfacing with an LLM. Do not claim that the LLM's underlying model weights change, that it autonomously retrains itself, or that it has achieved general intelligence unless a separate training implementation and empirical evidence establish those claims.

## 2. System boundary: LLM and learning system
Keep the following components distinct and connected through explicit versioned interfaces:

1. **LLM core:** the language model that receives context and produces outputs. Its weights are external to this prototype unless an explicitly authorized training pipeline is later added.
2. **Semantic 180 learning system:** the 14 medusot, neural servers, source corpus references, evidence graph, experiment/evaluation engine, controlled memory and update ledger.
3. **Source corpus:** the authoritative documents and the 175 indexed term records. This is evidence material, not mutable model memory.
4. **Runtime interface:** the adapter through which the LLM requests retrieval, source tracing, candidate generation, evaluation and approved memory retrieval from Semantic 180.

The learning system supports the LLM; it does not replace the LLM. The LLM may propose candidate structures, but cannot declare its own proposals source-backed or approve them without the defined validation process.

## 3. What “self-learning” means in this architecture
Implement self-learning as a closed, auditable improvement loop:

`LLM TASK / OBSERVATION → RETRIEVE SOURCES → BUILD REPRESENTATION → IDENTIFY GAP / ERROR → PROPOSE UPDATE → RUN TESTS → VALIDATE → ACCEPT / REJECT / UNRESOLVED → VERSIONED MEMORY → FUTURE LLM CONTEXT`

The loop must be capable of:
- identifying a retrieval failure, unsupported claim, ambiguity, contradiction or semantic drift;
- locating the relevant source material and preserving exact provenance;
- proposing a revised representation, relation, routing rule or retrieval strategy;
- testing the proposal against fixed and newly added evaluation cases;
- accepting only changes that pass their declared criteria;
- retaining accepted changes as versioned external memory or configuration;
- retrieving accepted changes in later LLM tasks;
- detecting regressions and rolling back a harmful update.

The loop may use the LLM to generate proposals and explanations. Validation must be independently checkable against sources and test criteria; an LLM agreeing with its own output is not validation.

## 4. Learning layers
Implement and expose these distinct learning layers:

### A. Source learning
The system acquires source references, extracts source-bounded records and tracks extraction completeness. The source itself remains immutable.

### B. Structural learning
The system organizes terms, gates, graphs, routes and typed relations. Changes are staged, validated and versioned.

### C. Operational learning
The system tests retrieval methods, routing policies, server configurations and processing sequences against measurable tasks.

### D. Evaluative learning
The system records errors, corrections, test outcomes, regressions and unresolved cases. It distinguishes source truth from model-generated hypotheses.

### E. LLM adaptation interface
The system supplies validated context, retrieval results, examples and approved memory to the LLM. Later, a separately authorized pipeline may use curated datasets for fine-tuning, adapters or other parameter updates. Such training is not part of v0.1 unless implemented and tested explicitly.

Do not collapse these layers into one generic “learning” score.

## 5. Role of the 14 medusot and neural servers
The 14 medusot form the distributed learning architecture. Each medusa is a separately addressable graph/service cluster associated with its exact indexed gate range.

Its internal neural servers perform declared functions such as:
- source and term retrieval;
- gate-based routing;
- representation construction;
- relation proposal;
- evidence tracing;
- contradiction and drift detection;
- evaluation and validation;
- memory/version management;
- result packaging for the LLM.

These are computational service roles, not biological neurons or physical nano-servers. A server must be executable or marked `SPECIFIED_NOT_IMPLEMENTED`. Do not claim that all 14 medusot learn or execute if only a subset has working implementations.

## 6. Memory architecture
Keep at least these stores logically separate:
- immutable source corpus references and source snapshots;
- 175-term index and gate allocation;
- accepted semantic/structural representations;
- candidate and rejected relations;
- validated learning memories;
- unresolved questions and evidence gaps;
- task/evaluation datasets;
- execution traces and model feedback;
- version and rollback ledger.

Each memory item must include provenance, status, creation/update event, source snapshot and validation record. The LLM must be able to distinguish:
- source-backed content;
- validated system representation;
- prior model output;
- candidate hypothesis;
- unresolved information.

Never promote an LLM-generated statement into source truth merely because it was repeated or stored.

## 7. Feedback and evaluation protocol
For every learning cycle, record:
- `learning_run_id`;
- task and observed failure/success;
- LLM identifier/version and relevant configuration, where available;
- medusa and neural-server versions;
- source snapshot IDs and hashes;
- retrieved evidence and exact locators;
- proposed changes;
- evaluation dataset and test protocol;
- baseline and post-change measurements;
- accepted/rejected/unresolved decisions and reasons;
- regression results;
- memory snapshot before and after;
- reproducibility and rollback information.

Use task-specific measurable criteria, such as exact-source retrieval, correct gate routing, provenance completeness, contradiction detection, drift detection and repeatability. Do not invent a universal intelligence or learning metric.

## 8. Parameter learning versus external-memory learning
This distinction is mandatory:

- **External-memory / system learning:** updates validated graphs, indexes, retrieval policies, tool configurations and versioned memories. This is the primary v0.1 target.
- **Parameter learning:** changes LLM weights through fine-tuning, adapters or another training method. This requires a separate authorized training pipeline, curated data, held-out evaluation, safety checks, versioning and rollback.

Do not describe external memory updates as weight training. Do not imply that a base LLM has learned permanently from a conversation unless its parameters or persistent learning system were actually updated and verified.

## 9. LLM integration contract
Expose a versioned local interface for at least:
- `RETRIEVE_SOURCE_CONTEXT`
- `LOOKUP_TERM`
- `TRACE_CLAIM_TO_SOURCE`
- `ROUTE_TO_MEDUSA`
- `PROPOSE_SEMANTIC_UPDATE`
- `RUN_LEARNING_EVALUATION`
- `VALIDATE_UPDATE`
- `GET_APPROVED_MEMORY`
- `GET_UNRESOLVED_ITEMS`
- `REPLAY_LEARNING_RUN`
- `ROLLBACK_UPDATE`

Each response must carry provenance, epistemic status, source snapshot, system version and execution trace. In v0.1, use local/mock interfaces where necessary and label them `MOCKED`; no undocumented external endpoint or live model-weight update.

## 10. Anti-drift rules for self-learning
The learning system must enforce:
- source before interpretation;
- no institutional or model authority in place of source evidence;
- no silent term substitution or boundary expansion/reduction;
- analogy is not identity;
- absence of evidence is not evidence of negation;
- unresolved stays unresolved;
- candidate relations never silently become accepted facts;
- summaries and visualizations cannot erase source distinctions;
- model-generated explanations remain distinguishable from source text;
- every accepted change can be traced, tested and rolled back.

A learning mechanism that reinforces its own unsupported outputs is a failure mode, not successful learning.

## 11. v0.1 implementation scope
Implement first:
1. the 14 medusa graph/service objects and 175 source-linked term references;
2. the neural-server topology and at least one executable end-to-end path;
3. source/evidence retrieval and exact provenance;
4. candidate-update staging;
5. a small fixed evaluation suite;
6. validation, versioned external memory and rollback;
7. an LLM-facing local interface contract and a mock adapter if no real LLM endpoint is authorized;
8. a viewer that shows the learning cycle and its actual execution states.

Do not wait for every source extraction to become semantically complete. Preserve the extraction status of each gate. Gates א׳–ח׳ remain incomplete wherever the source extraction index says so; ט׳–י״ד retain only the status actually recorded there.

## 12. Acceptance criteria and claims boundary
The v0.1 prototype demonstrates an LLM self-learning system architecture only when it can execute and replay at least one complete, source-grounded improvement cycle, for example:
- retrieve a term/source;
- identify a defined retrieval or structural issue;
- propose a candidate correction;
- test it against declared cases;
- validate or reject it;
- store the result in versioned external memory;
- retrieve that approved memory in a later simulated or real LLM request.

Report separately:
- medusot instantiated;
- neural servers specified / implemented / tested;
- learning cycles executed;
- candidate changes accepted / rejected / unresolved;
- measured before/after task results;
- replay and rollback test outcomes;
- real LLM adapter versus mock adapter;
- whether any parameter training occurred (default: NO).

Passing these criteria establishes a prototype of a source-grounded self-learning system for an LLM. It does not by itself establish autonomous self-training, permanent changes to LLM weights, general language understanding, or production readiness.

## 13. Build instruction
Update the Model 2 demo and README to present the architecture as:

**SEMANTIC 180 — SOURCE-GROUNDED SELF-LEARNING SYSTEM FOR AN LLM**  
**Core architecture:** 14-medusa neural-server constellation  
**Current source base:** 175 indexed terms  
**Learning mode in v0.1:** controlled structural, operational and external-memory learning  
**LLM parameter training:** not implemented unless separately evidenced

This document extends document 11 and governs the meaning of “self-learning” for this implementation. Documents 09 and 10 remain in force. Keep the branch separate; no merge to `main`, no canonical source writes, no publication, and no live Network-48 or Kraken connection without separately verified contracts and authorization.

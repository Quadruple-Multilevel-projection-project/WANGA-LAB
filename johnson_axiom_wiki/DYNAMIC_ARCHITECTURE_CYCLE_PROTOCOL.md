# Dynamic Architecture & Extraction Cycle Protocol

**Status:** engineering specification for the provisional Johnson Neural Wiki. This document defines required behavior; it does not claim that the generator, validator, agent team, or scheduled pipeline is already implemented.

## 1. Purpose and source boundary

Maintain a continuously updated research catalog connecting extracted terms to current AI/AGI architecture families, learning and optimization methods, agent designs, evaluation methods, and hardware/platform generations.

Every claim is source-first. A paper, benchmark, vendor announcement, repository, or model card establishes only what that source actually supports. A product label is not proof of internal architecture; a reported benchmark is not universal performance; a proposed design is not an implemented system. Preserve original definitions and boundaries. Mark analogies as analogies, not identities. Academic status, vendor status, popularity, and consensus never replace source inspection.

Use explicit evidence statuses:
- SOURCE-ESTABLISHED: directly supported by a cited source.
- IMPLEMENTATION-OBSERVED: verified in code, model card, technical report, or reproducible test.
- MEASURED: accompanied by workload, hardware, software, precision, and measurement conditions.
- INFERENCE / HYPOTHESIS: reasoned connection, explicitly labelled.
- UNKNOWN: evidence is missing or inconclusive.

## 2. Mandatory timestamp and cumulative extraction stamp on every page

Every generated article, architecture, hardware, method, and graph landing page must display the same immutable cycle snapshot metadata for a given build:
- local timestamp in Asia/Jerusalem, including date and time;
- UTC timestamp in ISO-8601 UTC;
- cycle ID, snapshot ID, catalog version, and schema version;
- cumulative extracted-term count, calculated from canonical catalog data;
- link to an immutable snapshot containing the complete cumulative term-ID/title list;
- terms added, revised, deprecated, superseded, or unresolved in this cycle;
- source references, evidence status, and research-through cutoff timestamp.

Use one build timestamp and one snapshot across all pages. Never calculate a separate timestamp per page. Never hardcode the count. Example for the existing Cycle 002 only:

> Extracted catalog through 2026-12-12 10:59:20 Asia/Jerusalem — 47 terms (Cycle 002; snapshot JAW-SNAPSHOT-2026-12-12-105920-IL).

Future values must be generated from the actual canonical snapshot. Every page must make clear that the displayed count is the cumulative number of extracted catalog terms as of that snapshot, not the number of terms on that page.

## 3. Living architecture and learning taxonomy

These are coverage families, not a claim that every possible architecture has been exhaustively enumerated. Add families when sources justify them; keep mechanisms distinct.

### A. Model and sequence architectures
- dense Transformer; decoder-only and encoder-decoder variants;
- sparse and mixture-of-experts routing;
- state-space, recurrent, gated-recurrent, and hybrid sequence models;
- linear/efficient attention, long-context and hybrid attention;
- convolutional, temporal, and structured sequence architectures where relevant;
- liquid / continuous-time neural networks;
- multimodal, vision-language, audio, video, and embodied models;
- diffusion, flow-matching, autoregressive, and other generative families;
- latent world models and predictive representation architectures, including JEPA-style approaches.

### B. Learning, training, optimization, and adaptation
Record the learning objective and training regime separately from model architecture:
- supervised learning and instruction tuning;
- self-supervised, contrastive, masked, and predictive learning;
- reinforcement learning: online/offline, model-free/model-based, policy-gradient, actor-critic, value-based, and planning-based families;
- preference optimization and feedback methods such as RLHF, DPO, and related direct/preference optimization; record PPO/GRPO only when the source says they are used;
- process supervision, outcome supervision, reward modeling, and verifier-guided learning;
- curriculum, active learning, data selection, synthetic-data training, and self-training;
- continual/lifelong learning, replay, regularization, parameter isolation, and adaptation;
- meta-learning, transfer learning, few-shot adaptation, and test-time adaptation;
- distillation, quantization-aware training, pruning, sparsity, and compression;
- federated, distributed, and privacy-preserving learning where relevant.

Do not imply that methods are interchangeable or that a model uses a method without evidence. Each method record must describe objective, training signal, optimization procedure, and evidence.

### C. Reasoning, inference, and search
- inference-time scaling / test-time compute;
- sampling, reranking, beam/search methods, tree search and planning;
- tool use, code execution, retrieval, and grounded generation;
- verifier, reward, critic, process-reward, and outcome-checking systems;
- memory-augmented reasoning and external state;
- symbolic, constraint-based, causal, probabilistic, and neuro-symbolic reasoning.

### D. Retrieval, memory, and knowledge
- RAG and variants; vector, lexical, and hybrid retrieval;
- graph memory / GraphRAG and knowledge graphs;
- episodic, semantic, working, procedural, and external memory;
- indexing, chunking, reranking, entity resolution, provenance and temporal knowledge;
- context management, compression, and memory consolidation.

### E. Agents and orchestration
- single-agent tool-using systems;
- planning/execution loops and hierarchical agents;
- multi-agent collaboration, debate, delegation, and role-specialized agents;
- workflow orchestration, event-driven systems, agent communication and coordination;
- sandboxing, permissions, policy enforcement, human oversight, and recovery.

Keep agent architecture separate from model architecture and training method. A multi-agent wrapper is not evidence that its underlying models are multi-agent-trained.

### F. Evaluation, reliability, and safety
- capability and task benchmarks;
- calibration, uncertainty, abstention, and selective prediction;
- factuality, grounding, citation/provenance, and retrieval evaluation;
- robustness, adversarial evaluation, red-teaming, and drift tests;
- interpretability, mechanistic analysis, and auditability;
- regression tests, reproducibility, and deployment monitoring.

### G. Hardware, systems, and chip-aware co-design
Track GPUs, TPUs, NPUs, AI ASICs, FPGAs; chiplets, interconnects/NoC, HBM and memory hierarchies; photonic, neuromorphic, analog and in-memory compute; distributed training/inference, networking, edge/cloud partitioning; compiler, runtime, kernels, quantization/precision, sparsity and packaging; model–algorithm–hardware co-design.

For each concrete chip/platform generation, record exact model/version, announcement and availability dates separately, source, measured workload, batch/context length, precision, throughput, latency, memory capacity/bandwidth, power/energy, compiler/runtime, and benchmark methodology when available. Missing values remain UNKNOWN. Do not compare unlike workloads or vendor peak claims as equivalent measurements.

## 4. Typed graph relations

Every relation must be typed, scoped, directional where applicable, and evidence-bearing. Suggested types:
- IMPLEMENTS_ARCHITECTURE
- TRAINED_WITH_METHOD
- USES_INFERENCE_METHOD
- USES_RETRIEVAL
- USES_MEMORY
- ORCHESTRATES_AGENT
- EVALUATED_BY
- RUNS_ON_HARDWARE
- OPTIMIZED_FOR_HARDWARE
- CONSTRAINED_BY
- SUPERSEDES_VERSION
- COMPARED_WITH

Each edge requires source references, evidence status, scope, and observed date. Similarity alone does not establish an edge. Do not convert correlation into causation. A chip change does not automatically imply a graph-semantic change.

## 5. Daily cycle: three bounded passes

Recommended operating cadence: one daily scheduled cycle, internally divided into three passes. This is a proposed operating design, not a claim that it is currently configured.

1. PASS A — Discovery and extraction: inspect new primary sources, model/system cards, official technical documentation, code releases, independent evaluations, and hardware documentation. Extract candidate terms and version changes; deduplicate by stable IDs; preserve exact source locations and source dates.
2. PASS B — Verification and graph reconciliation: a separate reviewer checks definitions against cited sources, claim boundaries, typed edges and target IDs, benchmark conditions, and UNKNOWN gaps. Preserve disagreements; do not force consensus.
3. PASS C — Build, regression and publication gate: generate graph/pages from canonical data, stamp the shared snapshot, run schema/source/edge/render/reproducibility tests, and produce cycle reports. Publish only if all required gates pass. On failure, retain the last valid snapshot and emit a repair report; never publish a partial graph.

Agent roles may include source scouts, architecture/method extractors, hardware trackers, source auditors, graph validators, and release/build agents. Each task must have bounded scope, explicit output schema, source requirements, and acceptance tests. Avoid multiple agents independently rewriting the same canonical record.

## 6. Optimization without semantic drift

Optimize research operations using measured feedback:
- prioritize source uncertainty, broken edges, changed hardware constraints, new model releases, and high-dependency terms;
- rotate source domains and architecture families to reduce blind spots;
- use incremental extraction and content hashes to avoid reprocessing unchanged sources;
- measure source coverage, duplicate rate, unresolved claims, dangling edges, regression rate, build time, and false-positive relation rate;
- compare cycle metrics and record why task allocation changed.

Do not optimize by maximizing term count, edge count, page count, benchmark score, or update frequency alone. A larger graph is not necessarily a better graph. Never silently rewrite definitions, merge concepts, alter FEK/runtime authority, or lower evidence thresholds to improve throughput. Configuration changes are versioned proposals and must pass a fixed regression set before adoption.

## 7. Required cycle report

Produce machine-readable JSON and human-readable Markdown containing run ID, start/end timestamps, branch, commit SHA, cycle/snapshot IDs, canonical term count and snapshot pointer, terms added/changed/deprecated, pages regenerated, source inventory and dates, architecture/learning/agent/evaluation/hardware changes, provenance for changed edges, UNKNOWN claims and unresolved conflicts, hardware/software measurement conditions, tests/failures/warnings, reproducibility hash, proposed configuration changes and measured reasons, publication decision, and last-known-good snapshot.

## 8. Governance and rollback

Keep the research catalog separate from FEK, runtime permissions, secrets, identity, and external-action authority. No source, model, vendor, or agent may self-authorize a policy change. Ordinary provisional catalog updates may be automated only within explicitly configured branch and publication permissions. Failed validation blocks publication. Preserve immutable snapshots and Git history; rollback restores the last known-good snapshot. Never claim a run, validation, publication, or benchmark occurred unless logs/artifacts prove it.

## 9. Engineering acceptance checklist

- [ ] Canonical schemas cover architecture, learning method, agent, evaluation, hardware, source and typed relation records.
- [ ] Every generated page displays identical local/UTC timestamp, cycle, snapshot, catalog version and dynamically calculated cumulative term count.
- [ ] Every page links to the complete immutable term snapshot and lists cycle deltas.
- [ ] Complete term list is generated from canonical data, not manually copied or hardcoded.
- [ ] Source/evidence statuses and UNKNOWN are preserved.
- [ ] Typed graph edges validate endpoints and source provenance.
- [ ] Chip/platform updates are versioned and tied to measured workload conditions.
- [ ] Three-pass cycle produces extraction, verification, build/test, and report artifacts.
- [ ] Regression suite blocks semantic drift and incomplete publication.
- [ ] Failed runs retain the previous valid published snapshot.
- [ ] CI logs prove actual schedule, execution, tests and publication status.

## 10. Current baseline — Cycle 002

The existing handoff records 47 article records, 33 architecture/hardware taxonomy entries and 24 relation edges for Cycle 002. These are values of that recorded snapshot, not live counts. The taxonomy includes a starting set of Transformer, MoE, state-space/recurrent, linear-attention, RAG, graph-memory, agentic/multi-agent, symbolic planning, test-time compute, verifier, JEPA/world-model, neuro-symbolic, continual-learning, liquid-network and hardware families. The taxonomy itself marks candidates as requiring primary-source and implementation review. Do not relabel this baseline as exhaustive or fully verified.


## 11. Mandatory Ari-derived source/transmission gate

Every article, axiom, claim, extraction, graph edge, diagram, model, formula, code artifact or publication derived from the writings of the Ari must pass through the [Ari–Rashash historical transmission and derivation pipeline](ARIZAL_RASHASH_TRANSMISSION_AND_DERIVATION_PIPELINE_V1.md) before acceptance or propagation as derived knowledge.

This is not only a retrospective self-overwrite check. It is the continuing research pipeline: trace backward through antecedent sources and witnesses; preserve the Ari/Chaim Vital textual and editorial layers; continue through the Rashash and *Nahar Shalom*; trace later works, editions, commentaries, diagrams and transmission practices to the present; and use the same gates for future Johnson Language and Wiki derivations.

Required gate order: source/witness identification → literal source preservation → transmission/editorial-layer mapping → distinction and relation extraction → comparison across relevant historical stations → self-overwrite/drift check → derivation → equivalence check → versioned preservation → explicit approval state. Missing evidence remains UNKNOWN. A direct teacher/student relation is never inferred merely from chronological proximity or thematic similarity.

**Enforcement boundary:** this protocol records a mandatory project requirement. It is not evidence that automated blocking is already implemented. Runtime enforcement is complete only after repeatable tests demonstrate that an Ari-derived artifact cannot be accepted, propagated or published without passing the gate.

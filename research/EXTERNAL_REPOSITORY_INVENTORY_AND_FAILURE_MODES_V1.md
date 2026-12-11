# External Repository Inventory for Johnson Abstract Points
Prepared: 2026-12-11

## Purpose and evidence rules
This first-pass inventory defines the next source-audit phase for Johnson Abstract Points / Johnson Mapping Processor. “Project states” means the repository's own README or docs; “observed limitation” means explicitly acknowledged by the project; “audit gap” means not established by the files inspected. Absence from a README is not proof a feature is absent from the full repository.

## Executive finding
Highest-value repositories for deeper comparison:
1. Etz Chaim AI — typed cognitive modules, source-linked specs, E1–E6 evidence labels, provenance-bearing channels, rectifiers, adversarial probes and self-improvement governance.
2. Yochai Open KG — source-linked semantic passages, canonical concepts, typed relationships and prerequisite learning DAG.
3. Sefaria/AppliedAI Virtual Havruta — RAG, source filters, multi-perspective answers, prompt/config separation, logging and token tracking.
4. qbl-graph — graph/ontology representation and source-attributed correspondences.
5. Sefirot and Tzimtzum Engine — perspective orchestration, information constraints and role separation.
6. PITOMADOM.C — Hebrew triliteral roots, root-level attention and numerical encodings; performance and novelty claims need independent benchmarks.
7. Layer8/TRACE/COS and Seal for Every Mind — useful patterns for labeling hypotheses, versioning normative commitments and verifying hashes, not proof of AGI.

No reviewed repository establishes AGI. This finite search cannot prove that no complete Lurianic AI exists anywhere.

## Repository inventory

### Direct architecture and agent-runtime projects

| Repository | What the project says it contains | Stated limitations / risks | What Johnson should inspect |
|---|---|---|---|
| [Etz Chaim AI](https://github.com/yohanpoul/etz-chaim-ai) | Python cognitive OS for LLM agents. README states 10 cognitive faculties, 13 rectifiers, 11 adversarial probes, 22 typed paths, 1,696 primary-source specs with E1–E6 labels and a nightly improvement daemon. Architecture doc defines typed inputs/outputs, metrics, rectifier links and spec references. | Self-improving spec mutation needs verification and human review. Capability claims require reproduction. Important correction: it explicitly has epistemic labels and provenance controls; it is inaccurate to claim it lacks these. | memory/ARCHITECTURE.md, memory/DECISIONS.md, verify-spec agent, spec corpus, rectifier code, tests, failure traces and auto-improve workflow. Compare E-labels to Johnson epistemic states and typed paths to REL. |
| [Tzimtzum Creation Engine](https://github.com/keninhio/tzimtzum-engine) | Claude Code multi-agent workflow with Concept and Embodiment modules. Concept phase: seven agents, up to three cycles. Embodiment: six agents plus transmission layer, fixed eight-call budget. Describes information withholding, blind pairs and synthesis. | README reports role drift when an agent sees too much original input; embodiment stage has no revision loop. Tied to Claude Code/subagent invocation. These are project scope limits, not proof it fails on every task. | concept-engine and embodiment-engine docs, prompts, example runs and evaluation notes. Model information-access policies explicitly. |
| [Sefirot chatbot](https://github.com/cursedhelm/Sefirot) (README refers to the older EveryOneIsGross/Sefirot URL) | Proof-of-concept chatbot traversing sefirot as perspectives, using OpenAI models and final reflection. | README explicitly calls pathfinding placeholder/messy, prompts underdefined, and long-term memory/UI TODOs. | Actual script, prompts, traversal logic and sample outputs. Use as baseline only; replace implicit perspective prompts with schemas, source records, relation types and tests. |
| [PITOMADOM.C / Janus Architecture](https://github.com/ariannamethod/pitomadom.c) | Single-file C experiment claiming 3.12M parameters, Hebrew triliteral-root representation, root-level attention, gematria and ordinal encoding; README compares Python, Go and C generations. | Strong novelty/emergence claims are project claims. README examples are not controlled benchmarks and cannot establish general semantic coherence. | C source, generation code, corpus/license, tests and baselines. Treat as an alternative representation experiment, not evidence of Johnson's claims. |

### Knowledge graph, ontology and source-grounding infrastructure

| Repository | What the project says it contains | Stated limitations / risks | What Johnson should inspect |
|---|---|---|---|
| [Yochai Open KG](https://github.com/Lightning-Learning-Studios/yochai-kg) | Read-only MCP gateway to Neo4j Jewish textual graph. docs/schema.md describes Text, TextUnit, SemanticUnit, Entity, CanonicalConcept, Constellation, Galaxy and learning corridors; typed relationships, source anchors, embeddings and prerequisite DAG. Counts are production counts dated June 2026 and may change. | Docs explicitly say LLM-extracted Entity nodes are evidence, not adjudicated truth. Gateway is read-only; graph infrastructure alone is not a cognitive-process model. | docs/schema.md, quickstart, disclaimer, tool schemas. Compare SemanticUnit, CanonicalConcept, typed relations, provenance and source anchoring to Johnson point/REL contracts. |
| [Sefaria/AppliedAI — Virtual Havruta](https://github.com/Sefaria/AppliedAI) | RAG study companion. README describes YAML prompt/config, multiple LLM chains, primary/secondary source filters, anti-attack, adaptation, editing, optimization, QA, logging and token tracking. | README describes aims and functions, not independent accuracy results. Citation correctness, retrieval misses and disagreement handling need tests. This audit did not establish that its citations are wrong. | Prompt/config files, retrieval implementation, citation flow, tests and sample conversations. Test whether Johnson epistemic state improves citation accuracy over a RAG baseline. |
| [qbl-graph](https://github.com/argotechnica/qbl-graph) | Neo4j/Cypher graph of correspondences in Western Hermetic Qabalah, primarily based on Israel Regardie; author hopes eventually to add multiple systems with source attribution. | Author says the prior ontology editor felt restrictive. This is an experiment, and Hermetic Qabalah must not be conflated with Lurianic Kabbalah. | Graph data, schema, Cypher import and attribution. Preserve tradition, source, date and interpretive lineage. |

### Research hypotheses, normative seals and discovery directories

| Repository | What the project says it contains | Stated limitations / risks | What Johnson should inspect |
|---|---|---|---|
| [Layer8 / TRACE / COS](https://github.com/Senka-Fujinami/Layer8-Cognitive-Architecture) | Research materials and draft models about human/AI cognition, interpretation, decision-making, transmission, observation, mismatch and instability. | README explicitly says these are working hypotheses, not established scientific findings, validated clinical tools or empirically confirmed protocols. | White paper and COS materials. Preserve a claim-status field distinguishing hypotheses from validated results. |
| [Seal for Every Mind](https://github.com/ichaimsem/seal-for-every-mind) | Versioned normative text, SHA-256 hashes, verify.py, preserved v1 and current v2; README says corrections from other models led to revisions. | Hash validity proves text integrity relative to expected bytes, not truth, model behavior or compliance. Normative commitments are not an executable cognitive architecture. | Verify script, version history and correction provenance. Separate normative rules from observed behavior and test results. |
| [Jewish & Torah Tech Projects](https://github.com/danielrosehill/Jewish-AI-Projects) | Curated directory of chatbots, datasets, text tools, MCP servers, APIs and related projects; it says inclusion is not endorsement. | Directory is not a system or benchmark; entries can become stale. | Use as discovery index, then verify each primary repository, license, status and checked date. |

## Important correction to the previous comparison
The initial summary described Etz Chaim AI as weak on epistemic status/provenance. That was too broad. Its memory/ARCHITECTURE.md explicitly defines E1–E6 evidence labels, provenance-bearing score channels, bidirectional audits between code references and spec IDs, and plan/verify/PR controls for spec mutations.

So Johnson's potential differentiator cannot simply be “we have provenance and epistemic labels.” The useful question is whether Johnson offers a more general, interoperable point-level contract across heterogeneous ontologies and perspectives, and whether it handles unresolved alternatives, context, place/time and semantic superposition better in matched tests. Etz Chaim already overlaps with several proposed features.

## Cross-project failure-mode taxonomy (first pass)
1. Prompt-only semantics — Sefirot README says pathfinding is placeholder/messy and prompts are underdefined. Evidence: project README.
2. Agent role leakage — Tzimtzum README reports drift when an agent sees too much input; embodiment has no revision loop. Evidence: project README.
3. Extracted entity mistaken for truth — Yochai explicitly says extracted entities are evidence, not adjudicated truth.
4. Hypothesis mistaken for validation — Layer8 explicitly labels models exploratory and unverified.
5. Integrity mistaken for truth — hash checks detect byte changes, not factual correctness. Inference from stated mechanism.
6. Novelty claims without comparative evaluation — PITOMADOM README makes strong claims; shown examples alone are not controlled benchmarks. Audit gap, not proof claims are false.
7. Ontology overconstraint / tradition conflation — qbl-graph author reports editor constraints and focuses on Hermetic Qabalah.
8. RAG aims without independent evaluation — Virtual Havruta README describes goals/functions; this audit has not found measured accuracy evidence.
9. Self-improvement mutation risk — Etz Chaim describes safeguards; next audit must check actual code/CI enforcement rather than assume success or failure.

## Parameter framework for the next stage
Every repository and claim should receive:
- project_id, canonical_repo_url, aliases, visibility, default_branch, license
- project_type: runtime / agent workflow / ontology / knowledge graph / model experiment / normative spec / directory
- source_checked_at, commit_sha, files_reviewed, files_not_reviewed
- architecture_claim, implementation_evidence, test_evidence, benchmark_evidence
- epistemic_status: VERIFIED_IN_SOURCE / PROJECT_REPORTED / INFERRED / NOT_FOUND_IN_REVIEWED_FILES / NOT_AUDITED / CONTRADICTED
- provenance_fields, relation_types, uncertainty_model, alternative-state support, temporal/context model
- failure_mode, failure_source, reproducibility, severity, confidence
- reusable_patterns, anti-patterns, Johnson_mapping, open_questions, next_action

Do not treat NOT_FOUND_IN_REVIEWED_FILES as equivalent to “does not exist in repository.” Do not assign superiority percentages without comparable benchmark data.

## Recommended audit order
Phase 1 — deep code audit:
1. Etz Chaim: specs, E-labels, typed paths, rectifiers, adversarial probes, auto-improve, CI/tests and failure traces.
2. Yochai: full schema, live tool contracts, provenance and entity-extraction caveats.
3. Virtual Havruta: retrieval, prompt config, citation generation, anti-attack and evaluation.
4. Sefirot: script, prompts, traversal and TODOs.
5. Tzimtzum: agent prompts, information access, revision handling and examples.

Phase 2 — representational alternatives:
6. qbl-graph schema and attribution.
7. PITOMADOM C source, dataset and baselines.
8. Layer8/COS paper and evidence labeling.
9. Seal verifier and revision provenance.
10. Expand discovery from Jewish-AI-Projects and GitHub search; deduplicate aliases.

Phase 3 — matched evaluation:
Use shared tasks: source-grounded questions, conflicting interpretations, missing sources, temporal changes and typed-relation extraction. Compare identical inputs/models where feasible. Measure citation precision, relation accuracy, calibration, contradiction retention, task success, latency and cost. Publish negative results and ablations.

## Primary repository links
- https://github.com/yohanpoul/etz-chaim-ai
- https://github.com/Lightning-Learning-Studios/yochai-kg
- https://github.com/EveryOneIsGross/Sefirot (README clone target resolves to https://github.com/cursedhelm/Sefirot)
- https://github.com/keninhio/tzimtzum-engine
- https://github.com/Senka-Fujinami/Layer8-Cognitive-Architecture
- https://github.com/ichaimsem/seal-for-every-mind
- https://github.com/ariannamethod/pitomadom.c
- https://github.com/argotechnica/qbl-graph
- https://github.com/danielrosehill/Jewish-AI-Projects
- https://github.com/Sefaria/AppliedAI

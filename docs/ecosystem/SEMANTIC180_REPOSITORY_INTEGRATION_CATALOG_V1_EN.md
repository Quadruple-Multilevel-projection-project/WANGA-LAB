# Semantic 180 / AoA / RDMS / VTA — Repository Integration Map
**Version:** 1.0.0 · **Date:** 2026-12-13 · **Status:** Source-reviewed map; proposed integrations pending review

> This is a navigation index across GitHub repositories, applications, specifications, and research projects. It does not claim that components are connected, interfaces are live, or proposed capabilities are implemented. Each entry separates inspected evidence from proposals.

## 1. Purpose

Place each topic in the repository best suited to own it, preserve repository identity, and provide a participation path. **Repositories retain their own responsibilities; integration uses explicit contracts, links, versions, and evidence—not automatic semantic or technical merging.**

## 2. Architecture map

| Layer / topic | Canonical home | Responsibility | Status |
|---|---|---|---|
| Semantic 180 / Neural Wikipedia | [WANGA-LAB](https://github.com/Quadruple-Multilevel-projection-project/WANGA-LAB) | Sources, extraction, distinctions, relations, graphs, provenance | Documentation and code exist; coverage incomplete |
| Architecture of Architectures (AoA) | [Cognitive Kernel](https://github.com/Quadruple-Multilevel-projection-project/WANGA-LAB/blob/main/johnson_axiom_wiki/ARCHITECTURE_OF_ARCHITECTURES_COGNITIVE_KERNEL_V0_1.md) | Parent framework; discernment before representation | Postulates/specification; full implementation not established |
| RDMS | [RDMS specification](https://github.com/Quadruple-Multilevel-projection-project/WANGA-LAB/blob/main/johnson_axiom_wiki/REQUIREMENT_DERIVED_MODEL_SYNTHESIS_V0_1.md) | Diagnose learning requirements and derive model requirements | Proposed subsystem |
| VTA | [Hebrew](https://github.com/Quadruple-Multilevel-projection-project/WANGA-LAB/blob/feature/vitruvian-tailors-architecture-v1/neural_wikipedia/architecture/VITRUVIAN_TAILORS_ARCHITECTURE_V1_HE.md) · [English](https://github.com/Quadruple-Multilevel-projection-project/WANGA-LAB/blob/feature/vitruvian-tailors-architecture-v1/neural_wikipedia/architecture/VITRUVIAN_TAILORS_ARCHITECTURE_V1_EN.md) | Subject-specific tailoring and Tailor's Kit specification | Specified; parts not implemented |
| Johnson Scissors | [VTA folder](https://github.com/Quadruple-Multilevel-projection-project/WANGA-LAB/tree/feature/vitruvian-tailors-architecture-v1/neural_wikipedia/architecture) | Controlled, source-preserving cutting | DESIGN CONCEPT / NOT VERIFIED |
| Tailor's Kit Generator | [VTA folder](https://github.com/Quadruple-Multilevel-projection-project/WANGA-LAB/tree/feature/vitruvian-tailors-architecture-v1/neural_wikipedia/architecture) | Generate tools specific to each pattern | SPECIFIED / NOT IMPLEMENTED |
| WANGA-X | [Blueprint engine](https://github.com/Quadruple-Multilevel-projection-project/WANGA-LAB/tree/main/wanga_x_v1) | Generate Blueprint IR from requirements | Executable structural prototype; does not train neural weights |
| AI231 Meta-Agent Factory | [Specification](https://github.com/Quadruple-Multilevel-projection-project/WANGA-LAB/blob/main/docs/AI231_META_AGENT_FACTORY_V1.md) | Agent contracts, permissions, validation, lifecycle | Specification; component statuses differ |
| Qualia / AI231 research | [Qualia](https://github.com/Quadruple-Multilevel-projection-project/Qualia) · [AI231.meta.io](https://github.com/Quadruple-Multilevel-projection-project/AI231.meta.io) | Logic, abstract representation, agents, relational structures | Research proposals |
| ARK Oversight | [ARK-KERNEL-OVERSIGHT](https://github.com/Quadruple-Multilevel-projection-project/ARK-KERNEL-OVERSIGHT) | Oversight, human review, rights, appeals, evidence | Proposed controls |
| Deployment infrastructure | [ai-agent-terraform](https://github.com/Quadruple-Multilevel-projection-project/ai-agent-terraform) | Potential multi-environment deployment | README warns main is stale |
| Repository discovery graph | [Neural Johnson Repository Graph](https://github.com/Quadruple-Multilevel-projection-project/WANGA-LAB/tree/main/neural_johnson_repository_graph) | Repository/source discovery graph | SEED / READ-ONLY |
| Rashash, Ari, Maimonides, 360 and sparks | [Neural Wikipedia](https://github.com/Quadruple-Multilevel-projection-project/WANGA-LAB/tree/main/neural_wikipedia) | Source-domain pages, extraction, distinctions | Research corpus; each mapping needs evidence |

## 3. Repository profiles — application, capabilities, and participation

### 3.1 WANGA-LAB — core repository
[Open repository](https://github.com/Quadruple-Multilevel-projection-project/WANGA-LAB)

**What it is:** The central research/engineering repository for evidence integrity, logic mining, provenance reconstruction, drift analysis, and verification. It also contains Semantic 180, Neural Wikipedia, AoA, RDMS, VTA, WANGA-X, and experimental logic components.

**Ecosystem role:** Canonical home for meta-architecture specifications, sources, schemas, derivation units, Blueprint IR, tests, indexes, and adapters.

**Participation:** Focused Issue/PR with sources, target path, input/output contract, tests, and implementation status. Specifications must not be represented as working code.

### 3.2 Qualia — synthetic cognition and logical-structure research
[Open repository](https://github.com/Quadruple-Multilevel-projection-project/Qualia)

**What it is:** A research initiative describing explicit logical constitution, symbol-processing units, logical gates, abstract semantic representation, recursive abstraction, and independent logical verification. The README presents a research question and experimental plan, not proof of a complete neural processor.

**Fit:** Potential source of research questions, formal definitions, logical constraints, test cases, and counterexamples for AoA/RDMS. Qualia does not replace AoA and is not VTA's parent.

**Contribution options:** Formalize a unit/gate, provide benchmarks and boundary cases, prove a narrowly scoped property, or propose a read-only adapter.

**Proposed integration note:** [Semantic 180 integration note](https://github.com/Quadruple-Multilevel-projection-project/Qualia/blob/integration/semantic180-architecture-map-v1/docs/semantic180-architecture-integration.md).

### 3.3 AI231.meta.io — agent network and workstream contracts
[Open repository](https://github.com/Quadruple-Multilevel-projection-project/AI231.meta.io)

**What it is:** A proposed agent-network charter covering bounded workstreams, long-context continuity, relational memory, provenance, pattern discovery, logical-structure construction, verification, and security. The 2,000 roles are a target; the charter reports zero verified recruited and zero verified active agents at its publication state.

**Fit:** Potential consumer of approved Blueprints and bounded work contracts; a source of tests for orchestration, memory, handoffs, and review.

**Contribution options:** Agent/task envelopes, handoff contracts, continuity benchmarks, permission tests, and evidence-backed result registration.

**Proposed integration note:** [Semantic 180 integration note](https://github.com/Quadruple-Multilevel-projection-project/AI231.meta.io/blob/integration/semantic180-architecture-map-v1/docs/semantic180-architecture-integration.md).

### 3.4 ARK-KERNEL-OVERSIGHT — oversight and review
[Open repository](https://github.com/Quadruple-Multilevel-projection-project/ARK-KERNEL-OVERSIGHT)

**What it is:** Proposed oversight controls for cases and simulations: IDs, versions, source inventories, separation of observations/claims/inferences/hypotheses, provenance, replay, human review, privacy, accessibility, rights, appeals, and stop/abstain/escalate behavior.

**Fit:** Oversight boundary for consequential outputs. ARK is not a semantic engine, architecture generator, or substitute for human authorization.

**Contribution options:** Evidence-bundle schema, replay tests, state-transition tests, appeal workflows, and tests that permissions or payment cannot bypass safeguards.

**Proposed integration note:** [Semantic 180 integration note](https://github.com/Quadruple-Multilevel-projection-project/ARK-KERNEL-OVERSIGHT/blob/integration/semantic180-architecture-map-v1/docs/semantic180-architecture-integration.md).

### 3.5 ai-agent-terraform — possible infrastructure realization
[Open repository](https://github.com/Quadruple-Multilevel-projection-project/ai-agent-terraform)

**What it is:** The README describes Terraform infrastructure for AI-agent/chat APIs across environments and regions, with modular structure and automated syntax checks.

**Fit:** Possible realization layer after architecture and Blueprint approval. It must not determine semantics or grant agent permissions.

**Limitation:** README explicitly warns that main is out of date. Select a maintained branch and inspect providers, state, secrets, IAM, network egress, and CI before adoption.

**Contribution options:** Terraform modules, isolated environments, policy-as-code, rollback, observability, and deployment evidence.

**Proposed integration note:** [Semantic 180 integration note](https://github.com/Quadruple-Multilevel-projection-project/ai-agent-terraform/blob/integration/semantic180-architecture-map-v1/docs/semantic180-architecture-integration.md).

### 3.6 think-thank-you-of-cyber-Department — content-composition example
[Open repository](https://github.com/Quadruple-Multilevel-projection-project/think-thank-you-of-cyber-Department)

The README shows a Python example assembling an article by concatenating philosophical and technical sections. This is a content-composition example only, not evidence of valid logical synthesis.

**Possible contribution:** Tests distinguishing text concatenation, source preservation, explicit relations, contradictions, and inference. Do not promote it to a core component before code/test audit.

### 3.7 tribal-archery/-logicl-neural-order — related external-owner source
[Open repository](https://github.com/tribal-archery/-logicl-neural-order)

WANGA-LAB source reports identify it as an inspected source for Neural Thinking Machine/orchestration. It has a different owner; collaboration, copying, or merging requires ownership, license, and permission review. It is not represented as owned by the current organization.

### 3.8 Organization -logicl-neural-order — unresolved identity
[Open repository](https://github.com/Quadruple-Multilevel-projection-project/-logicl-neural-order)

The README on master contains only the heading “Nanomathematics”. WANGA reports warn against assuming it is the same project as the tribal-archery repository. Status: IDENTITY / ANCESTRY UNRESOLVED until trees, commits, license, and ownership are compared.

### 3.9 Repositories not assigned at this stage
- **MNM:** minimal README; insufficient evidence of distinct identity or content.
- **globalSpeed:** media-speed browser extension; no direct fit with AoA/RDMS/VTA.
- **branches-:** README includes placeholders and hypothetical links; do not use them as verified product destinations.
- **glowing-octo-waddle:** README retrieval returned 404; content is UNKNOWN.
- **GOOGLE_API_KEY:** repository name does not establish an application or interface; never put keys or secrets in an index.

## 4. Topic-to-repository placement

| Topic | Canonical location | Repository |
|---|---|---|
| Relation/resemblance axiom and shared-predication limits | Cognitive Kernel and Maimonides source layer | WANGA-LAB / Johnson Axiom Wiki |
| Revealed manifestation graph in words | Neural Wikipedia / source boundaries | WANGA-LAB |
| Internal-mechanism description / source wisdom | Domain source pages, not a replacement graph | WANGA-LAB |
| Connection between manifestation and mechanism descriptions | AoA Cognitive Kernel / typed relation bridge | WANGA-LAB |
| Learning requirement derivation | RDMS / Learning Requirement Envelope | WANGA-LAB |
| Subject-specific architecture derivation | VTA / Architecture Pattern | WANGA-LAB |
| Johnson Scissors | VTA / cutting operator | WANGA-LAB |
| Tailor's Kit generation | Tailor Kit Generator + Manifest Schema | WANGA-LAB |
| Blueprint IR and structural checks | WANGA-X | WANGA-LAB |
| Agent contracts and lifecycle | AI231 Meta-Agent Factory | WANGA-LAB + AI231.meta.io |
| Logic and abstract representation research | Qualia | Qualia |
| Oversight, rights, appeals, human approval | ARK | ARK-KERNEL-OVERSIGHT |
| Deployment infrastructure | Terraform candidate | ai-agent-terraform |
| Worlds, circles, sparks, rain, rainbow | Separate source/research pages in Neural Wikipedia | WANGA-LAB |
| Abstract 360-point space | Johnson 360 / Place Field Spec | WANGA-LAB |
| Application coordination and interfaces | Integration contracts and adapters | WANGA-LAB registry; implementation in owner repos |

**Semantic caution:** resemblance, analogy, mathematical relation, semantic relation, and graph edge are not synonyms. A religious/philosophical source must not be converted into an engineering model as if identity between domains were proved. Every transition requires a typed mapping with source, conditions, limits, and status.

## 5. Cross-repository integration workflow

1. Discover — record repository, owner, branch, license, source files, and access status.
2. Read — inspect README and authoritative specifications; do not infer capability from a repository name.
3. Classify — CORE / RESEARCH PARTNER / OVERSIGHT / INFRASTRUCTURE / EXAMPLE / UNRESOLVED / UNRELATED.
4. Map — define responsibility, possible interface, and dependencies.
5. Contract — define schema, API, permissions, errors, version, and provenance.
6. Test — positive, negative, boundary, UNKNOWN, permission, and replay tests.
7. Review — obtain human review in the owning repository.
8. Integrate — only after approval, adapter, and tests; preserve repository independence.

### Proposed interface names
- GET /integration/manifest — repository, version, owner, capabilities, and status.
- POST /blueprints/validate — validate a Blueprint without activation.
- POST /evidence/bundles — ingest a provenance-bearing evidence bundle.
- GET /artifacts/{id}/lineage — inspect versions and sources.
- POST /adapters/{name}/dry-run — compatibility check without side effects.

These are proposed names only, not live endpoints. Each future API requires OpenAPI, authentication, scopes, rate limits, idempotency, error model, audit log, and tests.

## 6. Contribution tracks

Teams may propose source/extraction packages; data schemas or API contracts; read-only adapters; Tailor's Kit tools; benchmarks and counterexamples; evidence bundles and replay fixtures; isolated infrastructure modules; security/permission/privacy reviews; or Neural Wikipedia navigation/search interfaces.

Every proposal must state target repository, owner, source, problem, responsibility, deliverable, interface, dependencies, license, risks, tests, acceptance criteria, and UNKNOWN status.

## 7. Contribution links
- [WANGA-LAB Issues](https://github.com/Quadruple-Multilevel-projection-project/WANGA-LAB/issues) · [Pull Requests](https://github.com/Quadruple-Multilevel-projection-project/WANGA-LAB/pulls)
- [Qualia Issues](https://github.com/Quadruple-Multilevel-projection-project/Qualia/issues)
- [AI231.meta.io Issues](https://github.com/Quadruple-Multilevel-projection-project/AI231.meta.io/issues)
- [ARK Issues](https://github.com/Quadruple-Multilevel-projection-project/ARK-KERNEL-OVERSIGHT/issues)
- [ai-agent-terraform Issues](https://github.com/Quadruple-Multilevel-projection-project/ai-agent-terraform/issues)

Submitting an Issue grants no access, ownership, keys, acceptance, or compensation. Changes require review by repository owners.

## 8. Proposed integration PRs
- [Qualia PR #31](https://github.com/Quadruple-Multilevel-projection-project/Qualia/pull/31) — draft.
- [AI231.meta.io PR #24](https://github.com/Quadruple-Multilevel-projection-project/AI231.meta.io/pull/24) — draft.
- [ARK-KERNEL-OVERSIGHT PR #2](https://github.com/Quadruple-Multilevel-projection-project/ARK-KERNEL-OVERSIGHT/pull/2) — draft.
- [ai-agent-terraform PR #89](https://github.com/Quadruple-Multilevel-projection-project/ai-agent-terraform/pull/89) — draft.
- WANGA-LAB: this index is added to feature/vitruvian-tailors-architecture-v1 and PR #223.

## 9. Preservation rules
- Never edit one source repository to silently change another repository's meaning.
- Never copy code without license, ownership, and dependency review.
- A link does not prove collaboration or integration.
- Do not compare graphs/terms without typed relations and boundaries.
- Do not promote UNKNOWN to VERIFIED without evidence.
- Never merge PRs automatically.

## 10. Canonical WANGA-LAB sources
- [AoA Cognitive Kernel](../johnson_axiom_wiki/ARCHITECTURE_OF_ARCHITECTURES_COGNITIVE_KERNEL_V0_1.md)
- [RDMS](../johnson_axiom_wiki/REQUIREMENT_DERIVED_MODEL_SYNTHESIS_V0_1.md)
- [Neural Wikipedia Index](../johnson_axiom_wiki/NEURAL_WIKIPEDIA_INDEX.md)
- [WANGA-X Blueprint Engine](../docs/WANGA_X_EXECUTABLE_BLUEPRINT_ENGINE_V1.md)
- [AI231 Meta-Agent Factory](../docs/AI231_META_AGENT_FACTORY_V1.md)
- [VTA Hebrew](../neural_wikipedia/architecture/VITRUVIAN_TAILORS_ARCHITECTURE_V1_HE.md)
- [VTA English](../neural_wikipedia/architecture/VITRUVIAN_TAILORS_ARCHITECTURE_V1_EN.md)

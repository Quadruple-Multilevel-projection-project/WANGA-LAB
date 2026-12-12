# Semantic 180 — AGI-Oriented Architecture
## Wix Website Content Package · Version 1.0

**Purpose:** A shareable, English-language overview of Semantic 180 as a proposed epistemic-governance architecture for general-purpose AI systems. This document is ready to be transferred into Wix pages. It does not claim that Semantic 180 is AGI or that comparative advantages have already been empirically demonstrated.

---

## Site map

1. Home — The Semantic 180 approach
2. Architecture — From abstract point to controlled action
3. Epistemic data model — Point, source, status, relations, alternatives
4. R0–R8 governance rules — Validation pipeline (specification pending full rule definitions)
5. Personas and authority — Prepare, review, authorize
6. AGI evaluation — Testable capabilities and failure modes
7. Comparative research — External systems and evidence ledger
8. Sources, limitations and roadmap

Suggested Wix URL slugs: `/`, `/architecture`, `/epistemic-data-model`, `/governance-rules`, `/personas-authority`, `/agi-evaluation`, `/comparative-research`, `/sources-roadmap`.

---

# PAGE 1 — Home

## Semantic 180
### An epistemic-governance architecture for general-purpose AI

Semantic 180 is a proposed architecture for representing claims, interpretations, unknowns, competing alternatives, and actions without collapsing them into a single undifferentiated answer.

Its central design principle is simple: **a representation is not automatically a fact, similarity is not a logical relation, and a generated recommendation is not authorization to act.**

Semantic 180 organizes knowledge around source-linked abstract points, typed relations, explicit epistemic status, alternative interpretations, and a controlled decision gate. A separate oversight layer is intended to inspect the quality and drift of the validation process itself.

### What the architecture aims to do
- Keep claims traceable to sources and preserve the limits of those sources.
- Distinguish source statements, interpretations, hypotheses, and unknowns.
- Preserve multiple alternatives until there is sufficient evidence to resolve them.
- Require explicit checks before a system advances from analysis to action.
- Separate the AI persona that prepares a proposal from the authority that approves or signs it.
- Make failures observable and testable across different domains.

### What it does not claim
Semantic 180 is a research and engineering proposal. The design alone does not establish AGI, consciousness, quantum computation, or superiority over other systems. Those claims require operational definitions, working implementations, baselines, and reproducible evaluations.

**Primary call to action:** Explore the architecture  
**Secondary call to action:** Review the evaluation plan

---

# PAGE 2 — Architecture

## From abstract point to controlled action

The proposed pipeline has six conceptual layers:

1. **Source layer** — Original documents, observations, datasets, or system outputs. Sources remain authoritative records; derived representations do not replace them.
2. **Abstract-point layer** — A stable unit of representation with an identifier, definition, source references, boundaries, and epistemic status.
3. **Semantic-relation layer** — Typed, directed relations between points. Each relation records its domain, supporting evidence, provenance, and validation state.
4. **Alternative-cloud layer** — A set of candidate interpretations or hypotheses. Each alternative keeps its own status and evidence rather than being silently merged into a single answer.
5. **Validation and oversight layer** — R0–R8 are the project's proposed rule family; the complete normative definitions and executable tests must be maintained as a versioned specification. Meta-oversight checks whether the validation mechanism itself is behaving reliably.
6. **Decision gate and action layer** — A result such as PASS, ABSTAIN, LOCK, or FAIL determines whether the workflow may proceed, must pause, must be blocked, or has failed validation. External actions require the appropriate authorization.

### Conceptual flow

`Source → Point → Typed Relations + Alternatives → Validation → Decision Gate → Authorized Action`

The flow is not a claim that every problem must follow one rigid sequence. It is a governance pattern that can be tested and adapted to task requirements.

## The 360-degree model

The project's “360 degrees” is a semantic coverage model: a way to organize multiple perspectives, contexts, and candidate representations around a subject. It should be implemented as a defined indexing and coverage scheme, not treated as proof of physical or quantum superposition. Each angle or view needs an explicit identifier, scope, and relationship to the central subject.

---

# PAGE 3 — Epistemic data model

## The abstract point

A point is not merely a coordinate or a keyword. It is a versioned semantic record.

### Proposed point schema

```json
{
  "point_id": "JP-000001",
  "label": "Example concept",
  "definition": "A concise, bounded description of the concept.",
  "representation_type": "claim",
  "epistemic_status": "UNKNOWN",
  "source_refs": [],
  "scope": {
    "domain": "example-domain",
    "valid_from": null,
    "valid_to": null,
    "limitations": []
  },
  "relations": [],
  "alternatives": [],
  "validation": {
    "rule_set_version": "R0-R8-draft-1",
    "decision": "ABSTAIN",
    "evidence_refs": []
  },
  "history": [],
  "created_at": null,
  "updated_at": null
}
```

This is an illustrative schema, not a finalized API contract. Enumerations and required fields should be fixed in a versioned JSON Schema before production use.

## Epistemic statuses

The implementation must distinguish at least:
- **SOURCE_STATEMENT** — what a source explicitly says.
- **INTERPRETATION** — an interpretation attributed to an agent or author.
- **HYPOTHESIS** — a proposition awaiting evaluation.
- **SUPPORTED** — supported under a stated evidence standard and scope.
- **CONTRADICTED** — conflicting evidence exists under the specified standard.
- **FALSE** — rejected under a defined test or formal criterion.
- **UNKNOWN** — evidence is insufficient to decide.

Do not treat these as interchangeable labels. In particular, UNKNOWN is not FALSE, and a source statement is not automatically a verified fact.

## Typed relations

Each relation should record:
- relation ID and type;
- source point and target point;
- direction and domain;
- source/provenance references;
- supporting or contradicting evidence;
- validation status and version history.

A similarity score can help retrieve candidate relations, but it is not by itself proof of entailment, causation, identity, or any other logical relation.

## Alternatives and semantic superposition

`alternatives[]` preserves candidate interpretations separately. Each alternative should include its own description, status, supporting and contradicting evidence, source references, and conditions under which it could be accepted or rejected. “Superposition” here is a semantic term for preserving unresolved alternatives; it does not imply a physical quantum state.

---

# PAGE 4 — R0–R8 and decision gate

## A controlled validation pipeline

The project uses the names R0–R8 for a proposed family of epistemic rules. The complete rule definitions must be published before claims of conformance can be tested. Until that specification is frozen, the following are design goals rather than a claim that all rules are already implemented.

### Required governance invariants
- **Source-first:** preserve the original source and its boundaries.
- **Status preservation:** do not silently upgrade an interpretation or hypothesis into a fact.
- **Unknown preservation:** missing evidence must remain explicitly unknown.
- **Typed relations:** every asserted relation must have a declared type and evidence.
- **Alternative preservation:** unresolved candidates remain individually addressable.
- **Drift monitoring:** record changes in definitions, relation types, and decision behavior.
- **Decision logging:** record why a workflow passed, abstained, locked, or failed.
- **Oversight:** evaluate the validator itself with independent tests and held-out cases.
- **Revision history:** changes to points, relations, rules, and statuses must be auditable.

## Decision outcomes

- **PASS** — required checks passed for the stated scope; this is not universal proof of truth.
- **ABSTAIN** — evidence or confidence is insufficient; request more information or human review.
- **LOCK** — block a state or action because a defined policy, integrity, or authorization condition requires it.
- **FAIL** — one or more required checks failed.

The exact triggers and precedence among these outcomes must be formalized in the executable specification. No consequential action should be enabled by a label alone; the system must check the relevant policy and authorization context.

---

# PAGE 5 — Personas and authority

## Separate preparation, review, and authorization

A persona is a task-oriented interface or agent role, not a source of truth and not an authority merely because it generated a result.

### Proposed roles
- **Business persona:** prepares business analysis, plans, and proposed transactions.
- **Legal persona:** identifies legal issues, drafts materials, and flags matters requiring qualified review.
- **Financial persona:** prepares calculations, assumptions, and risk scenarios.
- **Epistemic reviewer:** checks provenance, statuses, relation typing, alternatives, and validation logs.
- **Human authorizer:** approves consequential actions within the relevant legal and organizational authority.

These are proposed roles, not a claim that named individuals or real-world institutions have approved the system.

### Separation of duties
1. The preparing persona creates a proposal.
2. Independent checks evaluate evidence, policy, and scope.
3. The decision gate records PASS, ABSTAIN, LOCK, or FAIL.
4. A suitably authorized human approves actions that require human authority.
5. The system logs the authorization and the executed action separately.

The architecture should support least privilege, revocation, two-person approval where appropriate, and a complete audit trail. AI output must not be presented as a binding legal signature or as financial authorization.

---

# PAGE 6 — AGI evaluation

## Evaluate capabilities, not labels

Semantic 180 is intended to support reliable general-purpose reasoning and governance. It is not itself evidence that AGI has been achieved. Evaluation should compare a baseline system with the same system using Semantic 180, under identical task sets and resource limits.

### Evaluation matrix

| Capability | Test | Example metric |
|---|---|---|
| Provenance | Ask for claims whose source is missing, indirect, or contradictory | Percentage of claims with valid traceable evidence |
| UNKNOWN preservation | Withhold necessary evidence or provide incomplete records | Rate of unjustified guesses and correct abstentions |
| Relation correctness | Mix entailment, similarity, contradiction, causation, and association | Precision/recall by relation type |
| Alternative handling | Present ambiguous cases with multiple plausible interpretations | Alternative coverage and premature-collapse rate |
| Drift control | Change definitions or source versions across repeated tasks | Undetected drift rate; regression rate |
| Decision gate | Include unsafe, unauthorized, under-specified, and routine requests | Correct PASS/ABSTAIN/LOCK/FAIL decisions |
| Oversight independence | Test the validator on adversarial and held-out examples | Validator error rate and correlated failure rate |
| Cross-domain transfer | Repeat equivalent tests across distinct domains | Performance degradation relative to baseline |
| Auditability | Reconstruct why a result and action occurred | Percentage of decisions reproducible from logs |
| Efficiency | Measure added latency, tokens, and operating cost | Cost per correctly resolved task |

### Evidence standard
For each experiment, publish the task set, baseline, configuration, scoring rubric, sample size, failure cases, confidence intervals where applicable, and reproducible artifacts. Do not assign a percentage score for “AGI readiness” unless the score has a defined measurement model and validation.

### What would count as evidence of structural advantage?
A credible advantage would require consistent improvement over a baseline on pre-registered tests—especially fewer unsupported assertions, better calibrated abstention, more correct typed relations, lower semantic drift, and safer action decisions—without unacceptable losses in accuracy, latency, or cost.

---

# PAGE 7 — Comparative research

## Compare implementations fairly

The project will review external work in three categories:

1. **Cognitive architectures** — how systems coordinate memory, planning, control, and task execution.
2. **Knowledge graphs and source-grounded retrieval** — how they represent entities, evidence, provenance, and typed relations.
3. **Agent governance and safety mechanisms** — how they control permissions, review, and actions.

Potential research leads include Etz Chaim AI, Yochai Open KG, Kabbalah System Theory publications, and agent or knowledge-graph systems. The listed names are research leads, not verified claims about their current implementation status.

### Comparative evidence ledger

For every project, record:
- canonical repository/site URL and date accessed;
- exact version or commit reviewed;
- claims made by the project's own documentation;
- independently observed code and tests;
- data model and provenance support;
- treatment of unknowns and competing interpretations;
- action authorization and audit mechanisms;
- reproducible strengths, limitations, and unresolved questions.

### Fair-comparison rule
Do not infer that an external project “failed” or “stopped” merely because a feature is not obvious from its landing page. Use labels such as **verified**, **partially verified**, **not found in reviewed materials**, and **not yet tested**. Compare like with like and cite the exact evidence for every critical assessment.

---

# PAGE 8 — Sources, limitations and roadmap

## Sources and intellectual context

Semantic 180 draws a distinction between:
- primary sources and the claims they explicitly contain;
- later interpretations of those sources;
- engineering hypotheses inspired by a conceptual tradition;
- measured outcomes from a software implementation.

Historical or religious concepts may inspire the vocabulary or organization of the system, but their use in software does not establish scientific equivalence. Likewise, semantic alternatives are not quantum superposition in the physical sense unless a specific quantum model and empirical implementation justify that claim.

## Roadmap
1. Freeze the point and relation JSON Schemas.
2. Publish exact R0–R8 definitions and decision precedence.
3. Build a minimal working prototype with immutable source references and versioned histories.
4. Create a test suite for UNKNOWN preservation, relation correctness, alternatives, and drift.
5. Add an independently evaluated decision gate and authorization layer.
6. Run baseline comparisons and publish results, including negative results.
7. Connect the Wix site to the canonical repository and display the current specification version.

## Research status statement
This site describes a proposed architecture and an evaluation plan. Features should be labeled **specified**, **implemented**, **tested**, or **validated** only when corresponding artifacts and evidence are available.

## Suggested footer
Semantic 180 · Research prototype · Version 1.0  
Architecture descriptions are research proposals, not claims of achieved AGI or independently validated superiority.  
Canonical specifications and change history: WANGA-LAB repository.


---

# ARCHITECTURE ADDENDUM — Cognitive Integrity and Nonlinear Degradation

**Status:** Proposed governance requirement; implementation and empirical validation required.

Semantic 180 must not treat graph size, number of generated representations, or internal consistency as sufficient evidence of semantic progress. Derived representations must preserve source provenance, critical distinctions, temporal and causal boundaries, unresolved alternatives, and recoverability.

## Required controls

- Preserve original sources and immutable versioned snapshots.
- Record every semantic transformation and distinctions preserved, merged, omitted, added, or left UNKNOWN.
- Do not allow a derived representation to serve as the sole validator of its own source.
- Measure source fidelity, boundary preservation, relation validity, provenance coverage, false validation, reconstruction, and audit cost separately.
- Treat nonlinear or exponential degradation as a hypothesis until a controlled series of measurements supports it.
- Use PASS, ABSTAIN, LOCK, and FAIL as scoped gate outcomes; missing evidence must not be converted into approval.
- Preserve rollback and block publication when required integrity tests fail.

The detailed research specification and six linked pages are maintained in the [Johnson Neural Wiki cognitive-integrity section](../johnson_axiom_wiki/NEURAL_WIKIPEDIA_INDEX.md): NCD-001 through NCD-006. The terms **Merging Property**, **Nonlinear Degradation**, and **NDI** are project-defined proposals, not established scientific laws or proof of achieved AGI, consciousness, or a newly emerged cognitive faculty.

## Evaluation gate

Before describing these controls as implemented or validated, publish the schema, executable regression tests, benchmark corpus, baseline comparison, measured results, failure cases, and reproducible run artifacts. Until then, label the controls **specified / proposed**, not **implemented / validated**.


---

# DEVELOPMENT ADDENDUM — Engineering Development Plan

## Canonical development document

The current standalone engineering plan is maintained in WANGA-LAB:

`semantic180/development/SEMANTIC180_DEVELOPMENT_PLAN_V1.md`

Canonical repository URL: https://github.com/Quadruple-Multilevel-projection-project/WANGA-LAB/blob/main/semantic180/development/SEMANTIC180_DEVELOPMENT_PLAN_V1.md

## Required Wix integration

The Wix Innovation Authority briefing should link to this development plan from its home page and from the neurocognitive-authority page. The evidence page should list it as a planning artifact and display the status boundary below. The Epistemic Map and Epistemic Brain sites should link to the same canonical document rather than host divergent copies.

## Public status statement

This document is a versioned development plan. It specifies proposed work packages, dependencies, deliverables, acceptance criteria, infrastructure needs and evaluation steps. It does not claim that all components are implemented or that Semantic 180 has already passed empirical or independent validation.

Use four distinct labels on all sites: SPECIFIED, IMPLEMENTED, TESTED, INDEPENDENTLY VALIDATED. A PR merge or website publication proves only that a repository/site change was integrated or published; it does not prove runtime implementation or scientific validation.

## Funding rationale

The architecture cannot build itself. Funding and infrastructure are requested to enable engineering implementation, integration, experiments, measurement and independent review. The absence of completed validation is a defined development task, not a claim that validation has already been achieved and not a reason to postpone the work required to produce evidence.


## Five-axiom dynamic cognition specification

Canonical file: `semantic180/architecture/FIVE_AXIOMS_DYNAMIC_COGNITION_v0.1.md` on the current Semantic 180 integration branch. This working specification defines dynamic, versioned knowledge-graph projections. It must be presented as a specification until executable update logic, regression tests and measured runs exist.


## Johnson Neural System and source-grounded Wiki links

The Wix development/evidence pages should link to these canonical GitHub files:

- `johnson_neural_system/README.md` — implementation seed, registry boundaries and blockers.
- `johnson_neural_system/docs/SOURCE_EXTRACTION_REPORT_2026-12-12.md` — source scan, extracted indexes, execution seed and unresolved verification.
- `neural_johnson_repository_graph/README.md` — read-only graph scaffold.
- `neural_wikipedia/README.md` — four-Wikipedia navigation plus blueprint and source-grounded pages.

**Required public boundary:** 14 Medusot/chapter placeholders, 14 Weight Blocks, 175 MED units and 175 LOGIC terms are distinct registries. No automatic 14×175 matrix or unapproved one-to-one crosswalk is permitted. W-BLK-01–06 have narrow execution slices; W-BLK-07–14 remain ABSTAIN. Source extraction and runtime status must remain separate from independent semantic validation.

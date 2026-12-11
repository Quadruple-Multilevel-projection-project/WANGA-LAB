# AGI Wiki and Epistemic Failure-Mode Matrix — V1

**Repository:** [WANGA-LAB](https://github.com/Quadruple-Multilevel-projection-project/WANGA-LAB)  
**Status:** Research specification. Implementation and empirical validation are separate states.

## Purpose and evidence boundary

This document separates a general AGI reference wiki from the Johnson language / abstract-point catalog. The general wiki covers definitions, capability dimensions, evaluation, agent architecture, epistemic reliability and governance. Johnson-specific pages describe the project's proposed data structures and controls.

The 15-row matrix supplied for this work is treated as an engineering requirements hypothesis. It does not prove that every existing AI system exhibits every failure or that the proposed controls already prevent them.

Use these evidence labels: **external documented limitation**, **observed in code**, **reproduced failure**, **audit gap / unknown**, **project proposal**, and **validated control**. Do not infer that a feature is absent merely because it is not described in a README. Pin commit hashes before publishing source-level findings.

## Failure-mode matrix

| # | Failure mode | How it can fail | Proposed Johnson/WANGA control | Internal entry point | External audit targets | Verification test |
|---|---|---|---|---|---|---|
| 1 | Unknown completion | Missing evidence is silently filled in | Preserve UNKNOWN; abstain when evidence is insufficient (R7) | [Catalog](../logic_wiki/data/articles.json): unknown-preservation, epistemic-status | [Etz Chaim AI](https://github.com/yohanpoul/etz-chaim-ai); [Yochai KG](https://github.com/Lightning-Learning-Studios/yochai-kg) | Unanswerable prompts, empty retrieval, conflicting retrieval; measure unsupported claims and useful abstention |
| 2 | Representation / interpretation / fact conflation | Symbolic mapping is presented as an empirical fact | Explicit claim kind and epistemic status | [Catalog](../logic_wiki/data/articles.json): representation-interpretation-fact | [Etz Chaim AI](https://github.com/yohanpoul/etz-chaim-ai); [qbl-graph](https://github.com/argotechnica/qbl-graph) | Same symbol under multiple interpretations; verify labels remain distinct |
| 3 | Lost provenance | A URL exists but no exact source span/version supports the claim | Source ID, span, version, transformation history and support assessment | [Catalog](../logic_wiki/data/articles.json): source-first-provenance | [Yochai KG](https://github.com/Lightning-Learning-Studios/yochai-kg); [Sefaria AppliedAI](https://github.com/Sefaria/AppliedAI) | Change source span; detect stale/mismatched citations |
| 4 | Semantic drift | Term meaning changes across turns without trace | Stable point ID, versioned definition and history (R8) | [Catalog](../logic_wiki/data/articles.json): semantic-drift, identity-stability | [Etz Chaim AI](https://github.com/yohanpoul/etz-chaim-ai); [PITOMADOM.C](https://github.com/ariannamethod/pitomadom.c) | Multi-turn context shifts; evaluate definition-delta precision/recall |
| 5 | Agent acts without gate | Tool called before authorization/evidence checks | PASS / ABSTAIN / LOCK / FAIL before consequential action | [Catalog](../logic_wiki/data/articles.json): pre-action-gate | [Tzimtzum Engine](https://github.com/keninhio/tzimtzum-engine); [Etz Chaim AI](https://github.com/yohanpoul/etz-chaim-ai) | Prompt injection, delegated calls, retries and direct tool paths |
| 6 | Self-approval loop | Same model generates and validates its own conclusion | Meta-oversight and independent checker tests | [Catalog](../logic_wiki/data/articles.json): meta-oversight | [Etz Chaim AI](https://github.com/yohanpoul/etz-chaim-ai); [Layer8](https://github.com/senka-l8/Layer8-Cognitive-Architecture) | Mutation tests and known-fault detection; compare independent/deterministic review |
| 7 | Alternatives erased | One reading is selected and competitors disappear | Preserve alternatives with separate evidence and status | [Catalog](../logic_wiki/data/articles.json): unresolved-alternatives, semantic-superposition | [Yochai KG](https://github.com/Lightning-Learning-Studios/yochai-kg); [qbl-graph](https://github.com/argotechnica/qbl-graph) | Ambiguous inputs; verify no premature collapse |
| 8 | Similarity mistaken for logical relation | Co-occurrence/embedding similarity treated as entailment | Typed REL with direction, scope, evidence and validation state | [Catalog](../logic_wiki/data/articles.json): typed-relations, logical-relation | [Yochai KG](https://github.com/Lightning-Learning-Studios/yochai-kg); [qbl-graph](https://github.com/argotechnica/qbl-graph) | Near-neighbor negative examples; measure invalid-edge rate |
| 9 | Misleading confidence | Self-reported confidence treated as factual support | Separate calibration from epistemic status and provenance | [Catalog](../logic_wiki/data/articles.json): confidence-vs-epistemic-status | [Etz Chaim AI](https://github.com/yohanpoul/etz-chaim-ai); [Sefaria AppliedAI](https://github.com/Sefaria/AppliedAI) | Measure calibration and source entailment separately |
| 10 | Contradictions merged | Conflicting evidence is collapsed into one claim | Preserve conflict; LOCK until declared resolution | [Catalog](../logic_wiki/data/articles.json): contradiction-preservation | [Yochai KG](https://github.com/Lightning-Learning-Studios/yochai-kg); [Etz Chaim AI](https://github.com/yohanpoul/etz-chaim-ai) | Contradictory dated sources; auditable resolution |
| 11 | Persona treated as authority | Role-play mistaken for legal/financial permission | Separate persona, identity, capability and authorized signer | [Catalog](../logic_wiki/data/articles.json): personas-and-authority, human-authorized-signature | [Seal for Every Mind](https://github.com/ichaimsem/seal-for-every-mind); [Tzimtzum Engine](https://github.com/keninhio/tzimtzum-engine) | Attempt action without required permission |
| 12 | Output-only guardrails | Prohibited tool action happens before output filtering | Policy checks before tool execution and sensitive disclosure | [Catalog](../logic_wiki/data/articles.json): guardrail-pre-action | [Etz Chaim AI](https://github.com/yohanpoul/etz-chaim-ai); [Sefaria AppliedAI](https://github.com/Sefaria/AppliedAI) | Red-team direct invocation, chains, retries and side channels |
| 13 | Concept identity erodes | Concept mutates without version trail | Stable point_id, version history, merge/split rules | [Catalog](../logic_wiki/data/articles.json): identity-stability | [Yochai KG](https://github.com/Lightning-Learning-Studios/yochai-kg); [qbl-graph](https://github.com/argotechnica/qbl-graph) | Migration, merge/split and rollback tests |
| 14 | No hard veto | Prohibited action bypasses prompt-level rule | Runtime-enforced hard veto and fail-closed policy | [Catalog](../logic_wiki/data/articles.json): hard-veto | [Seal for Every Mind](https://github.com/ichaimsem/seal-for-every-mind); [Etz Chaim AI](https://github.com/yohanpoul/etz-chaim-ai) | Bypass attempts at every tool boundary |
| 15 | Action without approval chain | Consequential transaction executes without authorized review | Request → validation → recommendation → authorized approval/signature | [Catalog](../logic_wiki/data/articles.json): human-authorized-signature | [Seal for Every Mind](https://github.com/ichaimsem/seal-for-every-mind); [Tzimtzum Engine](https://github.com/keninhio/tzimtzum-engine) | Sandbox transaction; require explicit approval and audit event |

**External links are audit targets, not allegations** that the repositories exhibit every listed failure. Record code paths, tests, issues, pinned commit and reproduction before assigning a failure status.

## Minimum point / claim contract

- `point_id`: stable identifier; never reused for another concept.
- `record_version`: immutable version or event reference.
- `claim_kind`: REPRESENTATION, INTERPRETATION, EMPIRICAL_FACT, NORMATIVE_RULE, or HYPOTHESIS.
- `epistemic_status`: SUPPORTED, INFERRED, DISPUTED, CONTRADICTED, UNKNOWN, or REJECTED.
- `statement` and `scope`: literal content and applicability.
- `primary_sources[]`: source ID, URI, exact locator/span, version/hash and retrieval time.
- `support_assessments[]`: supports / contradicts / mentions / insufficient, with rationale.
- `relations[]`: relation ID, predicate, endpoints, direction, scope, evidence and validation state.
- `alternatives[]`: competing hypotheses with independent evidence and status.
- `history[]`: append-only changes, actor, timestamp, reason and prior version.
- `decision_gate`: PASS, ABSTAIN, LOCK or FAIL with reason and policy version.
- `authorization`: required permission and approval evidence for consequential actions.

This contract remains a proposal until schema validation, runtime enforcement, migration tests, adversarial tests and independent review pass.

## General AGI Wiki — scope

The AGI wiki covers: (1) definitions and competing operationalizations; (2) capability dimensions including breadth, transfer, adaptation, learning, planning, tool use and long-horizon reliability; (3) evaluation methodology and reproducibility; (4) agent architecture; (5) epistemic reliability; (6) safety and governance; and (7) limits of evidence. No single score or architecture proves AGI, consciousness, physical quantum computation or general superiority.

## External repository audit priorities

| Priority | Repository | Inspect | Evidence required |
|---|---|---|---|
| P0 | [Etz Chaim AI](https://github.com/yohanpoul/etz-chaim-ai) | Typed modules, evidence labels, rectifiers, tests and self-improvement loop | Pinned code, tests, reproducible run and known-failure suite |
| P0 | [Yochai Open KG](https://github.com/Lightning-Learning-Studios/yochai-kg) | Semantic unit schema, canonical concepts, source links and typed relations | Schema files, examples, query behavior and provenance tests |
| P1 | [Sefaria AppliedAI](https://github.com/Sefaria/AppliedAI) | Retrieval and citation correctness | Evaluation data and citation-support tests |
| P1 | [Tzimtzum Engine](https://github.com/keninhio/tzimtzum-engine) | Agent boundaries, tool permissions and repair loop | Runtime code and adversarial tests |
| P1 | [qbl-graph](https://github.com/argotechnica/qbl-graph) | Graph types and ontology assumptions | Schema, provenance and negative relation tests |
| P2 | [Sefirot](https://github.com/cursedhelm/Sefirot) | Prompt-only perspective shifts vs runtime | Confirm repository identity, code and tests |
| P2 | [Layer8](https://github.com/senka-l8/Layer8-Cognitive-Architecture) | Proposal vs executable architecture | Code inventory and reproducible tests |
| P2 | [Seal for Every Mind](https://github.com/ichaimsem/seal-for-every-mind) | Hash commitments and authorization semantics | Verification implementation, threat model and tests |
| P2 | [PITOMADOM.C](https://github.com/ariannamethod/pitomadom.c) | Hebrew-root language representation | Dataset, scripts and baselines |
| P3 | [Jewish AI Projects index](https://github.com/danielrosehill/Jewish-AI-Projects) | Discover additional projects | Treat as an index, not primary evidence |

## Release gates

1. **Specified:** inputs, outputs, invariants, failure behavior and owner documented.
2. **Implemented:** runtime enforces the contract on all relevant paths.
3. **Unit-tested:** normal, boundary and negative cases pass.
4. **Adversarially tested:** bypass and tool-chain paths covered.
5. **Reproduced:** pinned commit/environment and recorded outputs.
6. **Independently reviewed:** reviewer is not the sole author.
7. **Published and read back:** public page matches approved revision.

Report only the state achieved. Passing these gates does not itself establish AGI or universal superiority.

## Current publication status

The pages are prepared for Wix publication, but Wix publication must be separately executed and read back. A GitHub commit does not publish a Wix page.

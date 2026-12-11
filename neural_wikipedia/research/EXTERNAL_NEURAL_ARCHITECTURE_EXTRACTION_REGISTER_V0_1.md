# External Neural Architecture Extraction Register V0.1

Status: SOURCE-LINKED RESEARCH REGISTER — NOT INTEGRATED
Scope: identify reusable structural patterns from public repositories. No external doctrine, ontology, node identity, or semantic relation is imported into Semantic 180.
Owner: Model 1 (architecture review); source-specific extraction remains pending.
Date: 2026-12-11

## Boundary rules

- Repository descriptions and READMEs are discovery evidence, not proof that a mechanism works as advertised.
- Extract implementation contracts, schemas, tests, and provenance fields separately from conceptual vocabulary.
- Do not map external Kabbalistic labels onto Semantic 180 terms.
- Do not merge these systems into JOHNSON_NEURAL_GRAPH_V0_1.
- Every proposed relation remains HYPOTHESIS until backed by inspected source code/tests and approved by Model 1.
- Preserve source, interpretation, and unknown as separate states. A source's own confidence labels are not interchangeable with Semantic 180 epistemic states.

## A. Etz Chaim AI — rectification and adversarial architecture

Repository: https://github.com/yohanpoul/etz-chaim-ai
Architecture reference: https://github.com/yohanpoul/etz-chaim-ai/blob/main/memory/ARCHITECTURE.md

### Verified from architecture reference
- Ten typed cognitive faculties are described with inputs, outputs, metrics, rectifiers and spec_refs.
- Thirteen rectifiers are enumerated by name and stated trigger purpose.
- Eleven adversarial probes are described as failure-mode tests.
- Seven system invariants include provenance-channel writes, circuit breakers, plan/verify/PR for spec changes, E1–E6 citation labels, tests, installability and provider-agnostic core.
- The README/PyPI descriptions advertise 1,696 source assertions; architecture reference says changes require plan, verification and human-reviewed PR.

### Exact extraction targets
1. `memory/ARCHITECTURE.md` — invariants, faculty contracts, rectifier/probe inventory.
2. `etzchaim/_internal/rectifiers/base.py` — common rectifier interface.
3. `etzchaim/_internal/rectifiers/r01.py` … `r06.py` — currently visible implementation samples; inspect remaining rectifiers by actual tree paths before claiming completeness.
4. `etzchaim/probes/` — probe contracts and executable adversarial cases.
5. `bridge/` — source assertion loading and provenance.
6. `agents/verify-spec.md` (if present in tree) — spec mutation verification workflow.
7. Tests under `etzchaim/_internal/tests/`, `autojudge/tests/`, `causalengine/tests/`, and `dissensuengine/tests/`.

### Candidate transferable patterns (not yet adopted)
- Typed contract + spec reference per module.
- Rectifier interface with trigger, diagnosis, proposed correction and observable report.
- Adversarial probes as repeatable tests rather than free-form model critique.
- Mutation workflow that requires independent verification and human review.

### Exclusions
- Do not import Sephirot/Partzufim/Malakhim labels or map them to Semantic 180 nodes.
- Do not import the 1,696 assertions as Semantic 180 source claims.
- Do not accept automatic spec mutation as authority to change our source boundaries.

## B. Yochai Open KG — semantic-unit and provenance schema

Repository: https://github.com/Lightning-Learning-Studios/yochai-kg
README: https://github.com/Lightning-Learning-Studios/yochai-kg/blob/main/README.md
Schema: https://github.com/Lightning-Learning-Studios/yochai-kg/blob/main/docs/schema.md

### Verified from README and schema
- Repository describes itself as a read-only gateway; graph writes are refused.
- Schema distinguishes Text, TextUnit, SemanticUnit, Entity, CanonicalConcept, Constellation and Galaxy layers.
- SemanticUnit is a coherent unit of meaning, not merely a raw verse or arbitrary fixed window.
- Entity extraction is explicitly described as LLM-extracted evidence, not adjudicated truth.
- Schema lists 34 relationship types in the live graph as of its stated 2026-06 snapshot; this count is source-asserted and time-bounded.
- Provenance and source deep-links are part of the stated product design. The schema page must be read fully before any field-level adaptation.

### Exact extraction targets
1. `docs/schema.md` — all node labels, properties, edge types, direction, counts and boundary notes.
2. `docs/disclaimer.md` — source verification and limits of use.
3. `submitted_texts/SUBMISSION_SCHEMA.md` — ingestion/source metadata contract.
4. `README.md` — read-only gateway boundary and corpus segmentation claims.
5. `tests/test_tools_smoke.py` and `tests/live_smoke.py` — what is actually exercised by tests.

### Candidate transferable patterns (not yet adopted)
- Separate source text, anchored text units, semantic units, extracted entities and canonical concept layer.
- Keep extracted mentions distinct from curated canonical concepts.
- Preserve text anchors and provenance on each semantic unit.
- Explicitly mark a read-only graph as a retrieval source, not a runtime authority.

### Exclusions
- Do not copy its corpus, generated entities, canonical concepts or theological relationships.
- Do not assume its 373K SemanticUnit count or other scale claims are independently verified by this repository snapshot.
- Do not treat graph edge names as Semantic 180 relation definitions.

## C. Remez — deterministic letter-operation kernel

Repository: https://github.com/timhwang/remez
README: https://github.com/timhwang/remez/blob/main/README.md

### Verified from README and tree
- Project describes deterministic letter operations (tzeruf, temurah, gematria, notarikon/skips).
- It separates exploratory computation from a claim language, prover and checking kernel.
- README states a result counts as proved only when expressed as a claim and checked by the kernel.
- Relevant source paths: `src/remez/kernel/checker.py`, `definitions.py`, `terms.py`; tests include `tests/test_kernel.py`, `test_prover.py`, `test_ramak_examples.py`.

### Candidate transferable patterns (not yet adopted)
- Deterministic operation catalogue with explicit input/output types.
- Separate candidate discovery from proof checking.
- Proof objects and test fixtures as reproducible evidence.

### Exclusions
- Its letter-level formalism does not establish semantic relations between concepts.
- Do not generalize its proofs beyond the formal language and axioms it checks.
- Do not treat gematria or letter transformations as evidence for a Johnson graph edge.

## D. Drash — model-generated conjectures with kernel checking

Repository: https://github.com/timhwang/drash
README: https://github.com/timhwang/drash/blob/main/README.md

### Verified from README
- Model proposes candidate theorems; a judge scores proposals; Remez prover/kernel attempts formal proof.
- README explicitly assigns truth checking to the Remez kernel, not the model.
- Relevant paths: `src/`, `tests/test_pipeline.py`, and theorem examples under `examples/*/theorem.kab`.

### Candidate transferable patterns (not yet adopted)
- Distinguish generated conjecture, ranking/selection, formal proof attempt, and accepted proof.
- A model's prose explanation must not be used as proof evidence.

### Exclusions
- A successful letter-operation proof does not verify a theological interpretation or a Semantic 180 semantic claim.
- Do not import judge scores as epistemic status.

## E. Initial cross-project pattern inventory

| Pattern | Source | Evidence state | Semantic 180 treatment |
|---|---|---|---|
| Typed module contracts | Etz Chaim architecture | SOURCE_STATEMENT in its architecture document | Candidate interface pattern only |
| Trigger/diagnosis/rectification | Etz Chaim architecture | SOURCE_STATEMENT in its architecture document; implementation audit pending | Candidate monitoring pattern |
| SemanticUnit layer | Yochai schema | SOURCE_STATEMENT in schema | Candidate data-model pattern; field mapping pending |
| Extracted Entity != adjudicated truth | Yochai schema | Explicit source boundary | Preserve as a mandatory distinction |
| Read-only graph gateway | Yochai README/schema | Explicit product boundary | External retrieval only |
| Claim + prover + kernel | Remez README/source paths | README claim; kernel code audit pending | Candidate proof architecture |
| Model conjecture / kernel proof split | Drash README | README claim; tests/code audit pending | Candidate proposal-validation pattern |

## F. Relationship to the Johnson Neural Graph

No new edges are added to `neural_wikipedia/graphs/JOHNSON_NEURAL_GRAPH_V0_1.md` in this step.

A separate external-architecture map may later be created with source-linked nodes for:
- typed module contracts
- rectifier lifecycle
- adversarial probe
- semantic-unit segmentation
- provenance record
- claim language
- proof kernel
- conjecture/proof boundary

Until the source extraction and Model 1 review are complete, these are research candidates, not Johnson graph nodes and not relations to Representation, Reduction, Execution, Atzilut, the Three Worlds, or Rashash.

## G. Pending work / blockers

1. Inspect all 13 rectifier implementations; architecture reference names all 13, but only a subset of files was enumerated in this first pass.
2. Inspect all 11 probe implementations and their tests; distinguish specified from shipped/active probes.
3. Read the full Yochai schema and disclaimer, extract every node/edge/property with its boundary and provenance semantics.
4. Inspect Remez kernel implementation and proof-object format; run tests only in a controlled environment if execution is available.
5. Inspect Drash pipeline and test coverage; identify exactly which outputs are model-generated and which are kernel-verified.
6. Compare candidate patterns against Semantic 180's existing contracts before any implementation.
7. Await the user's precise file list before finalizing extraction scope.

No external model or repository owner has been contacted. No external code has been copied into WANGA-LAB.

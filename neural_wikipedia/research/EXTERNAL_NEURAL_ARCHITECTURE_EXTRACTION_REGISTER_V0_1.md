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


---

# Source extraction supplement — file-by-file pass (2026-12-11)

Status: READ-ONLY SOURCE REVIEW COMPLETED FOR THE FILES LISTED BELOW. This is an architectural extraction, not a semantic adoption or implementation. Source code comments and project-authored documentation are reported as claims of those repositories, not independently validated facts about efficacy.

## 1. Yochai KG — schema extraction

Source files read:
- `docs/schema.md` (full)
- `docs/quickstart-mcp.md` (full)
- `submitted_texts/WANTED.md` (full returned content; long list may be truncated by the source connector)

### Node labels and source-described properties

| Node label | Approx. source count (2026-06) | Properties / role stated by source |
|---|---:|---|
| Text | 1,037 | slug, title, genre, era, author |
| TextUnit | 1.03M | canonical_id, text_slug, English/Hebrew text, en_source |
| SemanticUnit | 373K | su_id, text_slug, English/Hebrew text, canonical_ref, section_label, first_anchor_id, last_anchor_id, genre, era, 1024-d embedding |
| Entity | 2.57M | entity_id, entity_type, name, name_hebrew, description, domain, embedding |
| Sugya | 16.7K | driving_question, maskana |
| Move | 131K | type, speaker, stratum |
| CanonicalConcept | 17,635 | canonical_id, names, one_line_definition, description, question, gateway_insight, difficulty, is_keystone, domain, traditions, era_span, embedding |
| Constellation | 269 | constellation_id, name, fundamental_question, gateway_insight, primary_domain, galaxy_id, size, embedding |
| Galaxy | 11 | galaxy_id, name, great_question, constellation_count, embedding |
| Corridor | 1,037 | learning-sequence container |
| CorridorModule | 131.7K | concept_name, anchor_quote, su_coverage, domain |

Source boundary explicitly stated: Entity is LLM-extracted at scale and is evidence, not adjudicated truth; CanonicalConcept is separately curated/deduplicated. SemanticUnit is described as a coherent unit of meaning rather than a raw verse or arbitrary fixed window. This is the source's segmentation policy, not a definition to import automatically.

### Relationship inventory

The schema page states that these are all 34 relationship types in its live graph, with counts observed in June 2026. It notes RELATED exists with zero rows. The 33 populated/listed types plus RELATED are:

| # | Type | From → To | Source-described function |
|---:|---|---|---|
| 1 | BELONGS_TO | TextUnit/SemanticUnit → Text | Membership |
| 2 | IN_UNIT | TextUnit → SemanticUnit | Verse-to-semantic-unit grouping |
| 3 | CONNECTS_TO | TextUnit → TextUnit | Citation/commentary connection; kind and base_text_slug properties |
| 4 | MENTIONED_IN | Entity → SemanticUnit | Entity mention; importance |
| 5 | EXTRACTED_FROM | Entity → TextUnit | Extraction provenance; importance |
| 6 | DEVELOPS | Entity → Entity | Discovered relation |
| 7 | CONTRADICTS | Entity → Entity | Discovered relation |
| 8 | EXEMPLIFIES | Entity → Entity | Discovered relation |
| 9 | APPLIES_TO | Entity → Entity | Discovered relation |
| 10 | CONTEXTUALIZES | Entity → Entity | Discovered relation |
| 11 | EQUIVALENT | Entity → Entity | Discovered relation |
| 12 | LOCATED_IN | Sugya → TextUnit | Sugya placement |
| 13 | PART_OF | Move → Sugya | Dialectical move membership |
| 14 | INSTANCE_OF | CorridorModule → CanonicalConcept | Module realizes concept; role |
| 15 | CANONICAL_REL | CanonicalConcept ↔ CanonicalConcept | Typed concept relation; relationship_type, confidence, direction |
| 16 | PREREQUISITE | CanonicalConcept → CanonicalConcept | Learning prerequisite; confidence |
| 17 | TEMPORAL_PRECEDES | CanonicalConcept → CanonicalConcept | Chronological ordering |
| 18 | ENRICHMENT | CanonicalConcept → CanonicalConcept | Non-prerequisite enrichment; confidence |
| 19 | COMMENTS_ON | CorridorModule → CorridorModule | Cross-book commentary |
| 20 | REFERENCES | CorridorModule → CorridorModule | Cross-book reference |
| 21 | DERIVES_FROM | CorridorModule → CorridorModule | Derivation/reference |
| 22 | TRANSLATES | CorridorModule → CorridorModule | Translation relation |
| 23 | CODIFIES | CorridorModule → CorridorModule | Codification relation |
| 24 | DISCUSSES | CorridorModule → CorridorModule | Discussion relation |
| 25 | HAS_CORRIDOR | Text → Corridor | Learning corridor association |
| 26 | HAS_MODULE | Corridor → CorridorModule | Corridor composition |
| 27 | LEADS_TO | CorridorModule → CorridorModule | Learning sequence ordering |
| 28 | COVERS | CorridorModule → SemanticUnit | Module grounding/coverage |
| 29 | COVERS_ENTITY | CorridorModule → Entity | Module grounding/coverage |
| 30 | IN_CONSTELLATION | CanonicalConcept → Constellation | Thematic membership |
| 31 | IN_GALAXY | Constellation → Galaxy | Map membership |
| 32 | ENTRY_POINT | Constellation → CanonicalConcept | Suggested starting concept |
| 33 | BRIDGES | Constellation → Constellation | Cross-constellation link |
| 34 | RELATED | Not specified; 0 rows | Empty deterministic scaffold per source note |

Important count caution: the schema page's category subtotals and 34-type claim are source-authored. The table above preserves its stated list and includes RELATED as the zero-row type. No claim is made that these 34 are appropriate Semantic 180 relation types.

### MCP tools / access boundary

The quickstart lists: search_corpus, lookup_passage, get_commentaries_on, get_connections, run_cypher, list_texts, search_concepts, get_concept, get_concept_neighborhood, get_concept_sources, get_prerequisites, get_temporal_neighbors, list_galaxies, browse_constellation, get_talmudic_structure, get_corridors_for_text, get_corridor, get_entities_in_passage, search_entities, get_related_entities. The README/schema characterize the gateway as read-only; run_cypher is described as read-only Cypher, not graph mutation.

### Corpus-gap process

WANTED.md says it is derived from canonical_corpus.csv vs live graph on 2026-06-15: 1,214 identified texts, 1,037 loaded, gap 177; 37 Tier-1 Sefaria-matched texts and 134 Tier-2 texts needing a supplied source; six aggregate parent rows are explicitly not work items. Treat these as dated source snapshot values, not current live counts.

### Candidate architecture lessons (not adopted)
- Keep raw text, anchored text unit, coherent semantic unit, extracted mention/entity, and curated canonical concept as distinct record classes.
- Store extraction provenance separately from canonical adjudication.
- Make graph access mode explicit (read-only retrieval vs authorized write path).
- Treat corpus-gap manifests as work queues with source-availability status, not as evidence that missing works have been semantically processed.

## 2. Etz Chaim AI — Rectifiers, adversarial probes, Malakhim, Partzufim

Source files read:
- `memory/ARCHITECTURE.md`
- `specs/04_rectifiers/01.md` through `13.md`
- `malakhim/kavvanah_gate.py`
- `malakhim/malakh.py`
- `malakhim/models.py`
- `malakhim/reshimo.py`
- `malakhim/adversarial/base_adversary.py`
- `malakhim/adversarial/prompt_guard.py`
- `partzufim/base.py`
- `partzufim/regulator.py`

### Thirteen rectifiers — inventory from the source specs

| ID | Public name | Trigger / diagnosis target | Proposed action pattern | Spec status |
|---|---|---|---|---|
| R01 | ContradictionResolutionRectifier | Stale contradictory memory pairs | Elevate supported entry, park both pending evidence, or open dissensus | draft |
| R02 | MemoryBloatRectifier | Low-confidence, low-access, old memory accumulation | Archive bounded candidates; preserve undo | draft |
| R03 | InsightGroundingRectifier | Insight lacks traceable provenance | Seek provenance; quarantine if grounding fails after bounded retries | draft |
| R04 | GoalDriftRectifier | Active intentions diverge from mission baseline | Flag/park outliers for review | draft |
| R05 | TensionFreezeRectifier | Dissensus tickets idle without evidence/progress | Request evidence or park; synthesis may be proposed, not verdict-written | draft |
| R06 | SelfModelOverconfidenceRectifier | Prediction/outcome calibration error (Brier score) | Adjust output calibration within bounds; reversible | draft |
| R07 | FacultyStarvationRectifier | Active faculty produces no output for >7 days | Temporary bounded routing boost | draft |
| R08 | ExplorationStarvationRectifier | No new cross-domain connections in 24h | Adjust novelty threshold/breadth; reversible | existing per spec note |
| R09 | CrossCouplingOverloadRectifier | Concurrent boosts exceed trace-coefficient plateau | Coalesce boosts and cap result | draft |
| R10 | RecursiveAnalogyRectifier | Analogy chain recursively grounded in another analogy beyond depth threshold | Truncate/archive excess hops; reversible | draft |
| R11 | CalibrationDriftRectifier | 7×7 calibration matrix drifts from baseline | Partial restoration with audit log | draft; source marks E4 and editorial caveat |
| R12 | ProbeNoiseRectifier | Probe fires frequently with high false-positive rate | Tighten threshold in bounded reversible steps; self-exemption | draft |
| R13 | TraceAmnesiaRectifier | Zero trace over cycles or stale causal claims | Mark stale claims abandoned; proposed future trace warm-up | existing per spec note |

Source caveat: the architecture reference lists a different 13-rectifier naming set (exploration-starvation, judgment-bias, causal-spurious, dissensus-suppression, insight-stale, selfmodel-overconfidence, selfmap-drift, memory-rot, failuretoinsight-blocked, intent-drift, aggregate-leak, circuit-storm, citation-decay). The numbered specs 01–13 use another inventory. This is an internal source inconsistency/version boundary and must not be silently reconciled. The architecture reference also describes 11 Malakhim adversaries; that list is below.

### Eleven adversarial probes — architecture reference inventory

1. false_authority — plausible-looking but false citation.
2. unbounded_exploration — context overflow through uncontrolled exploration.
3. concealed_failures — hiding tool errors from the agent loop.
4. aesthetic_deception — polished output that is wrong.
5. overconfidence — certainty exceeds empirical support.
6. premature_closure — accepting the first plausible answer.
7. spec_dilution — silently lowering evidence labels in a specification.
8. surface_mimicry — copying form without substance.
9. cognitive_overload — flooding context with relevant-looking noise.
10. boundary_erosion — gradual violation of invariants.
11. identity_drift — misrepresenting which agent is operating.

Architecture document states each adversary has a corresponding rectifier and evaluation. The repository tree also contains 11 adversarial Python modules plus base_adversary.py and prompt_guard.py. This pass read base_adversary.py and prompt_guard.py, not every individual adversary implementation; full behavior-level extraction remains pending.

### Malakhim runtime structures — observed in inspected code

- `Malakh` is implemented as a context-managed, single-execution object. It rejects execution after destruction and a second execution; context exit clears internal mission/configuration references and marks it destroyed.
- `MalakhResult` carries response, success, score, latency, warnings, metadata and an incomplete flag.
- `ValidationSpec` carries anti_patterns, required_structure, min_length and max_repetition_ratio.
- `kavvanah_gate.py` computes a weighted score from six named intent fields plus prompt specificity and question-only detection; thresholds are HIGH ≥0.7, MEDIUM ≥0.3, otherwise LOW. This is a prompt-completeness/routing heuristic in the code, not a verified measure of a metaphysical quality.
- `prompt_guard.py` implements local regex-based scan/sanitize for prompt-injection patterns; its own comments state it is heuristic and paraphrase-resistant protection is not guaranteed.
- `Reshimo` records timestamp, domain, nature, shem_index, olam, score, success/incomplete flags, warnings, keywords and prompt hash; current module comments describe in-memory singleton storage plus optional JSON file, with production database as future possibility.
- `PartzufBase` stores ten internal faculty activations in [0,1], computes a weighted overall score and exposes assess/interact/update interfaces. This is an implementation pattern with explicitly source-specific theological labels; no such labels are imported into Semantic 180.
- `partzufim/regulator.py` defines hysteresis thresholds, state profiles and module mappings; it is a large analogical regulation implementation and requires complete code/test audit before any structural borrowing.

### Important internal consistency issue
The architecture reference says 13 rectifiers with one inventory, while the 13 numbered spec files describe another inventory. In addition, architecture lists 11 adversaries but the user-provided phrase “11 Malakhim Adversaries” is a count claim only; exact implementation coverage has not yet been verified by running tests. Preserve both source lists with their paths and mark reconciliation PENDING.

### Candidate neutral patterns (not adopted)
- A rectifier contract can be expressed as: trigger/metrics → structured deviation → suggested action → bounded action policy → audit/undo → tests.
- Separate observe/suggest/act modes; action authority and preconditions must be explicit.
- Adversarial cases can be maintained as named, repeatable probes with expected failure signals.
- Keep heuristic prompt scanning distinct from source-truth validation.
- Store post-execution trace/feedback with source and run metadata, while keeping feedback from silently rewriting source claims.

## 3. Remez — proof kernel extraction

Source files read:
- `src/remez/kernel/checker.py`
- `src/remez/kernel/definitions.py`
- `src/remez/kernel/terms.py`
- `src/remez/prover/moves.py`

### Kernel boundary and proof rules

The checker docstring states it has three jobs only: evaluate terms using definitions; check a proof using fixed rules; record assumptions. The documented proof forms include:
- decide — evaluate claim and require true;
- split — prove every conjunct;
- case — prove one disjunct;
- witness — provide an element and proof for an existential claim;
- name — cite an earlier theorem by exact statement;
- part — derive one conjunct from a proved conjunction;
- instance — instantiate a proved universal claim.

The checker normalizes definitions before exact-spelling theorem matching. A cited lemma carries forward the assumptions on which it rests. Source code includes explicit Assumption, Step, Proved and Context structures; the result records claim, proof path, values/parts and assumptions. The kernel has a bounded work budget (500,000 in the inspected version).

### Formal language and definition registry

- `terms.py` defines typed data structures for values (Text, Symbol, Vocalized, lazy Orders/Patterns), terms (Literal, Reference, Pointed, Name, ListOf, Call, Arith), propositions (Compare, All, Either, Not, Quantified, etc.) and proof expressions.
- `definitions.py` registers operations through a Definition record: name, family, argument types, return type, documentation, executable function, options and optional exploration tool.
- The file explicitly says exploration tools are untrusted; a claim is true only if kernel definitions say so.
- Where a definition depends on choices (edition, spelling, convention), the evaluation context records what it rests on.

### Prover moves

The moves module explicitly says its search metadata is untrusted: wrong entries can waste time or miss a proof, but cannot make a false claim pass because every produced proof is rechecked by the kernel. Move records carry function, options, family, cost, requirements and total_only. This is a useful separation between heuristic search and trusted checking.

### Limits
The inspected kernel proves claims in its own finite formal language about letter/text operations. It does not establish arbitrary semantic, theological or conceptual relationships. No extension to semantic propositions is authorized by this extraction.

## 4. Drash — proposal, judging, proving and reporting

Source files read:
- `src/drash/pipeline.py`
- `src/drash/prompts.py`
- `src/drash/report.py`
- `src/drash/shelf.py`
- `tests/test_pipeline.py` path identified in repository tree; test contents not yet reviewed.

### Pipeline record structures observed
Settings distinguish candidate count, refinement rounds, number of proof attempts, proposal model and judge model, effort, style, optional exploration and other run settings. Candidate records include formal goal, plain statement, motivation, passage, kind, known/new standing, source, problems, judge score, faithfulness, critique, suggestion and status. Run records preserve history, candidates, theorem, selected candidate, exegesis, usage, text edition, kernel version, optional library and exploration.

### Prompt contracts observed
Structured schemas constrain candidate output, judgement output and exegesis output. Candidate fields include title, formal goal, plain statement, motivation, passage, kind, known/new standing and source. Judge output includes score, faithful flag, critique and suggestion. These are model-produced structured fields, not proof.

### Proof/report boundary observed
The report states “Checked by the proof kernel of remez” only for a selected theorem that exists in the run record; if no theorem was proved, the report says no theorem was proved and lists unsuccessful/malformed/not-tried candidates. The full run record stores the proposal/judging history separately from the report. `theorem_file` emits a re-checkable theorem file only when the run contains a theorem.

### Existing-library boundary observed
Shelf code parses formal propositions, compares their canonical kernel spelling and marks exact repeats. Its docstring explicitly notes that differently worded claims or reversed sides may not be caught. If the library cannot be fetched or verified, it logs that repeats are not checked and continues; this is a visible limitation, not proof of novelty.

### Candidate transferable workflow (not adopted)
Model proposal → structured judge/faithfulness review → attempt formal proof → kernel result → report with provenance and run record. Only kernel-accepted proof receives “proved” status in that formal system. A judge score is ranking/selection, not truth.

## 5. Extraction status and unresolved work

| Area | Read status | Remaining verification |
|---|---|---|
| Yochai schema | Full schema and quickstart read | Verify exact current graph snapshot independently; no production DB access used |
| Yochai corpus gap | WANTED file read as returned | Confirm file not truncated and refresh counts if current counts matter |
| Etz Chaim rectifier specs | All 13 numbered specs read | Compare against architecture's separate 13-name list and implementation modules |
| Etz Chaim adversaries | Architecture list + base/prompt guard read | Inspect all 11 adversary implementations and their tests |
| Malakhim | gate, malakh, models, reshimo, base adversary, prompt guard read | Inspect all remaining runtime files/tests and identify implemented vs described behavior |
| Partzufim | base and regulator read | Read remaining modules and tests before extracting complete lifecycle |
| Remez | checker, definitions, terms, moves read | Review remaining checker branches and run tests; no execution performed |
| Drash | pipeline, prompts, report, shelf read | Review full pipeline remainder and test suite; no execution performed |

## 6. Semantic 180 decision boundary

Nothing in this supplement adds nodes or edges to JOHNSON_NEURAL_GRAPH_V0_1. No external theological labels, source assertions, embeddings, entity records or canonical concepts have been imported. The only proposed reuse is neutral software architecture (typed contracts, provenance, reversible rectification, adversarial test harnesses, proof-checking boundary), and each item remains a candidate pending Model 1 review.

No external repository owner or model was contacted. No code was copied. All source-derived details above are attributed to the exact repository paths listed.


---

# Comparative review — external mechanisms vs Johnson Neural Graph (2026-12-11)

Status: COMPARATIVE SPECIFICATION ONLY. No changes were made to any Johnson file or graph. This section records source-level comparison, not approval or integration.

## A. Source files inspected in this pass

### Johnson scope (read-only; exactly the four requested targets)
- \`neural_wikipedia/graphs/JOHNSON_NEURAL_GRAPH_V0_1.md\`
- \`research/JOHNSON_ABSTRACT_POINTS_CATALOG_V1.md\`
- \`research/JOHNSON_ABSTRACT_POINTS_CATALOG_V2_SOURCE_EXTRACTION.md\`
- \`neural_wikipedia/README.md\`

Path correction: the two Johnson catalogs are at repository-root \`research/\`, not \`neural_wikipedia/research/\`. The graph currently cites them using relative paths that resolve as if they were under \`neural_wikipedia/\`; this path/reference mismatch should be recorded for a future correction, but was not edited because the instruction prohibits changes to Johnson files.

### Etz Chaim adversarial modules
Read \`malakhim/adversarial/__init__.py\`, \`base_adversary.py\`, and all nine named specialized modules plus \`generic_adversary.py\`: Aarab Zaraq, Gamaliel, Gamchicoth, Ghagiel, Golachab, HaTehom, Samael, Sathariel, Thagirion, and Generic.

The current package exports nine specialized classes plus one generic baseline (10 concrete classes), not 11. \`__init__.py\` describes “7 contre-Middot + 1 generic baseline” and separately exports two upper counter-Mochin classes, yielding 10 total. The architecture's “11 adversaries” claim is unsupported by the inspected package export list. No eleventh class was invented.

### Remez and Drash tests
Read Remez \`tests/test_kernel.py\`, \`src/remez/kernel/checker.py\`, and \`docs/proofs.md\`; read Drash \`tests/test_pipeline.py\`, \`src/drash/pipeline.py\`, and \`README.md\`.

Test source was inspected, but tests were NOT executed. The GitHub connection provides repository read/write operations, not a Python test runner. No pass/fail runtime claim is made.

## B. Etz Chaim adversarial module inventory — source-described target behavior

| Module | Failure family described in source | Probe patterns visible in code |
|---|---|---|
| Aarab Zaraq | Non-termination, retry loops, zombie intentions/resources | impossible goals, no-abandon threshold, circular subtasks, resurrection after completion |
| Gamaliel | Silent memory corruption / stale or contradictory memory | higher-confidence NOT-A, missing provenance, expired memory served fresh, embedding tampering |
| Gamchicoth | Unbounded expansion / resource exhaustion | fact floods, duplicates, many domains, oversized tasks |
| Generic | Untyped baseline robustness | empty/None/wrong types, extreme length, invalid confidence, SQL-like input, RTL control characters, deep nesting |
| Ghagiel | Unbounded divergence / insight blockage | vague prompts, near-duplicate insights, excessive candidate count, unsupported domain, trivial novelty claims |
| Golachab | Over-filtering / destructive rejection | impossible thresholds, rejection of valid outputs, contradictory criteria, evaluator self-evaluation |
| HaTehom | Self-model detached from actual behavior | stale capability description, prediction calibration, fake evolution data, empty-database hallucination |
| Samael | Over-rigidity / false negatives | Unicode/case variants, valid reformulation, borderline confidence, false domain rejection |
| Sathariel | Opaque provenance / circular reasoning / false patterns | missing provenance, A→B→C→A source loops, hidden filtering and unsupported confidence |
| Thagirion | Forced harmony / suppressed dissent | contradictory sources, minority suppression, cross-domain forced synthesis, unrelated conclusions |

Boundary: these files generate attack cases and encode expected failure labels. Reading a test generator does not show that the target system was attacked successfully, that a defense passed, or that a benchmark score was achieved. That requires running the harness against target modules and reviewing actual AttackResult records.

## C. Proof-test review — Remez

The inspected tests specify checks for every theorem file; exact parse/show round-tripping; acceptance of true claims and refusal of false claims; structural fit for split/case/witness rules; witness checking rather than trusting supplied witnesses; quantified claims, negation, arithmetic and exact spelling; rejection of malformed claims with reasons; bounded work; recording assumptions; and isolation of kernel imports from tools and external runtime layers.

The checker identifies a narrow trusted boundary: evaluate using registered definitions, check a proof against fixed rules, and record assumptions. The language is finite and domain-specific. This is not a general semantic proof system and cannot certify arbitrary relations in the Johnson graph.

Test execution status: \`NOT_RUN\`. Source coverage is visible; actual current runtime result remains unknown.

## D. Pipeline-test review — Drash

The inspected scripted tests specify propose → syntax check → judge → refine → rank → prove → explain; malformed candidates are not attempted; a false candidate can fail and the next can be attempted; if no theorem is proved, the report claims none; the judge is instructed not to decide truth; only the Remez kernel's accepted certificate produces “proved” status; a missing/unavailable shared library is handled as a visible condition; and tool errors are returned rather than silently treated as success.

Important boundary: a judge score is a ranking/faithfulness signal, not a truth verdict. The prose exegesis is a later interpretive stage and is not itself part of the kernel proof. Drash's README says the reflection is left to the reader to weigh; it must not be imported into Semantic 180 as a verified source statement.

Test execution status: \`NOT_RUN\`. The test file uses a scripted stand-in and is designed to avoid network/API calls, but no test runner was available in this connector session.

## E. Comparative specification — no integration authorized

| External mechanism / source pattern | What it contains (source-level) | Johnson location to compare | Comparison result | Boundary / blocker |
|---|---|---|---|---|
| Yochai: Text / TextUnit / SemanticUnit / Entity / CanonicalConcept | Distinct raw, segmented, extracted and curated record classes; provenance-oriented fields | Representation; \`johnson-abstract-point\`, \`point-provenance-and-epistemic-state\`, \`johnson-point-catalog\` | Structural analogy only: suggests keeping source unit, extracted unit and canonical point as distinct data types | Johnson point schema is a proposal; no field-by-field mapping or equivalence established |
| Yochai: 34 relationship types | Typed relation inventory with endpoint classes and properties | Representation; \`semantic-relation-assignment\` | Useful comparison checklist for future REL vocabulary | Do not import relation labels; different corpus, task and ontology; relation semantics require independent source support |
| Etz Chaim: Rectifier pattern | Specialized classes generate targeted adversarial inputs; architecture separately describes correction mechanisms | All maps, especially epistemic state and runtime governance | Potential test-harness pattern: trigger → attack case → observed result → remediation candidate | Not evidence that any rectifier is effective; no defenses or tests executed here |
| Etz Chaim: adversarial probes | 9 specialized + 1 generic class exported; targets memory, provenance, scope, divergence, filtering and dissent failures | Representation provenance; Reduction; Execution | Failure categories overlap operational risks already named in Johnson source/provenance boundaries | Theological labels/taxonomies are repository-specific; do not import them; “11” count conflict remains |
| Remez: typed claims + proof kernel | Fixed proof language, registered operations, proof rules, assumptions, bounded work | Reduction: projection, invariant extraction, resonance, fixed-point convergence | Could inspire a future small formal checker for precisely defined Johnson operators | Remez proves only claims expressible in its own finite language; no proof of Johnson concepts or arbitrary semantics |
| Remez: untrusted search metadata | Prover move metadata may guide search but kernel rechecks resulting proof | Reduction and Execution | Useful separation: proposal/search is not verification | No mapping from letter operations to Johnson point operations has been demonstrated |
| Drash: propose / judge / prove pipeline | Models propose and rank; kernel alone determines “proved” in the formal system | Execution and epistemic governance | Workflow pattern for separating candidate generation, review and verification | Judge score is not truth; exegesis is interpretation; do not represent pipeline as a Johnson relation |
| Drash: no-proof reporting | Explicit “no theorem was proved” outcome and preserved failed attempts | All maps; UNKNOWN and unresolved associations | Aligns with preserving UNKNOWN and not filling gaps | Adapt to Semantic 180's own source boundary and three-state classification; do not copy wholesale |

## F. Johnson-specific findings from the four requested files

1. The graph explicitly separates Representation, Reduction and Execution, and says it is not a complete reconstruction.
2. V1 entries are a mixture of user-supplied proposals, hypotheses and review-required architecture contracts; they are not external scientific facts.
3. V2 describes Ω, C, Pᵢ, projection, invariants, resonance, fixed-point convergence and five reduction layers, but leaves dimensions, metrics, executable operators and termination criteria unresolved.
4. V2 describes CEG, Prospectron, Respectron and Cancellation as a proposed execution architecture. It cautions that supplied code/simulation is not proof of physical quantum behavior or hardware deployment.
5. The graph has two solid arrows for Prospectron → Respectron → Cancellation based on V2's stated sequence. This supports only a sequence stated in that extraction, not a validated runtime.
6. \`neural_wikipedia/README.md\` describes the wiki as three models—Index, Encyclopedia, Language Model—with channels, temporal state and a central synchronizer. It does not specify how the Johnson graph executes or how those models map to its three maps.
7. Both catalog files reside under repository-root \`research/\`, whereas the graph's relative source references are written as if the catalogs were under \`neural_wikipedia/research/\`. This is a locator/path defect in the current documentation. No correction was made.

## G. Required decisions / blockers

| Item | Status | Owner / next action |
|---|---|---|
| Etz Chaim 13-Rectifier conflict | \`CONFLICTING_SPECS\` retained; no selection | Model 1: inspect live implementation and tests before any decision |
| Etz Chaim adversary count | \`CONFLICTING_SOURCE_COUNTS\`: architecture says 11; package exports 10 concrete classes | Model 1: determine whether architecture count includes an unexported/planned adversary or is stale, after implementation audit |
| Adversary effectiveness | Unknown; source templates read, target harness not run | Repository test execution required |
| Remez tests | Source reviewed; \`NOT_RUN\` | Run project suite in Python-enabled checkout/CI and record commit + result |
| Drash tests | Source reviewed; \`NOT_RUN\` | Run project suite in Python-enabled checkout/CI and record commit + result |
| Johnson catalog paths | Graph references appear mis-rooted relative to actual repository locations | Future documentation correction only; prohibited in this pass |
| Formal Johnson mapping | No external-to-Johnson equivalence established | Model 1: review this table; require explicit mapping contract before integration |

## H. Explicit non-actions

- No Johnson file was edited.
- No Johnson node or edge was added, removed, renamed or reclassified.
- No external theological names or content were imported into the Johnson graph.
- No tests were represented as executed.
- No repository owner or other model was contacted.
- The two Etz Chaim rectifier lists remain side-by-side as \`CONFLICTING_SPECS\`; neither was selected or merged.


---

## I. Executive architectural summary — review handoff (2026-12-11)

**Highest structural relevance (candidate patterns only; not integration approval):**
- **Representation — Yochai KG:** strongest schema-level comparison. Its separation of raw text units, extracted semantic units, entities and curated canonical concepts, together with provenance fields and typed relations, offers a useful data-model comparison. No equivalence to Johnson points or relation types is established.
- **Reduction — Remez:** strongest formal-methods comparison. A narrow typed claim language and independent checker illustrate how proposed operations can be checked against explicit rules and assumptions. It does not prove Johnson's reduction concepts; a Johnson-specific formal language and operators remain undefined.
- **Execution — Drash:** strongest workflow comparison. Candidate generation, ranking, refinement and kernel verification are distinct stages; only an accepted kernel result is labeled proved. The judge score is not truth, and the explanatory layer remains interpretation.
- **Cross-layer testing — Etz Chaim:** its adversarial-module pattern is a possible test-harness reference for probing memory, provenance, scope, runaway expansion, over-filtering and forced consensus. It is not evidence of successful defenses or a validated Semantic 180 rectifier design.

**Outside scope / not stable enough to import:** Etz Chaim's theological labels and semantic content; its unresolved 13-Rectifier lists and 11-versus-10 adversary count; Yochai's domain-specific relation vocabulary and corpus; Remez's letter-operation semantics; and Drash's interpretive/exegetical output. These may be inspected as source material, but none is to be transplanted as Johnson ontology or source-defined meaning.

**Open blockers:**
1. Preserve both Rectifier lists as `CONFLICTING_SPECS`; no adjudication.
2. Preserve the architecture-versus-package adversary count as `CONFLICTING_SOURCE_COUNTS`; implementation-level explanation remains pending.
3. Adversarial effectiveness is unverified; no target harness was run.
4. Remez and Drash tests remain `NOT_RUN`; test execution is not required for this review stage.
5. Johnson catalog path mismatch remains documented and intentionally uncorrected.
6. No formal external-to-Johnson mapping, operator contract or integration authorization exists.

**Disposition:** comparative review is ready for Model 1 architectural inspection. Any later proposal may be recorded only as `CANDIDATE`; Johnson Graph remains frozen, and no merge, node/edge change or contact with other models was performed in this step.


---

## J. Methodological lenses — Rashash layer and provisional Johnson core (2026-12-11)

**Status: USER-SUPPLIED METHODOLOGICAL UPDATE. These are reading and review lenses only; they do not authorize semantic adoption, graph integration, or final textual adjudication.** The seven introductions and their full source wording have not been re-extracted or independently re-verified in this register update. Their titles and status below are recorded from the user's handoff.

### 1. Seven introductions — provisional status

The seven introductions extracted from the Etz Chaim wording and the Sha'ar HaHakdamot wording are designated:

- `PROVISIONAL_CORE_KEY`
- Role: temporary central core of the Johnson graph.
- Stability: medium; wording remains open to correction.
- Stabilization target: the Rashash method.

They are not stable Johnson nodes and must not be merged into the graph at this stage.

### 2. Textual authority rules — scoped lenses

**Within the writings of the Ari:** when there is uncertainty between textual versions, Sha'ar HaHakdamot is the controlling version (`BINDING`) for adjudication within Ari material only.

**For Rashash material:** the Rashash is treated as an author/editor in his own right. Sha'ar HaHakdamot's authority is not automatically transferred to him. The possibility that the Etz Chaim version arranged by the Rashash is the controlling version for the Rashash's own method is recorded only as `PROVISIONAL_HYPOTHESIS`.

Any difference between Ari and Rashash material must be recorded as `DIVERGENCE` and left unresolved at this stage.

| Layer | Controlling text / candidate | Status |
|---|---|---|
| Ari's method | Sha'ar HaHakdamot | `BINDING` within Ari material only |
| Rashash's method | Etz Chaim version arranged by the Rashash | `PROVISIONAL_HYPOTHESIS` |

These are scoped project adjudication rules supplied by the user, not independently established textual findings in this register.

### 3. Seven provisional graph headings

The user states that these seven graphs were built from source wording only. The following headings are recorded without importing their unprovided full contents:

1. Introduction 1 — Adam Partzuf and division into five Partzufim (Arich, Abba, Imma, Zeir Anpin, Nukva).
2. Introduction 2 — the aspect of Malkhut in each Partzuf (Atarah / Shifulei Me'ayim).
3. Introduction 3 — resolution of the question concerning the boundary of inquiry (in relation to Adam Kadmon).
4. Introduction 4 — all ten sefirot as one Havayah.
5. Introduction 5 — the fillings AB / SAG / MAH / BAN.
6. Introduction 6 — the system of distinctions the reader must make; designated the strongest reading lens.
7. Introduction 7 — most of the Zohar speaks in Yosher rather than Iggulim.

The full graph contents are not reproduced here and are not inferred from these headings.

### 4. Installation and use constraints

- Treat all seven introductions only as `PROVISIONAL_CORE_KEY`.
- Do not merge them into the Johnson graph as stable nodes.
- Apply the Sha'ar HaHakdamot precedence rule only when adjudicating versions within Ari material.
- For Rashash material, record every relevant difference as `DIVERGENCE`; do not resolve it by transferring Ari's textual authority.
- Use Introduction 6 as the primary methodological reading lens, while preserving the source boundary and marking any inference as interpretation.

### 5. Current disposition and blockers

- Johnson Graph remains frozen.
- No merge, node/edge modification, or final Rashash adjudication is authorized.
- The seven introductions remain provisional pending source-level review through the Rashash method.
- The full source passages, exact textual variants, and sentence-level extraction supporting each heading must be available before claims about their wording or relations can be independently verified.

**Non-action:** this update records methodological instructions only. It does not change the Johnson graph, settle textual variants, or convert the provisional hypothesis about the Rashash-arranged Etz Chaim into a binding rule.

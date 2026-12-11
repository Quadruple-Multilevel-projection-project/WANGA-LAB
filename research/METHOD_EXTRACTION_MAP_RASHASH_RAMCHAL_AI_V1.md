# Source-Grounded Method Extraction Map: Rashash, Ramchal, and Related Repo Materials — V1

**Status:** INITIAL INVENTORY + EXTRACTION WORKPLAN  
**Date:** 2026-12-11  
**Scope:** Accessible repository `Quadruple-Multilevel-projection-project/WANGA-LAB` on `main`, plus the Neural Wikipedia branch. This is not a claim that every user-owned GitHub repository is connected.

## 1. Immediate result

The accessible GitHub connection currently exposes one repository: WANGA-LAB. A recursive tree inventory returned 4,192 entries. No paths named Rashash, Ramchal, רש״ש, or רמח״ל were found in that tree. This means their primary-source corpus was **not found by filename in the accessible repository inventory**; it does not prove those materials do not exist in other repositories, unindexed files, external storage, or expired uploads.

The source-extraction catalog cites uploaded files including `הבחנת מנוע התבוננות.txt`, `Branch · הבחנת מנוע התבוננות.txt`, `Quantum Processor Architecture.txt`, `Branch · Quantum Processor Architecture.txt`, and `Multi-layer Cognitive Architecture.txt`. Their content is not present as accessible repository paths in this inventory. Some prior conversation uploads have expired and must be re-uploaded to inspect their exact contents. Do not reconstruct their missing text from summaries.

## 2. Source inventory: what is available now

| Source/artifact | Location / identifier | What it supports | Current limit |
|---|---|---|---|
| Johnson catalog source extraction v2 | `research/JOHNSON_ABSTRACT_POINTS_CATALOG_V2_SOURCE_EXTRACTION.md`, blob SHA `5c992b1ec4c25ff33c367b647ef232ae5bf688ce` | Records project proposals for Ω, C, abstract point vectors, projection, invariant extraction, resonance, fixed-point search, cognitive execution graph, Prospectron, Respectron, Cancellation, and multi-layer pipeline. | Several definitions are expressly incomplete or interpretive; do not label them verified algorithms. |
| Comparative Lurianic AI architectures v1 | `research/COMPARATIVE_LURIANIC_AI_ARCHITECTURES_V1.md`, blob SHA `2b39ecd629228474b9a1bf4840e6b6d7ebcbf995` | Separates Etz Chaim AI, Kabbalah System Theory, conceptual writing on Kabbalah/AI, Yochai Open KG, and Johnson Abstract Points as distinct kinds of work. | It does not establish AGI, complete doctrinal reconstruction, or a proven superior architecture. |
| Etz Chaim rectifier source audit v1 | `research/ETZ_CHAIM_RECTIFIER_SOURCE_AUDIT_V1.md`, blob SHA `7da4ed490d8f84378f54c8cf414a09f664a23e0e` | Defines a source-audit pattern: distinguish trigger, diagnosis, proposed rectification; keep adversarial probes separate; keep evidence labels distinct from operational states. | Audit of implementation/tests remains pending in that document. |
| Session source extraction summary | `SESSION_SOURCE_EXTRACTION_SUMMARY_2026-10-02.md`, blob SHA `198d7366470aa232c2febf9206e639431114c1ec` | A project extraction protocol for source units: cause, action/transition, relation, combination, outcome, path, convergence, center, purpose, revelation; preserves explicit/inferred/unresolved status. | It is a project extraction summary, not proof that every listed pattern belongs to Ramchal or Rashash. Attribution needs the original source passage. |
| Moreh Nevukhim source registry | `first-order-logic/sources/more-nevukhim/SOURCE-REGISTRY.md`, blob SHA `0e0cc42baa211275a94e331fda7523d6b0564b30` | Registers exact chapter targets and distinguishes SOURCE, SOURCE-CATALOG, EXTRACTED, VERIFIED, ANALYTIC, FORMAL. | This is Maimonides source work, not a Rashash/Ramchal corpus. |
| Makom precise source map | `docs/MAKOM_PRECISE_SOURCE_MAP_V1.md`, blob SHA `8c73b685e0556e94900aa727ed08c0fc88312997` | Demonstrates passage-first mapping, limits on inference, and explicit UNKNOWN when source does not define a concept. | Topic-specific to “makom”; reuse its method, not its conclusions. |
| Logic Wiki fractal architecture v2 | `docs/LOGIC_WIKI_FRACTAL_ARCHITECTURE_V2.md`, blob SHA `6cec349a3b73a559d7b8fb4eb788afac68eeb9ee` | Defines L0 source-grounded primitive, L1 typed fragment, L2 recursive candidate, L3 model candidate; editorial links are not entailment. | Project architecture and thresholds require actual tests before being treated as passed. |

## 3. Method families to extract — not yet attributed to any sage without evidence

### A. Source-grounded textual operation
1. Capture the exact passage and edition/location.
2. Segment the passage into atomic claims and operative phrases.
3. Separate source wording, close paraphrase, interpretation, formalization, and conjecture.
4. Record inputs, operation, conditions, relations, outputs, exceptions, and unresolved terms.
5. Build a counter-reading or boundary case.
6. Only then compare patterns across texts.

This method is supported by existing project source-mapping practices; it is a research protocol, not a claim about the historical method of Rashash or Ramchal.

### B. Causal and compositional movement
The session extraction summary proposes recording: cause → action/transition → relation → combination → result, while also retaining converging paths, center, purpose, and revelation when the source itself supports those elements. Keep the source's own order and do not force a network-shaped source into a linear argument. Treat this as a candidate extraction template until each source passage is inspected.

### C. Reconciliation / commentary method (Rashash research target)
**Status: SOURCE NOT YET AVAILABLE IN this repository inventory.** Do not yet assert a definitive Rashash algorithm. When source materials are supplied, extract separately:
- passage being commented on;
- cited cross-reference or parallel passage;
- exact problem/question;
- proposed resolution;
- dependencies and assumptions;
- whether the resolution is explicit, inferred, or uncertain;
- rejected alternatives, if the source records them;
- textual evidence and precise locator.
These fields are an intake schema for studying commentary, not findings about the Rashash's method.

### D. Ordered system / causal method (Ramchal research target)
**Status: SOURCE NOT YET AVAILABLE by explicit filename in this repository inventory.** Do not yet attribute a general-purpose algorithm to Ramchal. For each primary passage supplied, record:
- starting conditions / principles;
- ordered stages or levels;
- causal/dependency relations;
- transition rules;
- intended purpose or outcome, if explicitly stated;
- constraints, exceptions, and unresolved interpretive questions;
- source quotation and location;
- separate modern computational analogy, if useful.
These are extraction prompts only, not claims that Ramchal used this technical vocabulary.

### E. Modern AI architecture candidates already represented
- **Johnson Abstract Points:** stable semantic ID, type/scope, provenance, typed relations, epistemic status, alternatives, transformation history, counterexamples.
- **Semantic / epistemic governance:** distinguish source evidence labels from content epistemic state and from runtime status.
- **Logic Wiki / fractal composition:** L0 source primitive → L1 typed fragment → L2 composed candidate → L3 model candidate, with tests and inherited provenance.
- **Vitruvius:** architecture-description and module-composition lens, not a truth engine.
- **External comparison candidates:** Etz Chaim AI, Kabbalah System Theory, and Yochai Open KG; each must be assessed by actual code/source and benchmarks, not by labels or analogy alone.

## 4. Proposed common extraction record

Each extracted method should be stored as a source-linked record with:

- `method_id`, `tradition_or_author`, `work_title`, `edition`, `chapter_or_section`, `source_uri`, `source_commit_or_hash`
- `exact_span`, `normalized_text`, `operation_units[]`
- `inputs[]`, `preconditions[]`, `steps_or_relations[]`, `outputs[]`, `exceptions[]`
- `explicit_claims[]`, `interpretations[]`, `formal_analogy[]`, `counter_readings[]`
- `epistemic_status`, `attribution_status`, `reviewer_status`, `tests[]`
- `source_to_AI_mapping_status`: NOT_STARTED | PROPOSED | REVIEWED | TESTED

Do not use the author/tradition field as a substitute for passage-level attribution. Do not merge the Rashash and Ramchal into one method family merely because both might be relevant to the same architecture.

## 5. Priority queue

| Priority | Task | Input needed | Completion evidence |
|---|---|---|---|
| P0 | Recover the user's original Rashash/Ramchal source files and notes | Re-upload expired files or expose repository names/paths | File paths, hashes, and readable source spans |
| P0 | Enumerate all connected repositories | GitHub connection currently returns only WANGA-LAB | Repository names and inventory timestamp |
| P1 | Extract Rashash commentary/resolution patterns | Primary text/commentary passages | Atomic records with locators and alternative readings |
| P1 | Extract Ramchal sequence/causality patterns | Primary work, edition and selected passages | Atomic records with locators and scope limits |
| P1 | Reconcile project extraction notes with primary texts | Existing project notes plus sources | Claim-by-claim audit with source/interpretation split |
| P2 | Map approved methods to Johnson types and relation schema | Reviewed records | Versioned mapping table and counterexamples |
| P2 | Add tests for source traceability and relation integrity | Seed records and test harness | Reproducible test command/results |
| P3 | Compare with external AI/knowledge-graph projects | Pinned source revisions | Capability matrix with code/test evidence |

## 6. Guardrails

- Do not call a method “Rashash's method” or “Ramchal's algorithm” until a source passage supports that attribution.
- Do not treat a spiritual or theological concept as an executable algorithm without an explicit mapping proposal.
- Do not treat metaphorical quantum language as physical quantum implementation.
- Preserve unknowns and conflicting readings.
- A graph edge is navigational unless its formal relation semantics and evidence establish more.
- “Built”, “tested”, and “verified” require different evidence.
- Do not launch a background agent or claim one is running unless a concrete job/run identifier and status can be reported.

## 7. Immediate next action

Re-upload the expired source files cited in Johnson extraction v2—especially the two `הבחנת מנוע התבוננות` files and the Quantum Processor / Multi-layer Cognitive Architecture files—and share the GitHub repository names/URLs that are not visible in the current connection. Continue extracting from WANGA-LAB's accessible source catalog in parallel; do not fill gaps from memory.

# Johnson Axiom Neural Wiki — V1

**Status:** INITIAL RESEARCH CATALOG · PROVISIONAL · SOURCE REVIEW REQUIRED  
**Purpose:** A source-first, versioned encyclopedia and graph for reconstructing the lineage, configuration, and transformation of axioms across systems and editions. This is a project research wiki, not an official Wikipedia project and not a claim that the proposed graph is already a trained neural network.

## Relationship to the existing Logic Wiki

This is a dedicated Johnson research layer, not a replacement for `logic_wiki/`. The existing Logic Wiki catalogs general logical concepts, relations, and fractal-composition research. The Johnson Axiom Wiki focuses on:
- learning a source system before assigning values or translating it into another system;
- distinguishing historical, textual, editorial, and study-order sequences;
- reconstructing axiom lineage across editions and source layers;
- tracing bottlenecks backward to earlier evidence;
- preserving unresolved alternatives and the exact version that supports a decisive finding;
- recording each extraction cycle and any proposed reconfiguration for the next cycle.

## Core method recorded from the project discussion

1. **Source immersion:** study the source in its own terms; preserve wording, order, context, and source boundaries.
2. **System mastery:** build demonstrated familiarity with the whole system before assigning values, categories, weights, or external equivalents.
3. **Axiom reconstruction:** identify candidate axioms only after the system's recurring operations, distinctions, and dependencies have been studied.
4. **Comparative configuration:** compare systems only after their internal structures have been reconstructed independently.
5. **Backward evidence reconstruction:** when a decisive claim cannot be supported in the latest edition/layer, trace backward to the previous version and continue until evidence is found or the question remains UNKNOWN.
6. **Cycle learning:** treat each bottleneck and its resolution as input to review the extraction configuration for the next cycle. A configuration change is a proposal until explicitly reviewed and approved.

These are project-method candidates recorded from the current research discussion. Their status is not upgraded to universal or historically established rules merely by appearing here.

## Four independent orderings

Never collapse these into one timeline:

| Ordering | Question |
|---|---|
| Historical / production chronology | Who authored, transmitted, copied, collected, edited, or arranged each layer, and when? |
| Textual / edition structure | Where does each unit occur in each witness or edition? |
| Study order | What sequence do an introduction, editor, or teacher recommend, and for whom? |
| Axiom-reconstruction order | In what order can a researcher responsibly infer the system's rules after sufficient study? |

An introduction may be printed at the beginning while describing a later editorial state, an earlier source, or a recommended study path. Its physical location alone does not determine its historical or logical position.

## Source and evidence policy

- Keep primary text, manuscript witness, printed edition, editor's introduction, commentary, and later research as distinct source types.
- Do not attribute an editor's statement to an earlier author without evidence.
- Do not infer influence, copying, or derivation from similarity alone.
- Preserve exact source location: work, edition/witness, section, page/folio, and quotation/span where available.
- A later edition is not automatically more authoritative; an earlier edition is not automatically more original or correct.
- A search failure is not proof that a source or reading does not exist.
- If no sufficient evidence is found after backward tracing, retain `UNKNOWN` and document the search boundary.

## Article schema

Each article in `data/articles.json` has:
- stable `id`, `title`, `category`;
- `record_kind` and `epistemic_status`;
- bounded `definition` and `scope_note`;
- `claims` with source references and evidence status;
- `relations` as typed, explicitly scoped edges;
- `open_questions` and `revision_history`.

The initial catalog deliberately separates the methodological principles from claims about the historical Kabbalistic corpus. Historical claims remain provisional until checked against the relevant editions and witnesses.

## Initial source family under investigation

- *Etz Chaim* — source structure, gate/chapter placement, introductions and editorial apparatus.
- *Otzrot Chaim* — a distinct textual and editorial witness to compare with *Etz Chaim*, not assumed to be a simple abridgment or equivalent edition.
- Introductions and notes attributed to or associated with Rabbi Yaakov Tzemach, Rabbi Meir Poppers, Rabbi Chaim Vital, later editors, and commentators — each attribution and textual layer must be checked independently.

The project discussion identifies *Otzrot Chaim* as a key comparative edition/layer. The exact bibliographic meaning of labels such as "second edition" or "second arrangement" must be verified from title pages, introductions, colophons, and catalog records before being encoded as fact.

## Suggested workflow

```text
SOURCE REGISTER
  -> EDITION / WITNESS REGISTER
  -> INTRODUCTION & EDITORIAL LAYER EXTRACTION
  -> SOURCE IMMERSION
  -> SYSTEM MASTERY RECORD
  -> BOTTLENECK REGISTER
  -> BACKWARD EVIDENCE TRACE
  -> CLAIM / AXIOM CANDIDATES
  -> INDEPENDENT REVIEW
  -> COMPARATIVE CONFIGURATION
  -> NEXT-CYCLE CONFIGURATION PROPOSAL
```

## Non-goals and safeguards

- No numerical values or weights are assigned to source concepts in V1.
- No Kabbalistic concept is translated into a Johnson node type merely because the labels appear similar.
- No claim is made that the source tradition is a neural network, computational architecture, or AGI design.
- No axiom is marked canonical solely because it appears in an introduction or at the end of a book.
- No proposed next-cycle configuration is treated as approved or self-modifying production behavior.

## Files

- `data/articles.json` — initial article catalog.
- `data/relations.json` — typed relation candidates and their evidence status.
- `README.md` — method, boundaries, and operating instructions.

## Current readiness

**INITIAL CATALOG ONLY.** The repository branch contains a first structured vocabulary and relation map. It does not yet contain a complete extraction of all fifty gates, all introductions, or a verified edition-by-edition collation. The next evidence task is to register the actual source files and extract the introductions and editorial notes as separate records before expanding axiom claims.


## Dynamic architecture and hardware registry — Cycle 002

Every article page and the graph registry must carry a dated extraction snapshot. Each update records:
- exact UTC and Israel-local timestamp;
- cycle ID and catalog version;
- cumulative list of all terms present in the catalog at that revision;
- new, changed and unresolved terms/edges;
- source references and epistemic status;
- relevant hardware/platform generation and measured workload constraints where known.

### Current architecture families indexed
The catalog now includes dense Transformers, sparse MoE, state-space/recurrent models, linear-attention hybrids, RAG, graph memory/GraphRAG, agentic and multi-agent systems, symbolic planning, inference-time search/test-time compute, verifiers/process reward models, JEPA/world models, neuro-symbolic AI, continual learning, liquid neural networks, meta-cognition, knowledge representation, distillation/quantization and neural architecture search.

### Current hardware and co-design families indexed
GPU, TPU/tensor accelerators, NPU, AI ASIC, FPGA, chiplets, NoC, photonic computing, neuromorphic computing, analog/in-memory computing, memory-centric systems, edge-cloud routing and algorithm–hardware co-design.

### Evidence and completeness boundary
This is a research taxonomy seeded from current review literature, not an exhaustive census of every architecture, chip, vendor, product or active deployment. Review-level evidence is not implementation-level proof. Each concrete model/chip must receive its own versioned article with primary technical documentation, dated availability, benchmark conditions, memory/compute/energy/latency data and deployment status. Do not infer production maturity from a family label.

### Hardware-driven iteration rule
At every cycle, check whether a new chip generation, memory system, interconnect, precision mode, compiler or packaging approach changes the feasible model/system configuration. Record the hardware generation and workload. Re-evaluate architecture relations; do not silently move or reweight terms. Any change to the next extraction configuration remains a reviewed proposal.

### Per-page timestamp rule
Every article must expose `page_metadata.last_updated_at_local`, `last_updated_at_utc`, `cycle_id`, `snapshot_id`, `catalog_version`, `terms_extracted_to_date`, and `term_snapshot`. The snapshot is the cumulative catalog state at that revision, not a claim of universal completeness.


## Dynamic AI/AGI architecture, learning and hardware cycles

The mandatory engineering protocol is documented in [DYNAMIC_ARCHITECTURE_CYCLE_PROTOCOL.md](DYNAMIC_ARCHITECTURE_CYCLE_PROTOCOL.md). It expands the living catalog beyond model names to include learning/training/optimization methods, reinforcement learning, inference-time reasoning, retrieval and memory, agents/orchestration, evaluation/reliability, and chip-aware hardware/software co-design.

**Every page revision must display the extraction date and time in Asia/Jerusalem and UTC, cycle ID, snapshot ID, catalog/schema version, the dynamically calculated cumulative extracted-term count, and a link to the complete immutable term list for that snapshot.** It must also show the cycle's added/changed/deprecated terms and source/evidence status. All pages generated in one cycle must use the exact same snapshot and timestamp. Never hardcode the count or imply that the list is exhaustive.

The three-pass daily cycle is: (A) source discovery and extraction; (B) independent source/definition/edge verification; (C) deterministic build, regression tests, cycle report, and publication gate. Failed validation must preserve the last known-good publication. The daily cadence is a proposed target until a workflow and successful run logs verify it.

The Cycle 002 baseline remains 47 article records, 33 architecture/hardware taxonomy entries, and 24 relation edges as recorded in its immutable snapshot. These are historical snapshot counts, not current live counts or proof of exhaustive coverage.


## Cycle 003 — multiversal world-graph and encompassing structure

Two new axiom records were added to `data/articles.json`:

1. **Infinite worlds and Adam Kadmon as an encompassing structure** (`infinite-worlds-multiverse`). The user-supplied *Etz Chaim* excerpt explicitly describes “כמה אלפים ורבבות מיני עולמות”, an aspect that “כולל את כל החלל הזה אשר ממנו מתפשטים כל העולמות”, and “כמה וכמה עולמות לאין קץ” preceding the ten sefirot of Atzilut. The modern label **multiverse** is an interpretive descriptor for this multiplicity, not a claim of physical-cosmology proof. Exact edition and pagination remain unverified.

2. **Dual representation: world-graph and encompassing point** (`dual-representation-of-multiversal-structure`). This is a Semantic 180 architectural axiom derived by mapping the source distinction into the neural encyclopedia: preserve (a) a graph of worlds, levels and typed relations, and (b) a separate encompassing representation of the whole structure. Do not reduce the encompassing structure to a mere sum of graph nodes, and do not replace the graph with a single top-level node.

The source-derived claims and the modern architecture mapping are stored as separate epistemic layers. New typed relations are recorded in `data/relations.json`. The Kabbalistic source is not described as a neural network; the wiki's graph model is a contemporary project interpretation.

**Cycle 003 snapshot:** `JAW-SNAPSHOT-2026-12-12-133800-IL` · `2026-12-12 13:38:00 Asia/Jerusalem` · 49 catalog terms. Bibliographic verification of the precise *Etz Chaim* witness/page remains open.

# Johnson Neural Wiki — GitHub Repair Handoff

**Purpose:** hand this document to the engineering group responsible for repairing and making the Johnson Neural Wiki reliable in GitHub. This is an implementation and QA handoff, not a claim that the requested automation already works.

## 1. Repository state to inspect

- Repository: `Quadruple-Multilevel-projection-project/WANGA-LAB`
- Current working branch: `feature/johnson-axiom-neural-wiki-v1`
- Existing draft PR: https://github.com/Quadruple-Multilevel-projection-project/WANGA-LAB/pull/198
- Wiki root: `johnson_axiom_wiki/`
- Current canonical data files:
  - `johnson_axiom_wiki/data/articles.json`
  - `johnson_axiom_wiki/data/relations.json`
  - `johnson_axiom_wiki/data/architecture_taxonomy.json`
  - `johnson_axiom_wiki/data/extraction_snapshots/2026-12-12-cycle-002.json`
- Current integration pointer: `logic_wiki/README.md`

Cycle 002 was committed and the JSON files were fetched and parsed again. The read-back confirmed **47 article records**, **33 architecture/hardware taxonomy entries**, **24 relation edges**, and per-article snapshot metadata. This was a structural read-back only; no full test suite or production generator was run.

## 2. Concrete integrity defect already detected

A direct ID-integrity check found two dangling relation targets in `data/relations.json`:

| From | Relation | To | Defect |
|---|---|---|---|
| `axiom-reconstruction` | `PREREQUISITE_FOR` | `comparative-configuration` | target article ID does not exist |
| `four-orderings` | `COMPARES_WITH` | `study-order` | target article ID does not exist |

Repair by either adding properly scoped article records or changing/removing the edges. Do not invent a missing definition just to make the test pass. If a concept is only a subfield and not a standalone article, model it using an explicit schema for sub-concepts or remove the edge until sourced.

## 3. Required product behavior

### A. Dynamic, provisional terms — no per-term approval

The catalog is an evolving research workspace. Terms, definitions, categories, relations and candidate architecture configurations are temporary and may be:
- added;
- renamed or rewritten;
- split or merged;
- linked or unlinked;
- reclassified;
- marked deprecated or superseded;
- revised when later evidence changes understanding.

Do **not** require a person to approve each normal catalog edit. Keep every change versioned and reversible. Store author/source, timestamp, cycle, diff and reason. A term's provisional status must be visible, not used as a blocker to ordinary editing.

### B. Keep research catalog separate from fixed epistemic authority

The user's Recall architecture records this distinction:
- **FEK (Fixed Epistemic Kernel):** fixed at runtime; it is not the editable research glossary.
- **REL (Variable Relational Layer):** explicit, scoped, provenance-bearing relations that may be updated through recorded events.
- **Dynamic research catalog:** provisional terms and candidate relations; it may evolve without a per-term approval gate.

Do not let routine wiki edits silently rewrite FEK, authority profiles, permissions or runtime policy. FEK changes are a different architecture/version operation. Do not conflate a research term edit with a runtime authority change.

### C. Snapshot and timestamp on every page

Every generated article page must show:
- local timestamp in `Asia/Jerusalem` and UTC timestamp;
- cycle ID;
- snapshot ID;
- catalog/schema version;
- cumulative number of extracted terms;
- the complete term-ID list present in that snapshot (or a link to an immutable snapshot containing the full list);
- terms added/changed/deprecated in this cycle;
- source references and epistemic status.

All pages built in one run must use the **same** snapshot metadata. Do not calculate a separate timestamp for each page. The count must be calculated from the actual canonical data, never hardcoded.

### D. Keep sources and claim status separate

Preserve distinctions among:
- user/project instruction;
- primary source;
- manuscript witness;
- printed edition/reprint;
- editorial introduction/note;
- technical documentation;
- vendor announcement;
- independent benchmark;
- review paper;
- hypothesis or inference.

A review paper can seed an architecture-family record; it does not prove that a named product implements it or that it is production-ready. Vendor announcements are not independent benchmarks. Keep unsupported claims UNKNOWN or mark them as candidates.

### E. Architecture and chip cycle

The catalog should include model architectures, training/learning methods, inference-time methods, reasoning/planning, retrieval and memory, agentic/multi-agent systems, neuro-symbolic methods, evaluation/verifiers, orchestration, and hardware/platform families. For each concrete chip/model generation, store version, release/evidence date, source, workload, precision, throughput, memory capacity/bandwidth, latency, energy/power, software/compiler and benchmark conditions where available. Never compare unmatching workloads as though they were equivalent.

At every cycle, record whether a chip, memory, interconnect, compiler, precision or packaging change alters the feasible architecture. Do not silently change graph semantics based on a chip announcement alone.

## 4. Recall / Second Brain source material to preserve

Two Recall cards were retrieved in full for this handoff:

1. **“2. שש מישורי האחריות” / Magma X architecture baseline**  
   https://app.recall.it/item/686dc2c9-a650-4e0b-b18e-b433e5800d61  
   Relevant contents: six responsibility planes; FEK vs REL distinction; Persona ID vs Runtime Instance and engine; Retina R0–R8; Bat Ayin; separate Or Av / Or Sag; Nano-Core 1/2; 175 receptors; 14 medusot unresolved in accessible sources; Bat Kol; PASS / ABSTAIN / LOCK / FAIL; provenance and audit trace; external actions require explicit human governance.

2. **“Magma X: המוח השלישי (The Operational Mind)”**  
   https://app.recall.it/item/d8c9000d-be66-4127-a7b6-4e47022c2048  
   Relevant contents: orchestration layer joining governance and epistemic processing; R0–R8 processing; Bat Ayin focusing; Bat Kol continuation decision; execution model is not its own authority.

Treat Recall content as project source material, not as proof that every described component has already been implemented in code. Preserve unresolved source boundaries, especially the exact canonical 175/14 catalogs and the semantics of Or Av / Or Sag.

## 5. Minimum engineering work required

1. Inspect the entire current branch and PR diff before changing anything.
2. Reconcile canonical JSON schemas and define one documented schema version.
3. Repair the two dangling relation targets noted above.
4. Implement a deterministic validator, preferably Python standard library only unless the repository already has a supported test stack.
5. Add automated tests for:
   - valid JSON and schema version;
   - unique article IDs and unique source IDs;
   - every relation edge endpoint exists;
   - every article relation reference resolves according to the schema;
   - every claim's source reference exists;
   - every article has required snapshot metadata;
   - every page in a build uses one identical snapshot;
   - snapshot term count equals the actual article count;
   - term snapshot IDs equal the actual catalog IDs;
   - no duplicate relation IDs/edges where IDs are defined;
   - timestamps are valid ISO-8601 and include UTC offset / timezone metadata;
   - unknown fields and missing required fields are handled consistently;
   - generated pages are reproducible from canonical JSON.
6. Add a GitHub Actions workflow that runs validation and tests on every push and pull request.
7. Add a build step that creates or updates wiki pages only from canonical JSON. Never edit generated files as the source of truth.
8. Add a dry-run mode and report exactly which files would change.
9. Add regression tests for the two dangling edges and for timestamp/snapshot consistency.
10. Ensure failed validation prevents commit/deploy. It must return a non-zero status and a readable report; do not swallow exceptions.
11. Add a rollback path using Git history and immutable cycle snapshots.
12. Document the local run commands and the CI status checks in the wiki README.

## 6. Suggested local commands

Use the repository's actual supported environment after inspecting it. If the implementation uses Python and no dependency manager is already established, these are reasonable starting commands:

```bash
git checkout feature/johnson-axiom-neural-wiki-v1
git status --short
python --version
python -m json.tool johnson_axiom_wiki/data/articles.json > /tmp/articles.valid.json
python -m json.tool johnson_axiom_wiki/data/relations.json > /tmp/relations.valid.json
python -m json.tool johnson_axiom_wiki/data/architecture_taxonomy.json > /tmp/taxonomy.valid.json
```

After the group implements the validator, the documented commands should look like:

```bash
python -m johnson_axiom_wiki.validate --root .
python -m pytest -q
python -m johnson_axiom_wiki.build --root . --check
```

These last three commands are **target command names only**. They do not exist yet unless the repair group implements them. Do not report them as run or passing before that.

## 7. GitHub publication behavior requested

The user explicitly requests automatic publication of ordinary, provisional wiki/graph revisions without per-term approval. Implement this as:

1. extraction/update job creates a versioned commit on the configured research branch;
2. automated quality checks run;
3. if checks pass, automatically publish the generated wiki revision to the configured GitHub wiki/catalog destination;
4. record snapshot ID, commit SHA, timestamp and validation report;
5. if checks fail, do not publish; open a repair report with exact failing tests.

Do not make a draft PR or a human per-term approval a required step for normal catalog updates. Do not confuse this with changing FEK, runtime permissions, secrets, identity, financial/legal authority, or other external actions. Configure the actual target branch and publication destination explicitly in repository settings; do not assume branch protection or Actions permissions.

## 8. Acceptance criteria

The repair is complete only when:
- the full branch passes JSON/schema/graph/source/snapshot validation;
- all tests pass in GitHub Actions;
- a clean checkout can reproduce the same output;
- an intentionally broken edge makes CI fail;
- a corrected edge makes CI pass;
- an ordinary provisional term change can be committed and published automatically without a per-term approval;
- the snapshot and term list update across every generated article page;
- a failed build cannot publish a partial or inconsistent wiki;
- each output can be traced back to source, commit and cycle;
- a rollback restores the preceding valid published revision.

## 9. Important status statement

The current branch is a **provisional research catalog**, not a finished graph engine. Cycle 002's JSON was successfully read back and parsed, but the validator, tests, CI workflow, automatic publisher, and complete generated-page system are **not yet verified as implemented**. The two dangling edges above are confirmed defects and should be the first repair task.


## 10. Additional user requirement — dynamic AI/AGI and hardware-aware catalog

Engineering must implement the requirements in [DYNAMIC_ARCHITECTURE_CYCLE_PROTOCOL.md](DYNAMIC_ARCHITECTURE_CYCLE_PROTOCOL.md). This is additive to the minimum work above.

Required coverage includes model/sequence architectures; supervised and self-supervised learning; reinforcement learning and preference optimization; process/outcome supervision; continual, meta-, transfer and test-time learning; distillation/quantization; reasoning/search/verifiers; RAG and memory; agentic and multi-agent orchestration; evaluation/reliability/safety; and hardware generations including accelerators, memory, interconnect, chiplets, compilers and algorithm–hardware co-design.

**Every article page updated or generated in every cycle must display the exact extraction timestamp (Asia/Jerusalem and UTC), cycle ID, snapshot ID, catalog/schema version, dynamically calculated cumulative term count, and link to the complete immutable term list.** The page must also identify terms changed in that cycle and show source/evidence status. All pages in a build must share one timestamp and snapshot. Counts and lists must be generated from canonical data, never hardcoded.

Run three bounded passes per daily cycle: discovery/extraction; independent source and graph verification; build/regression/publication gate. Assign bounded agent tasks with explicit source requirements and outputs. Optimize task selection using measured coverage, unresolved claims, dangling edges, regression rates and hardware changes—not raw term or edge count. Do not let an agent silently rewrite source definitions, FEK, or runtime authority. Failed checks block publication and retain the last known-good snapshot.

Current workflows in this branch include daily autonomous operations, daily scientific digest, ecosystem agent sweep, and global drift daily run. They are not evidence that this Johnson wiki-specific three-pass pipeline exists. Engineering must inspect and reuse suitable workflows where possible, avoid duplicate schedules, and provide logs/artifacts proving the actual Johnson wiki cycle, page stamping, tests and publication behavior.

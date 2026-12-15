# xlsx_builder.py — Full Source Extraction and Architecture Audit v0.1

**Status:** SOURCE_EXTRACTED / STATIC_REVIEW_ONLY / NOT_EXECUTED  
**Source artifact:** uploaded `xlsx_builder.py`  
**Source length reported by Files:** 430 lines  
**Canonical working repository:** `Quadruple-Multilevel-projection-project/WANGA-LAB`  
**Audit date:** 2026-12-15

## 1. Scope and limits

The complete 430-line source was retrieved in three ranges (1–150, 151–300, 301–430). This document records its architecture and static findings. It does not claim the script was executed, its external dependencies were available, or its output workbook was produced.

## 2. What the script does

The script is a Python/openpyxl workbook generator named in its docstring as a “Central traceability workbook”. Its intended output is:

`/workspace/engineering-pack/out/xlsx/NineProcessors_Traceability.xlsx`

It constructs a traceability workbook for a proposed nine-processor registry, requirements, interfaces, source manifest, 231 letter-pair gates, 230 crystallographic space groups, optional modules, and decision/test registries. It does **not** implement a running neural network, an inter-model message transport, or a 3D node-placement algorithm.

## 3. External dependencies and environmental assumptions

### Python packages
- `openpyxl`: workbook construction, styling, and source workbook reading.
- Python standard library: `hashlib`, `sys`, `pathlib.Path`, `datetime`.

### Imported project modules
The script inserts the absolute path `/workspace/engineering-pack/scripts` into `sys.path`, then imports:
- `concept_registry.CONCEPTS`
- `data.PROCESSORS`
- `data.FAM_HE`
- `data.REQUIREMENTS`
- `data.generate_gates`
- `data.SPACE_GROUPS`
- `data.MESSAGE_FIELDS`
- `data.VOLUMES`
- `data.LETTERS`

Those modules are required inputs but were not included in the uploaded script itself. Without the matching directory and module versions, the builder is not self-contained and cannot be reproduced reliably.

### Hard-coded file locations
- Output: `/workspace/engineering-pack/out/xlsx/NineProcessors_Traceability.xlsx`
- Attachments: `/home/box/agent-data/agents/ca06dab3-ab48-4fde-9643-e3170abe9064/attachments`
- Engineering sources: `/workspace/engineering-sources`
- Weighted gate source: attachment file `7d0775dc36f6ef28def740eb4c742286c4a218f37a73c7ca9a3558ffb8e24680.xlsx`

These are environment-specific absolute paths. They must be converted to configuration or command-line parameters before the builder can run in GitHub Actions, a local workstation, or another model workspace.

## 4. Function inventory

| Function / object | Observed role | Important boundary |
|---|---|---|
| `sha256(p)` | Returns SHA-256 for an existing file, else `None` | Does not verify that a source claim is true |
| `style_header(ws, ncols)` | Styles header, sets filter range, freezes row 1, RTL | Filter range is set to row 1 only; review intended filtering behavior |
| `widen(ws, widths)` | Applies column widths | Presentation only |
| `put_row(ws, r, values, fill=None)` | Writes styled cells | No schema/type validation |
| `load_source_weights()` | Reads a specific source workbook sheet named `231 שערים (נקודות צפות)`, normalizes letter pairs, maps rank/label/type/weight | Silently returns empty weights if file or sheet absent; does not report why |
| `build()` | Constructs all workbook sheets, saves output, prints sheet names and matched weight count | Depends on unbundled modules and hard-coded paths |
| `if __name__ == "__main__"` | Calls `build()` | No CLI options or test runner |

Unused or apparently unused imports include `DefinedName`, `datetime`, `FAM_HE` (based on the inspected source; verify before cleanup).

## 5. Workbook sheet inventory

The builder creates 14 sheets in this order:

1. **Index** — cover text and summary formulas.
2. **SourceManifest** — source IDs, filenames/URLs, hashes, byte sizes, availability labels, inspection notes, citation notes, and copy locations.
3. **ProcessorRegistry** — nine processor rows sourced from `PROCESSORS`; includes family, Hebrew name, mission, inputs/outputs, state, instructions, learning, errors and tests.
4. **Requirements** — requirement IDs, text, status, volume references and linked processors.
5. **Interfaces** — fields from `MESSAGE_FIELDS`.
6. **InstructionRegistry** — processor/instruction/semantics rows.
7. **EncyclopediaSchemas** — `ENC-{processor_id}` schemas and shared fields.
8. **Gates231** — generated pair gates, orientation, source weight metadata, mapping status, META status and notes; a reserved META row is added at row 233 and explicitly is not a 232nd pair.
9. **SpaceGroups230** — ITA number, Hermann–Mauguin symbol, crystal system, optional pair binding and binding status.
10. **TestsAcceptance** — combinatorial, soak, replay, META, namespace-separation and optional E0 checks.
11. **DecisionLog** — DEC-01 through DEC-14, separating proposals, unresolved items, source constraints and hypotheses.
12. **VolumeMap** — volume number/title/filename/primary IDs.
13. **OptionalModules** — Ta'amim/Tagin orchestrator, MCP schema, AI231 viewer, PCE blueprint, E0 guard, lineage and unresolved registry/measurement items.
14. **ConceptRegistry** — concepts from `CONCEPTS`, including classification, processor links, sources, evidence and open questions.

## 6. Source and uncertainty safeguards already present

The script explicitly leaves several mappings unassigned rather than fabricating them:
- crystallographic space-group bindings in `Gates231` and `SpaceGroups230`;
- the META letter pair;
- AI231 letter identity/group mapping;
- several missing source artifacts;
- soak-test results and replay results.

It distinguishes 231 gates from 1028×36 channels, the 42-letter engine, Kraken36, six PCE sectors, four quadrants and 288. It flags the arithmetic statement `C(22,2)+22=231` as wrong; the correct identities are `C(22,2)=231` and `C(22,2)+22=253`.

These are useful provenance safeguards. They do not substitute for running validation tests.

## 7. Static defects / reproducibility risks to resolve

1. **Non-portable absolute paths.** The output and source directories are tied to one environment.
2. **Undeclared dependency versions.** No version pins or module hashes are embedded for `concept_registry.py`, `data.py`, or openpyxl.
3. **Silent source-weight fallback.** If the gate workbook/sheet is missing, weights become empty without a distinct failure status.
4. **Hard-coded availability labels.** Several SourceManifest records are labelled `PRESENT` regardless of a live existence check; hash calculation can be blank for missing paths. Availability should be computed and separated from prior notes.
5. **Summary formula mismatch.** Index A5 says “number of sheets”, but B5 counts entries in `VolumeMap!A2:A20` (volume rows), not workbook sheets.
6. **Summary formula risk.** B9 uses `COUNTIF(Gates231!G2:G400,"<>")-COUNTIF(Gates231!G2:G400,"")`; this is not a reliable count of assigned mappings and includes the reserved META row range. Define the metric precisely and count only relevant gate rows.
7. **Filter range.** `style_header` sets AutoFilter only on the header row. If full-table filtering is intended, the data range must be set after rows are written or Excel tables should be used.
8. **No schema validation.** Row lengths, required fields, enum values, duplicate IDs and foreign keys are not checked before save.
9. **No actual test execution.** The `TestsAcceptance` sheet lists protocols, but results are blank or marked `TO_RUN` / `SPEC_ONLY`; the builder does not execute those tests.
10. **No graph/runtime layer.** No node/edge store, model-instance transport, authentication, permissions gateway, event bus, message queue, or live 3D layout is implemented in this file.
11. **Source manifest can overstate inspection.** Some entries describe artifacts as present in the source environment, but the script only computes a hash if a local path exists; the record should distinguish claimed inventory from verified current availability.
12. **Workbook recalculation.** Formula cells are written but no calculation engine is invoked by the script; cached formula results may not be available until opened/recalculated in a spreadsheet application.

## 8. Fit with the multi-brain / 3D node-network design

Treat this builder as a **traceability-workbook generator**, not the neural-network runtime. The shared Git repository can be the versioned contract for:
- stable `brain_id`, `instance_id`, `persona_id`, `node_id`, `relation_id`, `source_id`, `task_id`;
- versioned schemas and review states;
- extracted source records and explicit directed relations;
- reproducible workbook generation and validation reports.

A separate graph/configuration layer is required for:
- node coordinates and coordinate-frame semantics;
- typed, directed, provenance-bearing edges;
- multi-brain exchange envelopes and permissions;
- adapters to each model/memory provider;
- runtime execution, retries, audit events and error handling.

A 3D Excel layout is a **data representation** unless a runtime consumes it. Coordinates must not be treated as validated semantic relations or physical measurements. Keep coordinate assignment empty until a versioned mapping rule is approved.

## 9. Recommended next engineering sequence

1. Locate and pin the exact `concept_registry.py`, `data.py`, source XLSX files, and any generator/configuration files used by this script.
2. Make paths configurable; add a manifest with hashes and explicit availability checks.
3. Add pre-save validation: expected sheet names, row schemas, unique IDs, complete gate-pair set, edge/foreign-key checks, and declared unknowns.
4. Correct summary metrics and filter ranges; add tests that fail the build on invariant violations.
5. Separate the workbook's current 231-pair/space-group namespace from the Semantic 180 70-node namespace unless an explicit, reviewed mapping exists.
6. Define a graph schema and a versioned node-coordinate mapping table.
7. Add model adapters only after the second model's provider, endpoint, permissions and read/write contract are identified.
8. Test one end-to-end exchange using a harmless sample item; log request, response, provenance, hash, review state and errors.
9. Keep all model-generated edges as `MODEL_OUTPUT` / `UNREVIEWED` until independently checked.

## 10. External repository search

Searches were performed for the name spellings “Davor Horsmans”, “Dov Horsmans”, “Horsmans”, “Horsman”, and related GitHub repository/code terms. No clearly matching repository for the person/repository described by the user was identified in those results. This does **not** prove no such repository exists; the spelling or username may differ. Do not treat unrelated search results as the target repository.

**Required disambiguation:** exact GitHub URL, username, or a repository name fragment from the user.

## 11. Evidence status

- **SOURCE_EXTRACTED:** complete uploaded script read in lines 1–430.
- **STATIC_REVIEW_ONLY:** findings above are based on source inspection.
- **NOT_EXECUTED:** no successful run of the original builder is claimed.
- **NOT_DEPLOYED:** no live multi-model connection is demonstrated by this file.
- **PERSON_REPOSITORY_UNRESOLVED:** target repository has not been reliably identified.

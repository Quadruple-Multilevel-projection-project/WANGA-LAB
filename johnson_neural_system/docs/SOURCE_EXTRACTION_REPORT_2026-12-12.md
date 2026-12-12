# Johnson Neural System — Source Extraction Report
**Date:** 2026-12-12  
**Status:** PARTIAL LIVE EXTRACTION / SOURCE-BOUNDED GRAPH BUILD  
**Publication:** NOT PUBLISHED

## Work completed

### 1. GitHub source scan
A live metadata/branch/tree scan was completed for the 15 prioritized GitHub entries in the priority workbook:
- 15 repository records located.
- 14 recursive trees scanned and pinned to commit/tree identifiers.
- One private AI231 repository received root-contents inspection only because its default branch name is nonstandard.
- Selected README, architecture, schema, registry and source-index files were read for the repositories listed in `config/github_source_scan_2026-12-12.json`.

Important identity corrections:
- `AmbassadorOv/SEMANTIC_AXIOM.md` is a repository whose README identifies it as GitHub Platform sample code. It is quarantined from the Semantic 180 authority role.
- `Quadruple-Multilevel-projection-project/-logicl-neural-order` has a README containing only `# Nanomathematics`; it is not assumed to be the main neural-order source.
- Repositories named Qualia and WANGA-LAB under different owners have different tree hashes at the captured commits; mirror equivalence is not established.
- `tribal-archery/-logicl-neural-order` is the primary inspected source for the current Medusot, neural orchestration and Semantic 180 architecture scaffold.

### 2. Source snapshots imported from the neural-order repository
Pinned source commit: `6e286c1639b158a7b7b135f0408a0b4d823f2a2e`.

Imported without changing the source repository:
- 14 chapter registry: CH-01…CH-14 reserved; titles, boundaries and assignments remain blank.
- 175 unit registry: MED-001…MED-175 reserved; term names, chapter IDs and source locators remain blank.
- 48-term initial concept index: names and source-node paths imported as candidates. Individual node records explicitly state that primary-source word-for-word validation is pending.

The source specification states that the 175 term repositories and 14 chapter teams are target topology, not already-created repositories/teams. No mass repository creation is claimed.

### 3. Etz Chaim index import
Imported the 306-row `אינדקס מילון` sheet from `Johnson_Etz_Chaim_Lexicon_v0.1.xlsx` as a compressed JSON source index.

- Source workbook SHA-256: `7f76f9497069f523648ed714b731e7f79006150b53a49b03cbe16a8136a2e6c5`
- 306 unique source record IDs.
- Definition fields populated: 0.
- Johnson expression fields populated: 0.
- Status: `INDEX_ONLY_DEFINITIONS_NOT_EXTRACTED`.

The imported records preserve source titles, hierarchical placement, unit type/number, edition and source notes. They do not constitute extraction of the underlying Etz Chaim primary text.

### 4. Full 175-term source mapping import

A second source file in the project Library contains the complete individual table for global terms 001–175. The extracted rows preserve each term name, source gate, input port, output port, boundary and PDF page locator.

- Source PDF SHA-256: `c10a05027836d004824f8e7b171539196e1e7142a13321e34338b860ebc1ca66`
- 175 unique global IDs, all present.
- 14 gate labels and 418 candidate input/output port references.
- The four original XLSX files named in the PDF were not found in the current Library or scanned repository trees, so the mapping is extracted from the project PDF and remains pending direct workbook/primary-book verification.

Gate counts from the table are: G01=4, G02=14, G03=5, G04=13, G05=4, G06=11, G07=12, G08=16, G09=10, G10=18, G11=16, G12=9, G13=17, G14=26.

Two explicit source inconsistencies remain:
- The narrative names G07-T001…G07-T011, but table rows 052–063 contain 12 terms.
- The narrative names G14-T001…G14-T027, but table rows 150–175 contain 26 terms.

Global IDs 001–175 are retained. Gate-local IDs are derived candidates only. The `MED-001…MED-175` and `CH-01…CH-14` mappings to the logic IDs/gates are also candidate edges only; no equivalence is assumed.

### 5. Weight Blocks and Medusa Cell runtime

The same project PDF supplies 14 declarative Weight Blocks (W-BLK-01…W-BLK-14), each with a gate, trigger-term range, execution rule, weight priority, hard-block VETO and next-route declaration. All 14 configurations were imported into `config/weight_blocks_14.json`.

The graph now connects each block to its gate, 175 trigger terms, VETO rule, weight-priority rule and declared next routes. There are 25 declared route edges.

A first deterministic runtime slice exists in `engine/medusa_cell.py`:
- W-BLK-01 assembles an assertive proposition from LOGIC-001 (subject) and LOGIC-002 (predicate), emitting LOGIC-003 and LOGIC-004.
- W-BLK-02 classifies quantity/quality and reduces unspecified scope to particular; universalizing unspecified scope triggers LOCK.
- W-BLK-03 classifies verb predicates as two-term and nominal predicates as three-term when an explicit copula/time is supplied. It abstains rather than inventing a copula.
- W-BLK-04 checks explicitly supplied opposition classes and enforces XOR for contradictory pairs, with VETO for invalid truth combinations.
- W-BLK-05 applies proposition conversion limits: universal affirmative converts only to particular affirmative; particular negative is vetoed.
- W-BLK-06 eliminates the shared middle term and assembles a conclusion from minor subject and major predicate; negative/particular inheritance and figure-one VETOs are tested.
- All six blocks preserve truth status UNKNOWN; PASS is structural only.
- W-BLK-07 through W-BLK-14 return ABSTAIN pending implementation and tests.

The configuration validator checks all 14 blocks and complete coverage of global term IDs 001–175. CI tests W-BLK-01 through W-BLK-06, including PASS/LOCK/ABSTAIN behavior, no-invented-copula, XOR, conversion and middle-term boundaries.

### 6. Integrated graph and Wiki projection
The deterministic graph builder composes:
- 15 GitHub repository nodes and exact file-presence evidence;
- 306 Etz Chaim source-index records;
- 48 Medusot term candidates;
- 14 chapter placeholders and 175 MED unit placeholders;
- 175 individual LOGIC term nodes and 14 gate nodes;
- 14 Weight Block nodes, 14 VETO nodes, 14 weight-priority nodes and the system output gate;
- 418 candidate input/output port-reference edges;
- 175 candidate MED-to-LOGIC crosswalk edges;
- 14 candidate chapter-to-gate crosswalk edges;
- 13 proposed repository-to-component integration edges;
- 175 block-to-term membership edges and 25 next-route edges.

CI-validated deterministic graph size from run 48909357399:
- **819 nodes**
- **1,604 edges**
- **984 source-structural edges**
- **620 candidate edges**, including port references, provisional crosswalks and repository integration candidates.

The Wiki generator projects:
- 20 architecture/source catalog articles;
- 306 Etz Chaim index pages;
- 15 repository pages;
- 48 candidate term pages;
- 14 chapter placeholder pages;
- 175 unit placeholder pages;
- 14 gate pages;
- 175 individual logic-term pages;
- 14 Weight Block pages;
- 1 Medusa Cell engine page.

CI-validated total: **782 Wiki pages**. CI passed **25 unit tests**, source-index validation, 175-term mapping validation, 14-block configuration validation, graph build, Wiki build, artifact upload and JSON validation.

These are source-index, registry and configuration pages, not 782 verified semantic definitions. All unimplemented runtime paths remain ABSTAIN.

## Relation and coordinate discipline

- Exact file containment and index membership are structural facts.
- Repository-to-component relations are candidates, marked INTERPRETATION / ABSTAIN.
- No geometric coordinates are assigned to source records without an approved mapping.
- No 14×175 semantic relation matrix is generated; the graph records block membership separately from candidate port/crosswalk relations.
- No Johnson syntax, expression, or full processor semantics are invented. Only the W-BLK-01 through W-BLK-03 structural slices are executable.
- The source graph is not a trained neural network and does not imply end-to-end runtime integration.

## Next extraction work

1. Obtain primary source text for each Etz Chaim unit and extract literal definitions with exact edition/page/section locators.
2. Obtain the four named original XLSX workbooks and reconcile the G07/G14 local-ID count conflicts.\n3. Approve or reject the provisional MED-001…175 ↔ LOGIC-001…175 and CH-01…14 ↔ G01…G14 crosswalks.\n4. Retrieve authoritative source data for Weight Blocks, Gate-13 and Relations/Unifying Hub.
5. Validate the 48 candidate nodes against Moreh Nevukhim primary text before promoting any semantic text or relation.
6. Inspect the remaining files of the 15 repositories, prioritizing ARTIFICAL-LOGICAL-ORDERS, WANGA-LAB.-01, AI231.meta.io and ARK.
7. Resolve private repository identity/branch anomalies and Wix URLs before claiming full coverage.
8. Add point coordinates only after frame-specific mapping rules are source-approved.

## Authorization boundary

This work is on the draft integration branch. No source repository was changed, no Wix page was published, no PR was merged, and no FEK/REL source was mutated.

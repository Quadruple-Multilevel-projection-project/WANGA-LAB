# PCE workbook inventory — source assets

Two uploaded workbooks were inspected at the workbook/sheet-metadata level:

- `PCE_FULL_ARRAY_MASTER.xlsx`: 70 worksheets.
- `PCE_CORE_FULL_CONSOLIDATED_MASTER.xlsx`: 60 worksheets.

The 60-sheet workbook shares the first 60 sheet names with the 70-sheet workbook. The full-array workbook has 10 additional sheets (the `31_*` engineering/activation layer). They must remain separate versions; do not treat the 60-sheet file as a complete replacement for the 70-sheet file.

## Shared 60-sheet scope

The workbooks contain source and network registers for Ibn Ezra Torah loci, Masoret links, five astrology books, six Sefer Yetzirah versions, drift-to-PCE maps, Tanakh-to-astronomy links, adjacency matrices, navigation paths, Wikisource catalog, tag patterns, cross-network edges, Tagin nodes, a 231-gate matrix, 3D constellation field, processor architecture, Ptolemy parameter map, Masoret datasets, Etz Chaim hierarchy, Mikdash catalog, Tagin links and File1/File2/File3 identity/topology/command tables.

## Additional 10 sheets in PCE_FULL_ARRAY_MASTER.xlsx

1. `31_00_CONFIG_INDEX`
2. `31_01_Tripartite_Agents`
3. `31_02_Six_Wheels`
4. `31_03_48_Ptolemy_Const`
5. `31_04_231_Gates_Placement`
6. `31_05_1028_Star_Slots`
7. `31_06_3D_Tesseract_Coords`
8. `31_07_Nested_Capsule_Spec`
9. `31_08_Drift_Correction_Log`
10. `31_09_Engineer_Activation`

These ten sheets are a newly surfaced integration/engineering layer and must be mapped to the module registry before any import or code generation.

## Source limitations recorded in workbook

The workbook's own master index states that the uploaded Sefaria PDF was a login-wall page and no Ibn Ezra commentary text could be extracted from it; Torah loci are structural placeholders where marked. Therefore, workbook rows are not automatically primary-source quotations or verified claims.

## Next audit

- Compare all 70 vs 60 sheet contents, not only sheet names.
- Preserve formulas, merged cells, comments, hidden rows/columns and original ordering.
- Record source row IDs and sheet coordinates for each imported claim.
- Identify placeholders and seeded rows.
- Hash both original workbooks and store them as immutable source artifacts.


## Cell-level extraction of the 31_* layer

The ten additional sheets have now been inspected at cell-content level and summarized in [PCE_31_LAYER_AUDIT.md](PCE_31_LAYER_AUDIT.md). The extraction records 620 agent rows, six wheel assignments, 48 constellation groups, 231 gate-placement rows, 1028 star-slot rules, 3D/4D coordinate proposals, nested capsule levels N=0..3, a drift correction log and a ten-step activation checklist. It does not claim runtime activation.

### Open data constraints

- Sheet 31_05 says full stellar coordinates are pending and must come from the cited external catalog; sample coordinates are not production.
- Sheet 31_04 has 231 unique pair strings but only 11 first-letter groups × 21 second-letter choices, including reversed pairs. This is not established as the classical unordered 231-pair set; see [231 gate enumeration audit](../verification/231_gate_enumeration_audit.md).
- The 3D/4D and nested capsule sheets are proposals/specifications and require dimensional, geometric and uniqueness validation.

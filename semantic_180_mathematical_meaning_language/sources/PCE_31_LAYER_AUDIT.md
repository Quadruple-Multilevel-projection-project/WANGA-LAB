# PCE full-array workbook — 31_* layer extraction

**Source:** PCE_FULL_ARRAY_MASTER.xlsx, sheets 31_00–31_09. The consolidated workbook has 60 sheets; the full-array workbook has 70. These ten sheets are an additive layer, not a replacement for the shared 60.

| Sheet | Extracted content | Status / limitation |
|---|---|---|
| 31_00_CONFIG_INDEX | 620 agents × 3 layers; six wheels; 48 constellations; 231 gate placements; 1028 star slots; 3D/4D coordinates; nested capsules; drift log; activation | Workbook navigation and declared statuses |
| 31_01_Tripartite_Agents | 620 agent rows with Identity, Topology, Command status, wheel, sector, gate and config key | Rows say configured; P*0 field populated for only 10 of 620 agents (610 blank); verify the sparse-link rule |
| 31_02_Six_Wheels | East, South, West, North, Zenith, Nadir plus center axis P*0 | Source says mapped; historical/cosmological correspondence requires evidence |
| 31_03_48_Ptolemy_Const | 21 northern + 12 zodiac + 15 southern constellations; ~1028 star entries; Argo Navis retained as one | Full coordinates explicitly require external CDS/Toomer table |
| 31_04_231_Gates_Placement | 231 gate records linked to wheel, constellation group, engine, prune rule and agent | Pair enumeration anomaly documented separately; do not identify automatically with C(22,2) |
| 31_05_1028_Star_Slots | Hash-based assignment rule for 1028 slots to 620 agents and 3 layers | Rules only; coordinates pending; sample coordinates are not production |
| 31_06_3D_Tesseract_Coords | X,Y,Z spatial coordinates; W nesting depth; placement formula for agents | Derived from images; requires geometry and uniqueness validation |
| 31_07_Nested_Capsule_Spec | Outer address [X,Y,Z,T,N], six-dimensional drift vector, levels N=0..3 | Specification only; full constitution and several symbols unresolved |
| 31_08_Drift_Correction_Log | Corrections for invented coordinates, unsupported bridges, status and count confusion | Log claims correction; audit independently |
| 31_09_Engineer_Activation | Ten steps: load registries, configure agents, inject coordinates, map gates, place agents, prune, verify P*0, hash, E0 guard, commit | Checklist; no evidence that activation completed |

## Cross-sheet relations
- 31_01 agents link to wheel, sector, gate, P*0 and config key.
- 31_02 wheels map to variant names and agent ranges.
- 31_03 constellations map to Q-sectors, wheels and agent pools.
- 31_04 gates map to wheel, constellation group, engine and agent.
- 31_05 slots map through hash rule to agent and layer.
- 31_06 provides a coordinate proposal for wheels and agents.
- 31_07 proposes nested state/capsule levels.
- 31_08 records prior drift corrections.
- 31_09 defines an activation gate, not proof of runtime readiness.

## Critical audit
Sheet 31_04 has 231 unique pair strings. The first character is only one of 11 letters א–כ, with 21 second-letter choices for each first character; the list includes both אב and בא. Therefore 231 rows = 11 × 21 in the observed table. This is not the usual one-time enumeration of unordered pairs from 22 letters, even though 22 choose 2 also equals 231. Do not equate the counts. Reconcile against the exact Sefer Yetzirah witness and its pair-order convention.

Sheet 31_05 explicitly states that full 1028 coordinates require an external catalog and are pending. The sample in other sheets must remain marked SAMPLE, not production.

## Exact cross-sheet count conflict

- 31_01 has 620 unique agent IDs. Wheel counts are W1=104, W2=104, W3=103, W4=103, W5=103, W6=103.
- 31_02 instead declares contiguous ranges W1–W5=103 each and W6=105 (001–103, 104–206, 207–309, 310–412, 413–515, 516–620).
- These assignments disagree. The 31_01 pattern is round-robin; the 31_02 ranges are contiguous. The workbook does not explain which is canonical.
- P0_Link contains P*0 for 10 agents; 610 are blank. Gate_Primary has 231 distinct values. Sector counts are 207 Northern, 207 Zodiac, 206 Southern.

## Required next checks
1. Confirm all 620 agent IDs and each layer status without counting header rows.
2. Verify wheel ranges, gate references and sector references.
3. Count and explain P*0 links and all missing fields.
4. Verify all 48 constellation records and source data.
5. Obtain the complete 1028 coordinate dataset.
6. Check 4D coordinate uniqueness and dimensions.
7. Verify 5D/6D capsule semantics and formulas.
8. Re-run the 10-step activation checklist; do not mark SAFE/ALLOW until evidence exists.

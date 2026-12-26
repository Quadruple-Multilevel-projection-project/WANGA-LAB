# Verification audit — PCE 231 gate enumeration

## Observed workbook facts
In PCE_FULL_ARRAY_MASTER.xlsx / 31_04_231_Gates_Placement:
- 231 records and 231 unique pair strings.
- First-character groups are exactly 11 letters: א, ב, ג, ד, ה, ו, ז, ח, ט, י, כ.
- Each first-character group has 21 second-letter choices.
- Both orientations occur: אב and בא; likewise other reversals.
- Therefore the observed construction is 11 × 21 = 231 records.

## Why this matters
The classical unordered-pair count for 22 distinct letters is C(22,2)=231, but numerical equality does not prove that this workbook's enumeration is the same set. A standard unordered enumeration would list each pair once; the observed workbook contains reversed pair strings and only 11 initial-letter groups.

## Required resolution
- Recover the exact source witness and its definition of the 231 gates.
- Specify the letter alphabet and treatment of final forms.
- Define whether the table is ordered, unordered, directed, orientation-quotiented, or another construction.
- State the generating algorithm and expected row set.
- Compare source-derived set with workbook set; report missing, extra and duplicate-equivalence pairs.
- Update the M2 and PCE registries only after this comparison.

## Status
EXTRACTED workbook fact; interpretation unresolved; classical equivalence UNKNOWN. No correction to the workbook has been made.

# Retina R0–R8 — Processing Pipeline

**Page ID:** `nw-retina-r0-r8-v1`  
**Version:** 1.0.0  
**Status:** SOURCE-GROUNDED PIPELINE DESCRIPTION; FULL NORMATIVE RULES PENDING

## Purpose

The Recall Magma X architecture defines a nine-stage processing sequence called R0–R8. This page preserves the stage names and the contracts stated in that architecture. It does not claim that every stage has an executable implementation.

## Stage register

| Stage | Name | Contract recorded in the source |
|---|---|---|
| R0 | Input Register | Preserve original input, source, time, modality and integrity. |
| R1 | Segmentation | Divide material into bounded units without completing or inventing meaning. |
| R2 | Receptor Addressing | Assign only to candidates from an approved 175-receptor catalog. |
| R3 | Typed Distinction | Identify subject, predicate, object, definition, condition, claim, inference and related logical roles. |
| R4 | Scope & Boundary | Record domain, boundary, exclusions, time and validity. |
| R5 | REL Assignment | Assign explicit, directed and documented relations. |
| R6 | Field Views | Build views and groupings according to ordering and boundary rules. |
| R7 | Conflict & Unknown | Map contradictions, gaps and unknowns. |
| R8 | Drift Review | Inspect terminology changes, expansion, narrowing, assumptions and format drift. |

**Source:** Recall card [2. שש מישורי האחריות](https://app.recall.it/item/686dc2c9-a650-4e0b-b18e-b433e5800d61), content section “One Eye — the retina and filters”.

## Data passed between stages

Each stage should preserve, rather than overwrite:

- original source identity and locator;
- source-unit identity;
- extracted content;
- distinctions and boundaries;
- relation candidates and their review states;
- contradiction and unknown records;
- version and iteration trace.

A downstream stage may add structured information, but it must not erase the upstream source or silently upgrade epistemic status.

## Aperture

The source defines **Aperture** as a focus/resolution parameter for filters, with broad, medium and fine settings. It affects processing width and depth; it does not change the identity or meaning of terms.

The numerical range 0.0–1.0 appears in a separate explanatory section of the Recall card. Until the controlling specification is reconciled, this page records the qualitative modes as the stable description and the numerical range as a parameter detail requiring confirmation.

## Required outputs

A completed pipeline pass should produce:

1. an input/source envelope;
2. segmented source units;
3. receptor-address candidates, with catalog version;
4. typed distinctions;
5. scope and boundary records;
6. REL assignments or proposed relations;
7. field views;
8. conflict and UNKNOWN records;
9. a drift review and traceable decision envelope.

## Acceptance conditions

- No source unit is discarded during segmentation.
- No missing receptor definition is invented.
- No relation is emitted without a relation type and provenance or an explicit proposed status.
- UNKNOWN remains distinct from FALSE.
- A similarity score is not treated as entailment.
- A pipeline pass is not itself proof that the resulting interpretation is true.
- Changes to stage rules are versioned and regression-tested.

## Implementation status

The Recall card describes the architecture and contracts. It does not prove that a complete R0–R8 runtime is deployed. Each stage must be marked separately as `SPECIFIED`, `IMPLEMENTED`, `TESTED` or `VERIFIED` only when the corresponding artifact exists.

## Related pages

- [Source and record boundaries](01-semantic180-source-and-record-boundaries-v1.md)
- [Receptor and gate boundaries](03-receptors-gates-and-johnson-graph-v1.md)
- [Bat Ayin and Bat Kol](04-bat-ayin-bat-kol-contract-v1.md)

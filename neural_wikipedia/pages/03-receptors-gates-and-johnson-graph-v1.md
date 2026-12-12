# Receptors, Gates and the Johnson Graph

**Page ID:** `nw-receptors-gates-johnson-boundaries-v1`  
**Version:** 1.0.0  
**Status:** BLOCKER REGISTER / CATALOG DEFINITIONS INCOMPLETE

## Purpose

This page records the boundary between the project's receptor catalog, gate descriptions and Johnson graph. It is designed to prevent unsupported expansion of the graph.

## Current source-backed distinctions

The Recall architecture card describes a retinal network of **175 logical receptors** and refers to **14 gates** as a filtering mechanism. It also explicitly records that:

- the complete canonical 175-receptor catalog is a blocking dependency;
- the names and definitions of the 14 medusot are not fully identified in the accessible source set;
- the relationship between 14 medusot and 14 gates remains open;
- records cannot become canonical merely because they appear in an example or diagram.

**Source:** [Recall — 2. שש מישורי האחריות](https://app.recall.it/item/686dc2c9-a650-4e0b-b18e-b433e5800d61), sections “Receptors 175 and 14 medusot” and “Canonical blockers”.

## Do not conflate these registries

| Registry | Meaning | Current status |
|---|---|---|
| 175 logical receptors | A source-defined logical receptor catalog | Catalog identities and full definitions not available here; canonicalization blocked |
| 175 indexed terms | A separate term inventory referenced in project work | Must not be assumed identical to 175 receptors |
| 14 gates | A filtering/gating structure described in the architecture | Full definitions and mapping need source verification |
| 14 medusot | A separate project term set | Identity and relation to gates unresolved |
| Johnson graph nodes | Typed representational units in the Johnson research scaffold | Initial scaffold; not the receptor catalog itself |

## Gate XIII

The Recall notes identify Gate XIII as a critical guard against “sharing of the name” — including equivocation, ambiguity or the use of one name across distinct objects.

The exact canonical wording, full rule, source passage and formal acceptance tests are not included in the available Recall card. Therefore:

- the guard function may be documented as an architecture note;
- the full Gate XIII definition remains `SOURCE_EXTRACTION_REQUIRED`;
- no complete 14-gate taxonomy is inferred from this single description.

## Graph-edge policy

The Johnson Neural Graph scaffold distinguishes:

- solid edges backed by an exact source statement, repository path and locator;
- dashed edges for catalog associations or proposed sequences;
- separate Representation, Reduction and Execution maps;
- research targets that remain isolated until source passages are extracted.

A dashed association must not be promoted to a semantic entailment or ontology assertion.

## Hard blocker: no automatic 14 × 175 mapping

Do not generate 2,450 or 4,900 mappings merely from the two catalog counts. A relation may be added only when:

1. both endpoint records have stable identities;
2. the relation type is explicit;
3. the source or declared project convention is recorded;
4. scope and limitations are stated;
5. review status is visible.

If the relation is only a candidate, label it `PROPOSED_RELATION`.

## Canonicalization entry requirements

A receptor or gate record can be marked `canonical=true` only when it has:

- stable ID;
- exact canonical name;
- original definition;
- primary source ID;
- page/section/line locator;
- scope and exclusions;
- tradition or domain boundary;
- version and reviewer status.

Until then use `UNKNOWN`, `PENDING_SOURCE_EXTRACTION` or `PROPOSED`, as appropriate.

## Related pages

- [R0–R8 processing pipeline](02-retina-r0-r8-pipeline-v1.md)
- [Source and record boundaries](01-semantic180-source-and-record-boundaries-v1.md)
- [Johnson Neural Graph scaffold](../graphs/JOHNSON_NEURAL_GRAPH_V0_1.md)
- [Johnson abstract-point catalog V2](../../research/JOHNSON_ABSTRACT_POINTS_CATALOG_V2_SOURCE_EXTRACTION.md)

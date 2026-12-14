# Semantic 180 — Mathematical Meaning Language (M)

**Status:** additive research module / architecture baseline v1.0.0  
**Parent repository:** [WANGA-LAB](https://github.com/Quadruple-Multilevel-projection-project/WANGA-LAB)  
**Branch:** `feature/s180-mathematical-meaning-language-v1`  
**Purpose:** establish the M-domain workspace for source-grounded mathematical meaning, while preserving the existing Logic Wiki, Johnson Neural Wiki, PCE workbooks, and WANGA-LAB architecture as distinct linked sources.

> This directory is a project module inside WANGA-LAB, not a newly created standalone GitHub repository. The connected GitHub integration does not expose repository creation. The four-repository plan remains intact: L (shared logical-mathematical layer), Q (quantum language), S (string language), M (mathematical meaning language). This directory stages M and links to L/WANGA-LAB; it does not claim the four repositories have been created.

## Governing rule

Source → boundary → extraction → typed relations → formalization → semantic interpretation → validation.  
A graph, equation, diagram, model, or implementation is a representation; none may overwrite the source or silently add a relation.

## Architecture

- `architecture/MASTER_ARCHITECTURE.md` — layer definitions and contracts.
- `architecture/MASTER_INDEX_V0_2.md` — inclusive cross-project index.
- `architecture/RECURSIVE_METHOD_INTEGRATION_INDEX_V0_2.md` — recursive three-method and submethod index.
- `REPO_INDEX.tsv` — modules and their edges.
- `data/module_registry.json` — machine-readable module registry.
- `data/lexicon_60_registry.json` — 60 lexical identities with provisional status.
- `formalism/FORMALISM_REGISTER.md` — candidate mathematics, domains, assumptions and proof obligations.
- `diagrams/` — Mermaid diagrams; navigation only, not proof.
- `schemas/` — node, edge, claim and envelope contracts.
- `governance/` — provenance, status, no-overwrite and proof-obligation policies.
- `sources/PCE_WORKBOOK_INVENTORY.md` — inventory of the two uploaded PCE workbooks.
- `sources/NEW_PDF_EXTRACTION_AUDIT.md` — provenance audit of the new mathematical-logic PDF.
- `sources/NEW_PDF_CORE_MATHEMATICAL_DICTIONARY.md` — extracted proposed nodes, edges, formulas and open formalisms.
- `diagrams/three_methods_recursive_integration.md` — method/channel/resolution and category diagrams.
- `sources/PCE_31_LAYER_AUDIT.md` — extraction of the ten additional 31_* sheets.
- `verification/231_gate_enumeration_audit.md` — open combinatorial reconciliation for the 231 gate list.
- `methods/method_3/chapter10_five_universals_ten_categories.md` — five predicables vs ten categories.
- `methods/method_3/chapters11_13_distinctions.md` — further logical distinctions.
- `methods/method_3/chapters01_14_term_inventory.md` — complete 14-chapter / 175-term inventory and Chapter XIV's four mathematical branches.
- `tests/TEST_PLAN.md` — validation plan and currently unverified tests.

## Connection to canonical WANGA-LAB materials

- [Logic Wiki](../logic_wiki/README.md)
- [Three Mathematical Languages index](../logic_wiki/SEMANTIC_180_THREE_MATHEMATICAL_LANGUAGES_INDEX_V0_1.md)
- [Johnson Neural Wikipedia index](../johnson_axiom_wiki/NEURAL_WIKIPEDIA_INDEX.md)
- [Master Extraction & Graph Atlas](../johnson_axiom_wiki/SEMANTIC_180_MASTER_EXTRACTIONS_AND_GRAPHS_ATLAS.md)
- [WANGA-LAB master architecture](../docs/SEMANTIC_180_WANGA_LAB_MASTER_ARCHITECTURE_V1.md)

## Domain separation

M owns source extraction and mathematical-meaning models derived from Ibn Ezra / Sefer Yetzirah / related corpus work. It does not own Q's quantum definitions or S's string-theory definitions. L supplies shared typed logic, relation contracts and validation crosswalks. Any cross-domain mapping must preserve the source-local object and carry an explicit mapping record.

## Epistemic status

All 60 lexicon records are currently registered as `PROVISIONAL_FROM_USER_SUPPLIED_V4`. This is not a claim that all 60 are source-verified axioms. Proposed equations and cross-domain correspondences remain hypotheses until their domains, maps, assumptions, proofs and counterexamples are recorded.

## Current engineering boundary

This branch contains an architecture and registry baseline. It does not yet implement the full PCE processor, 231-gate semantic engine, TANTA projection engine, four functors, or automated historical source verification.

## New architecture distinction

The historical method families M1/M2/M3 are indexed separately from the compilation's operation channels Calc/Geom/Sem and from its four resolution levels. The five mathematical primitives proposed in the compilation are also distinct from Rambam's five predicables.

## Five-repository topology

- [Five-repository topology and index contracts](architecture/FIVE_REPOSITORY_TOPOLOGY_V0_1.md)
- [Five-repository topology diagram](diagrams/five_repository_topology.md)

The proposed five-repository model is S180-MASTER plus L/Q/S/M. M contains the three historical methods M1/M2/M3. Q/S/M are the three mathematical-language domains; M1/M2/M3 are not those domains. Standalone repository creation remains pending; this branch stages the topology only.

## M1/M2/M3 method-interaction graph

See [typed method-interaction graph](diagrams/method_interaction_graph.md). The graph records candidate pairwise and multi-method integration families as PROPOSAL edges, with source-local meanings preserved and domain/codomain, invariants, losses, inverse status and evidence required before promotion.

## Multidimensional TANTA atlas

See [multidimensional atlas specification](diagrams/multidimensional_atlas_spec.md). This is an additive coordinate-atlas layer, not a replacement for the graph indexes. Charts and transitions remain PROPOSAL; the 21×11 / 231 equivalence remains UNKNOWN, and the ten source images require exact asset-level read-back before source verification.

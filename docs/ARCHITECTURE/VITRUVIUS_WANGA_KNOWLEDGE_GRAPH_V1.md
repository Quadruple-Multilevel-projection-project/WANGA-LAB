# Vitruvius × WANGA × Johnson — Initial Architecture Graph

**Status:** INITIAL CANDIDATE GRAPH — NOT AN ENTAILMENT GRAPH  
**Branch:** `codex/vitruvius-knowledge-graph-v1`  
**Graph data:** [VITRUVIUS_WANGA_KNOWLEDGE_GRAPH_V1.json](./VITRUVIUS_WANGA_KNOWLEDGE_GRAPH_V1.json)

## Goal

Connect the existing Vitruvius meta-architecture, WANGA lineage, Semantic180 epistemic data model, Logic Wiki/fractal taxonomy, Johnson abstract-point and thinking-language research, and Neural Second Brain into one provenance-preserving architecture graph.

This is a first integration index, not a claim that every repository, runtime, or source corpus has been connected or validated.

## Architecture

```mermaid
flowchart TD
  SRC[Primary sources + research evidence] --> CAT[Source-linked knowledge records]
  CAT --> LIN[Architecture families + WANGA lineage]
  LIN --> POL[WANGA Politeia: whole-system context]
  POL --> VIT[Vitruvius: architecture orchestration]
  SEM[Semantic180: typed points + epistemic status] --> TG[Typed Thinking Language graph / AST]
  NB[Neural Second Brain: four maps] --> TG
  JW[Logic Wiki: 81 articles / 39 source records] --> FR[Fractal taxonomy: candidate relations]
  JL[Johnson abstract-point research] --> TG
  FR --> VIT
  TG --> GATE[Evidence / readiness gate]
  GATE --> VIT
  VIT --> SEL[Documented candidate selection]
  SEL --> LOGIC[Rational Logic layer]
  GATE --> LIN
```

Dashed or proposed integration edges in the machine-readable graph must not be read as proof of live runtime calls.

## Vitruvius as architectural building blocks

The current Vitruvius specification lists candidate modern labels for extracting reusable structures:

- units
- relations
- order
- arrangement
- module
- proportion
- symmetry
- composition
- compositions of compositions

These are **candidate extraction labels**, not yet a verified taxonomy quoted from Vitruvius's *De architectura*. Before accepting each as source-derived, record the edition, book, chapter, exact span, translation/editorial status, interpretation, and a counterexample or boundary test where relevant.

The filter is deliberately conservative:

1. **Primary-source statement** — exact source passage and edition recorded.
2. **Scholarly interpretation** — attributed to a named secondary source.
3. **WANGA architectural interpretation** — clearly marked as a project synthesis.
4. **Johnson-language mapping** — candidate mapping with typed relation and tests.
5. **Verified implementation** — only after executable tests and independent review.

No analogy or lexical similarity automatically becomes an entailment edge.

## Core boundaries

- **Vitruvius** preserves the whole architectural context and provides a documented selection boundary; it is not the rational-logic engine or a truth oracle.
- **Johnson / Thinking Language** supplies candidate formal representations and operations; each construct needs types, input/output contracts, invariants, provenance and tests.
- **Semantic180** supplies the epistemic discipline: source, interpretation, hypothesis, supported/contradicted/unknown, alternatives and decision gates.
- **Logic Wiki** remains a catalogue; its editorial links and fractal taxonomy are not logical entailment by default.
- **Neural Second Brain** keeps its four knowledge maps distinct. Their integration into a shared graph is proposed, not proof that all four are implemented.
- **Readiness gate** controls promotion; a declared agent role is not evidence of execution.

## Repository evidence inspected

The graph records exact source paths and blob SHAs for:
- `docs/RESEARCH/VITRUVIUS_DEEP_RESEARCH.md`
- `docs/ARCHITECTURE/VITRUVIUS_ORCHESTRATOR_ARCHITECTURE.md`
- `docs/ARCHITECTURE/VITRUVIUS_ORCHESTRATOR_LINK_MAP.md`
- `logic_wiki/data/articles.json` — 81 articles and 39 source records at the inspected snapshot
- `logic_wiki/data/fractal_taxonomy.json` — explicitly `CANDIDATE_MAP_NOT_ENTAILMENT_GRAPH`
- `research/JOHNSON_ABSTRACT_POINTS_CATALOG_V2_SOURCE_EXTRACTION.md`
- `site/SEMANTIC180_AGI_WIX_SITE_PACKAGE_V1.md`
- `docs/THINKING_LANGUAGE_KRAKEN_INTEGRATION_2026-11-25.md`
- `logic_wiki/data/readiness_gate.json`
- `logic_wiki/data/agent_registry.json`
- `vitruvius/VITRUVIUS_INDEX_SCHEMA_V1.json`

## Immediate next build steps

1. Enumerate all repositories accessible to the GitHub connection and record which were actually inspected. This run returned one accessible repository, `Quadruple-Multilevel-projection-project/WANGA-LAB`; additional repositories cannot be assumed connected.
2. Extract the Vitruvius primary corpus by edition/book/chapter and attach exact passage references.
3. Parse every Logic Wiki article and source record into stable graph nodes; preserve the original catalogue and hashes.
4. Parse Johnson catalog entries into typed point candidates, retaining their original source file and epistemic status.
5. Add explicit relation contracts and negative examples for analogy, similarity, containment, composition, compatibility and entailment.
6. Validate dangling references, duplicate IDs, unsupported edges, contradictions and source coverage.
7. Only then generate a candidate architecture diagram and prepare a pull request for review.

## Open issues

- Full *De architectura* source audit: open.
- Vitruvius-to-Johnson mapping: candidate only.
- Full cross-repository coverage: not established.
- Runtime integration and agent execution: not established by the inspected specifications.

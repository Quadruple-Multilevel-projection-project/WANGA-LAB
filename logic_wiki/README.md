# WANGA Logic Wiki

An original, source-linked research encyclopedia for logical primitives, relations, operators, rules, recursive compositions, proofs, counterexamples and model versions. It is not an official Wikipedia project.

## Rules
- Stable article IDs and version control.
- Each factual claim links to a source or is explicitly labelled as proposal/hypothesis.
- Source, claim, interpretation, hypothesis and implementation status are different fields.
- A fractal map is a composition candidate, not automatic proof of correctness.
- Navigation should connect source → claim → primitive → relation → composition rule → test/report.
- Edit data/articles.json, not generated HTML/Markdown.
- Conversation contributions must come from accessible excerpts or user-provided exports under research/inbox/conversations.

## Structural pattern discovery (2026-12-11)
- [Structural Understanding Recursion V1](../research/STRUCTURAL_UNDERSTANDING_RECURSION_V1.md) — multi-resolution structure analysis, compression/loss accounting, relation preservation, cross-source composition and counterexample review. Proposal only; primary-source verification and executable tests remain required.
- [Process diagram](../diagrams/STRUCTURAL_UNDERSTANDING_RECURSION_V1.mmd).

## Current source-audit supplements
- [Etz Chaim AI Rectifier Source Audit — Correction V1](../research/ETZ_CHAIM_RECTIFIER_SOURCE_AUDIT_V1.md)
- [Supplemental rectifier catalog overlay](data/rectifier_audit_overlay.json) — additive records for Rectifier #4, #13 and the three-trace mapping. **Not yet merged into canonical articles.json.**
- Primary external source: [Etz Chaim AI memory/ARCHITECTURE.md](https://github.com/yohanpoul/etz-chaim-ai/blob/main/memory/ARCHITECTURE.md)

## Build locally

    python scripts/build_logic_wiki.py --root . --out logic_wiki/generated

The weekly workflow validates records and opens/updates a PR with generated wiki pages and a readiness report. It never auto-merges.

The first-model gate is intentionally not met by the seed glossary alone.


## Vitruvius × Kabbalah graph integration (2026-12-11)
- [Research specification](../research/VITRUVIUS_KABBALAH_GRAPH_INTEGRATION_V1.md)
- [Graph dataset](../vitruvius/semantic_graph/VITRUVIUS_SEMANTIC_GRAPH_V1.json)
- [Graph schema](../vitruvius/semantic_graph/VITRUVIUS_SEMANTIC_GRAPH_SCHEMA_V1.json)
- [Graph process diagram](../diagrams/VITRUVIUS_KABBALAH_GRAPH_INTEGRATION_V1.mmd)

Candidate map only. External repository code is not primary-source authority. Ramchal, Rashash and the tenth-gate template remain unresolved pending exact sources.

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

## Current source-audit supplements
- [Etz Chaim AI Rectifier Source Audit — Correction V1](../research/ETZ_CHAIM_RECTIFIER_SOURCE_AUDIT_V1.md)
- [Supplemental rectifier catalog overlay](data/rectifier_audit_overlay.json) — additive records for Rectifier #4, #13 and the three-trace mapping. **Not yet merged into canonical articles.json.**
- Primary external source: [Etz Chaim AI memory/ARCHITECTURE.md](https://github.com/yohanpoul/etz-chaim-ai/blob/main/memory/ARCHITECTURE.md)

## Build locally

    python scripts/build_logic_wiki.py --root . --out logic_wiki/generated

The weekly workflow validates records and opens/updates a PR with generated wiki pages and a readiness report. It never auto-merges.

The first-model gate is intentionally not met by the seed glossary alone.

## Johnson Axiom Neural Wiki

A separate Johnson research encyclopedia is being developed alongside this Logic Wiki:
- [Johnson Axiom Neural Wiki V1](../johnson_axiom_wiki/README.md) — source immersion, system mastery, axiom reconstruction, editorial/source genealogy, backward evidence reconstruction, bottleneck records, and next-cycle configuration proposals.
- [Initial article catalog](../johnson_axiom_wiki/data/articles.json)
- [Candidate typed relations](../johnson_axiom_wiki/data/relations.json)

This is a distinct research layer, not a replacement for the Logic Wiki. Its initial records are provisional; source claims about *Etz Chaim*, *Otzrot Chaim*, Rabbi Yaakov Tzemach, Rabbi Meir Poppers, and other editorial layers require edition-level verification. No source concepts are assigned numerical values or weights in V1.


## Semantic 180 — Three Mathematical Languages

- [Three Mathematical Languages & Logical-Mathematical Index v0.1](SEMANTIC_180_THREE_MATHEMATICAL_LANGUAGES_INDEX_V0_1.md) — navigation and lesson index for Q (quantum), S (strings), M (mathematical meaning) and L (shared logical-mathematical layer). Includes a proposed Book of Logic crosswalk, source register, four-repository topology and open verification gates.
- Second Brain companion record: document **1142**, child of document **1138**. This record preserves the broader four-repository plan and lesson sequence.

This is an additive research index. Q, S and M remain separate domains; the crosswalk is an analogy and design proposal, not proof of physical unification or historical identity.


## Semantic 180 — Mathematical Meaning Language (M domain)

- [M-domain architecture and repository index](../semantic_180_mathematical_meaning_language/README.md) — additive v1 baseline: 60-value registry, module map, mathematical formalism register, source/provenance contracts, PCE workbook inventory and Mermaid architecture maps.
- [M-domain master architecture](../semantic_180_mathematical_meaning_language/architecture/MASTER_ARCHITECTURE.md)
- [M-domain formalism register](../semantic_180_mathematical_meaning_language/formalism/FORMALISM_REGISTER.md)

This is a staged subproject within WANGA-LAB, not a newly created standalone repository. It does not replace the Q/S/M/L four-repository plan or the existing Neural Wikipedia / Logic Wiki.

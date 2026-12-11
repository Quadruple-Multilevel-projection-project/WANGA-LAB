# Semantic 180 — Epistemic Extraction Baseline V1

**Status:** SOURCE-BOUNDED PROJECT BASELINE · NOT AN AGI CLAIM · NOT A PRODUCTION RELEASE  
**Date:** 2026-12-11  
**Branch:** `feature/semantic180-epistemic-extraction-v1`

## 1. Source-first scope

This extraction consolidates the artifacts available in the current project session: the Anti-Drift workbook, the Epistemic Layer / Bat Ayin slide deck, the Etz Chaim hierarchy workbook, three PDF captures, the Magma X Vertical Slice 0.1 package, two Recall cards, the supplied Wix URLs, and the WANGA-LAB repository records.

The artifacts are not all primary sources. The XLSX files are project compilations; the PPTX is an architecture proposal; the PDFs include AI-assisted extraction/conversation captures; the ZIP is a software skeleton. Primary textual claims must still be checked against the relevant editions of *מילות ההיגיון*, *עץ חיים* and *מורה נבוכים*.

## 2. Extracted architecture

The proposed epistemic point is a typed record that preserves:
- an exact source locator and source hash;
- the original wording and the source-defined term or proposition;
- the scope and boundary of that unit;
- a project representation address (degree, local/global place, level);
- length, width and time fields, with UNKNOWN allowed;
- typed, directed relations with provenance;
- epistemic state and operational state as separate fields.

A graph edge is not automatically a semantic or ontological relation. It must declare type, direction, purpose, scope, source/convention and limitations.

## 3. Nine cells and aggregate node

The slide deck proposes a 3×3 matrix:
- layers: basic, essential, relational;
- knowledge statuses: grounded, interpretation, candidate/not yet verified.

The slide deck explicitly calls this a proposed reading and says the computational definition remains to be researched. A tenth aggregate node that points to the nine cells is a project-level architecture extension, not a source claim from the slide deck or a direct identity with the nine points in the Etz Chaim material.

## 4. Eye / Bat Ayin / Bat Kol

Magma X Vertical Slice 0.1 specifies a One Eye pipeline with R0–R8 filters, a Bat Ayin lens that preserves Or Av and Or Sag separately, two downstream Nano-Core interfaces, a 175-receptor catalog gate and Bat Kol as the sole continuation gate (PASS / ABSTAIN / LOCK / FAIL).

The Epistemic Layer slide deck separately describes two eyes (formal logic and reality anchors) joined at Bat Ayin. This is a source-version conflict. Do not silently reconcile it. Architecture Decision Required: select a canonical version or formally describe a versioned transition.

## 5. Source extraction findings

- Anti-Drift workbook: 6 sheets, including 7 anti-drift rules, 18 mapped rows for the 14 logic gates, 15 convolution units, 10 astronomy records, 8 mathematics records and 5 semantic review gates.
- Epistemic slide deck: 23 slides; includes the 3×3 proposal, 7 epistemic mechanisms, six graph-form types, Bat Kol runtime loop and eight measurable success indicators.
- Etz Chaim hierarchy workbook: 307 hierarchy rows, with summary/index/edition notes.
- Etz Chaim / first-order logic PDF: 79 pages; contains a sentence-structured mapping of the World of Nekudim and a later Maimonides *Guide* I:8 “place” extraction. It is a working extraction, not a critical edition.
- Neural Logic PDF capture: 177 pages; includes work on Gate XIII, shared-name categories, geder/roshem, and later material on Abulafia’s 24 circles. It is a Google AI Mode capture, not a primary source.
- “Makom” PDF capture: 34 pages; includes a working sequence on place, throne, descent/ascent, sitting, rising, standing, *nitzav* and *tzur*. Its reported word-count claim has not been independently rechecked against a primary edition.
- Magma X Vertical Slice 0.1: five runtime tests pass. The 175-receptor JSON catalog is intentionally empty and BLOCKED_PENDING_SOURCE_EXTRACTION.

## 6. AGI evaluation boundary

The current repository readiness gate explicitly says its thresholds are project policy, not universal scientific cutoffs, and says never to imply AGI, universal correctness or independently verified source truth.

The current evidence supports a bounded software prototype and an architectural proposal. It does not establish general intelligence, broad transfer, autonomous learning, general planning, or superiority to other AGI candidates. LNL/0.1 is a small typed declarative language, not a general natural-language compiler. ARK-Swarm is a bounded deterministic coordinator; lexical ranking is not semantic relevance.

## 7. Blocking unknowns

1. Canonical source-derived inventory of all 175 receptors.
2. Exact identity and definitions of the 14 medusot and their relation, if any, to the 14 gates.
3. Full source-backed Gate XIII extraction and exact subcategory boundaries.
4. Canonical decision on One Eye vs two-eye presentation.
5. Full Nano-Core 1/2 input/output/state contracts.
6. Source-grounded semantics of Or Av and Or Sag.
7. Numeric length/width/time values for each degree and point; none are to be invented.
8. Complete line-level extraction and adjudication of all PDF capture content.
9. Cross-domain holdout benchmarks, counterexamples and independent review cycles.

## 8. Handoff rule

Each downstream extractor receives the source registry, point schema, explicit unknowns and versioned article IDs. It must preserve original wording and source locators, add no inferred values as facts, and return both extracted records and unresolved boundaries. Public summaries must not include raw private conversation exports.

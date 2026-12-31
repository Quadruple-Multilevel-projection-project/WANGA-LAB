# MILOT-HAHIGAYON — MASTER ARCHITECTURE v1.2
Date: 2027-01-01
Status: SPECIFICATION / CROSSWALK — NOT A DEPLOYMENT CLAIM

## 1. Governing distinction

- LOGIC = the static formal system (the structure being operated).
- ANALYTICS = the dynamic operator/agent that invokes, tests, and applies the logic.
- The agent does not replace the formal system; the formal system does not execute itself.
- A missing formal module or missing source evidence forces ABSTAIN / UNVERIFIED. No inferred completion.

## 2. Canonical corpus — preserve existing records

The existing WANGA-LAB and Secondbrain records are the canonical corpus. This version adds a navigation and governance layer; it does not regenerate, rename, rewrite, or overwrite individual term or gate records.

- 14 gates, ranges:
  א 001–004; ב 005–018; ג 019–023; ד 024–036; ה 037–040; ו 041–051; ז 052–063;
  ח 064–079; ט 080–089; י 090–107; יא 108–123; יב 124–132; יג 133–149; יד 150–175.
- 175 term records already exist in the source indexes.
- GitHub term status currently evidenced as INDEXED, not automatically SOURCE-CHECKED or VERIFIED.
- Secondbrain root: document 1381. Gate records: 1382–1395. Term records: 1396–1570. Map: 1596. Gate ט causal graph: 1608. Related extraction note: 1377.
- Existing GitHub retrieval index: milaot-hahigayon/INDEX.md.
- Existing GitHub routing contract: milaot-hahigayon/ORCHESTRATOR.md.

## 3. Proportions and brain-layer mapping (proposed taxonomy)

| Domain | Definition | Components |
|---|---|---|
| LOGIC | Static system | E1–E7; 14 gates; 175/14 registry; proposed 14 moods and 5 types; proposed relation graph; 3 name-transfer distinctions |
| ANALYTICS | Dynamic operator | A0–A4; STEP 1–5; M1/M2/M3; four operator actions |
| EPISTEMOLOGY | Sources and authority | Source registry, source hierarchy, four proposed knowledge-source categories |
| ONTOLOGY | Root/subject matter | Term 150, “הכוח המדבר”, pending source-level verification |
| UNCERTAINTY | Gaps and disputes | D-01..D-05; unresolved source and count questions |
| META-ANALYTICS | Reflection between schema and application | L1 ↔ L2; not counted as ordinary LOGIC or ANALYTICS |

Proposed 13-layer mapping:
L01 Ontology; L02 Logic; L03 Epistemology; L04 Epistemology; L05 Uncertainty; L06 Logic; L07 Analytics; L08 Analytics; L09 Logic; L10 Epistemology; L11 Meta-analytics; L12 Logic; L13 Analytics.
The finer assignment of individual gates to a dominant domain is a working classification, not a source fact.

## 4. Engine and operator contracts

LOGIC (system): E1 Prop; E2 Square; E3 Convert; E4 Validate; E5 Classify; E6 Gate; E7 GAP.
Do not label E1–E6 implemented/tested solely from this specification. Verify each against repository code and tests. E7 remains a declared gap until implementation and tests are evidenced.

ANALYTICS (operator): A0 Orchestrator; A1 Ingest; A2 Vision/OCR; A3 Extract; A4 Index.
Proposed cycle: A0 → A1 → A2 → A3 → A4 → A0.
A0 routes work; A1–A4 are role contracts, not proof of deployed agents.

## 5. Source and uncertainty policy

Source hierarchy proposed by the supplied specification: PRIMARY Arabic Efros 1938 → PRIMARY translation English Efros 1938 → secondary editions → commentaries → modern research → reference indexes.
Coverage limits matter: the Arabic source is reported to end at Gate ז; it cannot alone resolve Gate ח (D-05). Wikitext/Wikipedia are reference/navigation, not primary witnesses.
The 21-item source registry and four RSG knowledge-source categories are candidate registry entries until each source is identified, retrieved, and its coverage inspected.
Never convert a bibliography entry into verified textual evidence.

Discrepancy register:
- D-01 Gate ב: claimed count disagreement; draft says resolved by primary, retain only with source citation.
- D-02 Gate ג: claimed count disagreement; draft says resolved by primary, retain only with source citation.
- D-03 Gate ד: claimed count disagreement; draft says resolved by primary, retain only with source citation.
- D-04 total 175: conditional on resolving D-05 and validating the ranges.
- D-05 Gate ח: Arabic primary coverage missing; 16/17 conflict remains OPEN / BLOCKING.
No discrepancy is closed in this crosswalk without a linked primary-source witness and a recorded check.

## 6. Relationship and graph policy

The draft's 4,900 edges are NOT_YET_VERIFIED. Every edge must carry source record, relation type, direction, evidence span, confidence/status, and version. Do not create edges from adjacency or analogy alone.
The three transfers (נעתק, מושאל, משתתף) remain distinct relation types. Do not collapse them into synonymy.
The proposed L1/L2 hermeneutic loop is a meta-analytic relation: schema constrains application; application may expose a schema defect, but only approved evidence can change the schema.

## 7. Operator protocol

1. IDENTIFY: resolve term ID, gate, and source record.
2. LOOKUP: inspect the best available primary witness for the relevant gate; if unavailable, report the coverage gap.
3. CROSS-CHECK: compare translations and secondary witnesses without replacing the primary.
4. DISCREPANCY: preserve competing readings and mark unresolved conflicts.
5. LOG: record timestamp, source ID, edition/version, locator, extraction status, and reviewer decision.

## 8. Epistemic statuses

INDEXED = a record exists in an index.
SOURCE-CHECKED = the locator and text were inspected against a named source.
RELATION-CHECKED = a specific relation has evidence.
VERIFIED = the claim is supported by adequate, recorded evidence and review.
UNVERIFIED / UNKNOWN = evidence absent or insufficient.
DISCREPANCY = incompatible witnesses or unresolved readings.
SPECIFIED_NOT_DEPLOYED = architecture is documented but not shown running.
IMPLEMENTED / TESTED / DEPLOYED require separate code, test, or runtime evidence.

## 9. PASSIG orchestration boundary

PASSIG Neural Orchestrator is the coordinating specification/plugin. Its four MCP service folders are scaffolds unless a live endpoint and successful end-to-end test are produced. This document does not claim a deployed PASSIG runtime.
The workflow is: source retrieval → logic-system invocation by analytics operator → evidence validation → index proposal → human approval. No autonomous merging or source-status promotion.
PASSIG forecasting/causal research and the book's logic corpus remain linked by explicit typed references, not conflated.

## 10. Non-destructive versioning

- Preserve existing term, gate, source, map, and causal-graph records.
- Add new versions and crosswalks as separate records.
- Never overwrite the canonical source text with interpretation.
- Keep unresolved disagreements side-by-side.
- Human owner is final authority for approval and merge.

## 11. Known limits of this release

This is a v1.2 governance and navigation specification. It does not certify:
- 96 VERIFIED / 78 UNVERIFIED counts in the draft;
- all 21 source records or the four RSG source categories;
- E1–E6 implementation/test status;
- 4,900 graph edges;
- 14 moods / 5 types as complete source-derived canon;
- live MCP deployment or end-to-end orchestration.
All such claims remain pending independent evidence.

# Semantic 180 — AGI Feasibility Architecture: Place, Persona, Anima/Animus, and Meta-Reflection

**Document status:** PROPOSAL / SPECIFIED AT CONCEPT LEVEL  
**Implementation status:** NOT_YET_VERIFIED  
**KRAKEN target:** 0.7 requested by project owner; exact v0.7 runtime/configuration endpoint was not discoverable in the connected repository or tools during this action. The repository evidence inspected includes KRAKEN Configuration v0.2 only. This document is therefore a proposed cognitive-logic workload contract, not a claim of deployment to KRAKEN 0.7.

## 1. Purpose

Semantic 180 is a proof-of-feasibility research programme for a general-purpose cognitive architecture. The objective is not to claim that AGI has been achieved. The objective is to specify and test whether a system can preserve source lineage, transfer structural relations across domains, integrate distinct reasoning channels, monitor its own outputs, detect drift, and maintain a stable operational role across tasks.

The architecture must distinguish source-derived semantics, model interpretation and engineering analogy, hypotheses requiring tests, and unknown or unresolved material.

## 2. Core architecture

The proposed persona architecture contains four functional layers:

1. **Retina / intake:** stores source snapshots, context, provenance, and the distinction between broad context and a focused current target.
2. **Pupil / attention:** selects a task-relevant focus without treating prior focus as permanently binding.
3. **Dual processing channels:** an analytic channel checks definitions, relations, evidence, and inference boundaries; an associative channel proposes patterns and candidate structural analogies. Their outputs remain separately recorded until comparison.
4. **Bat-Ein / meta-monitor:** observes the two channels after processing, compares their outputs, tracks uncertainty and drift, and proposes updates to the operational self-representation. It does not rewrite source records or retroactively convert interpretation into source fact.

These are engineering metaphors and proposed interfaces, not claims of biological equivalence or machine consciousness.

## 3. Place as a cross-domain test case

The term **Place / מקום** is used as a demanding semantic test case because the project explores multiple contexts in which the term may be used: location, relation, category, context, enclosure, level, and epistemic position.

The project’s current source map for *Milaot ha-Higayon* records a limited, explicit finding:
- T12-010 describes things as being “together in one place”; this supports a description of a mode of togetherness, not a complete definition of the essence of place.
- T11-017 discusses inability to combine together in one place in a context of possession and privation.
- T14-025 mentions time, place, and motion as subjects of natural philosophy; this is a domain reference, not a definition.
- T12-013 concerns proximity and requires further classification.

Accordingly, the architecture must not collapse these usages into one universal definition. The exact relation between each source’s use of “place” remains a source-level question.

## 4. Maimonides and Abulafia corpus integration

The research plan combines:
- *Guide for the Perplexed* (Maimonides), using the project’s proposed 177/178 chapter alignment as a mapping hypothesis that must be checked against the actual chapter inventory and edition;
- the project’s two Abulafian source corpora, *Hayyei ha-Nefesh* and *Sitrei Torah*;
- the 36-term/36-secret mapping currently proposed in project discussion;
- *Milaot ha-Higayon* as a logical vocabulary and distinction framework.

No claim of complete chapter-by-chapter extraction or complete verification of all 36 terms is made by this document. Each mapping must retain exact source locator, quotation/transcription status, edition/page, source-defined meaning, proposed operational analogy, and uncertainty.

## 5. Anima / Animus mapping

For this engineering proposal only:
- **Anima** denotes integrative/contextual processing: broad pattern collection, contextual continuity, and candidate synthesis.
- **Animus** denotes discriminative/analytic processing: definitions, typed relations, contradiction checks, evidence requirements, and boundary enforcement.

This is a design analogy, not a claim that the source texts define Anima/Animus, nor a claim that the system possesses a human psyche. The two channels must retain separate buffers and explicit provenance. Integration is allowed only after their differences are recorded.

## 6. Candidate emergent properties

The following are **candidate properties to test**, not established capabilities:

1. Reflexive Semantic Localization — locating the system’s current operation relative to source, task, context, and permitted role.
2. Epistemic Self-Boundary — identifying what the evidence supports and what remains unknown.
3. Contextual Identity Continuity — preserving operational invariants across task changes.
4. Dual-Perspective Integration — integrating associative and analytic results without erasing disagreement.
5. Hierarchical Semantic Awareness — distinguishing location, context, level, and relation.
6. Source-Position Tracking — retaining the origin and scope of each claim.
7. Enclosure Awareness — tracking what is included, excluded, bounded, or surrounding.
8. Semantic Perspective Switching — switching interpretive frames while preserving the source record.
9. Ontological Differentiation — avoiding category errors between entity, property, relation, and context.
10. Reflective Boundary Monitoring — detecting when an inference exceeds its evidence.
11. Cross-Scale Integration — relating local and global structures without assuming identity.
12. Temporal Identity Mapping — tracking changes in state while retaining versioned history.
13. Structural Analogy Detection — proposing correspondences while marking them as analogy.
14. Epistemic Asymmetry Recognition — distinguishing observer, object, evidence, and inferred knowledge.
15. Semantic Drift Detection — detecting substitutions, expansions, omissions, and format-induced distortions.
16. Self-Representation Updating — updating an operational model only from logged evidence.
17. Reflexive Role Awareness — identifying the system’s role and authority limits in a task.
18. Counterexample-Guided Revision — revising a candidate structure when a source counterexample breaks it.

## 7. Proposed data contract

Every claim or relation should carry claim_id and version; source_id, exact locator, edition, and transcription status; source quotation or faithful extract; source-defined semantic statement; operational interpretation, if any; claim class (SEMANTICS / INTERPRETATION / HYPOTHESIS / UNKNOWN); relation type and direction; context and boundary; uncertainty and missing evidence; reviewer and verification status.

A missing source locator or unsupported assertion must produce ABSTAIN / UNRESOLVED, not an invented default.

## 8. Validation plan

The proof-of-feasibility programme should include:
1. Source fidelity tests: compare extracted text with the supplied source and record omissions.
2. Term-boundary tests: detect synonym substitution, silent scope expansion, and conflation of distinct senses.
3. Cross-corpus tests: test candidate relations across Maimonides, Abulafia, and *Milaot ha-Higayon* while preserving each corpus’s own terminology.
4. Dual-channel tests: retain independent analytic and associative outputs; measure agreement, disagreement, and unsupported analogy rate.
5. Meta-monitor tests: inject known drift and verify detection without rewriting original source data.
6. Transfer tests: use held-out terms and domains not used to design the mapping.
7. Reproducibility tests: rerun identical frozen inputs and compare outputs, provenance, and decisions.
8. Baseline/treatment tests: compare the integrated architecture against a baseline model on identical tasks and acceptance criteria.

Primary outcome measures should include independently accepted task quality, source fidelity, unsupported-claim rate, contradiction escape rate, drift detection precision/recall, transfer performance, rework time, and cost per accepted task. No performance gain should be claimed without measured baseline and treatment results.

## 9. KRAKEN integration boundary

The existing repository’s KRAKEN v0.2 specification describes KRAKEN as a bounded heterogeneous execution fabric with a Cognitive Logic Plane and a Heterogeneous Compute Plane. It explicitly assigns semantic validity to WANGA’s logic and semantic contracts, not to KRAKEN.

This proposal should therefore enter KRAKEN only as a bounded, typed workload after the exact target runtime contract is confirmed. Required fields include workload ID, contract version, source lineage, Place/context, input/output schemas, resource limits, acceptance tests, timeout policy, and allowed execution mode.

**KRAKEN 0.7 deployment status: BLOCKED / NOT VERIFIED.** No v0.7 configuration or runtime endpoint was available in the inspected project resources. No execution, scheduling, or publication to a live KRAKEN 0.7 runtime is claimed.

## 10. Governance and status discipline

- Architecture proposal: SPECIFIED at concept level.
- Machine-readable schema: NOT_YET_IMPLEMENTED in this document.
- Runtime integration: NOT_YET_VERIFIED.
- Emergent properties: CANDIDATES, not proven.
- AGI: research objective, not achieved result.
- Source claims: require exact locators and verification before promotion.

The project’s source-first rule applies: source before conclusion; boundary before explanation; interpretation explicitly marked; unknown remains unknown. Academic status, model confidence, or institutional authority cannot replace source inspection.

## 11. Repository and workspace responsibilities

- GitHub: canonical versioned specification, schemas, code, tests, diagrams, and evidence.
- Notion: architecture narrative, research decisions, and handoffs.
- KRAKEN: execution only after admission contract and runtime version are confirmed.

## 12. References inspected

- WANGA-LAB, ai-drift-forensics/david-jones-kraken/KRAKEN_CONFIGURATION_V0_2.md — KRAKEN v0.2 architecture and status.
- WANGA-LAB, ai-drift-forensics/david-jones-kraken/EVIDENCE_GATE.md — evidence gate and distinction between existing, configured, and proposed.
- Notion, “AI231 / WANGA — Thinking Language + Kraken Integration” — cognitive logic / compute plane separation and Place contract.
- Notion, “פענוח מדויק של מקום — מפת מקורות V1” — limited source-level statements about T12-010, T11-017, T14-025, and T12-013.

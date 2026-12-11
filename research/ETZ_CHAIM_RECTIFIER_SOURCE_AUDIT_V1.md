# Etz Chaim AI Rectifier Source Audit — Correction V1

**Date:** 2026-12-11  
**Target source:** [yohanpoul/etz-chaim-ai — memory/ARCHITECTURE.md](https://github.com/yohanpoul/etz-chaim-ai/blob/main/memory/ARCHITECTURE.md)  
**Internal project:** [WANGA-LAB](https://github.com/Quadruple-Multilevel-projection-project/WANGA-LAB)  
**Status:** SOURCE-VERIFIED ARCHITECTURE FACTS; IMPLEMENTATION AUDIT PENDING

## 1. Correction record

A previous analysis incorrectly stated that `dissensus-suppression` and `citation-decay` were not found, and introduced unsupported aliases/numbering such as “Contradiction Resolution”, “Insight Grounding” and “Trace Amnesia”. Those statements are withdrawn.

The reviewed source explicitly lists:
- Rectifier #4: `dissensus-suppression` — contradictions being hidden.
- Rectifier #13: `citation-decay` — E-label distribution shifting toward E5/E6.

The source defines each rectifier by three conceptual parts: trigger condition, diagnosis function, and proposed rectification. It separately defines 11 adversarial probes (“malakhim”). Rectifiers and adversarial probes are therefore distinct source categories and must not be collapsed.

## 2. Exact source facts vs implementation status

| Item | Source-backed statement | What is not yet established |
|---|---|---|
| Rectifier #4 | Name and purpose: detect suppression/hiding of contradictions. | Whether every runtime path detects it reliably; tests and production traces need inspection. |
| Rectifier #13 | Name and purpose: detect citation/evidence-label decay toward E5/E6. | Whether the distribution metric is correctly computed and enforced; inspect code, tests and traces. |
| Rectifier contract | Trigger → diagnosis → proposed rectification. | The source description alone does not prove every component is implemented or correctly wired. |
| Adversarial probes | A separate list of 11 adversaries, including concealed failures, overconfidence, premature closure, spec dilution and boundary erosion. | Exact code coverage and correspondence to each rectifier require a code/test audit. |
| Spec governance | Spec mutations are described as Plan → verify-spec → PR for human review. | Actual enforcement across all mutation paths requires checking hooks, CI and tests. |

## 3. WANGA / Semantic 180 integration: three independent traces

Do not map all rectifier behavior into I3. Preserve the source's three-part contract as separate records:

### A. Monitoring Trace — I4 / derived monitoring
Stores the trigger event only:
- `rectifier_id`
- `trigger_id`
- `triggered_at`
- `metric_or_predicate`
- `observed_value`
- `threshold_or_condition`
- `source_ref`
- `run_id`

A trigger records that a condition was observed. It does not itself establish a contradiction or authorize a correction.

### B. Challenge / Diagnosis Trace — I3
Stores the diagnosis produced after a trigger:
- `diagnosis_id`
- `rectifier_id`
- `diagnosis_type`
- `affected_records[]`
- `supporting_trace_refs[]`
- `contradicting_trace_refs[]`
- `severity`
- `uncertainties[]`
- `review_state`

For #4, the diagnosis should identify the conflicting records and the evidence that a contradiction was hidden or suppressed. For #13, it should identify the affected citations/specs and the observed shift in E-label distribution. A diagnosis may request Hard Veto evaluation; it does not issue the veto.

### C. Proposal Trace — derived `rectifier_trace`
Stores a proposed remedy only:
- `proposal_id`
- `diagnosis_ref`
- `proposed_change`
- `target_records[]`
- `expected_invariants`
- `regression_tests[]`
- `rollback_plan`
- `human_review_required: true`
- `proposal_status: PROPOSED | ACCEPTED | REJECTED | SUPERSEDED`

A proposal cannot alter source records, promote epistemic status, change FEK, clear a LOCK, or modify the Decision Gate.

## 4. Hard Veto and Decision Gate boundary

1. Rectifiers monitor, diagnose and propose. They do not decide.
2. Adversarial probes challenge the system through a separate test channel; their output is evidence for review, not a rectifier decision.
3. Hard Veto is evaluated by the WANGA authority layer against its declared invariant/policy. A rectifier cannot set `hard_veto_status` directly.
4. If an independently evaluated contradiction meets the project's LOCK condition, the gate records LOCK. A rectifier proposal cannot reopen it.
5. Any release from LOCK follows the separately defined authorized human-governance procedure and leaves an audit trace.
6. `SOURCE_STATEMENT`, `SUPPORTED`, `CONTRADICTED` and `UNKNOWN` remain content/evidence statuses; `PASS`, `ABSTAIN`, `LOCK` and `FAIL` remain operational states.

## 5. Specific extraction priorities

### Priority 0 — #4 dissensus-suppression
Extract and verify:
- exact trigger expression / metric;
- diagnosis output schema;
- links to dissensusengine and autojudge;
- adversarial probe coverage (especially concealed_failures, premature_closure, boundary_erosion);
- tests for hidden, merged, dropped and genuinely resolved contradictions;
- false-positive behavior when sources are compatible or refer to different scopes/times.

### Priority 0 — #13 citation-decay
Extract and verify:
- exact E1–E6 definitions and distribution calculation;
- denominator, time window, aggregation level and alert threshold;
- whether E5/E6 growth reflects new speculative material or actual citation degradation;
- affected spec IDs and bidirectional audit behavior;
- tests for broken source links, missing spans, source-version changes and unsupported promotion.

Do not assume that E5/E6 are inherently defective: the source defines them as hypothetical/proposed and speculative. The relevant signal is an unexplained or policy-violating distribution shift, not the mere existence of hypotheses.

## 6. E-label compatibility note

The source's E1–E6 labels are:
- E1 verbatim primary-source excerpt (source says exact quote ≤15 words);
- E2 direct paraphrase of primary source;
- E3 derivation from primary source(s) with explicit step;
- E4 analogical extension;
- E5 hypothetical/proposed;
- E6 speculative.

These labels are not identical to WANGA epistemic statuses. Preserve them as a source-specific evidence-strength / derivation label, mapped alongside (not substituted for) WANGA `epistemic_status`, `claim_kind`, provenance and operational state.

## 7. Required next code audit

Inspect the pinned repository revision and record:
1. `etzchaim/rectifiers/` modules for #4 and #13;
2. faculty references and metric definitions;
3. adversary modules and their corresponding evals;
4. `agents/verify-spec.md`, aggregate-write hook, bidirectional audit and CI workflows;
5. unit/slow tests and failure traces.

For every finding record commit SHA, file path, line range, test command, result and audit date. Until that is done, use `SOURCE_SPECIFIED_IMPLEMENTATION_NOT_YET_VERIFIED`, not “implemented” or “working”.

## 8. Decision

Adopt the three-trace mapping as the WANGA integration proposal:
**Monitoring (I4) → Diagnosis/Challenge (I3) → Proposal (derived rectifier_trace)**.

Keep Adversarial Probes separate. Keep Hard Veto and Decision Gate outside rectifier authority. This correction supersedes the earlier inaccurate “not found” statement and unsupported rectifier aliases.

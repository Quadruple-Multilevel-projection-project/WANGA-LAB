# מילות ההיגיון — שער ט׳: מודל סיבתי מבוסס־מקור v0.1

**Status:** SOURCE-ALIGNED EXTRACTION + FORMALIZATION PROPOSAL; implementation and empirical validation NOT_YET_VERIFIED  
**Date:** 2026-12-24  
**Source text:** User-supplied transcription of *מילות ההיגיון*, שער ט, Wikisource page “מילות הגיון/שער ט”.  
**Existing repository extraction:** `milaot-hahigayon/sentences/שער-ט.md` (T9-001–T9-019).  
**Related existing research:** `research/maimonides/README.md`; `research/maimonides/chapters/guide-i-69-causal-formal-decomposition.md`; `first-order-logic/guide-extraction-registry.md`.  
**Important source boundary:** This document analyzes *מילות ההיגיון*, שער ט. It does not merge it with *מורה נבוכים* א:סט. The latter has a separate source record and additional arguments. Similar terminology does not make the texts identical.

## 1. Purpose

Extract the causal structure explicitly present in Gate 9 and propose a machine-readable model suitable for PASSIG, causal reconstruction and future neural-architecture design.

The goal is not to attribute modern causal-inference terminology to Maimonides. The formal schema below is a contemporary engineering representation of distinctions found in the source.

## 2. Source-grounded claims

### 2.1 Four causes

The source explicitly names four causes:

1. **חומר — Material cause:** what the thing is made from / its material substrate.
2. **צורה — Formal cause:** in natural beings, not merely the perceptible outline or appearance; rather, the principle that establishes the specific kind. The source's test is that removing it would mean the thing is no longer an individual of that kind.
3. **פועל — Efficient/agent cause:** that which brings forms into matter; the source identifies an agent/producer and distinguishes proximate from remote agents.
4. **תכלית — Final cause:** that for the sake of which the thing or artifact is made or used.

The four are explanatory aspects of one investigated thing. They must not be collapsed into one generic “cause” field, nor treated as four consecutive events in a single causal chain.

### 2.2 Artifact examples

**Chair**
- Matter: wood.
- Agent: carpenter.
- Form: square / triangular / round configuration, according to the chair.
- End: sitting on it.

**Sword**
- Matter: iron.
- Agent: blacksmith.
- Form: length, limited width and sharpened edges.
- End: use for killing (faithful description of the source's example, not endorsement).

The artisan conceives a form in some matter for an intended purpose. The four-cause schema is then extended from artifacts to natural beings.

### 2.3 Natural-being example

For the human being, the source gives:
- Matter: animality / living animal substrate (חיות).
- Form: rational/speaking faculty (הכח המדבר).
- End: attaining intelligibles (השגת המושכלות).
- Agent: the giver of that form; the passage names God, while distinguishing the remote agent and the proximate agent sought for each generated being.

Do not reinterpret the source's historical metaphysics as a contemporary biological claim.

### 2.4 Proximate and remote causes

The source explicitly states that the four causes may be near or remote. It illustrates this in the efficient-cause chain:

rising vapor → strong movement of air / wind → palm trunk breaks → wall breaks → stone falls → Reuben's arm breaks.

The stone is named as the proximate agent breaking the arm. The rising vapor is named as the remote agent. Wind and palm trunk are also agents in the chain, at different distances.

The matter example similarly distinguishes Reuben's proximate matter (body parts) from more remote matter (humors and the four elements). The passage then reasons toward a shared underlying matter (החומר הראשון / היולי).

The text says the same ordering applies to form and final cause, distinguishing near/far and first/last. Do not invent detailed intermediate examples for those categories where the source does not provide them.

### 2.5 First matter

The source describes the four elements as changing into one another and being generated from one another, inferring a common substrate called first matter (החומר הראשון), also called hyle (היולי). It also mentions simple matter and the term אל ענצאר in its historical terminology.

For computational use, this is at most an analogy for a shared substrate beneath transformations. It is not a license to identify first matter with modern data, parameters, silicon, latent space or any physical substrate without a separately defined and justified mapping.

### 2.6 Source vocabulary

The source's concluding list identifies ten terms:
חומר; פועל; צורה; תכלית; הסבות הקרובות; הסבות הרחוקות; היסודות; החומר הראשון; היולי; אל ענצאר.

## 3. Critical distinctions to preserve

| Distinction | Source-grounded meaning | Engineering safeguard |
|---|---|---|
| Matter vs form | Substrate is not the principle that makes the thing the kind it is | Never encode both as a generic component list |
| Form vs perceptible shape | Natural form is not merely visible outline | Do not equate neural topology alone with the full formal cause |
| Agent vs end | Producer/action differs from purpose | Do not infer purpose from the mechanism that produced an outcome |
| Near vs remote | Causes can be at different causal distances | Preserve intermediate causes and path |
| Cause-type vs causal-depth | Material/formal/efficient/final are kinds; near/remote are depth distinctions | Orthogonal fields, not one enum |
| First matter vs particular matter | A common underlying substrate is distinguished from proximate material | Do not collapse substrate levels |
| Source claim vs formal model | Modern schema is our reconstruction | Label all formal fields as FORMALIZATION, not quotation |

## 4. Proposed typed representation

A single investigated target should have a **four-aspect explanatory record**, not a four-node causal chain.

Suggested object:

```json
{
  "target_id": "X",
  "source_context": {
    "work": "מילות ההיגיון",
    "gate": "ט",
    "source_span_id": "T9-..."
  },
  "explanatory_aspects": {
    "material": [],
    "formal": [],
    "efficient": [],
    "final": []
  },
  "evidence_status": "SOURCE | EXTRACTION | INTERPRETATION | HYPOTHESIS | UNKNOWN"
}
```

Each aspect entry should retain:

- `cause_record_id`
- `cause_type`: MATERIAL | FORMAL | EFFICIENT | FINAL
- `cause_entity_or_property`
- `relation_semantics`: MADE_OF | CONSTITUTED_AS | PRODUCED_BY | FOR_THE_SAKE_OF
- `depth`: PROXIMATE | INTERMEDIATE | REMOTE | FIRST_OR_LAST | UNKNOWN
- `parent_cause_id` / `child_effect_id` where an actual chain is evidenced
- `source_span`
- `domain_context`
- `status`
- `notes`

**Schema warning:** `depth` is not necessarily a total numeric distance. The source gives qualitative nearness/remoteness, not a universal metric. A numerical distance requires an independently defined domain-specific measure.

## 5. Two structures, not one

### A. Four-aspect explanation

For target X:

- Material(X): what it is materially from.
- Formal(X): what establishes it as this kind of thing.
- Efficient(X): who/what brings it about.
- Final(X): for the sake of what it exists or is made.

These are four explanatory questions about X. They are not four chronological stages.

### B. Efficient-cause propagation chain

Where the source supports a sequence of agents and effects, represent a directed path:

`remote cause → intermediate cause(s) → proximate cause → observed effect`

For the arm example:

`rising vapor → wind → palm trunk → wall → stone → broken arm`

Preserve the original wording's causal assignments. Do not infer that chronology alone proves causation in other datasets. For empirical systems, each edge needs independent evidence, an explicit mechanism or intervention support.

## 6. Natural-form test

The source gives a criterion for natural form:

> If the relevant principle were removed, the thing would no longer be an individual of that specific kind.

Formalization proposal:

`FORM_CRITERION(X, F, K) = Removing(F from X) entails X is no longer an instance of kind K`

This is a conceptual criterion, not yet an executable test. To operationalize it in a technical domain, specify:
- the kind/class K;
- what counts as removal or intervention on F;
- the identity conditions for X;
- observable consequences;
- counterexamples and boundary cases.

For neural systems, a candidate formal-cause question is: which organizational property makes this system the particular architecture/class it is? Layer count alone is not assumed sufficient. Candidate properties may include computational graph, module roles, connectivity constraints and state-transition organization. These are engineering hypotheses, not statements from the historical source.

## 7. Application to PASSIG and neural architecture generation

The following is a proposed transfer, not a source claim.

| Gate 9 distinction | PASSIG / neural-system question |
|---|---|
| Matter | What substrate/resources/data/state does the system require? |
| Form | What organization makes it the required kind of computational system? |
| Efficient cause | Which process creates, trains, modifies or deploys it? |
| Final cause | Which task/criterion is the system designed to serve? |
| Proximate cause | Which immediate mechanism produced the observed behavior or failure? |
| Remote cause | Which upstream condition or design decision contributed through intermediates? |
| First/remote material | What shared substrate or resource underlies transformations? |
| Near/far finality | What immediate objective serves a higher-level objective? |

Example: a neural model fails under distribution shift.
- **Observed effect:** performance degradation.
- **Proximate efficient cause (candidate):** changed input distribution / mismatch in active features.
- **Intermediate causes (candidate):** representation no longer separates relevant states; gating or memory path does not activate.
- **Remote causes (candidate):** training data coverage, objective design, architecture constraints, deployment assumptions.
- **Formal aspect:** architecture and organization of representations/paths.
- **Material aspect:** training data, parameters, compute/memory substrate.
- **Final aspect:** task objective and higher-level deployment purpose.

These are hypotheses until supported by trace data, controlled interventions, ablations or other causal evidence.

## 8. Proposed causal reconstruction procedure

1. **Fix the target:** define the exact event, capability, failure or system property to explain.
2. **Record observations:** separate raw observations from interpretations.
3. **Build the four-aspect record:** independently fill material, formal, efficient and final aspects. Permit UNKNOWN.
4. **Build efficient-cause paths:** add only evidenced directed links from candidate causes through intermediates to the target.
5. **Mark depth:** classify each efficient cause as proximate, intermediate or remote only relative to the target and a stated domain boundary.
6. **Search upstream:** for each cause, ask what produced or enabled it, without assuming an infinite regress or inventing a first cause.
7. **Trace finality separately:** record immediate objective and higher-order objective as a purpose hierarchy, not as efficient causation.
8. **Check type errors:** reject matter/form, agent/end, cause/persistence, correlation/causation and temporal-order/causation conflations.
9. **Test candidates:** use interventions, ablations, counterfactual comparisons or mechanism-specific tests where feasible.
10. **Preserve unresolved branches:** do not force one explanation if several remain viable.
11. **Issue a traceable result:** every claim links to source/evidence and carries epistemic status.

## 9. Minimum machine-readable causal edge contract

An empirical causal edge should contain:

- `edge_id`
- `cause_id`
- `effect_id`
- `edge_type` (EFFICIENT_CAUSE | ENABLES | CONSTRAINS | PREVENTS | MATERIAL_DEPENDENCE | FORMAL_CONSTITUTION | FINALITY)
- `direction`
- `causal_depth`
- `mechanism`
- `domain_and_scope`
- `time_window`
- `evidence_refs`
- `intervention_or_counterfactual` (if available)
- `alternative_explanations`
- `status` (OBSERVED | SOURCE_ASSERTED | INFERRED | HYPOTHESIS | TESTED | VERIFIED | UNKNOWN)

Do not use an undifferentiated edge called simply `CAUSES` when the source or experiment distinguishes causal roles.

## 10. Relation to existing repository work

This addendum extends, but does not replace:

- `milaot-hahigayon/sentences/שער-ט.md` — existing T9-001–T9-019 extraction.
- `research/maimonides/README.md` — existing causal/logical extraction method and typed dimensions.
- `research/maimonides/chapters/guide-i-69-causal-formal-decomposition.md` — separate *Guide for the Perplexed* I:69 analysis. Do not merge its claims into *Milaot ha-Higayon* Gate 9.
- `first-order-logic/guide-extraction-registry.md` — existing extraction registry preserving four causes and causal depth.
- `WANGA_NAMING_PLACE_NUMERIC_DERIVATION_CONTRACT_V1.md` — qualitative relation types must be preserved before scalarization; causal labels require direction, scope, provenance and evidence.
- `docs/THINKING_LANGUAGE_KRAKEN_INTEGRATION_2026-11-25.md` — causal/structural types remain qualitative before numeric evaluation.

## 11. Test cases required before implementation can be marked TESTED

1. **Four-aspect completeness:** an artifact can have all four distinct aspects without converting them into a sequence.
2. **Missing aspect:** unknown matter/form/agent/end remains UNKNOWN; no guessed value.
3. **Near/remote path:** preserve all intermediate causes and identify the proximate cause relative to a named effect.
4. **Cause type vs depth:** a cause can be both EFFICIENT and REMOTE; these fields must not conflict.
5. **Form/matter separation:** removing a candidate formal principle is not represented as removing physical material.
6. **Finality separation:** a higher-order purpose is not silently represented as an efficient cause.
7. **Temporal-order control:** a time-ordered event list without causal evidence does not pass as a causal path.
8. **Attribution control:** distinguish a source's report of another view from the author's own assertion.
9. **Source-boundary control:** Gate 9 claims and *Guide* I:69 claims remain separately sourced.
10. **Counterexample retention:** failed causal hypotheses remain in the record and are not overwritten by later candidates.

## 12. Current status and UNKNOWNs

- Gate 9 explicitly provides the four causes: **SOURCE**.
- Gate 9 explicitly distinguishes proximate and remote causes: **SOURCE**.
- Gate 9 gives an efficient-cause chain example: **SOURCE**.
- Gate 9 extends near/far ordering to form and finality: **SOURCE**.
- The typed schema in this document: **FORMALIZATION PROPOSAL**.
- The proposed mapping to neural architecture design: **ENGINEERING HYPOTHESIS**.
- A numeric metric for causal distance: **UNKNOWN / NOT DEFINED BY SOURCE**.
- A universal algorithm for identifying all four causes automatically: **UNKNOWN**.
- Empirical predictive benefit of this schema: **NOT TESTED**.
- Runtime implementation: **NOT IMPLEMENTED IN THIS CHANGE**.

## 13. Review gate

This is an additive research draft on a separate branch. It does not alter the canonical Gate 9 extraction, existing Maimonides records, runtime schemas, weights, or main branch. Merge or promotion requires user review and source/semantic review.


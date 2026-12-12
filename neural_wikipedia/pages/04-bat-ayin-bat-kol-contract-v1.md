# Bat Ayin and Bat Kol — Focus, Channels and Decision Contract

**Page ID:** `nw-bat-ayin-bat-kol-v1`  
**Version:** 1.0.0  
**Status:** ARCHITECTURE CONTRACT SUMMARY; COMPONENT IMPLEMENTATION NOT VERIFIED

## Purpose

This page records the roles and boundaries assigned to Bat Ayin, Or Av, Or Sag, Nano-Core 1/2 and Bat Kol in the available Magma X architecture.

## Bat Ayin — focusing lens

The architecture card locates **Bat Ayin / Crystalline Lens** as the focusing and integration component for a field already organized by the retina.

The source says the lens:

- focuses the processed input;
- uses Aperture to control focus depth;
- emits two distinct channels/products;
- passes the focused material downstream to Nano-Core 1 and Nano-Core 2.

## Or Av and Or Sag

The two channels must remain separate.

| Channel | Source description | Boundary |
|---|---|---|
| Or Av | Visible channel / information processed for execution | Do not treat as a complete source of truth or authorization |
| Or Sag | Internal channel | Exact content semantics require a more precise source; do not invent a definition |

The architecture explicitly says not to merge Or Av and Or Sag. Their internal data contracts remain incomplete.

## Nano-Core 1 and Nano-Core 2

The source places both Nano-Cores downstream of the Bat Ayin lens and upstream of/alongside the 175-receptor network in the described processing sequence.

Their internal input, output, state, ownership and execution contracts are not specified in the accessible card. Therefore they are recorded as processing components, not personas or authorities.

## Bat Kol — continuation authority

Bat Kol is described as the single decision point for whether processing continues. The execution engine does not authorize itself.

The architecture defines four operational outcomes:

| State | Meaning |
|---|---|
| PASS | Continue within the permitted scope after required checks |
| ABSTAIN | Do not decide because evidence, definition, authorization or context is insufficient |
| LOCK | Stop because a defined boundary violation or non-resolvable conflict requires blocking |
| FAIL | A required operational, integration or validation check failed |

Operational state is not the same as semantic truth status. A record may have an epistemic status such as `SOURCE_STATEMENT`, `INTERPRETATION`, `HYPOTHESIS`, `SUPPORTED`, `CONTRADICTED` or `UNKNOWN`, while the workflow separately has PASS/ABSTAIN/LOCK/FAIL.

## Hard Veto

The Recall architecture describes an epistemic Hard Veto that can force LOCK when a defined categorical boundary is violated. A governance permission does not override an epistemic lock.

Release of a lock is reserved for the designated human-governance process after review of the audit trace. This is an architecture rule; the accessible card does not establish a deployed enforcement service.

## Minimal decision envelope

The following is a documentation-level interface sketch, not a finalized API schema:

```json
{
  "truth_status": "SOURCE_STATEMENT | INTERPRETATION | HYPOTHESIS | SUPPORTED | CONTRADICTED | UNKNOWN",
  "operational_state": "PASS | ABSTAIN | LOCK | FAIL",
  "source_refs": [],
  "unknowns": [],
  "conflicts": [],
  "reason_codes": [],
  "audit_trace_ref": null
}
```

## Runtime order in the operational summary

The Recall card describes this sequence:

1. Intake — receive a task envelope with defined permissions.
2. Filtering — process through Retina R0–R8.
3. Focus — focus through Bat Ayin.
4. Authority — obtain Bat Kol decision.
5. Execution — invoke permitted models/tools only after authority.
6. Audit — record the process for human review.

The sequence is a source-described architecture flow, not proof of an active deployed runtime.

## Related pages

- [R0–R8 processing pipeline](02-retina-r0-r8-pipeline-v1.md)
- [Source and record boundaries](01-semantic180-source-and-record-boundaries-v1.md)
- [Authority, execution and audit](05-authority-execution-audit-v1.md)

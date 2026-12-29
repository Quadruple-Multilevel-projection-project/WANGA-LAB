# Bidirectional Causal-Foresight Architecture — RETRO / PRO / COMP

**Status:** ARCHITECTURE SPECIFICATION / NOT IMPLEMENTED OR VALIDATED  
**Name:** NS-BCFO — Neuro-Symbolic Bidirectional Causal-Foresight Orchestrator

## Separate branches

### RETRO — backward causal reconstruction
Candidate methods include 053–058, 044–052, and 004. RETRO returns candidate causal structures, assumptions, evidence references, temporal order, and unresolved confounding or identification issues. It distinguishes observation, association, intervention evidence, and counterfactual inference.

### PRO — forward forecasting
Uses suitable methods from all five families. Expert elicitation and futures methods may inform scenario constraints or prior distributions only through an explicit adapter. Expert judgments remain tagged as expert judgments; they are not silently converted into empirical facts.

### COMP — cross-convolution / third product
Compares RETRO and PRO outputs against a shared, versioned evidence snapshot. It records agreement, disagreement, scope mismatch, and unresolved dependencies. It does not force averaging or erase contradictions.

## Proposed 4×4 causal matrix

Four causal kinds (material, formal, efficient, final) × four distance levels (proximate, intermediate, remote, root). A cell is a structured slot, not an assumption that every phenomenon has all sixteen evidenced causes.

| Cause | Proximate | Intermediate | Remote | Root |
|---|---|---|---|---|
| Material | Immediate substrate/resources | Infrastructure and prerequisites | Macro environment | Foundational constraints |
| Formal | Local system rule | Architecture and rules | Structural topology | Foundational axioms |
| Efficient | Immediate trigger/intervention | Intervention chain | Indirect drivers | Initial change generator |
| Final | Near operational objective | Strategy | Decision-maker future images | Overarching purpose |

Each edge/cell should carry identifiers, cause/effect nodes, relation type, temporal order, mechanism, evidence references, source status, assumptions, method IDs, uncertainty representation, and epistemic status (FACT / EVIDENCE / HYPOTHESIS / UNKNOWN).

## Expert-elicitation adapter

The adapter must not manufacture a precise prior from qualitative categories alone. Retain the original elicitation response and round, agreement/disagreement distribution, scenario labels and constraints, calibration data if available, mapping function and rationale, resulting prior family or bounded prior set, and sensitivity analysis. If calibration is insufficient, return an interval, scenario constraint, or UNKNOWN rather than an invented point prior.

## COMP decision vocabulary

- PASS: evidence and validation gates satisfied for the specified claim.
- ABSTAIN: insufficient evidence or uncertainty too broad.
- LOCK: unresolved contradiction or policy-defined stop condition.
- FAIL: a specified test or hard constraint failed.

A failed gate blocks the affected claim/path; it does not automatically invalidate unrelated claims.

## Rambam and Saadia integration boundary

The existing 175-term Rambam corpus and 14-gate index are referenced as a semantic/logic validation layer. No method-to-term or method-to-gate mapping is asserted here. Such mappings require source references and explicit statuses. Saadia/RSG veto rules are a proposed validation contract pending source-level specification; labels RSG-01..06 are not claimed here as verified transcription.

## Implementation status

This commit creates a catalog and interface specification only. No model execution, HMC sampling, causal discovery, forecasting benchmark, or background orchestration is claimed.

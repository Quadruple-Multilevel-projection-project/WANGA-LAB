# Model 1 — Dual-Eye Epistemic Prototype v0.1

**Date:** 2026-12-09  
**Parent branch:** `model2/semantic-180-architecture-v0.1`  
**New branch:** `model1/semantic-180-dual-eye-epistemic-poc-v0.1`

## Purpose
Create an isolated experimental model from the existing structural Medusa prototype, adding an executable first approximation of the two-eye division and an Abulafia-inspired epistemic recurrence layer.

## Source boundary
The parent branch directly supports these inherited facts: 175 indexed term records, 14 provisional gate shells, 175 expanded medusa IDs marked PROPOSED/UNRESOLVED, and a structural-only Medusa runtime. The parent runtime explicitly does not perform semantic interpretation. This new branch does not change those statuses or invent mappings.

## New executable experiment
The right eye receives explicitly supplied evidence and preserves its channel and source reference. The left eye applies limited logic/provenance checks and can veto. The epistemic layer detects lexical recurrence across at least two caller-marked verified inputs and emits a candidate in a separate interpretation field. The response keeps known evidence, interpretations and unknowns separate.

## What this does not prove
- It does not prove that the source is true merely because the caller marked it verified.
- It does not perceive sensory reality.
- It does not reproduce a historical or complete method of Abraham Abulafia.
- It does not establish semantic identity from repeated words.
- It does not implement or activate the 175 expanded medusae as semantic neural units.
- It does not demonstrate learning, general intelligence or production readiness.

## Test plan
Six unit tests cover recurrence labeling, unverified input isolation, single-input non-recurrence, invalid channel rejection, duplicate ID rejection and contradiction veto. Results must be recorded from actual execution; the presence of test code is not a pass.

## Governance
This is a new, isolated Model 1 branch. No canonical branch is modified, no deployment is performed and no PR is merged by this change.


## Initial local test execution

The six test cases were executed locally against the prototype implementation copied from the branch source. Result: **6 passed, 0 failed** (`Ran 6 tests in 0.001s`, `OK`). The tests cover recurrence labeling, unverified-input isolation, no recurrence from a single input, invalid channel rejection, duplicate ID rejection, and contradiction veto.

This is a local prototype test result, not a GitHub Actions result. The PR is open as Draft; no merge or deployment has occurred.

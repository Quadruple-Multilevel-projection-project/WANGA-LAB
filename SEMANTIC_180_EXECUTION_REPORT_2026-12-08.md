# Semantic 180 — Model 2 execution report

**Status: PARTIAL**  
**Repository:** `Quadruple-Multilevel-projection-project/WANGA-LAB`  
**Branch:** `model2/semantic-180-architecture-v0.1`  
**Inspected branch head before this increment:** `4c8aabaedceb3c95e2bed594db7e4cf2e76b413f`  
**Execution environment:** Python 3.13.5 (local validation harness)

## Source and instruction verification

Read the live GitHub issues #180 and #181 and the linked directives 15 and 16 on the target branch. Also inspected:
- `milaot-hahigayon/INDEX.md`;
- the 175 numbered term-file paths under `milaot-hahigayon/terms/`;
- the prior 14-gate handoff and build-order documents;
- the neural-server clarification and execution governance gate;
- the existing first-medusa POC.

The index lists 175 numbered source records in 14 gate ranges, and all 175 numbered term-file paths are present on the branch. The individual term records themselves state that their quoted source text has not necessarily been verified against the scanned original. This increment preserves that limitation. The CLI probe ran against a local copy of the exact branch snapshot of `TERM-001`; unit tests used an isolated temporary source fixture.

## Files added

- `data/medusa_registry.v1.json`
- `semantic180/__init__.py`
- `semantic180/medusa_runtime.py`
- `semantic180/README.md`
- `diagrams/semantic180-175-medusa-structural-runtime.mmd`
- `tests/test_semantic180_medusa_runtime.py`
- `runs/semantic180-probe.json`

## Implemented and verified locally

- 175 unique expanded IDs: `MEDUSA_001`–`MEDUSA_175`.
- 14 separate baseline gate shells: `MEDUSA-01`–`MEDUSA-14`.
- 175 term source references kept as a separate layer.
- No invented term-to-expanded-medusa or baseline-to-expanded-medusa mappings.
- All 175 expanded entries remain `PROPOSED` / `UNRESOLVED`.
- Reusable neural-server pipeline implemented as software services: ingress, term lookup, evidence, router, center selector, state ledger and egress.
- A two-medusa structural route executed with `TERM-001`; the runtime read the indexed source record and emitted an eight-event trace.
- Center candidate selection is an explicit caller hint, not learned inference.
- Routing-priority state is a test parameter only; its proposal remains `PROPOSED_NOT_PROMOTED` and has a rollback snapshot.
- Unit tests: **6 passed** using `python -m unittest discover -s tests -v`.
- CLI execution: **exit code 0** using `python -m semantic180.medusa_runtime --term-id TERM-001 --route MEDUSA_001,MEDUSA_002 --center-hint MEDUSA_002 --context-id demo-context-001 --candidate-priority 0.6 --output runs/semantic180-probe.json`.
- Runtime trace snapshot SHA-256: `98848d5b64267a1c1b7fe4eac61b872aea8fa01ee11db79d10c2e412a4d05594`.

## Not yet implemented / not claimed

- No semantic purpose or source mapping is established for the 175 expanded medusae.
- No validated semantic-weighting mechanism or learned center-selection algorithm exists in this increment.
- No fixed-versus-dynamic semantic evaluation has been performed.
- No source text extraction or independent validation against the scanned book was performed.
- The 14 baseline records are provisional gate shells, not proof of 14 operational medusa neural-server clusters.
- No Network-48 or Kraken connection was attempted.
- No canonical source was changed; no merge to `main`; no external deployment.

## Acceptance assessment

The structural registry and one source-bounded, multi-medusa probe are implemented and locally tested. The full semantic-learning and adaptive-network acceptance criteria in directives 15 and 16 are **not yet met**. This report therefore remains `PARTIAL`, not `PASS`.

# Semantic 180 — 175 Medusa structural runtime (branch prototype)

**Status:** `PARTIAL` — executable structural probe; no semantic network or learning result claimed.  
**Target branch:** `model2/semantic-180-architecture-v0.1`  
**Scope:** non-canonical, branch-only implementation.

## Implemented in this increment

- A registry with exactly 175 stable IDs (`MEDUSA_001` … `MEDUSA_175`).
- The 14-gate provisional baseline retained separately as `MEDUSA-01` … `MEDUSA-14`.
- The 175 source-term records retained as a separate layer, with exact source paths and gate membership from `milaot-hahigayon/INDEX.md`.
- No inferred term-to-expanded-medusa or baseline-to-expanded-medusa mappings.
- Every expanded unit remains `PROPOSED` / `UNRESOLVED`; no domain purpose is invented.
- A reusable server pipeline: ingress, term lookup, evidence, router, center selector, state ledger and egress.
- A two-medusa structural probe that passes an opaque, source-referenced request through an explicitly supplied route.
- Caller-selected center proposals and routing-priority candidate state are versioned as `PROPOSED_NOT_PROMOTED`; rollback is available.
- Deterministic replay and contract tests.

## Explicit non-claims

- The 175 entries are not 175 semantically designed or operational medusae.
- The 14 baseline entries are provisional gate shells, not 14 verified neural servers.
- The routing-priority value is a structural experiment parameter, not a validated semantic weight.
- The center is supplied by the caller in this probe; it is not learned or inferred.
- The source term wording is not revalidated against the scanned book by this increment.
- No external neural service, Network-48 or Kraken transport is connected.

## Run

From the repository root:

```bash
python -m unittest discover -s tests -v
python -m semantic180.medusa_runtime \
  --term-id TERM-001 \
  --route MEDUSA_001,MEDUSA_002 \
  --center-hint MEDUSA_002 \
  --context-id demo-context-001 \
  --candidate-priority 0.6 \
  --output /tmp/semantic180-probe.json
```

The command reads the indexed term file and emits a trace. It does not return or rewrite the source text.

## Registry counts

| Layer | Count | Status |
|---|---:|---|
| Source term records | 175 | `INDEXED`; source text not revalidated here |
| Preserved 14-gate baseline shells | 14 | `SPECIFIED` / `PROVISIONAL_GATE_SHELL_ONLY` |
| Expanded medusa identities | 175 | `PROPOSED` / `UNRESOLVED` |
| Semantic mappings to expanded layer | 0 | `UNRESOLVED_NO_MAPPING_ASSERTED |
| Semantic neural implementations | 0 | Not claimed |

See `data/medusa_registry.v1.json` and `diagrams/semantic180-175-medusa-structural-runtime.mmd`.

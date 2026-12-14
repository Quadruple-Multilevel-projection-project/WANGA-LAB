# Provenance, epistemic status and no-overwrite rules

## Source tags

| Tag | Scope |
|---|---|
| `GR-SRC` | Greek mathematical sources |
| `IN-AR-SRC` | Indian/Arabic numeral and algebraic transmission sources |
| `SY-IE-SRC` | Ibn Ezra / Sefer Yetzirah / Saadia source family — each work still needs its own locator |
| `MAIM-SRC` | Maimonides source family |
| `ABUL-SRC` | Abulafia source family |
| `ARI-SRC` | Ari / Etz Chaim source family |
| `180S-MOD` | modern Semantic 180 proposal or construction |

A combined tag does not mean the sources agree or that a historical synthesis has been proven. Each claim must identify its actual work, edition, locator and quoted/extracted span.

## Claim status

- `SOURCE_VERIFIED`: checked against an identified primary/critical source and exact locator.
- `DIRECT_EXTRACTION`: faithful extraction; source verification may still be pending.
- `INTERPRETATION`: an explanation derived from source material.
- `HYPOTHESIS`: testable proposed relation.
- `PROPOSAL`: architecture or implementation design.
- `ANALOGY_ONLY`: comparison without identity/equivalence claim.
- `NOT_IMPLEMENTED`: design exists, code does not.
- `TESTED`: a reproducible test ran and evidence is attached.
- `VERIFIED`: independent review supports the stated bounded claim.
- `UNKNOWN`: insufficient evidence; must not be silently replaced.

## Required claim fields

claim_id, exact_statement, source_id, work, edition, locator, source_span, extraction_method, interpretation, scope, relation_type, status, reviewer, version, supersedes (optional, never delete predecessor).

## Relation status

A relation can be SOURCE_EXPLICIT, FORMALLY_DERIVED, INTERPRETIVE, HYPOTHETICAL, ANALOGICAL, CONTRADICTED, or UNKNOWN. Direction, participants and domain are mandatory.

## No-overwrite protocol

1. Preserve the source record unchanged.
2. Create a new version or additive record for every correction.
3. Link old and new records with `supersedes` / `corrects`, never erase lineage.
4. Keep contradictory readings side by side until source review resolves them.
5. Never promote a diagram or computation to source authority.
6. If a conversion cannot preserve a distinction, record the loss and block promotion.
7. Human project owner retains final decision authority.

# Neural Johnson Repository Graph — Seed v0.1

Status: ARCHITECTURE_SEED / READ_ONLY_DISCOVERY. This is an additive pipeline beside the existing Logic Fractal Wiki workflow. It does not replace `logic_wiki/data/articles.json`, mutate FEK, publish Wix content, or merge repositories.

## Purpose

Create one configurable graph across:
- Git repositories and their file trees;
- Wix Headless publication surfaces;
- existing Logic Wiki article IDs and source references;
- topic clusters for source-led research, including Kabbalah-related corpora;
- reusable repository compositions (profiles) that can be regenerated as repositories and sources are added.

## Canonical boundaries

1. GitHub is the source of code, schemas, manifests, evidence and workflow definitions.
2. Wix is a publication/integration surface. A Wix URL is not evidence that its content is current or semantically verified.
3. Logic Wiki remains the existing knowledge-article graph. This pipeline writes a bridge/export; it does not rewrite article definitions.
4. Repository membership, shared paths, tags and similarity are navigation/composition metadata, not proof of semantic identity or entailment.
5. Every discovered item retains its URL, source repository, ref/branch, retrieval status and observed timestamp. Failed retrieval remains UNKNOWN.
6. No automatic merge, deletion, rename, publication, FEK/REL change or status promotion.

## Four architecture clusters (initial grouping, not a claim that only four repositories exist)

- SEMANTIC_CORE: WANGA-LAB (canonical research/engineering source) and its declared mirror candidate.
- NEURAL_LOGIC: -logicl-neural-order and logic-wiki / neural-wikipedia integration points.
- GOVERNANCE_KERNEL: ARK-KERNEL-OVERSIGHT and governance/control references.
- RESEARCH_CORPORA: ARTIFICAL-LOGICAL-ORDERS, AI231.meta.io, Qualia and MNM.

The source registry contains eight repository records. Mirror equivalence is not presumed; it must be proven by commit/tree comparison.

## Pipeline

`source registry → repository/Wix discovery → normalized nodes → typed provenance edges → configurable compositions → Logic Wiki bridge → validation report`

Output files:
- `repository-graph.json`: nodes, edges, retrieval observations.
- `compositions.json`: profile-specific subgraphs and membership explanations.
- `logic-wiki-bridge.json`: stable article IDs and unresolved source-reference links.
- `run-report.json`: counts, failures, unknowns and warnings.

## Run locally

```bash
python3 neural_johnson_repository_graph/scripts/build_graph.py --root .
```

Network discovery is best-effort and read-only. Missing access, HTTP errors and unknown branch/tree state are recorded; they are never replaced with guessed content.

## Daily cycle

`.github/workflows/neural-johnson-repository-graph.yml` runs once per day at 12:00 Asia/Jerusalem. GitHub Actions cron is UTC, so the workflow checks local Jerusalem time on both seasonal UTC slots and executes only when the local hour is 12. The workflow is read-only and stores its output as a GitHub Actions artifact. It does not push generated graph data back to main.

## Kabbalah / source-research topic packs

The initial topic taxonomy is an intake index only:
- ABULAFIA_COMBINATION: Abulafia, letter combination, permutation, vocalization, gematria.
- SEFER_YETZIRAH: Sefer Yetzirah, letters, gates, 231 gates.
- ETZ_CHAIM_LURIANIC: Etz Chaim, sefirot, partzufim, tzimtzum, reshimu.
- MOREH_NEVUKHIM: Guide for the Perplexed, maqom/place, levels of being.
- RAMCHAL: Ramchal, logical units and source passages.
- RASHASH: Rashash, structural patterns and resolution levels.
- MILOT_HAHIGAYON: terms of logic, definition, predication, contradiction, syllogism.
- ASTRONOMY_CALENDAR: seven planets, zodiac, eclipse plane, calendar cycles and intercalation.

A topic tag only routes a source for review. It does not assert equivalence between traditions or validate any proposed mapping.

## Integration contract

The bridge exposes stable `article_id`, `source_refs`, `relation_ids` and article URL fields from the existing catalog. The graph may suggest candidate cross-links, but only a source-backed, typed relation may be written into the canonical article catalog after review. No Wix write credential is used by this workflow.

## Known blockers

- Wix connected read/write credentials are not available to GitHub Actions; only public HTTP reachability can be sampled here.
- The 12 noon schedule is implemented in GitHub Actions with a local-time guard; ChatGPT recurring automation cannot promise an exact recurring time.
- The previously reported 8-repository list is a seed inventory, not proof that it is complete.
- Kabbalah source content must be ingested from the actual primary texts / verified scans before definitions or relations are promoted.


## Cross-repository ecosystem index

- [Hebrew repository/application integration catalog](../docs/ecosystem/SEMANTIC180_REPOSITORY_INTEGRATION_CATALOG_V1_HE.md)
- [English repository/application integration catalog](../docs/ecosystem/SEMANTIC180_REPOSITORY_INTEGRATION_CATALOG_V1_EN.md)

The catalog is a navigation bridge only. Repository membership, links, tags, and similarity do not establish semantic identity, ownership, entailment, or completed integration. Proposed connections require typed provenance edges and owner review.

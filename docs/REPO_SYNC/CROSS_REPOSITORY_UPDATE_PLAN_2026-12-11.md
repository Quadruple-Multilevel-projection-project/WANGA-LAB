# Cross-Repository Update Plan — 2026-12-11

Status: DISCOVERY_COMPLETE_FOR_NAMED_SOURCE_SET / IMPLEMENTATION_PARTIAL
Canonical coordination repository: Quadruple-Multilevel-projection-project/WANGA-LAB
Working branch: codex/vitruvius-knowledge-graph-v1
Pull request: https://github.com/Quadruple-Multilevel-projection-project/WANGA-LAB/pull/193

## Scope rule

"All repositories" is not interpreted as every repository visible to the GitHub connection. The connected account exposes many unrelated upstream mirrors, forks, samples, and experiments. This update covers the eight repositories explicitly named in the existing `SEMANTIC180_GIT_SOURCE_MANIFEST_2026-12-10.json`. No repository is modified merely because it is accessible.

## Canonical architecture

WANGA-LAB is the canonical source for:
- architecture contracts and integration boundaries;
- Neural Wikipedia schema and graph;
- Semantic180 evidence/provenance contracts;
- Vitruvius architecture-description and lineage-selection specification;
- source inventory and cross-repository coordination.

Vitruvius is treated as a technical architecture-description method: components, interfaces, dependencies, composition, lineage, compatibility, constraints, and validation. Historical Vitruvius graph material is archival input, not canonical truth and not copied forward without review.

## Repository disposition

| Repository | Role recorded in source manifest | Update disposition |
|---|---|---|
| Quadruple-Multilevel-projection-project/WANGA-LAB | Primary Wix inventory, architecture, and research source | CANONICAL_UPDATE_TARGET. Changes are made on the working branch and reviewed through PR #193; no direct main writes. |
| AmbassadorOv/WANGA-LAB.-01 | Repository mirror / parallel copy; matching Wix source paths were found | MIRROR_RECONCILIATION_REQUIRED. Compare against canonical paths and preserve mirror-specific work before syncing. No blind overwrite. |
| AmbassadorOv/ARTIFICAL-LOGICAL-ORDERS | Searched; no Wix/sitemap/site-manifest paths found | HOLD_FOR_CONTENT_REVIEW. Do not inject Wix/Neural Wiki files without confirming its distinct purpose and interfaces. |
| Quadruple-Multilevel-projection-project/AI231.meta.io | Searched; no Wix/sitemap/site-manifest paths found | INTERFACE_REVIEW_REQUIRED. Treat as a separate site/publication surface; only add a minimal pointer after reviewing its site contract. |
| Quadruple-Multilevel-projection-project/-logicl-neural-order | Experimental PyTorch code; source inventory explicitly says do not modify pending source/constraint mapping and tests | READ_ONLY_HOLD. No edits until the architecture is mapped to its implementation and test evidence. |
| Quadruple-Multilevel-projection-project/ARK-KERNEL-OVERSIGHT | Searched; no Wix/sitemap/site-manifest paths found; low signal | READ_ONLY_HOLD. Inspect tree/branches before proposing any integration. |
| AmbassadorOv/Qualia | Searched; no Wix/sitemap/site-manifest paths found | HOLD_FOR_CONTENT_REVIEW. No speculative integration. |
| Quadruple-Multilevel-projection-project/MNM | Searched; no Wix/sitemap/site-manifest paths found | HOLD_FOR_CONTENT_REVIEW. No speculative integration. |

## Required per-repository update sequence

1. Read repository-specific instructions, default branch, open branches/PRs, and current tree.
2. Identify the repository's actual responsibility and canonical artifacts.
3. Compare its interfaces with the WANGA-LAB contracts.
4. Propose the smallest repository-specific change; never copy the whole canonical repository into a satellite.
5. Work on a dedicated branch and PR. Never write directly to main.
6. Add source links, relation types, status, owner, and validation evidence.
7. Run repository-specific tests and verify the resulting diff.
8. Update this coordination record only after the repository action is evidenced.

## Cross-repository data contract

Every shared artifact must carry:
- stable artifact ID and schema/version;
- canonical repository and path;
- source/provenance references;
- relationship type and direction;
- scope and applicability boundary;
- epistemic/implementation status;
- validation/test evidence;
- supersedes/superseded-by links when applicable.

Allowed evidence statuses remain distinct: SOURCE_OBSERVED, EXTRACTED, INTERPRETATION, HYPOTHESIS, SPECIFIED, PLANNED, BUILT, PROTOTYPED, TESTED, VERIFIED, UNKNOWN, and REJECTED. Do not collapse these states.

## Known blockers

- The existing source manifest is dated 2026-12-10 and explicitly says live revalidation is pending.
- The existing repository inventory is a bounded scan, not proof that every accessible repository has been examined.
- The 2026-11-15 inventory reports 63 accessible repositories and a 10-repository scan batch; it is not a complete current integration map.
- The current connected-repository search confirms WANGA-LAB and several related candidates, but does not justify blanket edits to all accessible repositories.
- The Rashash/Ramchal primary-source corpus and Vitruvius passage-level source audit remain separate research tasks. Architecture analogies do not establish historical attribution.

## Completion criteria

A repository is "updated" only when a repository-specific commit exists on a non-main branch, the diff is reviewed, relevant tests pass (or the absence of tests is recorded), and a PR or equivalent review artifact is linked. A central plan or pointer alone does not count as updating that repository.

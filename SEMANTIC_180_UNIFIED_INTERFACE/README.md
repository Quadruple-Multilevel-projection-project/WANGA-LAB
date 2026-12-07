# Semantic 180° — Unified Bilingual Interface
**Owner:** Model 1 / Architecture  
**Version:** 0.1 provisional pseudo-prototype  
**Status:** DRAFT — directory prototype only; not a live integration hub  
**Languages:** English / Hebrew (RTL/LTR)

## Purpose
Provide one bilingual entrance to the distributed Semantic 180 website portfolio. The shared interface is a navigation and registry layer, not an authority over source meaning and not a replacement for each site's own content or governance.

## What exists in this build
- Responsive single-page HTML interface.
- English/Hebrew language switch with direction switching (LTR/RTL).
- Search/filter across the registered site cards.
- Six Wix sites verified in the connected Wix account on 2026-12-07, each linked to its known published URL.
- A visible distinction between the user's stated 500-site portfolio target and the six currently verified Wix sites.
- Six interface segments: site registry, semantic navigation, bilingual presentation, evidence/provenance, cross-site links, review/handoff.
- Explicit boundary notice: no data synchronization, semantic graph connection, or publication workflow is claimed.

## Site inventory boundary
The connected Wix account returned six published Wix sites. These are the only site records populated in `site_registry.json`. The 500 count is a project target supplied by the user, not a verified count of existing sites. The remaining 494 target slots are not site records and are not fabricated.

## Verified site records
| Site | Published URL | Site ID | Content/semantic role |
|---|---|---|---|
| Semantic 180 Portal | https://headless-wyonleurfce-artsemcontract-140e.wix-site-host.com/ | 945bc639-edbe-4f3f-bdfb-0249f236e5b5 | Not audited |
| Semantic 180 Architecture | https://headless-sftzcjfbeqf-artsemcontract-140e.wix-site-host.com/ | 9b0a2000-a220-4598-bbca-ef737c546e0c | Not audited |
| Semantic 180 — Deep | https://headless-eupdkpbdxje-artsemcontract-140e.wix-site-host.com/ | e82194f1-7869-466a-b147-ac5b7df130cd | Not audited |
| Semantic 180 — Cognitive | https://headless-vnhwnrbkdkx-artsemcontract-140e.wix-site-host.com/ | 23515e72-61ba-4dcb-a57b-be3f42e60488 | Not audited |
| Semantic 180 — Makom | https://headless-tgutaeonmvt-artsemcontract-140e.wix-site-host.com/ | d38d52d4-8d89-465d-a185-6e8fb1eeb075 | Not audited |
| Drift AI Lab | https://headless-ywaspxfmdij-artsemcontract-140e.wix-site-host.com/ | 111480c8-47ff-4f31-a454-e6f8659ae49f | Not audited |

## Interface segments and intended function
1. **Site registry:** stable site ID, canonical URL, owner, version, language, semantic scope, publication and verification state.
2. **Semantic navigation:** search and navigation by source, term, chapter, gate and project layer; do not merge meanings merely because labels match.
3. **Hebrew/English:** interface translation and direction switch; quotations and source labels retain their source language.
4. **Evidence/provenance:** each semantic assertion should resolve to source, locator, version/hash and epistemic/verification status.
5. **Cross-site links:** explicit typed relations between site records; distinguish source-backed relations from proposed or unresolved relations.
6. **Review/handoff:** a reviewable public-facing demonstration boundary for future institutional presentation; it does not grant approval or canonical write authority.

## Source-first and anti-drift constraints
- Source precedes interpretation.
- Each site's content and semantic scope must be audited before classifying it.
- Same title or term does not prove same meaning.
- Proposed links are not semantic facts.
- Unknown site content remains UNKNOWN; no synthetic descriptions are promoted to facts.
- The portal cannot rewrite canonical definitions or source content.
- No collector or site component receives canonical write privileges.
- Publication, cross-site synchronization and production integrations require separate verified authorization.

## What this prototype does not yet do
- It does not enumerate or connect 500 verified sites.
- It does not ingest the full content of the six Wix sites.
- It does not implement a semantic search backend, vector database, graph store or cross-site synchronization.
- It does not connect the 14 medusot, the 48-node internal network or Kraken 0.7.
- It does not authenticate users or enforce per-site permissions.
- It does not validate semantic equivalence or correctness.
- It does not publish changes to the existing Wix Portal site.

## Acceptance tests for v0.1
- [x] Six known Wix site URLs and IDs represented in registry.
- [x] Every site card links to its exact published URL.
- [x] Language switch updates labels and RTL/LTR direction.
- [x] Search filters site cards.
- [x] 500 target is explicitly distinguished from six verified sites.
- [x] Unverified content and integration claims are visibly qualified.
- [ ] Manual browser test in desktop and mobile browsers.
- [ ] Source/content audit for all six Wix sites.
- [ ] Import of the authoritative 500-site inventory.
- [ ] Semantic graph and evidence API integration.
- [ ] Institutional review and publication approval.

## Next execution sequence
1. Obtain the authoritative list of 500 sites (stable ID, URL, owner, purpose, source corpus, language, access and publication status).
2. Audit the six existing Wix sites and map their real content to source-backed scopes.
3. Load the full inventory in batches, preserving missing/duplicate/redirected/unauthorized states.
4. Implement source-backed cross-site relations and search.
5. Connect the 14-medusa pseudo-prototype through a typed read-only adapter.
6. Add the 48-node network and Kraken only after their interface contracts are verified.
7. Review the demo and obtain explicit publication approval.

## Reproduction
Open `index.html` in a modern browser. No build step, external library, API key or backend is required. All six site cards are static registry entries in this prototype.

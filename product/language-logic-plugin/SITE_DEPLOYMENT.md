# Language Logic Engine — Deployment Record

## Public site

- Live: https://headless-uzqpabmhmpr-artsemcontract-140e.wix-site-host.com
- Wix dashboard: https://manage.wix.com/dashboard/1a02cc2d-23ed-4b3c-bfa2-51395be174bd
- Hosting: Wix static/headless site; deployed file set contains `index.html`, `assets/styles.css`, `assets/app.js`, and `README.md`.
- Site purpose: product explanation and Innovation Authority presentation, with an explicitly manual/illustrative sentence annotation walkthrough.
- Update 0.2: adds a source-example panel based on the uploaded `Master_Preface_Consolidated.xlsx`, showing the five Gate 13 linguistic entries and the file's mapping to Gates א׳, ב׳, ו׳, ח׳. The page labels this as content from a consolidated work file, not verification against the full original book edition.

## Source archive

The current deployment source archive is supplied separately as `language-logic-site-v0.2.zip`. SHA-256:

`228f5e46b45dd55bede5161817f33821f2eafb72a0968248cf8d29487fa5e3d0`

Individual source hashes:

| File | SHA-256 |
|---|---|
| `index.html` | `2480c5de190c655533b50082faedc8d7733551e7693c3f2672e5d2b48ab838ac` |
| `assets/styles.css` | `78af3f6a563bfec3e26b38512940273fcf938a4a74698cb580c0f5d2dedcf6d9` |
| `assets/app.js` | `b44b8109c29b440a2ef1496538449d541b5d33f74b15aafea81e55b875f6c8cc` |

## Verification performed

- JavaScript syntax check: `node --check assets/app.js` — passed.
- HTML parser check — passed.
- Wix upload response — published successfully; site files now reflect update 0.2.
- Wix preview panel — refreshed successfully after update.
- Browser-level interactive test against the live URL — not performed in this run.

## Important boundary

The interactive demo performs whitespace tokenization and manual user annotation. It does not execute the Book of Logic rules or claim automatic language analysis. The WANGA-LAB symbolic kernel remains a separate bounded prototype without a natural-language adapter.

## Architecture map

CloudMindMaps: https://cloudmindmaps.app/m/MtqMb-QuaKwyNmrB

## GitHub review

Draft PR: https://github.com/Quadruple-Multilevel-projection-project/WANGA-LAB/pull/184

PR #183 (Semantic 180 diagram neural hub) remains separate and untouched.

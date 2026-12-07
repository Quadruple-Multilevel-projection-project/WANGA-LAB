# Language Logic Engine — Deployment Record

## Public site

- Live: https://headless-uzqpabmhmpr-artsemcontract-140e.wix-site-host.com
- Wix dashboard: https://manage.wix.com/dashboard/1a02cc2d-23ed-4b3c-bfa2-51395be174bd
- Hosting: Wix static/headless site; deployed file set contains `index.html`, `assets/styles.css`, `assets/app.js`, and `README.md`.
- Site purpose: product explanation and Innovation Authority presentation, with an explicitly manual/illustrative sentence annotation walkthrough.

## Source archive

The deployment source archive is supplied separately as `language-logic-site.zip`. SHA-256:

`801abe636e3a30f607291dad3c996c8fccb6fd5b64bf8558bf1d133d119f0c49`

Individual source hashes:

| File | SHA-256 |
|---|---|
| `index.html` | `722b0e5a33ee9152cbe625cd3122eba51a5768a8c646f6e51ff8ed9acba36ef0` |
| `assets/styles.css` | `4bc43133a67e7a36b9523e45263408bc88d042d68648688dcca59e150b7b6fc9` |
| `assets/app.js` | `b44b8109c29b440a2ef1496538449d541b5d33f74b15aafea81e55b875f6c8cc` |

## Verification performed

- JavaScript syntax check: `node --check assets/app.js` — passed.
- HTML parser check — passed.
- Wix upload response — published successfully.
- Wix preview panel — opened successfully.
- Browser-level interactive test against the live URL — not performed in this run.

## Important boundary

The interactive demo performs whitespace tokenization and manual user annotation. It does not execute the Book of Logic rules or claim automatic language analysis. The WANGA-LAB symbolic kernel remains a separate bounded prototype without a natural-language adapter.

## Architecture map

CloudMindMaps: https://cloudmindmaps.app/m/MtqMb-QuaKwyNmrB

## GitHub review

Draft PR: https://github.com/Quadruple-Multilevel-projection-project/WANGA-LAB/pull/184

PR #183 (Semantic 180 diagram neural hub) remains separate and untouched.

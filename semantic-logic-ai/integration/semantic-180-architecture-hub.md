# Semantic 180 Architecture Hub integration

Live Wix destination: https://headless-ncrjkselydk-artsemcontract-140e.wix-site-host.com/

The 175-Medusot layer is integrated additively into the existing hub. Existing files and sections were preserved; the homepage navigation and a new `medusot-layer` section were extended, and new static pages were added.

## New routes
- `introduction-medusot.html` — introduction to the layer
- `medusot-index.html` — index of stable Medusa identifiers
- `medusot/medusa-001.html` … `medusot/medusa-175.html` — individual unit pages
- `gates/gate-01.html` … `gates/gate-14.html` — gate placeholders awaiting source reconciliation

## Evidence status
The identifiers are architectural placeholders, not verified names or definitions. The complete master source for the 175 Medusot names and the 14 chapter titles must be reconciled before assigning semantics or relations. Unresolved fields remain explicitly marked `UNRESOLVED`.

## Diagram
```mermaid
flowchart TB
  SRC["Verified primary sources"] --> G["14 logical gates"]
  G --> M["175 stable Medusa IDs"]
  M --> R["Typed relations + provenance"]
  R --> V["Boundary and evidence validation"]
  V --> CORE["Semantic 180 Core"]
  CORE --> APP["Transcription · Translation · Search · API"]
```

## Preservation rule
Wix upload used additive mode (`replaceAll: false`). Existing homepage, app.js, styles.css, language-anchor.html and place-identity-drift.html were not deleted or replaced except the homepage's intentional navigation and integration-section edit.

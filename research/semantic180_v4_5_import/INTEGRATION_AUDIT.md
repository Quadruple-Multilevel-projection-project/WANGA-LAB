# Integration Audit — S180 v4.5 / Nodes 061–070

**Status:** INITIAL AUDIT · ADDITIVE OVERLAY · SOURCE COLLATION PENDING

## Archive inspection

The supplied archive contains 16 files, including:

- `S180_UNIFIED_v4.5.json` — 70 nodes, 140 edges.
- `06-Neural-Graph-Index/NEURAL_NODE_INDEX_001_070.md`.
- `gates/Gate-6-Execution-61-64.md`.
- `gates/Gate-7-Recursion-and-MetaMath-47-60-65-70.md`.
- `verification/epistemic_boundary_guard.py`.
- `verification/horoscope_t0_dynamic_edges.py`.
- `.github/workflows/s180_pipeline.yml`.

The existing epistemic boundary guard passed against the extracted archive JSON: 70 nodes, edges, hashes, and plane-separation constraints passed.

## Important baseline differences

The user's proposed node descriptions are not identical to the archive's existing node metadata. These differences are preserved rather than reconciled silently.

| Node | Existing archive source tag | User-supplied term / source | Treatment |
|---|---|---|---|
| NODE_061 | `[IBN-SRC]` | `[ARI-SRC]` — צמצום האור האמצעי / החלל הפנוי; עץ חיים, שער א׳, ענף ה׳ | Keep both in separate baseline/overlay layers |
| NODE_062 | `[SYS-ARCH]` | `[ARI-SRC]` — קו יושר וגולגלתא (א״ק); שער ההקדמות, הקדמות א׳–ו׳ | Keep both in separate baseline/overlay layers |
| NODE_063 | `[FOR-MOD]` | `[ARI-SRC]` — עקודים (כלי אחד לעשרה אורות); שער ההקדמות, דרושי א״ק, עקודים ונקודים | Keep both in separate baseline/overlay layers |
| NODE_064 | `[TXT-SRC]` | `[ARI-SRC]` — הכאה והסתלקות (אור מקיף ואור פנימי); עץ חיים, שער א׳, ענף ה׳; שער ההקדמות | Keep both in separate baseline/overlay layers |
| NODE_065 | `[ARI-SRC]` | `[ARI-SRC]` — נקודים (כלים נפרדים) | Term and source description are extended in overlay |
| NODE_066 | `[ABU-SRC]` | `[ARI-SRC]` — שבירת הכלים | Preserve source-tag conflict explicitly |
| NODE_067 | `[RMB-SRC]` | `[RASHASH-SRC candidate]` — השתלשלות העולמות והפרצופים (א״ק ואבי״ע); הקדמת רחובות הנהר לרש״ש, דפים ב׳–י״ג | Candidate tag only; not added to canonical tag enum |
| NODE_068 | `[IBN-SRC]` | `[RASHASH-SRC candidate]` — התלבשות פרטית וכללית; הקדמת רחובות הנהר לרש״ש, דפים ב׳–י״ג | Candidate tag only; not added to canonical tag enum |
| NODE_069 | `[SYS-ARCH]` | `[TORAT-CHACHAM-SRC candidate]` — בירור הניצוצין ותיקון הכלים; תורת חכם | Candidate tag only; exact textual loci pending |
| NODE_070 | `[FOR-MOD]` | `[RASHASH-SRC / TORAT-CHACHAM-SRC candidates]` — יחודים והמשכת המוחין; הקדמת רחובות הנהר (ב׳–י״ג); תורת חכם | Candidate tags only; exact textual loci pending |

## Edge model conflict

The archive graph has 140 edges and a canonical linear navigation chain in the flat node index. The user-supplied graph adds a domain-specific directed topology among nodes 061–070 and a terminal `ROOT_SYNC` target.

These are different graph layers. The proposed topology is stored separately in `ARI_SRC_NODES_061_070.overlay.json`; the archive's 140-edge graph is not modified by this commit.

**Specific edge discrepancy found in the supplied node list:** `NODE_067.edges_in` lists `NODE_062`, but `NODE_062.edges_out` lists only `NODE_063` and `NODE_064`. The Mermaid view is generated from `edges_out` and therefore does not draw `NODE_062 → NODE_067`. The validator intentionally fails closed on this mismatch; no edge has been added or removed to make the lists agree.

## Source verification requirements

1. Recover exact source loci for every proposed textual term.
2. Separate direct quotations from headings, paraphrases, editorial additions, and engineering labels.
3. Preserve orthographic differences (including בחי׳ / בבחינת, ערך / בערך, added letters, parentheses, square brackets, and omissions) in a dedicated collation ledger.
4. Do not treat `RASHASH-SRC` or `TORAT-CHACHAM-SRC` as established canonical tags until their schema migration is reviewed.
5. Do not treat a conceptual edge as a source-derived relation unless the source wording supports it.

## Import completion gate

This first integration slice is not a completed archive import. Completion requires all 16 archive files to be committed under a declared path, byte/parse checks, validation of the node overlay, and a successful CI run.

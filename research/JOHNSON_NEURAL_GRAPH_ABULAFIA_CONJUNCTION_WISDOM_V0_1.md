# Johnson Neural Graph — Abulafia Conjunction Wisdom: Source-Bounded Graph Update

**Document ID:** WANGA-JN-ABULAFIA-CONJUNCTION-001  
**Version:** 0.1.0  
**Status:** SOURCE-BOUNDED EXTRACTION / ATTRIBUTION REVIEW PENDING  
**Branch:** `research/abulafia-johnson-neural-graph-v0-1`  
**Parent:** `JOHNSON_NEURAL_GRAPH_SEMANTIC_LAYER_FORMATION_V0_1.md`

## 1. Correction to the previous graph mapping

The previous formulation that placed Abulafia's conjunction practice as merely "material" mapped into the 175 logical concepts is incomplete and risks collapsing distinct systems.

The graph must distinguish at least two independently described conjunction traditions:

1. **Sefer Yetzirah / Lurianic conjunction references** — including the passage in *Etz Chaim*, Gate 3, Chapter 2, which calls the permutations of the twenty-two letters "חכמת הצירוף" and connects them in that passage to correspondences among limbs and configurations of the Partzufim.
2. **Abulafia's conjunction method** — presented in the supplied *Otsar*, Part I, pp. 32–33 passage as a distinct wisdom whose completion requires joining knowledge associated with *Sefer Yetzirah* and *Guide of the Perplexed*. The passage explicitly says the resulting wisdom is "אחת מיוחדת" and "התכלית האחרונה".

These are **not to be merged into one node or treated as interchangeable methods**. The shared term "צירוף" is not sufficient evidence of identity, common operators, or historical derivation.

## 2. Primary-source evidence recorded

### A. Abulafia — supplied *Otsar*, Part I, pp. 32–33

The supplied passage makes three source-level statements relevant to this graph:

- The work being composed is said to include many matters and not to be a commentary on *Sefer Yetzirah* alone.
- Knowledge of the Name is said not to be attainable from *Sefer Yetzirah* alone, nor from *Guide of the Perplexed* alone.
- The two kinds of knowledge, and their wisdoms, are to be joined into "חכמה אחת מיוחדת".

**Short source quotation:**  
> "עד שתחוברנה שתי הידיעות של שני הספרים האלה יחד והחכמות שתיהן אל אחת מיוחדת"

**Second short quotation:**  
> "הספר שאני מחבר בו ספרתי לך ענינו, הוא שיכלול ענינים רבים, לא פירוש על ספר יצירה בלבד."

**Citation record:** `SRC-ABULAFIA-OTSAR-I-32-33`  
Bibliographic status: the supplied excerpt identifies the work as *אוצר*, חלק א׳, pp. 32–33. Edition, editor, publication details, and stable public scan/URL have **not yet been independently verified**. Preserve the page citation as user-supplied source data pending bibliographic verification.

### B. Lurianic passage — *Etz Chaim*, Gate 3, Chapter 2

The user supplied the Wikisource text at:
https://he.wikisource.org/wiki/עץ_חיים/שער_ג/פרק_ב

The passage states:
> "וזהו ענין חכמת הצירוף כ"ב אותיות א"ב, אל"ף עם כולם וכולם עם אל"ף"

In its immediate context, the passage links the letter-combination discussion to the meeting of limbs across the five Partzufim and their unequal correspondences.

**Citation record:** `SRC-ETZ-CHAIM-G3-C2`  
Status: source text supplied in conversation; edition-level collation not performed.

## 3. New graph entities

| ID | Label | Entity type | Epistemic status |
|---|---|---|---|
| `JN-TRAD-SEFER-YETZIRAH-LURIANIC-LETTER-COMBINATION` | צירוף כ״ב אותיות בהקשר עץ חיים | Source-described method/tradition node | SOURCE_STATEMENT |
| `JN-TRAD-ABULAFIA-CONJUNCTION-WISDOM` | חכמת הצירוף של אבולעפיה | Distinct wisdom/method node | SOURCE_STATEMENT |
| `JN-ABULAFIA-JOINT-KNOWLEDGE-OPERATOR` | חיבור שתי הידיעות והחכמות לאחת מיוחדת | Method-level composition claim | SOURCE_STATEMENT |
| `JN-SOURCE-OTSAR-I-32-33` | אוצר, חלק א׳, עמ׳ 32–33 | Source-span node | USER_SUPPLIED_SOURCE_PENDING_BIBLIOGRAPHIC_VERIFICATION |
| `JN-SOURCE-ETZ-CHAIM-G3-C2` | עץ חיים, שער ג׳, פרק ב׳ | Source-span node | USER_SUPPLIED_SOURCE_TEXT |

## 4. Typed relations

The following edges are authorized as source-bounded textual relations:

- `JN-TRAD-ABULAFIA-CONJUNCTION-WISDOM` — `SUPPORTED_BY` → `JN-SOURCE-OTSAR-I-32-33`
- `JN-ABULAFIA-JOINT-KNOWLEDGE-OPERATOR` — `DESCRIBED_IN` → `JN-SOURCE-OTSAR-I-32-33`
- `JN-TRAD-SEFER-YETZIRAH-LURIANIC-LETTER-COMBINATION` — `SUPPORTED_BY` → `JN-SOURCE-ETZ-CHAIM-G3-C2`
- `JN-ABULAFIA-CONJUNCTION-WISDOM` — `DISTINCT_FROM_IN_THIS_SOURCE_DESCRIPTION` → `JN-TRAD-SEFER-YETZIRAH-LURIANIC-LETTER-COMBINATION`

The last edge records a **non-equivalence constraint for this graph model**: the supplied Abulafia passage describes a distinct combined wisdom, while the *Etz Chaim* passage describes its own letter-combination framework. It does not, by itself, prove that the traditions have no historical influence or shared antecedents.

## 5. Composition model — do not flatten the sources

Represent the Abulafia passage as a source-described synthesis:

`Knowledge(Sefer Yetzirah) + Knowledge(Guide of the Perplexed) -> One distinct wisdom`

This is a faithful structural summary of the passage, **not** a claim that the two books are simply concatenated, that either source is exhausted by the method, or that the operation has already been formally reconstructed.

The node must remain separate from:
- the twenty-two-letter permutation method described in *Etz Chaim*, Gate 3, Chapter 2;
- Lurianic Partzuf/limb correspondence structures;
- later interpretations or modern mathematical/ computational analogies.

Potential interfaces may be investigated later, but no interface edge is authorized until a source span and an explicit transformation rule are recorded.

## 6. Johnson schema application

For these nodes, do not force an unsupported mapping to the five predicables.

- `belongs_to_175`: `false` for the tradition/method nodes themselves. They are not automatically members of the 175-term logical corpus.
- `maps_to_millot`: `[]` until a specific, justified mapping is established.
- `essence_constraint`: `["none"]` pending an independently sourced classification; do not assign body, soul, or intellect by analogy.
- `formation_contribution`: `"interpretation_only"` for proposed cross-tradition synthesis; `"relation"` for the source-supported textual edges.
- `epistemic_status`: use the statuses in the entity table and retain the source locator.
- `hard_veto_flags`: include `"NO_METHOD_COLLAPSE"` on both tradition nodes.

## 7. Required validation before stronger claims

1. Identify and verify the exact edition and bibliographic details of *Otsar*, Part I, pages 32–33.
2. Collate the quotation against a stable scan or critical edition.
3. Extract the surrounding sections of the Abulafia work to identify the book's declared scope and the specific operations meant by "joining".
4. Keep the *Etz Chaim* passage as a separate source record; do not use it as evidence for Abulafia's method.
5. Only then define candidate operators, inputs, outputs, and composition rules for the Abulafia method.

## 8. Change log

- Added a distinct Abulafia conjunction-wisdom node.
- Added a separate node for the letter-combination passage in *Etz Chaim*.
- Added a source-bounded composition claim based on *Otsar*, Part I, pp. 32–33.
- Added a non-equivalence constraint to prevent conflation with the Lurianic passage.
- Corrected the prior graph tendency to treat Abulafia only as content mapped into the 175 logical primitives.

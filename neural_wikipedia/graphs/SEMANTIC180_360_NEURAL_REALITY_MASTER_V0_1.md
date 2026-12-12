# Semantic 180 — 360° Neural Reality Master Graph v0.1

**Repository:** WANGA-LAB / Neural Wikipedia  
**Version:** 0.1  
**Status:** INTEGRATED_ARCHITECTURE_PROPOSAL — source-bounded and provisional  
**Branch:** model1/semantic180-360-reality-graph-v0.1

**Scope:** Connect the current project descriptions of 360° reality, total place / special place, the neural-eye persona, dual-eye logic and epistemic processing, Bat Ayin reflection, the RSG-derived knowledge path, the seven provisional Ari introductions, the separate Rashash method layer, the Jellyfish network, and Neural Wikipedia.

> This is a new master map and navigation/integration layer. It does **not** replace or modify JOHNSON_NEURAL_GRAPH_V0_1.md. The existing Johnson graph remains its own frozen research scaffold. No unverified cross-layer relation is promoted to a confirmed Johnson edge.

---

## 0. Reading and evidence contract

### 0.1 Status vocabulary

| Status | Meaning |
|---|---|
| SOURCE_DERIVED | Recorded in an inspected project document or repository file. This does not automatically mean the underlying primary work was independently verified. |
| USER_DECLARED_RULE | An explicit project rule supplied by the user. It governs project handling, not an independently proven historical claim. |
| PROVISIONAL_CORE_KEY | A temporary central reading key; open to wording changes and not a stable graph node. |
| PROVISIONAL_HYPOTHESIS | A proposed relation or interpretation that still needs source comparison. |
| DIVERGENCE | A difference between authorial or textual layers that must remain visible and unresolved. |
| UNKNOWN | The available sources do not determine the value or relation. |
| NOT_TESTED | No runtime test or measurement was performed. |

### 0.2 Rules

1. **Source before interpretation; boundary before explanation; verification before approval.**
2. Keep source meaning and Semantic 180 operational meaning in separate fields. Reusing a term does not make the two meanings identical.
3. Do not infer identity from analogy, diagram proximity, similar wording, or a shared label.
4. Do not convert an unknown into a negative claim, or a possibility into a fact.
5. Keep retina, pupil, logical processing, epistemic processing, Bat Ayin observer, and Jellyfish network as distinct architectural components.
6. A proposed relation is drawn dashed. Solid lines represent only relations expressly stated in an inspected project description or source extract; they do not assert that code has been implemented or tested.
7. The 360° scope is the project's intended scope for representing encountered realities, contexts, and changing views. It is not presented here as a proven exhaustive model of all existence.

---

## 1. Master architecture — one connected map, distinct layers

```mermaid
flowchart TB
  subgraph REALITY["360° reality and place field"]
    R360["REALITY_FIELD_360<br/>All encountered views and contexts"]
    TOTAL["TOTAL_PLACE<br/>Cumulative mirrors, contexts, events,<br/>documents, actions and outputs over time"]
    MIRRORS["VARIABLE_MIRRORS<br/>The current changing encounter"]
    SPECIAL["SPECIAL_PLACE<br/>Dynamic focal connection for this encounter;<br/>no absolute definition"]
    R360 -. "project scope" .-> TOTAL
    TOTAL --> MIRRORS
    MIRRORS -->|"yields the relevant focus in this encounter"| SPECIAL
  end

  subgraph PERSONA["Neural-eye persona"]
    RETINA["RETINA<br/>Persona structure and continuity of identity"]
    PUPIL["PUPIL<br/>Receives / identifies the required focal connection"]
    LEFT["LEFT EYE — NANO-CORE 1<br/>Logic / 175 logical terms"]
    RIGHT["RIGHT EYE — NANO-CORE 2<br/>Epistemic path / RSG-01..06"]
    CHIASM["REFLECTION / OPTIC CHIASM<br/>Cross-check logical form and epistemic material<br/>without deleting separate provenance"]
    BAT["UPPER BAT AYIN<br/>Second mind / observer"]
    SELF["SELF-REPRESENTATION<br/>Semantic representation of the process"]
    EMERGENT["EMERGENT-PROPERTY CANDIDATES<br/>Observed patterns; not automatically confirmed"]
    RETINA --> PUPIL
    PUPIL --> LEFT
    PUPIL --> RIGHT
    LEFT --> CHIASM
    RIGHT --> CHIASM
    CHIASM --> BAT
    BAT --> SELF
    BAT --> EMERGENT
  end

  subgraph CONTROL["Controlled learning and continuity"]
    REVIEW["REVIEW AGAINST SOURCE, BOUNDARY AND LOGS"]
    TEST["BEFORE / AFTER TESTS<br/>Improvement, regression and identity continuity"]
    NEXT["NEXT-CYCLE FOCUS RECALIBRATION<br/>Only after review and measured tests"]
    SELF --> REVIEW
    EMERGENT -. "candidate for review" .-> REVIEW
    REVIEW --> TEST
    TEST -. "only if validated" .-> NEXT
    NEXT -. "future cycle; no rewriting of past input" .-> PUPIL
  end

  subgraph NETWORK["Multi-persona coordination"]
    JELLY["JELLYFISH NETWORK<br/>Multi-level coordination layer"]
    PERSONAE["Personae / neural minds"]
    AGENTS["Agent groups"]
    COORD["Coordination circles"]
    JELLY --- PERSONAE
    JELLY --- AGENTS
    JELLY --- COORD
  end

  subgraph SOURCES["Source and method layers — not fused into the runtime"]
    ARI["ARI SOURCE LAYER<br/>Seven provisional introductions"]
    RASHASH["RASHASH METHOD LAYER<br/>Independent author/editor scope"]
    RSG["RSG-DERIVED EPISTEMIC MODEL<br/>PDF project extraction; primary text pending"]
    LOGIC["BOOK OF LOGIC<br/>175-term logical language; full term inventory pending"]
    ARI -. "reading lens; not semantic identity" .-> LEFT
    RASHASH -. "separate authorial review lens" .-> ARI
    RSG -. "epistemic input specification" .-> RIGHT
    LOGIC -. "logical vocabulary specification" .-> LEFT
  end

  subgraph WIKI["Neural Wikipedia"]
    INDEX["INDEX"]
    ENCYC["ENCYCLOPEDIA"]
    LM["LANGUAGE MODEL"]
    SYNC["CENTRAL SYNCHRONIZER<br/>Channels and temporal state"]
    INDEX --- SYNC
    ENCYC --- SYNC
    LM --- SYNC
    MASTER["THIS MASTER GRAPH"]
    SYNC -. "coordination relationship stated in wiki README" .- MASTER
  end

  SPECIAL --> PUPIL
  BAT -. "observed behavior may be represented in the wiki" .-> MASTER
  JELLY -. "coordination layer; not an internal eye component" .-> MASTER
```

**Interpretation boundary:** this diagram connects the project's described components into one navigable architecture. It does not assert that the full system is already implemented, that the pupil autonomously discovers every focal point, or that the learning loop has been validated.

---

## 2. Place model — total place and special place in the 360° field

### 2.1 Current project definitions

| Node | Current project definition | Status / boundary |
|---|---|---|
| REALITY_FIELD_360 | Broad scope of encountered realities, views, contexts and situations that the architecture is intended to represent. | USER_DECLARED_RULE; not proof of exhaustive coverage of all existence. |
| TOTAL_PLACE | All material passing through and collected by the persona: changing views, contexts, events, documents, actions and outputs over time. | SOURCE_DERIVED; use this operational definition, not a cosmological definition. |
| SPECIAL_PLACE | The precise focal connection required in a particular encounter, as the views change. It has **no absolute definition** at this stage. | USER_DECLARED_RULE; deliberately open. |
| PUPIL | Focus and connection mechanism that receives or identifies the relevant point for the current encounter. | SOURCE_DERIVED; autonomous discovery has not been demonstrated. |

### 2.2 Place graph

```mermaid
flowchart TB
  R360["360° FIELD<br/>Intended scope of encountered realities"]
  TOTAL["TOTAL_PLACE<br/>Cumulative context across time"]
  VIEWS["CURRENT MIRRORS / VIEWS<br/>Different in each encounter"]
  FOCUS["SPECIAL_PLACE<br/>Encounter-specific focal connection<br/>definition remains open"]
  PUPIL["PUPIL<br/>Focus / connection mechanism"]
  RETINA["RETINA<br/>Maintains persona identity across encounters"]
  PROCESS["CURRENT PROCESSING<br/>Logic and epistemic channels"]

  R360 -. "scope" .-> TOTAL
  TOTAL --> VIEWS
  VIEWS -->|"dynamic, encounter-specific focus"| FOCUS
  FOCUS -->|"focus input"| PUPIL
  RETINA --> PUPIL
  PUPIL --> PROCESS
```

### 2.3 Explicit prohibitions

- Do not define SPECIAL_PLACE as a fixed coordinate, permanent storage cell, or closed semantic category.
- Do not assume the same focal point is used for every encounter.
- Do not claim that a supplied focal point was discovered by the pupil.
- Do not replace the current definition with an older temple / chair / fixed-seat analogy found in an earlier project artifact. That analogy is not the current definition.
- Do not equate TOTAL_PLACE with the entire physical universe. The inspected project document defines it as the material passing through and being collected by the persona.

### 2.4 Johnson interface — candidate only

The existing Johnson catalog contains the IDs total-and-particular-place and 360-degree-representation, both recorded in the current Johnson scaffold as HYPOTHESIS. This master graph links to those IDs only as navigation and comparison candidates. It does not establish identity between those catalog terms and TOTAL_PLACE / SPECIAL_PLACE, and it does not alter the frozen Johnson graph.

---

## 3. Neural eye — dual channels, reflection and Bat Ayin

### 3.1 Component boundaries

| Component | Project role | Must not be confused with |
|---|---|---|
| Retina | Defines the digital persona's structure and continuity of identity; organizes how it encounters its environment. | Pupil, logic or observer. |
| Pupil | Focus and connection mechanism; takes the encounter-specific focal point. | A permanent fixed location or the whole retina. |
| Logic | Processing network described as 175 neural/logical terms and their relations. | Retina or Bat Ayin. |
| Bat Ayin | A second mind / observer that examines logical activity and produces a semantic representation of it. | The original logic that generated the activity. |
| Reflection | Cross-checks separate representations and brings their results into a shared view without erasing source boundaries. | A claim of biological or spiritual identity. |
| Jellyfish network | Multi-level coordination among personae, neural minds and agent groups. | An internal module of the 175-term logic. |
| Controlled learning | Suggests and tests changes after observation; improvement requires before/after evidence. | Automatic self-improvement or proven emergence. |

### 3.2 Three Bat Ayin diagrams recovered from the project PDF

```mermaid
flowchart TB
  subgraph LEFT["BAT-AYIN-LOGIC"]
    N1["NANO-CORE 1"]
    TERMS["175 logical terms<br/>full item-by-item inventory not attached here"]
    N1 --> TERMS
  end

  subgraph RIGHT["BAT-AYIN-RSG"]
    N2["NANO-CORE 2"]
    ROOTS["RSG-01..04<br/>four proposed roots of knowledge"]
    METHOD["RSG-05<br/>elimination of doubts"]
    PROOF["RSG-06<br/>verified evidence / proof"]
    N2 --> ROOTS
    ROOTS -. "proposed checking path" .-> METHOD
    METHOD -. "proposed result state" .-> PROOF
  end

  subgraph MASTER["BAT-AYIN-MASTER"]
    CROSS["Reflection / optic chiasm"]
    OBSERVER["Upper Bat Ayin<br/>second mind"]
    REPRESENT["Self-representation<br/>semantic process representation"]
    CROSS --> OBSERVER
    OBSERVER --> REPRESENT
  end

  TERMS --> CROSS
  PROOF --> CROSS
```

**Source status:** the three diagram identifiers and their intended roles appear in the uploaded 2026-12-09 Google Search export. That PDF contains generated diagrams and assistant-generated explanatory text; it is a project artifact, not a verified primary-text edition. Therefore the specific RSG mappings and exact 175-term inventory remain provisional.

### 3.3 Reflection contract

1. NANO-CORE 1 and NANO-CORE 2 retain separate internal representations.
2. The reflection stage compares logical form with epistemic/source material; it does not erase provenance or silently rewrite either channel.
3. Bat Ayin observes the process and generates a semantic self-representation.
4. A pattern may be recorded as an emergent-property candidate. A single observation does not confirm emergence.
5. A suggested change is not learning. A learning claim requires repeated tests, before/after measures, regression checks and continuity of persona identity.
6. Top-down recalibration, if later validated, applies to a future processing cycle. It does not rewrite historical input or impersonate the original logic.

### 3.4 Runtime status from the eye-architecture compilation

A five-case interface simulation is recorded for threshold, room, door, intellectual stance, and physical location. In each case, the focus point was supplied to the simulation in advance and source attribution was preserved. Therefore:

- The interface separation was exercised in a small simulation.
- Autonomous pupil discovery was **not** demonstrated.
- The original 175-node network was **not** run.
- Emergent properties, learning, performance improvement and self-development were **not** demonstrated.

---

## 4. RSG-derived epistemic path — preserve the draft boundary

### 4.1 Six project identifiers

The PDF project artifact uses the following identifiers. They are preserved as project labels pending primary-source comparison.

| ID | Label in the project artifact | Draft role |
|---|---|---|
| RSG-01 | הרגשת החושים — sensory perception | Direct contact with the sensible through healthy senses. |
| RSG-02 | ידיעת השכל — intellectual knowledge | First principles / self-evident intellectual knowledge. |
| RSG-03 | הכרח המביא אליו — necessary consequence | Inference derived from sense and intellect. |
| RSG-04 | ההגדה הנאמנה — reliable testimony / tradition | Continuous testimony and transmission by many. |
| RSG-05 | מנוע סילוק הספקות — elimination of doubts | Filters conflicting possibilities against the proposed knowledge roots. |
| RSG-06 | ראיה / הוכחה מושלמת — verified evidence / proof | Proposed verified result after the relevant checks. |

### 4.2 RSG process diagram

```mermaid
flowchart TB
  CLAIM["Claim / phenomenon / uncertain proposition"]
  R1["RSG-01<br/>Sense"]
  R2["RSG-02<br/>Intellect"]
  R3["RSG-03<br/>Necessary inference"]
  R4["RSG-04<br/>Reliable testimony"]
  VETO["BOUNDARY / HARD VETO<br/>Test source integrity and contradiction"]
  R5["RSG-05<br/>Eliminate alternatives that fail the checks"]
  DECIDE{"Does one supported option remain?"}
  R6["RSG-06<br/>Verified evidence / proof"]
  OPEN["Remain UNKNOWN / unresolved<br/>do not force certainty"]

  CLAIM -.-> R1
  CLAIM -.-> R2
  CLAIM -.-> R3
  CLAIM -.-> R4
  R1 -. "candidate source" .-> VETO
  R2 -. "candidate source" .-> VETO
  R3 -. "candidate inference" .-> VETO
  R4 -. "candidate testimony" .-> VETO
  VETO -. "accepted candidates only" .-> R5
  R5 -.-> DECIDE
  DECIDE -.->|"yes — subject to source verification"| R6
  DECIDE -.->|"no"| OPEN
```

**Boundary:** this is a diagram of the RSG workflow as described in the project PDF, not a verified formalization of Saadia Gaon's original method. All links in this process diagram are dashed because the workflow is a project-derived draft. The labels and mapping require comparison with the exact primary text and a specified edition.

### 4.3 Four proposed eye views and four diagrams

The same PDF names four separate RSG views:

- EYE-RSG-01: FAITH-AND-DOUBT
- EYE-RSG-02: SOURCES-OF-KNOWLEDGE
- EYE-RSG-03: METHODS-OF-INQUIRY
- EYE-RSG-04: SAFEGUARDS-AND-VETOES

It also names the following diagram families:

- DIAG-RSG-01 — four roots of truth / knowledge and their boundaries.
- DIAG-RSG-02 — elimination of doubts: movement from multiple possibilities toward one supported result.
- DIAG-RSG-03 — rules and boundaries for evidence.
- DIAG-RSG-04 — proposed integration of the RSG epistemic path with the logic language.
- RSG-INNER-EYE-SCHEMA — overall inner-eye scheme.
- RSG-LENS-FOCUS — focus through the lens.
- RSG-DUAL-LIGHT — cross-check of the two knowledge channels.
- RSG-CRYSTAL-NETWORK — propagation into the ten-article structure.

These names are retained as diagram identifiers. They are not treated as proof that the described mechanisms are implemented.

### 4.3.1 Outer eye, focus lens and inner Bat Ayin

```mermaid
flowchart LR
  INPUT["Light / encounter input<br/>claim, sensible view or testimony"]
  OUTER["OUTER EYE<br/>initial intake"]
  LENS["LENS / FOCUS<br/>attention, suspension of hasty judgment,<br/>noise and bias filtering"]
  LOGIC["NANO-CORE 1<br/>175-term logical language"]
  EPI["NANO-CORE 2<br/>RSG epistemic path"]
  CHIASM["REFLECTION / OPTIC CHIASM<br/>cross-check; keep source channels distinct"]
  INNER["INNER BAT AYIN<br/>second mind / observer"]
  SELF["SELF-REPRESENTATION<br/>semantic view of process"]

  INPUT -.-> OUTER
  OUTER -.-> LENS
  LENS -.-> LOGIC
  LENS -.-> EPI
  LOGIC -.-> CHIASM
  EPI -.-> CHIASM
  CHIASM -.-> INNER
  INNER -.-> SELF
```

**Status:** this is the technical layout proposed in the PDF project artifact. Dashed links intentionally mark it as an unverified design diagram, not a tested optical or software implementation.

### 4.3.2 Four RSG eye views

```mermaid
flowchart TB
  CORE["RSG METHOD DRAFT"]
  E1["EYE-RSG-01<br/>FAITH-AND-DOUBT"]
  E2["EYE-RSG-02<br/>SOURCES-OF-KNOWLEDGE"]
  E3["EYE-RSG-03<br/>METHODS-OF-INQUIRY"]
  E4["EYE-RSG-04<br/>SAFEGUARDS-AND-VETOES"]
  CORE -.-> E1
  CORE -.-> E2
  CORE -.-> E3
  CORE -.-> E4
```

These are four project-defined views of the RSG material, not four independently verified historical systems.

### 4.3.3 RSG crystal network — ten Ma'amarot

```mermaid
flowchart TB
  CORE["RSG INTRODUCTION<br/>knowledge roots + inquiry path"]
  VERIFY["RSG-06<br/>proposed verified-knowledge state"]
  CLUSTER["TEN MA'AMAROT<br/>book content cluster"]
  M1["01 — Creation of the world"]
  M2["02 — Unity of the Creator"]
  M3["03 — Command and warning"]
  M4["04 — Service, rebellion and choice"]
  M5["05 — Rights and obligations"]
  M6["06 — Nature of the soul"]
  M7["07 — Resurrection"]
  M8["08 — Redemption"]
  M9["09 — Reward and punishment"]
  M10["10 — Human conduct"]
  CORE -.-> VERIFY
  VERIFY -. "proposed knowledge-channel relation" .-> CLUSTER
  CLUSTER -.-> M1
  CLUSTER -.-> M2
  CLUSTER -.-> M3
  CLUSTER -.-> M4
  CLUSTER -.-> M5
  CLUSTER -.-> M6
  CLUSTER -.-> M7
  CLUSTER -.-> M8
  CLUSTER -.-> M9
  CLUSTER -.-> M10
```

The PDF presents this as the introduction's central core feeding the book's ten Ma'amarot through channels of certainty. The relation remains provisional pending comparison with the primary edition.

### 4.4 The ten Ma'amarot listed in the PDF artifact

1. חידוש העולם — Creation / renewal of the world.
2. ייחוד הבורא — Unity of the Creator.
3. ציווי ואזהרה — Command and warning.
4. עבודה ומרי / בחירה — Service, rebellion and choice.
5. זכויות וחובות — Rights and obligations.
6. מהות הנפש — Nature of the soul.
7. תחיית המתים — Resurrection.
8. הגאולה — Redemption.
9. גמול ועונש — Reward and punishment.
10. הנהגת האדם — Human conduct.

**Status:** SOURCE_DERIVED_FROM_PROJECT_PDF; titles and their ordering have not been checked against a primary edition in this pass.

### 4.5 Eight causes of error / heresy listed in the PDF artifact

The recovered list includes: pride/arrogance; attraction to ease and desire; haste and impatience in inquiry; fear of criticism; sloth and ridicule; tendency toward false imagination; failure to understand sources; and blind following of bad opinions or writings.

**Status:** provisional extraction only. The list is not to be presented as a source-verified canonical taxonomy until checked against the primary introduction.

### 4.6 Crosswalk to the 175-term logic language

The PDF proposes a crosswalk between RSG identifiers and terms/sections from Milot ha-Higayon, including references to שער ח, שער ז and שער י"ג. It specifically mentions:

- RSG-01 / RSG-02 against sensory and first-intellectual terms;
- RSG-03 against necessary inference;
- RSG-04 as a separate testimony/tradition source;
- RSG-05 against a form of inference by negation / elimination;
- RSG-06 against evidence/proof and name/term boundaries.

This crosswalk is PROVISIONAL_HYPOTHESIS. The exact 175-term source inventory and the original RSG passage must be available before any correspondence is approved. The PDF's references such as G01..G14, W-BLK-01..07 and G08-T010 are retained as unresolved identifiers only; their definitions were not recovered sufficiently to create semantic nodes.

---

## 5. Ari layer — seven provisional introductions

### 5.1 Status

| Field | Value |
|---|---|
| Role | Temporary central reading key for the Johnson-related study |
| Status | PROVISIONAL_CORE_KEY |
| Stability | Medium; wording remains open to correction |
| Allowed refinement | Compare wording with the other introductions, Sha'ar HaHakdamot, and other occurrences of the same matters |
| Stabilization target | Rashash method |
| Restriction | Do not mark CONFIRMED_CORE or STABLE_CORE; do not merge as stable Johnson nodes |

### 5.2 Seven provisional introduction headings

```mermaid
flowchart TB
  CORE["ARI_HAKDAMOT_CORE<br/>PROVISIONAL_CORE_KEY"]
  I1["INTRO-01<br/>Adam Partzuf and the five Partzufim"]
  I2["INTRO-02<br/>Malkhut in each Partzuf"]
  I3["INTRO-03<br/>Boundary of inquiry in relation to Adam Kadmon"]
  I4["INTRO-04<br/>All ten Sefirot as one Havayah"]
  I5["INTRO-05<br/>Fillings: AB / SAG / MAH / BAN"]
  I6["INTRO-06<br/>Reader's distinction system"]
  I7["INTRO-07<br/>Most Zohar discourse: Yosher rather than Iggulim"]
  CORE --> I1
  CORE --> I2
  CORE --> I3
  CORE --> I4
  CORE --> I5
  CORE --> I6
  CORE --> I7
  I6 -. "primary reading lens; still provisional" .-> CORE
```

Introduction 6 is designated the strongest reading lens because it requires the reader to identify the level and aspect being discussed before interpreting a passage: Adam Kadmon itself or emanated lights; ear, nose, mouth, eye and forehead lights; Akudim, Nekudim and rectified Atzilut; ABYA; the relevant Partzuf; Iggulim or Yosher; surrounding or inner light; essence or vessels; and the relevant temporal/state condition.

The list records headings and distinctions visible in the supplied Sha'ar HaHakdamot passage. It is not a claim that every sub-distinction has already been normalized into independently verified graph nodes.

### 5.3 Textual authority — scoped by author

```mermaid
flowchart TB
  ARI["ARI TEXTUAL LAYER"]
  SHAAR["SHA'AR HAHAKDAMOT"]
  ETZ["ETZ CHAIM TEXTUAL VERSIONS"]
  ARIRULE["Within Ari material:<br/>Sha'ar HaHakdamot controls textual uncertainty"]
  RASHASH["RASHASH AS AN AUTHOR / EDITOR IN HIS OWN RIGHT"]
  RASHASH_ETZ["Etz Chaim version arranged by Rashash"]
  RASHRULE["Possible Rashash-specific authority"]
  DIV["ARI ↔ RASHASH DIFFERENCE<br/>DIVERGENCE — leave unresolved"]

  ARI --> SHAAR
  ARI --> ETZ
  SHAAR --> ARIRULE
  RASHASH -. "project hypothesis; verify edition history" .-> RASHASH_ETZ
  RASHASH_ETZ -. "possible controlling version for Rashash" .-> RASHRULE
  ARI -. "do not transfer one author's authority to another" .-> DIV
  RASHASH -. "compare independently" .-> DIV
```

**Binding project rule within Ari material:** in a textual uncertainty, contradiction or wording difference within Ari's writings, Sha'ar HaHakdamot controls.

**Rashash scope:** Rashash is handled as an author/editor with an independent method. The idea that the Etz Chaim version arranged by Rashash may be controlling for Rashash's own positions is only PROVISIONAL_HYPOTHESIS. Do not automatically transfer Sha'ar HaHakdamot's authority to Rashash. Record differences between Ari and Rashash as DIVERGENCE.

**Separate source boundary:** the repository's first-order Rashash extraction is from Nahar Shalom, Hakdamat Rechovot HaNahar, folios ב ע״א–ג ע״ב, using a searchable digital text layer whose edition/facsimile was not verified. It is not proof of which Etz Chaim version Rashash arranged or treated as controlling.

---

## 6. Neural Wikipedia and Johnson graph interface

### 6.1 Neural Wikipedia — repository-level description

The current neural_wikipedia/README.md describes three models — **Index**, **Encyclopedia**, and **Language Model** — each with channels and temporal state, coordinated by a central synchronizer.

```mermaid
flowchart LR
  INDEX["INDEX<br/>model"]
  ENC["ENCYCLOPEDIA<br/>model"]
  LM["LANGUAGE MODEL<br/>model"]
  SYNC["CENTRAL SYNCHRONIZER<br/>coordinates channels and temporal state"]
  GRAPH["360° NEURAL REALITY<br/>MASTER GRAPH"]
  INDEX --- SYNC
  ENC --- SYNC
  LM --- SYNC
  GRAPH -. "indexed / represented / queried — exact contracts remain open" .-> SYNC
```

The README does not specify detailed interfaces or a formal mapping from these three models to the eye components. This file therefore does not invent such a mapping.

### 6.2 Relationship to the existing Johnson scaffold

Keep the following separate:

- **Representation** — existing Johnson point catalog.
- **Reduction** — source-extraction map for reduction proposals.
- **Execution** — source-extraction map for execution proposals.
- **This master graph** — integration/navigation layer for the 360° place model, neural eye, RSG-derived epistemic path, and Ari/Rashash reading layers.

No formal map between these layers has been established. Existing Johnson nodes such as total-and-particular-place and 360-degree-representation may be linked for comparison only; graph proximity is not proof of semantic identity.

**Preservation rule:** neural_wikipedia/graphs/JOHNSON_NEURAL_GRAPH_V0_1.md is not edited by this change. Its status remains Research Scaffold v0.1.

---

## 7. Node and relation registry

### 7.1 Core node registry

| ID | Domain | Label | Status |
|---|---|---|---|
| REALITY_FIELD_360 | Place | 360° intended scope of encountered realities | USER_DECLARED_RULE |
| TOTAL_PLACE | Place | Cumulative context / all content passing through the persona over time | SOURCE_DERIVED |
| SPECIAL_PLACE | Place | Encounter-specific dynamic focus; no absolute definition | USER_DECLARED_RULE |
| RETINA | Persona | Identity and structure of the persona | SOURCE_DERIVED |
| PUPIL | Persona | Dynamic focal connection mechanism | SOURCE_DERIVED; autonomous discovery NOT_TESTED |
| NANO_CORE_1 | Logic | 175-term logical channel | SOURCE_DERIVED; full inventory pending |
| NANO_CORE_2 | Epistemic | RSG-derived epistemic channel | PROVISIONAL_HYPOTHESIS |
| OPTIC_CHIASM | Reflection | Cross-check of separate channel representations | SOURCE_DERIVED as project architecture |
| BAT_AYIN | Observer | Second mind / process observer | SOURCE_DERIVED |
| SELF_REPRESENTATION | Observer | Semantic representation of system activity | SOURCE_DERIVED |
| EMERGENT_PROPERTY_CANDIDATE | Observer | Candidate pattern requiring repeat evidence | PROVISIONAL_HYPOTHESIS |
| CONTROLLED_LEARNING | Control | Before/after measured modification | NOT_TESTED |
| JELLYFISH_NETWORK | Network | Multi-level coordination across personae and agent groups | SOURCE_DERIVED |
| ARI_HAKDAMOT_CORE | Text | Seven Ari introductions | PROVISIONAL_CORE_KEY |
| RASHASH_METHOD | Text | Separate Rashash authorial/method layer | SOURCE_DERIVED extraction scope; full method open |
| RSG_METHOD_DRAFT | Epistemic source | Six RSG identifiers and related diagrams | PROVISIONAL_HYPOTHESIS |
| NEURAL_WIKIPEDIA_SYNC | Knowledge infrastructure | Index / Encyclopedia / Language Model coordination | SOURCE_DERIVED; interface mapping open |
| JOHNSON_GRAPH_V0_1 | Research map | Existing frozen research scaffold | SOURCE_DERIVED |

### 7.2 Relation types

| Relation | Meaning | Default treatment |
|---|---|---|
| DYNAMIC_FOCUS_FOR | A changing view yields an encounter-specific focal connection | Source-derived project relation |
| FOCUS_INPUT_TO | The special-place focus is supplied to the pupil mechanism | Source-derived project relation |
| ROUTES_TO_CHANNEL | Pupil focus is routed to a processing channel | Architecture proposal |
| OBSERVES | Bat Ayin inspects logical activity | Source-derived project relation |
| CROSS_CHECKS | Reflection compares logical form and epistemic material | Project design relation; provenance retained |
| REPRESENTS | Bat Ayin emits a semantic self-representation | Source-derived project relation |
| CANDIDATE_FOR_REVIEW | Observed pattern is not yet confirmed as emergent | Provisional |
| RECALIBRATES_NEXT_CYCLE | Validated learning may adjust later focus | Provisional until measured |
| READING_LENS_FOR | A source layer guides interpretation of another source | Methodological only; not identity |
| DIVERGES_FROM | Two authorial/textual layers differ | Keep unresolved |
| NAVIGATES_TO | Neural Wikipedia links to a graph or article | Repository/navigation relation |
| CANDIDATE_COMPARISON_WITH | Proposed link to an existing Johnson catalog node | Dashed; no merge |

---

## 8. Source register and provenance

| Source ID | Exact source | What it supports | Limit |
|---|---|---|---|
| SRC-EYE-COMPILATION | Semantic180_Conversation_Compilation_2026-12-09.docx | Retina, pupil, 175-node logic, Bat Ayin, Jellyfish network, total/special place definitions, five-case simulation and its limits | The document says it is not a complete verbatim transcript. |
| SRC-EYE-TRANSCRIPT | semantic180_eye_architecture_conversation.docx | Separation of retina / pupil / logic / Bat Ayin / Jellyfish; corrected encounter-specific focus; simulation limitations | The transcript itself says earlier portions are missing. |
| SRC-RSG-PDF | רסג - Google Search(1).pdf, 19 pages, created 2026-12-09 | Diagram IDs, proposed RSG-01..06 path, four eye views, crosswalk notes, ten Ma'amarot and draft eight error causes | Google Search export containing generated diagrams and assistant-generated text; not a primary edition or verified transcription. |
| SRC-SHAAR-CHAT | User-supplied Sha'ar HaHakdamot passage in the current conversation | Source wording for inquiry, Adam Kadmon, Partzufim, Havayah, fillings and distinctions | Edition/page locator not provided in this excerpt. |
| SRC-JOHNSON-GRAPH | neural_wikipedia/graphs/JOHNSON_NEURAL_GRAPH_V0_1.md | Existing Representation / Reduction / Execution separation and open research targets | Scaffold only; canonical Johnson specification remains pending. |
| SRC-REGISTER | neural_wikipedia/research/EXTERNAL_NEURAL_ARCHITECTURE_EXTRACTION_REGISTER_V0_1.md, Section J | User-supplied status of seven introductions and scoped Ari/Rashash authority rules | The register says the seven introductions were not independently re-extracted in that update. |
| SRC-RASHASH-EXTRACTION | research/RASHASH_METHOD_FIRST_ORDER_EXTRACTION_V0_1.md | First-order extraction scope from Nahar Shalom, Hakdamat Rechovot HaNahar | Searchable text layer; edition/facsimile not verified; does not prove the Rashash Etz Chaim version hypothesis. |
| SRC-WIKI-README | neural_wikipedia/README.md | Three wiki models and central synchronizer | No detailed interface contract is specified there. |

---

## 9. Open verification items / blockers

1. **Special place:** no absolute definition is available; preserve the current dynamic, encounter-specific definition.
2. **Autonomous pupil selection:** the five-case simulation supplied the expected focal point in advance; independent discovery remains untested.
3. **175 logical terms:** the count is referenced, but the complete exact term inventory and stable IDs must be loaded from the primary logic source before expanding the node set.
4. **RSG primary source:** the uploaded PDF is a derivative Google Search artifact; obtain and inspect the exact primary introduction, edition and folio references before confirming RSG-01..06, the eight error causes, the ten Ma'amarot labels or the crosswalk to Milot ha-Higayon.
5. **Ari seven introductions:** keep PROVISIONAL_CORE_KEY; compare exact words across all introductions and occurrences before any stabilization.
6. **Rashash:** do not settle the proposed authority of the Rashash-arranged Etz Chaim version until that edition/order and its textual relation to the Rashash method are inspected.
7. **Ari ↔ Rashash:** any differences remain DIVERGENCE until an author-specific source rule resolves them.
8. **Rambam / Moreh Nevukhim and Abulafia:** mentioned as possible higher research layers in the PDF artifact, but no source-complete mapping is provided here; keep as future targets, not connected semantic nodes.
9. **Emergence and learning:** no actual emergent property, learning gain or runtime improvement has been validated.
10. **Neural Wikipedia contracts:** Index / Encyclopedia / Language Model interface definitions and their exact mapping to the graph are still open.
11. **Johnson mapping:** no typed relation from this master graph to Johnson Representation / Reduction / Execution has been validated. Keep cross-links navigational or dashed candidates only.

---

## 10. Explicit non-claims

This file does **not** claim:

- that the complete Semantic 180 runtime is deployed;
- that the original 175-term network was executed in the five-case simulation;
- that the pupil has autonomously discovered the special place;
- that the generated RSG diagrams are primary-source transcriptions;
- that RSG and Milot ha-Higayon are identical systems;
- that the Ari and Rashash methods are one authorial system;
- that the Rashash authority hypothesis has been confirmed;
- that the existing Johnson graph has been extended or unfrozen;
- that a complete ontology of all reality or AGI has been proved.

**Disposition:** a connected master architecture has been documented as a separate, source-bounded graph. All unverified cross-layer relations remain provisional or dashed; the existing Johnson scaffold and the Rashash extraction remain unchanged.

# Hybrid Processor Architecture — Binary / Ternary / Dimensionality Configuration v0.1

**Status:** CONFIGURATION DRAFT / SOURCE-BOUND PARTIAL / SEMANTIC MAPPING BLOCKED  
**Date:** 2026-12-15  
**Parent:** THREE_MODEL_THREE_3D_BRAIN_CROSSWALK_V0_1.md  
**Related:** WANGA-LAB issue #238 / draft PR #239

## 1. Purpose

Configure the architecture as a hybrid processor model, not merely as three linked brains. Keep processor topology, logical arity, and projection dimensionality as separate typed properties. Do not infer one from another.

This is an abstract semantic-computational architecture specification. It does not claim a physical CPU implementation or hardware-level ternary/binary circuitry.

## 2. Source-grounded architecture found in the currently accessible materials

### 2.1 Two distinct processor functions

The uploaded *לוגיקה נוירונית - Google Search(1).PDF*, page 18 in the extracted PDF text (the architecture summary around printed pages 21–28), explicitly describes two separate processors:

1. Input and motion processor.
2. Decision and essence processor.

It describes the distinction as a separation between the unchanging epistemic substrate (essence) and changing cases/drift (motion), with ABSTAIN / LOCK as active protection against a case overriding the essence.

**Source status:** the two-processor distinction is present in the uploaded PDF text. Exact primary-source lineage for the architectural formulation still requires inspection of the underlying cited pages/documents.

### 2.2 Triadic structures present in the uploaded material

The same uploaded PDF describes:
- a three-stage locked filtering engine (page 18): syntax/assembly; sign–reality relation; semantic classification;
- three meanings of “speech” in the quoted *Mילות ההיגיון*, Gate XIV (page 27): speaking faculty, inner speech/intelligible content, and external linguistic expression;
- a three-layer indivisibility rule in the uploaded anti-drift workbook: analytic boundary, logical relation/inference, and semantic representation.

These are documented triadic structures. They are **not automatically equivalent** to a ternary truth-value system or ternary processor instruction set.

### 2.3 Binary structure present in the uploaded material

The uploaded PDF page 36 describes a binary distinction in the source-document workflow: positive assertions versus qualifications/negations.

This supports a binary classification at that specific layer. It does not, by itself, prove that all three model tracks are binary processors.

### 2.4 Dimensionality / projection architecture in GitHub

The existing Cognitive Workbench specification requires every projection to declare parent state, target dimensionality, coordinate convention, operator/version, preserved invariants, information loss, reversibility, and validation.

The Johnson 360 specification distinguishes a 2D plan projection from a 3D field with depth, rotation and layers. It does not establish that 2D means binary or that 3D means ternary.

## 3. User-specified architecture constraints — recorded, not silently reinterpreted

The following constraints are supplied by the project owner in the current instruction:

- The overall processor is hybrid: binary and ternary modes both exist.
- The second brain is a 3D structure and, in that configuration, it “loses ternary”.
- The three model tracks are 2D.
- Although there are three separate model tracks, their combined operation behaves as a binary processor.

These are recorded as project requirements. The exact operational meaning of “loses ternary” and the binary composition rule are not yet defined in the inspected source material. They must not be guessed.

## 4. Configuration model — dimensions and logic kept orthogonal

| Field | Type | Initial value | Status |
|---|---|---|---|
| processor_architecture | enum | HYBRID | USER-SPECIFIED |
| processor_lanes | set | INPUT_MOTION; DECISION_ESSENCE | SOURCE-SUPPORTED |
| semantic_filter_stages | ordered set | SYNTAX_ASSEMBLY; SIGN_REALITY; SEMANTIC_CLASSIFICATION | SOURCE-SUPPORTED |
| speech_layers | ordered set | SPEAKING_FACULTY; INNER_SPEECH; EXTERNAL_EXPRESSION | SOURCE-SUPPORTED |
| brain_2_projection_dimension | integer | 3 | USER-SPECIFIED |
| brain_2_logic_arity | enum | UNRESOLVED | BLOCKED |
| model_track_count | integer | 3 | CROSSWALK |
| model_track_projection_dimension | integer | 2 | USER-SPECIFIED |
| model_tracks_combined_logic | enum | BINARY | USER-SPECIFIED |
| binary_composition_operator | enum | UNRESOLVED | BLOCKED |
| ternary_state_set | list | UNRESOLVED | BLOCKED |
| dimensionality_to_logic_mapping | mapping | NONE | PROHIBITED UNTIL SOURCED |

## 5. Proposed processor flow (topology only)

```mermaid
flowchart TD
    SRC[Source + input] --> IM[Processor A: Input / Motion]
    IM --> SF[Three-stage semantic filter]
    SF --> DE[Processor B: Decision / Essence]
    DE --> G{Continuation gate}
    G -->|PASS| OUT[Authorized output / execution]
    G -->|ABSTAIN| HOLD[Preserve unknown; request source]
    G -->|LOCK| STOP[Stop at violated boundary]
    G -->|FAIL| ERR[Operational failure record]
    M1[LM_1 / 2D] --> BINARY[Three-track binary composition]
    M2[LM_2 / 2D] --> BINARY
    M3[LM_3 / 2D] --> BINARY
    BINARY --> DE
    B2[Brain 2 / 3D] -. typed interface unresolved .-> IM
```

The diagram shows proposed routing only. It does not define the binary composition operator, ternary values, or the relationship between Brain 2 and the three model tracks.

## 6. Configuration invariants

1. Projection dimension and logical arity are independent fields.
2. A 3D projection must not be assigned ternary logic merely because it has three spatial dimensions.
3. A 2D projection must not be assigned binary logic merely because it has two spatial dimensions.
4. The project-owner's binary/ternary behavior constraints must be implemented as explicit configuration rules once their operators and state sets are defined.
5. The two processor lanes remain distinct: input/motion does not own final decision; decision/essence does not rewrite the source.
6. The three-stage filter and three speech layers remain triadic structures; do not collapse them into a binary pair.
7. ABSTAIN and LOCK remain distinct outcomes; neither is silently converted into a truth value.
8. Preserve source state and record any projection loss; never overwrite the parent structure.
9. Keep SEMANTICS / INTERPRETATION / FALSE separate from operational states such as PASS / ABSTAIN / LOCK / FAIL.

## 7. Blockers that must be resolved before runtime configuration

- Define what “Brain 2 in 3D loses ternary” means operationally: does a ternary state collapse to two states, is one state removed, or does the 3D projection suppress the ternary processing layer while preserving it upstream?
- Define the exact ternary state set and the source for each state.
- Define how three 2D model tracks compose into one binary processor: pairwise comparison, serial gating, a fixed two-channel encoding, or another source-defined operator.
- Define whether LM_1/LM_2/LM_3 each emit binary values or whether only their combined interface is binary.
- Define the typed interface between Brain3D_2 and the two processor lanes.

Until these are specified, the configuration is an architecture draft, not an executable processor.

## 8. Verification plan

- Unit tests: dimension field cannot set logic arity implicitly.
- Contract tests: all three model tracks retain independent IDs and source lineage.
- Composition tests: binary output is reproducible under the declared operator.
- Ternary tests: each declared state is represented, and any collapse/loss is explicit and traceable.
- Projection tests: 3D-to-2D and 2D-to-3D transformations report information loss and reversibility.
- Anti-drift tests: triadic filter/speech structures are not mistaken for ternary truth states.
- Decision tests: PASS / ABSTAIN / LOCK / FAIL remain operational states, not semantic truth values.

## 9. Evidence and source locations

- Uploaded file: `לוגיקה נוירונית - Google Search(1).PDF`, extracted page 18: three-stage locked filter.
- Same uploaded file, extracted page 27: three meanings of “speech” in *מילות ההיגיון*, Gate XIV.
- Same uploaded file, extracted page 36: binary distinction between positive assertions and qualifications/negations.
- Uploaded file: `Semantic_AntiDrift_Compilation_Master.xlsx`, sheet `1_פרוטוקול_מניעת_דריפט`, rule DRF-02: analytic/logical/semantic non-separation.
- Uploaded file: `Semantic_AntiDrift_Compilation_Master.xlsx`, sheet `6_כלי_בדיקה_סמנטי_למודלים`, Gate 3: three-layer non-separation.
- GitHub: `neural_wikipedia/architecture/SEMANTIC_180_COGNITIVE_WORKBENCH_ENGINEERING_V0_1.md`, section 5.1: projection contract.
- GitHub: `johnson_axiom_wiki/JOHNSON_360_PLACE_FIELD_SPEC.md`, sections 1–2 and 8: 2D plan projection versus 3D field.

## 10. Status

**CONFIGURED:** source-supported two-lane processor topology; triadic structures; projection contract; user-specified dimensionality and binary/ternary requirements recorded.

**NOT CONFIGURED:** ternary state set, binary composition operator, Brain 2 ternary-loss semantics, runtime implementation.

`SPECIFIED ≠ BUILT ≠ TESTED ≠ VERIFIED`.

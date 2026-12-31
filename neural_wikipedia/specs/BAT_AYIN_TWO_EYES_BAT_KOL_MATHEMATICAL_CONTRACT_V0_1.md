# Semantic 180 — Two Eyes, Bat Ayin and Bat Kol
## Mathematical and operational contract v0.1

**Status:** Additive design specification; not a deployed runtime.  
**Repository:** Quadruple-Multilevel-projection-project/WANGA-LAB  
**Companion configuration:** neural_wikipedia/config/epistemic_bridge_bat_ayin_bat_kol_v0_1.yaml

## 1. Sources inspected

**Recall**
- “2. שש מישורי האחריות” — FEK/REL, One Eye, Retina R0–R8, Bat Ayin, separate Or Av / Or Sag, Nano-Core 1/2, 175 receptors, 14 medusot, Bat Kol and governance.
- “Magma X: המוח השלישי” — Intake → Filtering → Focus → Authority → Execution → Audit.

**Secondbrain**
- 1007: two-eye architecture — right Rasag / left Milaot HaHigayon.
- 1008: left eye — original term, form, exact locator, logical-linguistic distinctions.
- 1009: right eye — Rasag mapping. The four roots are a project synthesis based on a search/session PDF, not a verified primary Rasag edition.
- 1013: reciprocal Bat Ayin / Bat Kol symmetry test; architecture test and logical simulation, not live runtime.
- 1034: Recall extraction, separate Or Av / Or Sag and Nano-Core / receptor boundaries.

**GitHub**
- neural_wikipedia/pages/01-semantic180-source-and-record-boundaries-v1.md
- neural_wikipedia/pages/02-retina-r0-r8-pipeline-v1.md
- neural_wikipedia/pages/03-receptors-gates-and-johnson-graph-v1.md
- neural_wikipedia/pages/04-bat-ayin-bat-kol-contract-v1.md
- neural_wikipedia/pages/05-authority-execution-audit-v1.md
- johnson_neural_system/config/system_manifest.json

The source pages explicitly mark implementation status as pending or unverified.

## 2. The two eyes

### Right eye — Rasag / epistemic source review

The project mapping assigns it source, testimony/report, basis of knowing and scope-of-conclusion checks. Its listed four roots are:
1. sensory perception;
2. intellectual knowing;
3. what necessity brings;
4. faithful report.

**Boundary:** document 1009 says this is a project synthesis derived from a search/session PDF, not a verified primary Rasag edition. The four-root list therefore remains a project mapping, not a primary-source-verified taxonomy.

Its output is an epistemic record:
**E_R = (source, locator, integrity, observation/report, epistemic basis, scope, exclusions, unknowns).**

### Left eye — Milaot HaHigayon / logical-linguistic form review

Its project-defined role is to inspect the exact original term and locator, term form and contextual use, definitions and distinctions, proposition structure, relations among names, and inference.

Its output is a logical-form record:
**E_L = (term, original form, locator, definition, logical role, relation type, inference form, scope, exclusions, conflicts).**

The right eye does not replace logical classification. The left eye does not replace source and epistemic review.

## 3. Mathematical relationship

The two eyes are different typed functions over the same immutable source envelope S:

- **R: S → E_R** — right-eye epistemic/source record.
- **L: S → E_L** — left-eye logical/linguistic record.

They can be run independently and in parallel because they read the same source units but produce different record types. Their outputs are not interchangeable.

Bat Ayin is the focusing/integration operator:

**B_A(E_R, E_L, Aperture, scope) → (Or Av, Or Sag, U, focus trace)**

where U preserves unresolved items and conflicts.

Bat Kol is a separate operational decision function:

**D_BK(E_R, E_L, Or Av, Or Sag, U, permissions, policy) → {PASS, ABSTAIN, LOCK, FAIL}**

These are typed interface signatures proposed to formalize the documented roles. They are not equations quoted from a historical source.

### Aperture
The GitHub retina contract supports qualitative broad, medium and fine focus/resolution modes. A numerical 0.0–1.0 range appears in a separate explanatory part of the Recall source, but the GitHub contract leaves that numeric range requiring confirmation. v0.1 therefore uses qualitative modes only and assigns no numeric default.

### Or Av and Or Sag
- **Or Av:** visible channel / information processed for execution. It is not a complete source of truth or authorization.
- **Or Sag:** internal channel. Its exact content semantics remain UNKNOWN. Do not invent them or merge the channel with Or Av.

### Nano-Core 1/2
Both are downstream of Bat Ayin in the documented sequence. Their exact input, output, state, ownership and execution contracts remain pending. They are not decision authorities or personas by implication.

## 4. Bat Ayin ↔ Bat Kol: reciprocal symmetry

The project stress test defines two directions:

**Eye → Voice:** Every item Bat Kol states must point to an observation or source. A detail without a trace is rejected or explicitly marked as a hypothesis.

**Voice → Eye:** Every finding Bat Ayin identifies must be checked against source, context and exact wording. An unsupported finding cannot be completed by intuition.

Two mutual invariants:
1. Bat Ayin checks that Bat Kol does not attribute to the input something that was not captured.
2. Bat Kol checks that Bat Ayin does not invent or complete a finding unsupported by the source.

This is a symmetric audit relation, not a claim that Bat Ayin and Bat Kol have identical roles. Bat Ayin focuses/integrates; Bat Kol decides whether continuation is operationally permitted.

## 5. Decision states

| State | Condition | Action |
|---|---|---|
| PASS | Required checks pass for declared scope and permissions | Continue within that scope |
| ABSTAIN | Source, context, definition, evidence or authorization is insufficient | Hold and request missing input |
| LOCK | Defined categorical boundary violation or hard veto | Stop and preserve audit trace |
| FAIL | Required technical, integration or validation operation failed | Record failure and repair |

Keep operational state separate from semantic truth/evidence status. UNKNOWN is not automatically FALSEHOOD. A model confidence score is not Bat Kol authorization.

## 6. Proposed fast execution path

This section is an engineering proposal, not source doctrine or a measured speedup.

1. **Single immutable intake:** create one source envelope and segment it once through the applicable R0–R8 records.
2. **Parallel eye views:** run the right and left eye analyses concurrently over the same source snapshot. Neither writes into the other’s output.
3. **Reuse unchanged work:** cache completed records by source ID, source version, exact locator, source-unit digest, pipeline version, eye-contract version and Aperture mode.
4. **Incremental update:** if a source changes, reprocess only changed or dependent source units; never reuse a result across a changed source version.
5. **Join once at Bat Ayin:** wait for both typed eye packets, preserve both, then form the two separate channels.
6. **Reciprocal checks:** run Eye→Voice and Voice→Eye traceability checks.
7. **Bat Kol gate:** decide PASS / ABSTAIN / LOCK / FAIL using explicit checks, permissions and policy.
8. **Execution after authority:** execute only after PASS; sensitive external actions still require human approval.
9. **Audit once:** append source snapshot, eye outputs, lens outputs, conflicts, decision and execution receipt to one trace.

Do not run a full 175×14 cross-product, invent missing receptor/gate mappings, duplicate source intake, or repeatedly scan the full corpus when a versioned delta is sufficient.

## 7. Performance measurement

No speedup factor is asserted. Compare a serial baseline against parallel eye-view processing on the same corpus, model versions and hardware. Record:
- end-to-end latency p50/p95;
- right-eye and left-eye latency;
- Bat Ayin and Bat Kol latency;
- cache-hit rate;
- ratio of source units reprocessed;
- duplicate-intake ratio;
- ABSTAIN / LOCK / FAIL rates;
- source-trace coverage;
- human-review rate.

Parallel execution is beneficial only if latency or cost improves without reducing source traceability or increasing unsupported findings.

## 8. Open boundaries

1. **One Eye vs Two Eyes:** source pages explicitly record this as unresolved. The proposed parallel views do not settle the canonical architecture.
2. **Right-eye four roots:** project synthesis only; primary Rasag source validation is pending.
3. **Or Sag:** internal channel semantics remain UNKNOWN.
4. **Nano-Core 1/2:** full contracts remain pending.
5. **175 receptors / 14 gates / 14 medusot:** do not conflate registries or create automatic cross-products.
6. **Implementation:** Epistemic Bridge is contract-referenced, but full runtime, concurrency, cache, decision enforcement and model-provider connections are not verified.

## 9. Acceptance tests

- Both eyes receive the same source snapshot ID and exact locators.
- Right- and left-eye outputs use distinct schemas.
- One eye cannot overwrite the other's output.
- Every Bat Kol statement has an observation/source trace or is marked hypothesis.
- Every Bat Ayin finding is checked against source, context and wording.
- Missing evidence yields ABSTAIN, not fabricated completion.
- A defined hard-veto violation yields LOCK.
- A technical execution failure yields FAIL.
- Or Av and Or Sag remain separate in storage, logs and downstream interfaces.
- A language model cannot self-authorize.
- Cache is invalidated when source, locator, pipeline, scope or Aperture changes.
- The audit trace is reproducible from the source snapshot and configuration version.

**Conclusion:** the compatible fast-path design is one immutable source/retina intake, two parallel and non-interchangeable eye analyses, one Bat Ayin focus/join step with two separate outputs, reciprocal trace checks, and then one Bat Kol decision gate. This is a buildable specification, not an implemented or benchmarked runtime.

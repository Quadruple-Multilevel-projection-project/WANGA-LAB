# Semantic 180 — Multi-Persona Epistemic Integration / Third Brain

Status: architecture specification and deterministic contract test. Proposed design, not a verified live neural implementation.

## 1. Core structure

Each persona has its own binocular system:
- Right eye: analytic stream.
- Left eye: logical stream.
- Bat Ayin: records multiple epistemic layers, computes the persona's algorithmic projection from the two eye streams, and returns that projection to the shared network.

The persona projection is a precise, local representation: it describes what that persona sees from its own assigned scope, terms, sources, and operational perspective. It is not automatically the global meaning.

## 2. Third brain — digital integration

The Third Brain receives the returned projections from all participating personas and constructs a digital representation of the whole system.

It must perform two operations without conflating them:
1. **Integration / aggregation:** place the persona projections into one structured digital representation, with typed links and provenance.
2. **Preservation:** retain every original persona projection, source reference, scope, timestamp/version, uncertainty, and disagreement. The whole representation must not erase its particulars.

The user's phrase "שכבה שמאבדת אותם" is treated here as "מאחדת/מאגדת אותם" only as a provisional reading. If "מאבדת" was intended literally (discarding the individual layers), that would conflict with the requirement that the collective representation remain exact and auditable.

## 3. Collective semantic layer

The collective semantic layer is built from the relations among the precise individual projections. It represents:
- the overall field of the shared perspective;
- the particular location/scope of each persona;
- overlap and complementarity;
- disagreement and non-overlap;
- source-supported relations between particular and whole.

**Makom rule:** the collective representation must preserve both the whole perspective and each particular position together. It must not replace the particulars with a single averaged location. A relation between whole and particular is only asserted when supported by the project's source definitions; otherwise it is a proposed modeling relation.

## 4. Epistemic layer

The epistemic layer is derived from the collective semantic layer but is not identical to it. It records, per proposition:
- source and exact provenance;
- scope and boundary;
- which personas support it;
- whether support is independent or derived from a shared source;
- contradictions and dissent;
- verification state;
- unknowns and missing premises.

Consensus is not truth. A proposition becomes a shared epistemic commitment only under an explicit acceptance rule and adequate source verification. Unanimity without independent evidence remains agreement, not proof. A contradiction must remain visible. Unknown must not become false or be silently completed.

## 5. Data contract

Each persona projection:
`persona_id, projection_id, analytic_input_ref, logical_input_ref, bat_ayin_record_id, scope, local_place, claims[], relations[], source_refs[], unknowns[], dissent[], version`

Each collective semantic record:
`collective_id, member_projection_ids[], whole_perspective, particular_perspectives[], overlap[], complementarity[], conflicts[], relation_provenance[], unknowns[], version`

Each epistemic record:
`epistemic_id, proposition, source_refs[], supporting_personas[], dissenting_personas[], independence_check, boundary, verification_state, unresolved[], acceptance_rule_id`

No field is inferred merely because a slot exists. Missing values remain null / NOT_YET_VERIFIED. Canonical 14 Medusot and 175-term IDs must be supplied from the authoritative registries before mapping.

## 6. Three brains / layer roles

- **Brain 1 — Persona retinal systems:** two eyes and Bat Ayin for each persona; outputs exact local projections.
- **Brain 2 — Bat Ayin integration layer:** stores and returns the persona's multi-layer epistemic record and projection to the network. (If the project uses a different Brain 2/Brain 3 naming convention, the registry must settle it.)
- **Brain 3 — Collective digital integration:** integrates all persona projections into the whole digital structure; preserves particulars; constructs the collective semantic layer and the epistemic layer.

The above numbering is a proposed mapping based on this instruction, not a verified canonical project registry.

## 7. Data flow

`Analytic eye + Logical eye → Bat Ayin → Persona projection → Third Brain → Collective semantic layer → Epistemic layer`

Feedback to the network carries the original projection IDs and provenance. No feedback step overwrites the source records.

## 8. Acceptance tests

The deterministic suite tests:
1. Exact persona projections retained.
2. Whole and particular perspectives coexist.
3. Disagreement is retained rather than averaged away.
4. Shared source is not misrepresented as independent corroboration.
5. Unknown values remain unknown.
6. Epistemic commitment requires an explicit acceptance rule.
7. Updating one persona updates the collective representation without rewriting other personas.
8. The collective semantic layer remains distinct from the epistemic layer.

A passing test validates only the data contract and test implementation. It does not establish live cognition, semantic truth, or actual inter-model consensus.

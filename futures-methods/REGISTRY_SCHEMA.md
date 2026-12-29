# Method Registry Schema (v0.1.0)

Each method record should eventually include:

- method_id: stable identifier, e.g. FUT-001
- ordinal: integer 1–94
- name and family_id
- description
- processing_roles: RETRO, PRO, COMP
- epistemic_adapter_type
- input_schema_ref and output_schema_ref
- assumptions and known_failure_modes
- evidence_refs, implementation_refs, benchmark_refs
- catalog_status: CATALOGED / DEPRECATED / SUPERSEDED
- implementation_status: NOT_IMPLEMENTED / PROTOTYPE / IMPLEMENTED
- validation_status: NOT_VALIDATED / TESTED / BENCHMARKED / VALIDATED / REJECTED

## Suggested epistemic_adapter_type values

EMPIRICAL_DATA, EXPERT_JUDGMENT, SCENARIO_CONSTRAINT, TIME_SERIES, CAUSAL_GRAPH, INTERVENTION_EFFECT, SIMULATION_DISTRIBUTION, POSTERIOR_DISTRIBUTION, PREDICTION_SET, ENSEMBLE_OUTPUT, CHANGE_DETECTION, SENSITIVITY_ANALYSIS, UNKNOWN.

## Required controls

1. Never infer implementation or validation from catalog inclusion.
2. Preserve raw outputs and method-specific uncertainty.
3. Record dataset version, split strategy, forecast horizon, target definition, and baseline.
4. Prevent temporal leakage and post-treatment leakage.
5. Store model and configuration versions with every run.
6. Keep expert elicitation separate from observed data.
7. Preserve contradictory outputs as explicit records.
8. Treat missing, false, and unknown as distinct states.

# Neuro-Persona Retina PoC v0.1

**Status:** experimental structural prototype; not a trained neural network and not a deployed autonomous persona.

This first iteration implements four bounded ideas:

1. A persona has a persistent computational identity derived from an explicitly supplied retinal receptor graph.
2. Execution workers are replaceable resources and do not become the persona identity.
3. Bat Ayin is a separate, read-only observer that records time-indexed semantic event representations.
4. Drift is reported when observed action differs from declared intent; missing source lineage is reported separately.

## Run

    python -m unittest discover -s neuro_persona_poc_v0_1/tests -v

No external service, model endpoint, credential, or network access is required.

## Source boundaries

- The graph supplied to the prototype is a synthetic fixture, not the canonical 175-term registry.
- The fingerprint is a computational structural signature, not a biometric identity claim.
- Event summaries are structured records, not proof of inner awareness or consciousness.
- Learning/weight updates, live browser observation, agent orchestration, and institutional authority are out of scope.
- A later integration must map every canonical term and edge to a source reference, input/output contract, tests, and status before activation.

## Files

- persona.py: identity, worker rotation, observer and drift records.
- tests/test_persona.py: deterministic acceptance tests.
- docs/NEURO_PERSONA_RETINA_POC_V0_1.md: scope, architecture, and next gates.

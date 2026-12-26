# 07 — MODEL_INTERFACE_CONTRACT
**Version:** v0.1 | **Status:** DRAFT

## Purpose
Define a neutral handoff format for participating models and functional components. This contract carries work products and provenance; it does not redefine another model's semantic domain, authority, or constitutional rules.

## Message envelope
```json
{
  "protocol": "SEM180_MODEL_INTERFACE",
  "schema_version": "0.1",
  "message_id": "msg_unique",
  "correlation_id": "workflow_unique",
  "epoch_id": "epoch_unique",
  "sender": {"model_id": "model_id_or_component_id", "role": "declared_role"},
  "recipient": {"model_id": "recipient_model_or_component", "role": "declared_role"},
  "artifact": {
    "artifact_id": "artifact_unique",
    "artifact_type": "SOURCE|EVIDENCE|CLAIM|RELATION|REPORT|CHANGE_PROPOSAL",
    "version": "0.1",
    "location": "durable_reference_or_null",
    "sha256": null
  },
  "epistemic_status": "OBSERVED|EXTRACTED|DERIVED|HYPOTHESIS|UNRESOLVED",
  "verification_status": "UNVERIFIED|PASS|FAIL|REVIEW_REQUIRED",
  "requested_action": "REVIEW|VALIDATE|SUMMARIZE|PROPOSE",
  "constraints": {
    "canonical_write_allowed": false,
    "scope": [],
    "max_output_tokens": null
  },
  "response": {
    "status": "QUEUED|RUNNING|COMPLETE|FAILED|ABSTAIN",
    "artifact_refs": [],
    "issues": []
  }
}
```

## Normative rules
1. Preserve sender, recipient, epoch_id, message_id, artifact version, and provenance through every handoff.
2. A receiving model may critique or transform an artifact only within its declared role and requested action.
3. Distinguish quotation, extraction, inference, hypothesis, and unresolved questions.
4. Do not treat another model's output as a primary source.
5. Do not silently rewrite another model's definitions, terms, or authority boundaries. Submit a change proposal instead.
6. `canonical_write_allowed` is false by default. This interface does not grant database permissions.
7. Human approval is a separate signed event, not a model-generated status string.
8. If required context or source material is missing, return UNRESOLVED and request the exact artifact; do not reconstruct it from memory.
9. Include failures and partial completion explicitly; never report a task COMPLETE if required outputs are missing.

## Boundary contract across Model 1–4
- Model 1: architecture, interfaces, boundary control, and review.
- Model 2: implementation infrastructure, demo sites, and first fractal POC.
- Model 3: data/evidence interface review against its assigned 14-project and 175-term materials; no alteration of their definitions.
- Model 4: infrastructure research, production requirements, scale and capacity research.

These role labels are the currently supplied project allocation and remain subject to the project's governing authority. This document does not delegate authority between models.

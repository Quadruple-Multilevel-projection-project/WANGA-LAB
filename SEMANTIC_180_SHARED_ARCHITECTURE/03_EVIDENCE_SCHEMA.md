# 03 — EVIDENCE_SCHEMA
**Version:** v0.1 | **Status:** DRAFT

## Data separation
Store four distinct record classes: SOURCE (identity and origin), EVIDENCE (captured source fragment), CLAIM (statement made about the world), and RELATION (typed connection between records). Do not merge them into one mutable document.

## Required evidence fields
| Field | Type | Requirement |
|---|---|---|
| source_id | string | Stable ID for the source record |
| source_url | URI string | Exact URL requested/captured |
| canonical_url | URI string or null | Canonical URL if explicitly observed; otherwise null |
| collected_at | RFC 3339 timestamp | UTC timestamp of capture |
| source_version | string or null | ETag, Last-Modified, revision, or documented snapshot identifier; null if unavailable |
| source_hash | string or null | SHA-256 of the exact stored raw bytes; null until bytes are durably stored and hashed |
| source_locator | object/string | Exact locator: page URL + fragment, heading, paragraph index, DOM selector, PDF page, or timestamp |
| raw_content_location | URI/path or null | Durable immutable object reference; null until persistence succeeds |
| extraction_method | string | Tool, version, mode, and extraction configuration |
| claim_id | string or null | Claim identifier; null for evidence not yet mapped to a claim |
| epistemic_status | enum | OBSERVED / EXTRACTED / DERIVED / HYPOTHESIS / UNRESOLVED |
| verification_status | enum | UNVERIFIED / PASS / FAIL / REVIEW_REQUIRED |

## Supporting record shapes
- SOURCE: source_id, source_url, canonical_url, collected_at, source_version, source_hash, raw_content_location, access_policy, capture_receipt.
- EVIDENCE: evidence_id, source_id, source_locator, verbatim_text_or_media_ref, extraction_method, content_hash.
- CLAIM: claim_id, claim_text, epistemic_status, verification_status, evidence_refs[], author_component, created_at.
- RELATION: relation_id, subject_id, predicate, object_id, evidence_refs[], epistemic_status, verification_status.

## Validation rules
1. Never fabricate source_hash or raw_content_location. Null is valid while unavailable.
2. Hash the exact immutable bytes stored, not a normalized text rendering. Record algorithm and byte length alongside the hash in implementation.
3. Every EVIDENCE record must reference an existing SOURCE.
4. Every CLAIM presented as evidence-backed must reference one or more EVIDENCE records.
5. Extraction is not verification. A successful fetch means only that content was retrieved.
6. Canonical URL is metadata, not proof of authenticity.
7. A failed or blocked fetch is recorded as an execution event, not as evidence of page contents.
8. Keep original language and verbatim text; translations and summaries are separate derived artifacts.

## Minimal JSON example
```json
{
  "source_id": "src_example_001",
  "source_url": "https://example.org/report",
  "canonical_url": null,
  "collected_at": "2026-12-07T00:00:00Z",
  "source_version": null,
  "source_hash": null,
  "source_locator": {"type": "heading", "value": "Overview"},
  "raw_content_location": null,
  "extraction_method": "NOT_YET_EXECUTED",
  "claim_id": null,
  "epistemic_status": "EXTRACTED",
  "verification_status": "UNVERIFIED"
}
```
This is a schema illustration, not a record of a real capture.

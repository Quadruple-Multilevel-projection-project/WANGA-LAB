# 02 — FRACTAL_CONSTELLATION_001
**Version:** v0.1 | **Status:** DRAFT

## Purpose
Specify one complete, bounded research cycle from task intake to reviewed evidence package. This is one five-role constellation of functional components and participating models, not a claim of a deployed multi-browser fleet or a collection of autonomous agents.

## Five roles and contracts

### 1. Constellation Manager — Google ADK (PROPOSED)
**Input:** authorized task envelope, epoch_id, source policy, limits, allowed domains.  
**Output:** task manifest, task assignments, run state, final execution report.  
**Must:** assign unique task_id; enforce timeout/retry ceilings; preserve epoch; stop on missing prerequisites.  
**Must not:** alter source text, assert evidence truth, approve canonical writes.

### 2. Collector / Browser Scout — Playwright (PROPOSED)
**Input:** task_id, approved URL/domain scope, browser policy, capture budget.  
**Output:** navigation receipt, response metadata, timestamps, raw page artifact reference, source URL.  
**Must:** obey robots/terms/access controls and rate limits; record redirects and failures.  
**Must not:** bypass authentication, CAPTCHAs, paywalls, or technical access restrictions; write canonical data.

### 3. Extractor — Firecrawl (PROPOSED)
**Input:** captured/approved URL and extraction instructions.  
**Output:** extracted text/structured blocks, extraction method/version, locator hints, raw artifact reference.  
**Must:** preserve source linkage and extraction provenance.  
**Must not:** convert extracted statements into verified claims.

### 4. Structure Mapper — deterministic Python module (PROPOSED)
**Input:** extraction artifact and schema version.  
**Output:** candidate SOURCE/EVIDENCE/CLAIM/RELATION records with stable IDs and explicit epistemic labels.  
**Must:** separate verbatim evidence from derived claims; preserve exact locators.  
**Must not:** silently normalize away distinctions or promote hypotheses to facts.

### 5. Independent Verifier — separate Python validator (PROPOSED)
**Input:** candidate records, raw artifact references, manifest and validation rules.  
**Output:** PASS / FAIL / REVIEW_REQUIRED with machine-readable reasons.  
**Must:** validate required fields, hashes, referential integrity, allowed enums and provenance.  
**Must not:** self-approve semantic claims or authorize canonical writes.

## Shared execution envelope
```json
{
  "protocol": "SEM180_COMPONENT_CONTRACT",
  "schema_version": "0.1",
  "epoch_id": "required",
  "task_id": "required",
  "component_id": "required",
  "role": "required",
  "input_refs": [],
  "constraints": {},
  "output_refs": [],
  "execution_status": "QUEUED|RUNNING|COMPLETE|FAILED|CANCELLED",
  "epistemic_status": "OBSERVED|EXTRACTED|DERIVED|HYPOTHESIS|UNRESOLVED",
  "verification_status": "UNVERIFIED|PASS|FAIL|REVIEW_REQUIRED"
}
```

## Single POC acceptance path
One authorized public URL → one browser capture → one extraction → one structured candidate package → independent schema/provenance validation → staging artifact → human review report. Repeat the same manifest and URL to test replay/idempotency.

## Safety and write boundary
All collection and processing components write only to a non-canonical staging area. Canonical write is outside this constellation and requires a separate human approval and a separately authorized deployment process. No component credential in this POC may have canonical database write privileges.

## Explicit non-goals
No parallel browser fleet, no thousands-of-browser claim, no autonomous site interaction beyond approved public-page capture, no canonical semantic updates, and no changes to the 14 projects / 175 terms / constitutional definitions.

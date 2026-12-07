# 04 — EXECUTION_AND_SCALING
**Version:** v0.1 | **Status:** DRAFT

## Measurement policy
Only report measurements produced by a reproducible run in the target environment. Each result must include run_id, epoch_id, timestamp, software versions, configuration, sample size, method, and raw execution receipt. Documentation claims and estimates are not measurements.

## Current verified activity
| Activity | Result | Evidence boundary |
|---|---|---|
| Create isolated Git branch from main | SUCCESS | GitHub integration returned branch name `model2/semantic-180-architecture-v0.1` |
| Browser capture in this branch | NOT RUN | No browser process launched |
| Extraction in this branch | NOT RUN | No extractor execution |
| Evidence persistence and hash | NOT RUN | No raw source artifact persisted |
| End-to-end replay | NOT RUN | No run to replay |
| Browser concurrency | NOT MEASURED | No concurrency benchmark |
| Failure/recovery | NOT MEASURED | No fault-injection test |
| Evidence quality | NOT MEASURED | No independent content audit |
| Cost per task | UNKNOWN | No billing data or priced run |

A previous conversational report mentioned two successful page fetches (529.085 ms and 404.570 ms). Those figures are not independently reproducible from this branch and are excluded from the benchmark baseline.

## POC benchmark protocol
Run 1: one approved public URL, concurrency=1, capture + extract + persist + validate.  
Run 2: same URL and manifest, replay mode; verify idempotency and stable source/evidence IDs.  
Run 3: induce a controlled timeout; verify bounded retry and terminal status.  
Run 4: after single-run acceptance, test concurrency=2 with two distinct permitted URLs.

Record:
- tasks_submitted, tasks_completed, tasks_failed, tasks_cancelled
- browser_instances_peak, concurrency_configured
- queue_wait_ms, navigation_ms, extraction_ms, persistence_ms, total_ms
- retry_count, recovery_success, timeout_count
- evidence_required_fields_passed, locator_accuracy_review, hash_recalculation_match
- provider_cost_actual, currency, billing_period, cost_method

## Scaling gates
Do not increase concurrency until single-task replay, evidence persistence, and timeout recovery pass. Increase in controlled steps (1 → 2 → 5 → 10), subject to provider quotas, site policies, and operator approval. Do not extrapolate linearly to hundreds or thousands of browsers.

## Acceptance criteria for WORKING
The complete path must pass at least three repeatable runs, include a replay, preserve raw artifacts and matching hashes, record failure/recovery behavior, and produce a reviewable report. No acceptance criterion has yet been met by a browser POC in this branch.

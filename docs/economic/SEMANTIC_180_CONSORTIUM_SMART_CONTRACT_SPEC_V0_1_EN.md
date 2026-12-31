# Semantic 180 — Consortium Smart-Contract System Specification
## Functional Boundaries, Data Model, Controls and Deployment Gates

**Document ID:** S180-ECON-SC-001  
**Version:** 0.1.0  
**Status:** Technical specification proposal; no production contracts deployed.

## 1. Purpose and non-goals

The smart-contract layer supports a multi-entity consortium by recording participation, work packages, contribution evidence references, review decisions, internal recognition metrics, approved rights references, and authorized payment instructions.

It does not:
- create a legal entity or partnership;
- itself assign intellectual property;
- turn SCU into a security, share, debt, or dividend;
- custody money or replace a bank, custodian, escrow, or regulated payment provider;
- decide legal entitlement, tax treatment, or regulatory status;
- autonomously distribute dividends or charitable funds;
- publish confidential personal data or source materials.

## 2. Contract modules

### 2.1 ParticipantRegistry
Stores participant/entity reference, role, tier, permission set, agreement identifier/version, effective date, and status. Personal identity documents remain off-chain.

### 2.2 WorkPackageRegistry
Stores work-package ID, commissioning entity, owner, scope hash/reference, budget ceiling, time policy, milestone definitions, acceptance criteria, dependency references, and status.

### 2.3 ContributionRegistry
Stores contribution ID, contributor reference, work-package ID, contribution type, evidence hashes/references, submitted time, approved time, version, source/permission status, and event history.

### 2.4 ReviewAndAppeal
Records assigned reviewers, conflict declarations, review status, reason codes, decisions, appeal windows, independent appeal outcomes, and reviewer identity references.

### 2.5 SCUAccounting
Stores formula version, approved inputs, calculation result, caps, correction events, and non-transferability flag. It must not expose a transfer or trading function.

### 2.6 RightsRegistry
Records a reference to an executed legal instrument, parties, right category, effective date, conditions summary, and current status. The signed instrument remains the authoritative legal source.

### 2.7 TreasuryPolicy
Stores approved signatories, quorum, thresholds, allowed purposes, per-transaction limits, emergency pause, and required external approvals.

### 2.8 PaymentInstruction
Creates a payment instruction only after off-chain invoice validation, budget confirmation, approval quorum, and accounting classification. Execution occurs through a regulated payment provider or authorized bank process.

### 2.9 AuditLog
Append-only events for changes, approvals, rejections, corrections, pauses, upgrades, and reconciliation references. Corrections create new events; they do not erase history.

## 3. Core event lifecycle

Proposed → Authorized Work Package → Work in Progress → Contribution Submitted → Review → Accepted / Partially Accepted / Rejected / Disputed → Compensation Approval (if contracted) → Payment Instruction → Reconciliation

Research with no final product may be accepted if the agreed research protocol, evidence, and report are delivered. Acceptance of a research result does not automatically create an equity or dividend right.

## 4. Data boundaries

On-chain or tamper-evident ledger fields should be limited to stable identifiers, hashes, statuses, timestamps, role references, agreement references, approval events, and non-sensitive accounting metadata.

Off-chain protected storage holds identity information, full source documents, private code, confidential research, employment data, invoices, bank details, and signed contracts. Access is role-based and logged.

## 5. Authorization matrix

| Action | Initiator | Required approval |
|---|---|---|
| Register participant | Secretariat | Identity/eligibility check and agreement confirmation |
| Create work package | Workstream lead | Budget owner and authorized contracting entity |
| Submit contribution/time | Contributor | Self-submission only; not self-approval |
| Approve time/output | Reviewer or manager | Independent reviewer; budget owner for payable time |
| Approve SCU | Assigned reviewers | Conflict-free review; appeal route |
| Register economic right | Legal/secretariat role | Executed agreement and authorized signatories |
| Create payment instruction | Finance | Contract, invoice, budget, tax/accounting checks |
| Execute treasury action | Finance initiator | Multi-signature quorum and provider controls |
| Upgrade/pause contracts | Technical administrator | Governance approval and documented emergency policy |
| Approve dividend | Company board/shareholders as required | Legal distributable-profit and solvency tests; outside SCU logic |

## 6. Threat model and controls

Threats include false time entries, collusive approvals, duplicate claims, contribution plagiarism, source/license violations, unauthorized IP assignment, SCU manipulation, treasury compromise, private-key loss, insider abuse, data leakage, and smart-contract vulnerabilities.

Controls include evidence references, reviewer separation, conflict disclosure, duplicate detection, capped budgets, multi-signature treasury, least privilege, rate limits, pause controls, independent audits, key recovery, off-chain privacy, and a documented incident process.

## 7. Deployment gates

- Gate 0: legal and accounting review of intended workflows.
- Gate 1: schema and threat-model review.
- Gate 2: local unit tests and property-based tests.
- Gate 3: sandbox/testnet pilot with no real funds.
- Gate 4: independent smart-contract security audit.
- Gate 5: governance approval, provider integration, operational runbooks.
- Gate 6: limited production rollout with caps, monitoring, reconciliation, and emergency pause.

No deployment gate may be bypassed by a workstream lead. Production use requires explicit authorization.

## 8. Minimum acceptance tests

1. Participant without a valid agreement cannot receive protected access.
2. Contributor cannot approve their own time, output, or SCU.
3. Duplicate contribution IDs are rejected.
4. A rejected contribution remains visible in the audit history with its reason.
5. A correction appends a new event and preserves the prior record.
6. SCU cannot be transferred or traded.
7. SCU alone cannot create a payment or dividend instruction.
8. Restricted grant funds cannot be routed to an unrelated commercial or investment purpose.
9. Payment cannot exceed the approved work-package budget.
10. Treasury execution requires the configured multi-signature quorum.
11. Paused contracts cannot execute treasury actions.
12. A rights entry without a signed legal instrument reference remains pending.
13. Confidential content is not written to public-chain storage.
14. Dividend workflows require an external legal/accounting approval record.
15. Every payment instruction can be reconciled to a contract, invoice, approval, and payer.

**Status boundary:** this document specifies a proposed system. It does not claim that contracts have been coded, audited, deployed, or connected to real funds.
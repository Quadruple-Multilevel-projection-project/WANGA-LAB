# Semantic 180 — Economic Consortium Blueprint
## Multi-Entity Governance, Participation, Funding and Value-Sharing Architecture

**Document ID:** S180-ECON-CONSORTIUM-001  
**Version:** 0.1.0  
**Status:** Architecture proposal; not a formed legal consortium or an executed agreement.  
**Parent architecture:** Semantic 180 / AoA / VTA / Engineering Gap Register.

## 1. Design objective

Create a federated economic consortium that enables independent contributors, research groups, software companies, institutions, funders, and investors to collaborate on Semantic 180 while preserving:
- each participant's contribution history and attribution;
- source, context, version, and intellectual-property provenance;
- separation of work compensation, capital investment, donations, licensing, revenue participation, and dividends;
- transparent governance and auditable financial controls;
- participant protections and a sustainable path to paid work;
- the ability to add or remove participating entities without transferring all project assets or authority to one party.

The consortium is a coordination and contractual architecture. It is not automatically a corporation, charity, fund, bank, or legal person. The final legal form and jurisdiction remain unresolved pending professional advice and founder approval.

## 2. Recommended topology: federated, multi-entity structure

Use a consortium agreement as the common coordination layer, with separate legal entities only where their distinct functions require them. Do not create every proposed entity immediately. Activate each only after a business case, funding, jurisdictional analysis, and governance approval.

### Layer A — Consortium Council and Secretariat
**Function:** shared governance, membership, workstream coordination, common standards, budget recommendations, and dispute routing.

**Legal form:** initially a contractual consortium or collaboration agreement among founding participants/entities; later a dedicated association or company only if counsel recommends it.

**Must not:** automatically own every participant's IP, control all funds, or override source/axiom authority.

### Layer B — Core IP and Stewardship Entity (conditional)
**Function:** hold or administer specifically assigned project IP, trademarks, software rights, and licenses where legally appropriate.

**Controls:** written IP schedules, contributor-specific assignment or license terms, open-source compatibility, provenance, reversion/termination rules, and independent audit.

**Boundary:** no transfer of pre-existing IP by implication. Background IP remains with its owner unless a separate written license or assignment is signed. Source texts, axioms, and scholarly materials retain their stated source status and applicable rights.

### Layer C — Operating and Development Company
**Function:** contract with customers and vendors, employ or engage contributors, own operational equipment, deliver paid services, license authorized products, and pay approved work packages.

**Revenue:** service fees, implementation, support, subscriptions, licensing, and other lawful commercial revenue.

**Boundary:** commercial revenue and operating costs are accounted for separately from charitable donations and investor capital.

### Layer D — Independent Foundation / Research Fund (conditional)
**Function:** receive eligible donations and grants for charitable, educational, or research purposes consistent with its governing documents and donor restrictions.

**Boundary:** independent governance and restricted accounting. No automatic transfer of donations to the Operating Company, IP Entity, or investors. Any grants or service contracts must be lawful, mission-consistent, documented, independently approved, and priced appropriately.

### Layer E — Investment Vehicle(s) (conditional and regulated)
**Function:** raise or pool investment capital only through a structure permitted by the relevant jurisdictions and investor eligibility rules.

**Boundary:** no public solicitation, crowdfunding, pooled investment, token issuance, or management of third-party assets until securities, financial-services, tax, AML/KYC, custody, and marketing requirements have been reviewed and all required authorizations obtained.

### Layer F — Treasury, Payment and Escrow Providers
**Function:** hold and transmit money through appropriately regulated banks, payment providers, custodians, or escrow providers; maintain segregated accounts and reconciliations.

**Boundary:** smart contracts may create payment instructions or audit records but should not be treated as a substitute for regulated custody, banking, or legal control of funds.

## 3. Relationship map

Participants and Member Entities  
→ Consortium Agreement + Council  
→ Workstream and Work-Package Contracts  
→ Contribution Ledger + Review  
→ Approved Compensation / Contractual Rights  
→ Operating Company / IP Licenses / Foundation Grants / Investment Vehicle  
→ Regulated Payment and Custody Providers

The Foundation and Investment Vehicle are separate branches. Donations do not flow into investment pools by default. The IP Entity is not automatically the employer, fund manager, or dividend payer. The Consortium Council coordinates but does not create legal rights beyond the agreements signed by the relevant parties.

## 4. Membership and participation tiers

Use the four project tiers:
1. Associate — participation, research, review, and community contribution.
2. Contributor — assigned and evidenced work packages.
3. Architect / Workstream Lead — technical or domain responsibility and delivery oversight.
4. Founding Partner / Core Steward — sustained strategic stewardship and agreed commitments.

Record separately:
- **Participation tier:** responsibility and access level.
- **Contributor status:** submitted, reviewed, accepted, rejected, disputed.
- **Capital status:** donor, grantor, investor, lender, or none.
- **IP status:** background IP owner, licensee, assignee, author, or none.
- **Economic-rights status:** wage/fee, milestone fee, revenue share, vesting right, equity, dividend eligibility, or none.

No tier automatically grants equity, voting control over all matters, or dividend rights.

## 5. Contract stack

Each participant or entity signs only the contracts applicable to its relationship.

| Contract | Parties | Purpose |
|---|---|---|
| Consortium Membership Agreement | Consortium and member | Membership, governance, confidentiality, access, dispute routing |
| Participation Agreement | Project and individual/entity | Tier, role, obligations, conduct, permissions |
| Work Package Agreement | Commissioning entity and contributor | Scope, budget, time rules, milestones, acceptance, payment |
| Contribution & Attribution Schedule | Contributor and relevant rights holder | Record, attribution, evidence, status, authorship |
| IP Background & Foreground Schedule | Contributor/entity and rights holder | Existing IP, new IP, license/assignment, open-source terms |
| Confidentiality & Data Agreement | Relevant parties | Confidentiality, privacy, data security, retention |
| Economic Participation Agreement | Obligor and participant | Defined revenue participation, vesting, caps, conditions, audit |
| Investment Subscription / Shareholder Agreement | Issuer/vehicle and investor | Investment, risk, securities rights, governance |
| Grant Agreement | Foundation/funder/grantee | Restricted purpose, milestones, reporting, clawback where lawful |
| Treasury & Payment Mandate | Account holder and provider | Signatories, payment limits, segregation, reconciliation |
| Dispute and Appeals Protocol | Relevant parties | Independent review, escalation, mediation/arbitration/court as agreed |

The exact parties, governing law, tax treatment, enforceability, and mandatory disclosures require legal review.

## 6. Contribution evidence architecture

Each contribution is a versioned record with a stable ID and immutable event history. Suggested fields:

- contribution_id;
- participant_id and verified identity reference (personal data stored off-chain);
- project, domain, workstream, and work_package_id;
- contribution_type: research, source, design, code, test, review, management, validation, negative result, blocker, prevention, or other;
- description and intended outcome;
- start/end or duration, with submitted and approved time distinguished;
- evidence references: commits, documents, test reports, source locations, meeting records, or review artifacts;
- source and license/permission status;
- parent/child and dependency relationships;
- reviewer(s), conflicts disclosed, decision, rationale, and appeal status;
- status: DRAFT, SUBMITTED, UNDER_REVIEW, ACCEPTED, PARTIALLY_ACCEPTED, REJECTED, DISPUTED, or ARCHIVED;
- provenance, version, hash, and correction history.

Do not put sensitive personal data, credentials, private source material, or confidential code on a public chain. Store protected evidence in access-controlled systems; record hashes and references only where appropriate.

### Time recognition

Use four separate time states:
1. submitted time;
2. manager-reviewed time;
3. approved billable/compensable time under a Work Package Agreement;
4. non-billable but recognized research or governance effort.

No automatic payment follows from a raw time entry. The work package must define which time category is payable, at what rate or cap, and who approves it.

### Negative and non-output contributions

A research effort can be accepted as a valid contribution even when the hypothesis fails or no final artifact is produced, if it has a defined question, method, evidence, result, and review. The system records the result and learning; payment still depends on the pre-agreed work terms.

## 7. SCU — Semantic Contribution Units

SCU may be used as a non-transferable internal recognition metric. It must not be represented as a token, share, debt, security, guaranteed payment, or dividend claim.

Illustrative formula:

SCU = approved effort × responsibility/complexity × evidence quality × relevance

Before adoption, define:
- rating scales and evidence;
- role-neutral calibration;
- caps and anti-gaming rules;
- independent review and appeals;
- conflict-of-interest controls;
- treatment of team and shared contributions;
- no double counting of the same output;
- versioning of the formula;
- prohibition on retroactive reduction of already-approved records.

SCU should not determine cash payments or ownership unless a separately negotiated and legally reviewed agreement expressly uses it as one input.

## 8. Economic waterfall and accounting separation

Do not create one pooled pot for all inflows. Maintain separate ledgers, bank accounts, budgets, and approvals for:

1. **Donations and restricted grants:** used only for permitted purposes under donor and foundation restrictions.
2. **Investment capital:** used under the investment documents and applicable law; not treated as revenue or donation.
3. **Operating revenue:** commercial income of the entity that earned it, less costs, taxes, liabilities, and reserves.
4. **Contributor compensation:** wages, fees, milestone payments, and approved expenses under contracts.
5. **Contractual revenue participation:** paid only according to a defined agreement and audited calculation base.
6. **Dividends:** paid only by a company to legally eligible shareholders from distributable profits after required approvals and solvency/capital tests.
7. **Impact grants:** separately governed disbursements to eligible recipients.

Every flow needs a named legal payer, payee, purpose, source of funds, authorization, accounting classification, and audit trail.

## 9. Governance model

Establish distinct decision domains:

- **Source and Knowledge Stewardship:** protects source fidelity, axioms, provenance, and epistemic status. It cannot silently alter source content.
- **Technical Architecture Council:** approves interfaces, technical standards, security, and engineering acceptance.
- **Workstream Leads:** manage delivery within approved scope and budgets.
- **Economic and Finance Committee:** reviews budgets, payment policy, reserves, and financial reporting.
- **Independent Audit and Ethics Function:** reviews conflicts, contribution disputes, allocation fairness, and restricted-fund compliance.
- **Member Assembly / Council:** approves reserved matters under the consortium agreement.

Reserved matters should include changes to the constitution/consortium agreement, IP transfers, issuance of equity or tokens, borrowing, related-party transactions, changes to economic-rights rules, dissolution, mergers, and material changes to source/axiom stewardship.

No single workstream lead may unilaterally approve their own contribution, invoice, SCU assessment, or distribution.

## 10. Smart-contract architecture

Build in stages. Do not deploy financial contracts with real funds in the first iteration.

### Contract modules
- Registry: participant and entity references, roles, permissions, agreement version.
- WorkPackage: scope, budget ceiling, milestones, time policy, acceptance conditions.
- ContributionRegistry: contribution events, evidence hashes, status, attribution.
- ReviewAndAppeal: reviewer assignment, conflict declarations, decisions, appeals.
- SCUAccounting: versioned formula and internal recognition totals.
- RightsRegistry: pointer to signed off-chain legal instrument and status; not a substitute for it.
- TreasuryPolicy: signatories, multi-approval thresholds, permitted purposes, limits.
- PaymentInstruction: approved payment request to regulated provider; no autonomous custody.
- AuditLog: append-only event history and reconciliation references.

### Mandatory safeguards
- multisignature approval for treasury actions;
- role-based access and least privilege;
- time delays and emergency pause;
- independent security audit before production;
- testnet and sandbox first;
- no public token sale or speculative token;
- no automatic dividend distribution;
- manual legal/accounting approval for regulated or discretionary actions;
- correction events rather than destructive edits;
- versioned contract upgrades with explicit governance approval.

## 11. Initial implementation roadmap

### Stage 0 — Founder decisions and legal discovery
Decide founding parties, initial jurisdiction(s), purpose, IP baseline, funding boundaries, and who can approve commitments. Obtain legal, tax, and regulatory analysis before soliciting investment or donations.

### Stage 1 — Contractual consortium and contribution ledger
Execute a limited pilot consortium agreement and participation/work-package templates. Build an off-chain ledger with audit history, access controls, evidence links, review, and appeals. No token and no real-fund smart-contract custody.

### Stage 2 — Paid work packages and first demonstrator
Select a small set of VTA work packages. Fund them with an approved budget. Test time recognition, research-result acceptance, attribution, invoices, payments, and dispute handling.

### Stage 3 — Economic-rights pilot
Only after legal review, pilot a narrowly defined contractual revenue participation or vesting mechanism. Do not imply that SCU itself is an equity instrument.

### Stage 4 — Separate funding entities
Create a foundation, operating company, IP entity, or investment vehicle only where required and adequately funded. Keep their accounts, boards, obligations, and funds separate.

### Stage 5 — Audited smart-contract automation
Automate low-risk registry and approval workflows first. Add payment instructions only after security, legal, accounting, and provider reviews. Never use code to bypass legal approvals.

## 12. Initial work packages for building the consortium

| ID | Work package | Deliverable |
|---|---|---|
| ECO-01 | Consortium Constitution | membership, governance, reserved matters, exit and dispute rules |
| ECO-02 | Legal Entity & Jurisdiction Analysis | options paper; no jurisdiction assumed |
| ECO-03 | Participation Tier Framework | role, access, obligations, progression |
| ECO-04 | Contribution Ledger Schema | versioned record, evidence, time, attribution, review |
| ECO-05 | SCU Policy | calibration, anti-gaming, appeals, non-transferability |
| ECO-06 | Work Package & Compensation Templates | budgets, time rules, milestones, payment terms |
| ECO-07 | IP and Licensing Framework | background/foreground IP, authorship, open-source compatibility |
| ECO-08 | Funding Separation Policy | donations, grants, investment, revenue, reserves |
| ECO-09 | Economic Rights Framework | revenue participation, vesting, equity and dividend boundaries |
| ECO-10 | Smart Contract Technical Specification | modules, roles, threat model, event schemas |
| ECO-11 | Audit, Ethics & Dispute Framework | independent review and appeals |
| ECO-12 | Pilot and Demonstrator | tested pilot using selected VTA work packages |

## 13. Decisions intentionally left open

The following are UNKNOWN until the founders and qualified advisers decide them:
- jurisdiction and legal form of the consortium;
- identity of founding members and participating entities;
- whether the initial structure is contractual only or includes a company/association;
- ownership or licensing of existing and future IP;
- whether a foundation is appropriate and eligible;
- whether an investment vehicle is needed and legally permissible;
- SCU scales, weights, and whether any agreement may reference them;
- compensation rates, budgets, vesting, revenue-share percentages, and caps;
- governing law, tax treatment, dispute forum, and regulatory permissions.

No percentages, dividends, ownership allocations, legal status, or investor rights are invented in this blueprint.

## 14. Acceptance criteria for the first consortium pilot

The pilot is successful only when:
1. every participant has a signed applicable agreement;
2. every work package has an owner, scope, budget, and acceptance criteria;
3. time and non-output research contributions can be recorded and reviewed;
4. contributors can inspect their own records and appeal decisions;
5. no one can approve their own payment or contribution alone;
6. IP and source permissions are recorded before publication or commercialization;
7. restricted donations, investment funds, and operating revenue are not commingled;
8. payments reconcile to approved contracts and accounting records;
9. the system preserves history and does not overwrite prior records;
10. independent review confirms the pilot's controls.

**The consortium is not considered legally formed, funded, or operational merely because this blueprint or its software is published.**
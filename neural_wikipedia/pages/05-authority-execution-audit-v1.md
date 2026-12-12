# Authority, Execution and Audit — Role Boundaries

**Page ID:** `nw-authority-execution-audit-v1`  
**Version:** 1.0.0  
**Status:** PROJECT ARCHITECTURE SUMMARY; DEPLOYMENT NOT CLAIMED

## Purpose

The available Magma X architecture separates task governance, semantic authority, execution, tool access and human oversight. This page records the responsibilities explicitly named in the source without inventing the full enumeration of the six responsibility planes.

## Named responsibility owners

| Owner / component | Responsibility stated in the source |
|---|---|
| Model 1 / KRAKEN | Overall integration, architecture decisions and preservation of model boundaries |
| Semantic 180 | FEK/REL, source boundaries, claim-status classification and semantic approval |
| Epistemic Bridge | Eye contract, retina, Aperture, Bat Ayin, channels and Bat Kol |
| XT 800 | Governance, orchestration, permissions, approvals, audit and routing |
| Model 2 | Websites, interfaces, diagrams and demonstrations |
| Model 3 | Extraction of the 14 and 175 catalogs, Gate XIII, ontology and relations |
| Model 4 | Schemas, parser, graph/provenance store, adapters, tests and engineering/production planning |
| Persona X | Identity, instances, memory and permission tests |
| Human authority | Approval of sensitive external actions, publication and deployment |

**Source:** Recall card [2. שש מישורי האחריות](https://app.recall.it/item/686dc2c9-a650-4e0b-b18e-b433e5800d61), responsibility table.

The card refers to six responsibility planes, but the accessible material does not provide a complete canonical list of all six plane names and definitions. This page therefore records the named owners and duties, not an invented six-row plane taxonomy.

## Separation rules

- Identity, authority, permissions and memory are distinct objects.
- The execution plane cannot grant itself authority.
- Governance cannot silently rewrite the fixed epistemic core (FEK).
- A language model is an execution engine, not the final source of semantic authority.
- External actions require the relevant permission and, where specified, human approval.
- Each instance should have an explicit identity, memory scope and permission scope.

## Runtime sequence

The operational summary records:

`Intake → Filtering → Focus → Authority → Execution → Audit`

Execution occurs only after the authority decision. Audit records should make it possible to reconstruct the input, source units, relation assignments, decision and output.

## Minimum audit record

A trace should retain:

- task and instance identifiers;
- original input and source references;
- permissions and declared scope;
- FEK and catalog versions;
- R0–R8 stage outputs;
- REL assignments and review state;
- Or Av and Or Sag as separate outputs;
- conflicts and unknowns;
- Bat Kol decision and reason codes;
- tool/model calls and returned outcomes;
- human approval references where required.

This is a proposed minimum documentation checklist derived from the source architecture, not a claim that every field is already implemented.

## Safety and governance blockers

- No credentials belong in source files or audit logs.
- Shared memory across instances requires explicit scope.
- Tool calls require policy enforcement and audit.
- Sensitive publication, deployment, identity, financial, legal and signature actions require human authorization as specified by the project.
- A LOCK is not bypassed by ordinary workflow permissions.

## Related pages

- [Bat Ayin and Bat Kol](04-bat-ayin-bat-kol-contract-v1.md)
- [Source and record boundaries](01-semantic180-source-and-record-boundaries-v1.md)
- [R0–R8 processing pipeline](02-retina-r0-r8-pipeline-v1.md)

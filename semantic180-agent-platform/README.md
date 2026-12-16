# Semantic 180 Multi-Agent Platform — Bootstrap

**Status:** Draft configuration / not deployed / agents inactive  
**Authority:** Human project owner retains final decision authority.  
**Repository:** WANGA-LAB (additive integration branch). The separately requested `Semantic-180-Automation` repository was not available through the connected GitHub capability; no repository was created.

## Purpose

Provide a provider-neutral, multi-instance agent configuration with GitHub as the versioned source of configuration, Second Brain as the operational knowledge/workspace store, Recall as a searchable source library, and Gmail / AgentMail as separately governed communication channels.

This directory defines a proposed runtime contract. It does not create model accounts, OAuth grants, service accounts, inboxes, provider webhooks, credentials, cloud deployments, or active agents.

## Architecture

- **XT 800 / Governance:** task routing, schedules, permission checks, approvals, audit and stop controls.
- **Semantic 180 / Semantic authority:** FEK/REL boundaries, source custody, status classification, anti-drift and UNKNOWN preservation. It does not send messages or grant external permissions.
- **Magma X / Persona registry:** stable persona identity separated from model engine and runtime instance.
- **Execution adapters:** interchangeable model providers; each runtime instance receives a scoped task envelope.
- **Memory adapters:** Second Brain and Recall are distinct stores with explicit provenance and read/write capabilities.
- **Communication adapters:** Gmail is the user's connected mailbox; AgentMail provides agent-owned inboxes when provisioned. They are not merged.
- **Human governance:** approval for external messages, credential changes, publication, deployment, financial/legal actions and irreversible writes.

## Initial role roster

See `config/agents.yaml`. Roles are blueprints, not deployed agents. A role may be instantiated in more than one environment; each instance must have a distinct `instance_id`, isolated memory scope and explicit permission profile.

## Logical execution boxes

See `config/instances.yaml`. The boxes are logical deployment targets, not proof that separate cloud machines or ChatGPT accounts exist.

## Connection truth at bootstrap

| System | Current evidence | Configuration treatment |
|---|---|---|
| GitHub | Connected repository write access confirmed for this branch | Versioned config and PR only |
| Second Brain | Search/read and document-write tools available in ChatGPT session | Workspace adapter; external GitHub Actions access not assumed |
| Recall | Search/fetch read access confirmed; write capability not available in this session | Read-only adapter; handoff/manual sync for writes |
| Gmail | Connected Gmail tools available in ChatGPT session | Draft-first; send requires approval; GitHub runner does not inherit ChatGPT OAuth |
| AgentMail | Connector available; inbox inventory returned zero inboxes | Provisioning remains pending; do not invent an address |
| Model providers | No provider API keys or external model endpoints supplied | Adapter placeholders only |

## Start-up sequence

1. Review the configuration and approve the agent roster.
2. Create provider credentials in the chosen secret manager; never commit secrets.
3. Provision AgentMail inboxes and define authorized recipients.
4. Configure the Second Brain / Recall bridge using supported APIs or an explicitly approved relay. No automatic cross-store synchronization is assumed.
5. Run static validation and security review.
6. Deploy one non-production vertical slice with all outbound actions disabled.
7. Verify source capture, memory read-back, audit trace, failure handling and permission enforcement.
8. Enable only the specifically approved capabilities.

## Safety defaults

- All agents are inactive until explicitly deployed.
- Outbound email, external HTTP calls, repository writes to protected branches, publishing and deployment are disabled by default.
- No automatic send to addresses found in old notes or mail.
- No shared secrets in prompts, artifacts, issues, logs or repository files.
- UNKNOWN is retained; no inference of provider access or successful delivery.
- Model output is not an authority decision. Semantic 180 and human approval boundaries remain separate.

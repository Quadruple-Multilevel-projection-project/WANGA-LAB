# Language Logic Engine — Product Proof of Concept

**Public demonstration:** https://headless-uzqpabmhmpr-artsemcontract-140e.wix-site-host.com  
**Plugin:** https://chatgpt.com/plugins/plugins_6b170cc2818c8191951af9fe20180ced  
**Architecture map:** https://cloudmindmaps.app/m/MtqMb-QuaKwyNmrB  
**Package version:** 0.2.0  
**Current state:** website published; private skills-only plugin updated; natural-language adapter not implemented.

## Product definition

Language Logic Engine is intended to apply a source-derived logic method to natural-language sentences. Its workflow is:

1. preserve the original sentence;
2. extract literal components;
3. identify source-backed terms and roles;
4. represent explicit relations;
5. validate provenance, contradictions and missing premises;
6. return a structured result with epistemic status.

The four interface dimensions are Sentence, Terms, Relations and Network. They are navigation/representation dimensions, not a substitute for verified source definitions.

## Existing implementation boundary

The repository's `logic_engine_v1` is a bounded deterministic symbolic kernel. Its README documents explicit rule matching, evidence-reference eligibility, derivation traces, contradiction review, scope/permission gates and corpus validation. It explicitly does not parse natural language or provide general NLP.

The current Wix walkthrough splits a sentence into whitespace-delimited units and allows manual labels. It is a UI demonstration only, not an automatic analysis engine.

## Source limits

The supplied `Logic_175x14_Pipeline_HE.md` identifies itself as a work document, not a verified implementation specification. It says the original 175×14 workbook was unavailable, and `Term_001`…`Term_175` and `Gate_01`…`Gate_14` are placeholders. Canonical term and gate names must not be invented.

## Integration policy

GitHub is the code and evidence repository. Wix hosts the public product brief. The private plugin package supplies two portable skills: source-grounded sentence analysis and orchestration of tools available in the current host. Living Brain, CloudMindMaps, Mind Maps Generator, Portable Mind Maps, Semantic 180 Language Anchor and other connectors are not all persistent dependencies of this plugin. A persistent connection requires a verified endpoint/app reference, permission and an end-to-end test. 1 Billion Brain Cells is a brain-training game, not a semantic reasoning engine.

## Development gates

- [ ] Recover canonical source text and workbook.
- [ ] Verify the 175 term names/definitions and 14 gate names.
- [ ] Formalize schemas and source-linked rules.
- [ ] Implement a natural-language adapter.
- [ ] Connect adapter to the symbolic kernel through a tested interface.
- [ ] Build a labelled Hebrew sentence benchmark.
- [ ] Evaluate accuracy, abstention, false positives and reproducibility.
- [ ] Publish a production MCP service and interactive ChatGPT App view.

Do not mark a gate VERIFIED without retained evidence.

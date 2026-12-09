# EXECUTION ORDER — MODEL 2 START NOW
Status: ACTIVE EXECUTION DIRECTIVE
Project: Semantic 180
Target branch: `model2/semantic-180-architecture-v0.1`

## 1. Immediate instruction to Model 2

Stop extending architecture discussion. Begin implementation now, in the existing target branch, against directives 11, 12, and 13.

The immediate deliverable is a runnable, inspectable pseudo-prototype of the controlled self-learning and self-evolving architecture. Do not claim production readiness. Do not claim a capability is implemented until the code, execution trace, and test evidence demonstrate it.

### Required execution sequence

1. Inspect the current repository, branch, and directives 11–13. Report the actual starting commit and existing implementation.
2. Create the smallest runnable vertical slice:
   - configuration schema and version identifier;
   - immutable baseline configuration;
   - candidate configuration store and diff;
   - isolated candidate sandbox;
   - fixed evaluation suite and explicit acceptance invariants;
   - baseline-versus-candidate evaluator;
   - decision record: ACCEPT / REJECT / UNRESOLVED;
   - versioned staging promotion and rollback.
3. Connect the vertical slice to the 14-medusa registry and neural-server routing only to the extent supported by existing source/code. Do not invent missing term allocations, ports, schemas, or runtime behavior.
4. Add an execution trace and reproducible run instructions. Include actual command outputs and test results; label mocks and simulations explicitly.
5. Add the detailed Mermaid architecture and execution diagrams specified below.
6. Publish every implementation step in the repository: commit code, tests, diagrams, evidence, blockers, and a concise progress log to this working branch. Keep changes reviewable and incremental.
7. Finish with a precise status: IMPLEMENTED / PARTIAL / BLOCKED for each requirement, with file paths, commit SHAs, test commands/results, and unresolved items.

## 2. Protected boundaries

- Do not write to or replace the canonical source corpus.
- Do not merge to main, publish externally, or deploy.
- Do not connect Network-48, Kraken 0.7, or external systems without verified interface contracts and explicit authorization.
- Preserve source provenance and the Semantics / Interpretation / Falsehood distinction.
- No self-modification of protected invariants, evaluator criteria, provenance rules, approval gates, or rollback controls.
- Architecture changes remain candidates until they pass the fixed evaluation suite.
- If source, schema, permission, or runtime evidence is missing, mark BLOCKED or UNRESOLVED. Do not fill gaps by assumption.

## 3. Required Mermaid diagrams

Include at least these detailed diagrams in the repository, preferably in `SEMANTIC_180_SHARED_ARCHITECTURE/diagrams/`, and link them from the implementation report:

### A. System architecture
Show separately:
- source corpus (read-only);
- LLM core;
- 14-medusa registry and medusa units;
- neural-server clusters inside each medusa;
- 175-term index (only source-verified mappings);
- evidence/provenance layer;
- learning/orchestration layer;
- architecture evolution engine;
- candidate sandbox;
- fixed evaluator and invariant gate;
- versioned staging configuration;
- runtime interface / user task path;
- approval boundary and rollback path.

### B. Learning and evolution loop
Show:
OBSERVE → DIAGNOSE → DESIGN CANDIDATE → BUILD SANDBOX → VALIDATE → EVALUATE → COMPARE → ACCEPT / REJECT / UNRESOLVED → VERSION → MONITOR → NEXT ITERATION.
Make rejection, unresolved, and rollback paths explicit.

### C. Data, evidence, and authority flows
Separate task flow, data flow, evidence/provenance flow, candidate-configuration flow, and human approval flow. Do not draw an arrow that implies write access to the canonical corpus.

### D. Runtime sequence
Show one reproducible task from input through medusa/neural-server routing, evidence capture, candidate evaluation, decision, and trace output. Label every mock or unimplemented component.

## 4. Overnight review request — Grok / Agent 008

Grok is requested to conduct an independent review of Model 2's actual committed work during the overnight review window. Review the implementation and evidence, not just the architecture prose.

Review tasks:
1. Inspect each new/changed file and commit in the target branch.
2. Compare implementation against directives 11–14 and the protected boundaries above.
3. Run the documented tests where the environment permits; otherwise identify exactly what could not be run.
4. Challenge the Mermaid diagrams against the code: identify missing components, false connections, ungrounded hierarchy, hidden write paths, and mismatches between diagram and implementation.
5. Identify semantic drift, unsupported claims, source-boundary violations, unverified integrations, and confusing use of the terms “self-learning”, “self-evolving”, “neural server”, and “medusa”.
6. Propose concrete improvements, each tied to a file, line/section, observed defect, and testable correction.
7. Classify each finding as BLOCKER / MAJOR / MINOR / QUESTION and distinguish source-backed findings from reviewer interpretation.
8. Do not edit protected files or approve/merge/publish. Submit review findings as a separate report or issue/comment, preserving Model 2's authorship and change history.

Grok must not assume the overnight review is a scheduled background process unless an actual scheduler/agent run is configured and evidenced. If no such facility is available, perform the review when activated and record the actual review time and scope.

## 5. Completion criteria

The first implementation milestone is complete only when:
- the vertical slice runs reproducibly;
- baseline and candidate are evaluated on the same fixed tests;
- decision and evidence are persisted;
- rollback is demonstrated;
- Mermaid diagrams match the implementation;
- Model 2 publishes a progress/evidence report;
- Grok's independent review is recorded, or explicitly marked NOT YET PERFORMED.

No narrative claim substitutes for executable evidence.

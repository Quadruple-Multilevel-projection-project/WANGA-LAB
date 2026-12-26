# Verification and regression test plan

No full M-domain engine is claimed as implemented by this baseline. The following tests are required before a module can be marked TESTED or VERIFIED.

## A. Source integrity
- Preserve source hash and source locator through every extraction.
- Ensure transformed claims retain source spans and context.
- Ensure no source record is overwritten by a derived record.

## B. Typed graph
- Reject edges without relation type, direction policy, scope and provenance.
- Reject endpoint type mismatch unless an explicit bridge contract permits it.
- Preserve multi-participant relations as hyperedges when pairwise flattening loses roles.

## C. Mathematical checks
- Verify `comb(22,2) == 231`.
- Verify ordered-pair count `22*22 == 484` and diagonal count `22`.
- Test modular claims only with explicit modulus and exponent domain.
- Test cycle synchronization against compatibility and coprimality requirements.
- Test projection codomains and map composition.

## D. Logic and decision guard
- Contradiction fixture must return LOCK.
- Missing source or missing proof obligation must return ABSTAIN.
- PASS requires all required source, scope, typing and proof gates.
- An analogy must never be promoted to equivalence by the guard.

## E. Cross-domain mappings
- Positive and negative examples for every Q/S/M mapping.
- Counterexample search and preservation audit.
- Distinguish physical quantum state from a semantic state label.
- Distinguish string-theory objects from metaphorical string/connection language.

## F. Regression and drift
- Re-run all accepted source fixtures after schema or mapping changes.
- Compare claim IDs, source spans, relation types and semantic status.
- Report additions, removals, changed edges and unresolved differences.

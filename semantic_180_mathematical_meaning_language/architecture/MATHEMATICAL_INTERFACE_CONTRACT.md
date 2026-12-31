# Mathematical interface contract

Every mathematical module must declare:

```yaml
module_id: stable-id
objects:
  - id: object-id
    type: explicit mathematical type
    domain: set/space/category
    codomain: if applicable
operations:
  - id: operation-id
    arity: integer or variadic
    preconditions: []
    postconditions: []
relations:
  - id: relation-id
    source_types: []
    target_types: []
    direction: directed | undirected | n-ary
    provenance: source-claim-id
invariants: []
assumptions: []
counterexamples: []
status: PROPOSAL | HYPOTHESIS | TESTED | VERIFIED | UNKNOWN
```

An operation is not executable merely because its name or formula is present. It requires typed inputs, preconditions, deterministic behavior where claimed, error conditions, tests and evidence.

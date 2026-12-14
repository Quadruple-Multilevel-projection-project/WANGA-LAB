# Formalism Register — candidate mathematics and proof obligations

This register distinguishes standard mathematical identities from project hypotheses and source-derived claims. It is not a proof catalogue.

| ID | Candidate formalism | Correct typed statement | Project use | Status / obligation |
|---|---|---|---|---|
| F-01 | Positional numeral system | (N=\sum_{i=0}^{k} d_i b^i), with base (b\ge2) and digits (0\le d_i<b) | place value / wheel | Standard mathematics; historical source mapping requires source evidence |
| F-02 | Modular arithmetic | (a\equiv b\pmod m\iff m\mid(a-b)) | Libra / remainder checks | Standard; identify modulus and valid input domain every time |
| F-03 | Cyclic group | (C_n=\mathbb Z/n\mathbb Z) | cycle and periodicity | Standard; actual cycle lengths must be derived, not assumed |
| F-04 | Angle partition | (\theta_j=2\pi j/n\), (j=0,\ldots,n-1) | 360-degree partitions | Standard; choice of n is domain-specific |
| F-05 | Unordered pairs | (\binom{22}{2}=231) | 231 distinct pairs among 22 letters | Standard combinatorics; this is not the set of all 22×22 ordered pairs |
| F-06 | Ordered pairs | (22^2=484) | directed/ordered letter relations | Standard; do not conflate with 231 unordered pairs |
| F-07 | Diagonal pairs | (22) pairs ((a,a)) | self-relations | Standard; whether diagonal is included is a modelling decision |
| F-08 | Graph | (G=(V,E)) | node-edge representation | Standard; semantic meaning requires typed nodes/edges and provenance |
| F-09 | Typed multigraph | (G=(V,E,\tau_V,\tau_E,\pi)) | multiple edge types, direction and source lineage | Proposed schema; define relation semantics and validation |
| F-10 | Hypergraph | (H=(V,\mathcal E)), (mathcal E\subseteq\mathcal P(V)) | one relation with >2 participants | Standard; preserve participant roles and order where relevant |
| F-11 | Permutation group | (S_n), (|S_n|=n!) | rearrangements | Standard; a pair count of 231 is not a permutation count |
| F-12 | Chinese remainder theorem | For pairwise coprime moduli, compatible residues determine one class modulo their product | calendar/cycle synchronization | Standard; compatibility and coprimality conditions required |
| F-13 | Stereographic projection | (S^2\setminus\{N\}\to\mathbb R^2) | projection language | Standard codomain is the plane; a subsequent embedding into R3 is a separate map |
| F-14 | Crystallographic space groups | 230 space-group types in 3D crystallography | comparison with 231 gates | Count coincidence is not an isomorphism; construct object sets, map, operations and invariants |
| F-15 | TANTA | Four source terms: טעמים, נקודות, תגין, אותיות | source-layer organization | Source terminology; mapping to software layers is a modern projection, not identity |
| F-16 | Functor | (F:\mathcal C\to\mathcal D) preserving identities and composition | F1-F4 bridge candidates | Not a functor until categories, objects, morphisms and laws are specified |
| F-17 | Knot invariant | A quantity/class unchanged under ambient isotopy | topology proposal | Must specify link/knot, equivalence relation and invariant; visual crossings alone insufficient |
| F-18 | Tensors / state spaces | Domain-specific typed vector/tensor spaces and maps | Q/S comparisons | Do not use quantum terms as metaphorical labels for M objects |
| F-19 | 5^n and 6^n modulo 10 | (5^n\equiv5\pmod{10}), (6^n\equiv6\pmod{10}) for integer (n\ge1) | round-number invariants | True arithmetic statement; source interpretation separate |
| F-20 | Golden ratio / arc ratio | Define ratio (\phi=(1+\sqrt5)/2) or arc-specific ratio explicitly | edge/arc geometry | No universal role assigned until exact geometric construction and invariance are stated |

## Required mathematical record for every proposed connection

Every formal mapping must include:
1. source and target objects;
2. domain and codomain;
3. operation/map;
4. assumptions and boundary conditions;
5. preserved structure/invariant;
6. counterexample search;
7. source provenance;
8. epistemic status;
9. independent review.

## Immediate corrections / unresolved claims

- (\binom{22}{2}=231) counts unordered distinct pairs. A 22×22 matrix has 484 ordered entries; adding 22 diagonal entries to 231 does not yield the full matrix.
- Standard stereographic projection maps a sphere (minus a pole) to a 2D plane. A map to 3D requires a second embedding or a different construction.
- 230 crystallographic space-group types and 231 letter-pair gates are distinct sets. No isomorphism is established by numerical proximity.
- (F_1\ldots F_4) are placeholders until their categories and functor laws are defined.
- (Delta\Phi=(2n+1)\pi), (H=\pi/9), 333, 403, and (42\to231\to33/66\to P^*_0) remain project proposals pending exact derivations, conventions and source locators.

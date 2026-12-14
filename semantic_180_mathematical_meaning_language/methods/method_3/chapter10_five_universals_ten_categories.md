# Method 3 — Chapter X: Five Universals and Ten Categories

**Source:** Maimonides, Treatise on Logic, ed. Israel Efros (1938), Chapter X, pp. 51–54 in the accessible translation. Hebrew locator: Millot ha-Higgayon, שער י.  
**Status:** source-grounded extraction from the accessible translation; Hebrew edition collation still open.

## Five universals / predicables
1. Species — universal predicated of individuals and constitutive of their essence.
2. Genus — universal including two or more species and constitutive of their essence.
3. Difference — essential characteristic that distinguishes one species from another.
4. Property — always present in every individual of a species but not constitutive of the species' essence.
5. Accident — present in most or some individuals, not constitutive of essence. The chapter distinguishes broader/narrower accidents and permanent/inseparable from separable accidents.

These five are not the ten categories. They are roles in predication, classification and definition.

## Ten categories / highest genera
1. Substance
2. Quantity
3. Quality
4. Relation
5. Time
6. Place
7. Posture
8. Possession
9. Action
10. Passion

The source presents substance as the first category and the other nine as accidents. Each category has subaltern species, lowest species, individuals, differences and properties. The chapter names all ten but explicitly says it explains only substance in detail.

## Hierarchical depth
- Highest genus / summum genus.
- Subaltern genus/species: the same term is a genus relative to lower terms and a species relative to a higher genus.
- Component species: a genus may be divided into its component species.
- Lowest species / infima species.
- Individual / particular.

Do not compress these into a flat category list. Record the role of each node relative to its parent and children.

## Definition and description
- Definition: genus + essential difference.
- Description: genus + property or accident.
A property can be universal to all individuals of a species without being constitutive of its essence. An accident may be inseparable or separable; these distinctions must not be conflated.

## Proposed data model
A category is a typed root object. Each category owns a source-grounded taxonomy forest. Nodes carry category_id, genus_level, parent_id, child_ids, is_lowest_species, individual_scope, differentia_refs, property_refs, accident_refs, source_refs and epistemic_status. Predicable roles are stored in a separate relation layer, not as the same node type as categories.

## Formal obligations
- Decide whether the ten category trees are disjoint or whether a source-defined object may be described under more than one category; do not assume.
- Specify category-specific inheritance laws.
- Do not infer that every property of a species is inherited by its genus or siblings.
- Record which claims are from the translation, which from the Hebrew witness, and which are modern formalization.

## Diagram
```mermaid
flowchart TD
  P[Five predicables: role layer] --> G[Genus]
  P --> S[Species]
  P --> D[Difference]
  P --> Pr[Property]
  P --> A[Accident]
  C[Ten categories: top-level roots] --> C1[Substance]
  C --> C2[Quantity]
  C --> C3[Quality]
  C --> C4[Relation]
  C --> C5[Time]
  C --> C6[Place]
  C --> C7[Posture]
  C --> C8[Possession]
  C --> C9[Action]
  C --> C10[Passion]
  C1 --> SG[Subaltern genus/species]
  SG --> LS[Lowest species]
  LS --> I[Individuals]
  D -. defines with genus .-> S
  Pr -. describes .-> S
  A -. describes .-> S
```

## References
English translation: https://janos.cs.technion.ac.il/MAIMONIDES-TREATISE-ON-LOGIC.pdf#page=18
Hebrew text locator: https://or-breslev.co.il/library/כתבי-הרמבם/מלות-ההגיון/שער-י/

# M3 — Millot ha-Higgayon / Treatise on Logic: Chapters I–XIV Inventory

**Source:** Maimonides, *Treatise on Logic*, ed. Israel Efros (1938), English translation with the original Arabic and three Hebrew translations.  
**Status:** chapter counts and chapter subjects extracted from the accessible Efros translation. Hebrew witnesses still require collation.

| Chapter | Terms | Subject structure |
|---|---:|---|
| I | 4 | Subject, predicate, proposition, enunciative sentence |
| II | 14 | Affirmative/negative, universal/particular, quantity/quality, singular and indesignate propositions |
| III | 5 | Binary/trinary propositions, copula, word, mode |
| IV | 13 | Opposition, contrariety, contradiction, subcontrary; necessary, impossible, possible, actual |
| V | 4 | Conversion and inversion |
| VI | 11 | Syllogism, premises, conclusion, middle term, first/major and last/minor extremes |
| VII | 12 | Three figures, valid moods, categorical/hypothetical, apagogic, inductive and analogical syllogisms |
| VIII | 17 | Perceptions, first ideas, conventions, traditions; demonstration, dialectic, rhetoric, sophism, poetry, enthymeme |
| IX | 10 | Matter, form, agent, purpose; proximate/remote causes; elements and first matter |
| X | 17 | Five universals, ten categories, genus/species hierarchy, definition and description |
| XI | 16 | Per se/per accidens, essential/accidental, potential/actual, contraries, habit/privation, correlation |
| XII | 9 | Five modes of priority and four kinds of simultaneity |
| XIII | 18 | Parts of speech and compound expressions; synonyms, homonyms, distinct terms and six homonymy modes |
| XIV | 25 | Rational faculty, inner/outer speech, logic as instrument, philosophy and the sciences, mathematics' four branches |
| **Total** | **175** | **14 chapters** |

The total is explicitly stated at the end of the Efros translation and the chapter subtotals sum to 175. This verifies the count in the uploaded compilation. It does not establish a one-to-one map between these terms and the PCE's 175 receptors.

## Chapter XIV — logos and the mathematical sciences
The chapter distinguishes three senses:
1. Rational faculty — the human power to conceive ideas and learn arts.
2. Inner speech — the idea conceived in the soul.
3. External speech — linguistic expression of what is impressed on the soul.

The chapter says logic gives the rational faculty rules against error and gives external speech rules so that expression agrees with inner thought, neither adding to nor subtracting from it. Logic is described as an instrument to science, not a part of the sciences.

It then lists the four foundational branches of mathematics:
- Arithmetic.
- Geometry.
- Astronomy.
- Music.

This is an additional classification axis. It is not identical to the project's three historical method families (M1/M2/M3), the proposed operation channels (Calc/Geom/Sem), or the four resolution levels.

## “First / middle / last” — three different contexts
- Chapter VI: first/major term, middle term, last/minor term in a syllogism.
- Chapter X: highest genus, subaltern genus/species, lowest species and individual in a taxonomy.
- Chapter IX: proximate/remote causes and first/last form or purpose.
These must be modeled as separate relation families.

## Diagram
```mermaid
flowchart TD
  LOG[Millot ha-Higgayon: 14 chapters / 175 terms]
  LOG --> I[Ch. I–IX: language, propositions, inference, evidence, causes]
  LOG --> X[Ch. X: five predicables + ten categories]
  LOG --> XI[Ch. XI: essentiality, modality, opposition, correlation]
  LOG --> XII[Ch. XII: priority and simultaneity]
  LOG --> XIII[Ch. XIII: lexical classes and homonymy]
  LOG --> XIV[Ch. XIV: logos and sciences]
  XIV --> L1[Rational faculty]
  XIV --> L2[Inner speech]
  XIV --> L3[External speech]
  XIV --> MATH[Mathematics]
  MATH --> A[Arithmetic]
  MATH --> G[Geometry]
  MATH --> AS[Astronomy]
  MATH --> MU[Music]
```

## Source
https://janos.cs.technion.ac.il/MAIMONIDES-TREATISE-ON-LOGIC.pdf#page=18

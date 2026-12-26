# 01.2A — Matrix 231 and milui
**Lexicon:** 5, 59 · **Status:** C(22,2)=231 verified as a mathematical count; source mapping and PCE workbook enumeration remain open.

For a 22-element set, unordered pairs of distinct elements are (\binom{22}{2}=231). Ordered pairs are (22^2=484); diagonal pairs number 22. These are different spaces. A 22×22 matrix may encode directed relations, while a 231-edge set encodes unordered non-diagonal pairs. State which one is used at each layer.

Permutation space (S_{22}) has (22!\) elements; do not call the 231 pairs “all permutations”. A"ת ב"ש is an involution only under the specified letter ordering and mapping.

```mermaid
flowchart TD
 A[22 letter set] --> U[Unordered distinct pairs C(22,2)=231]
 A --> O[Ordered pairs 22^2=484]
 A --> D[Diagonal pairs =22]
 U --> M[Pair matrix / gate registry]
```

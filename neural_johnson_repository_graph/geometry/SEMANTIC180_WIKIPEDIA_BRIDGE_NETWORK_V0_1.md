# Semantic 180 — Wikipedia Bridge Network v0.1

**Status:** implemented structural scaffold; source review and semantic crosswalk still pending.

## Purpose

The third network joins the 360-point field/private-graph registry, the private-graph weight-network interface, and the project's versioned Logic Wiki catalog. It imports the catalog's article identifiers, source keys and declared article cross-links.

## Imported structure

- One concept node per article in \`logic_wiki/data/articles.json\`.
- Source-key nodes for the source IDs declared by those articles.
- Directed article-to-source reference edges.
- Directed article cross-links from the article \`relations\` fields.
- Optional taxonomy cross-links from \`logic_wiki/data/fractal_taxonomy.json\`.
- 360 stable point references, each retaining its matching private-graph ID.
- Explicit interfaces to the first field network and second private-graph weight network.

## Semantic boundary

The catalog itself defines article relations as editorial candidates, not entailment. Therefore imported article links are tagged \`EDITORIAL_RELATION_CANDIDATE\`; taxonomy links remain candidates too. Neither is a logical proof, causal edge, identity claim or semantic equivalence.

No article is assigned to a 360 point or private graph without a source-backed crosswalk. Every article receives an explicit unresolved mapping record. This prevents invented mappings while keeping the bridge ready for later audited integration.

## Instance-specific weights

Every imported edge occurrence has a separate weight scope and a neutral value of 1.0 with status \`INITIALIZER\`, \`trained=false\`. This is not a learned synaptic weight, confidence, truth or probability. Later training requires approved positive and negative examples, a relation-specific objective, a held-out evaluation and versioned review.

## Sparse topology

The builder adds only declared catalog links, declared source references and a small number of network-interface edges. It does not create all-to-all connectivity. Repeated source IDs are represented once and reused.

## Build

\`\`\`bash
python3 neural_johnson_repository_graph/scripts/build_semantic180_wikipedia_bridge_network.py --root .
python3 -m unittest neural_johnson_repository_graph/tests/test_semantic180_wikipedia_bridge_network.py -v
\`\`\`

Output: \`neural_johnson_repository_graph/output/semantic180_wikipedia_bridge_network.json\`.

## Known blockers

- The current local Logic Wiki catalog has 27 articles; this is not evidence of complete Wikipedia coverage.
- Source keys must be resolved to exact source URLs/versions and relevant passages before semantic weighting.
- Article-to-point/private-graph crosswalks remain unresolved.
- No approved training corpus or objective exists; all weights remain initializers.

# Johnson Neural Graph — Research Scaffold v0.1

**Repository:** WANGA-LAB / Neural Wikipedia  
**Status:** Initial source-linked scaffold; NOT a complete reconstruction of the Johnson Neural Graph.  
**Purpose:** Put the currently catalogued Johnson-point, reduction and execution concepts in one inspectable graph while preserving unresolved mappings.

## Boundary and evidence rules

- A node records a project concept; it does not prove an ontological or physical entity.
- A solid arrow is used only for an operation/order explicitly described in the currently catalogued source extraction.
- A dashed arrow marks a proposed or unresolved mapping. It is not an established relation.
- Navigation links in `logic_wiki/data/articles.json` are not automatically semantic entailments.
- The Atzilut / three-world reflection structure and the Rashash method are recorded as user-supplied research targets. Their exact source passages, node inventory and mapping rules have not yet been extracted into this graph.
- This file is a research map, not a claim that the graph has been mathematically reconstructed.

## Graph

```mermaid
flowchart TB
  JNG["JOHNSON NEURAL GRAPH<br/>target structure — reconstruction pending"]

  subgraph REP["A. Representation / Johnson points"]
    JP["Johnson abstract point<br/>typed semantic unit"]
    CLOUD["Abstract point cloud<br/>typed relations"]
    PLACE["Total and particular place<br/>proposed distinction"]
    MAP360["360° representation map<br/>index semantics unspecified"]
    SUPER["Semantic superposition<br/>unresolved alternatives"]
    REL["REL assignment<br/>directed typed relation + evidence"]
    JP -. "catalogued proposal" .-> CLOUD
    JP -. "scope / place mapping pending" .-> PLACE
    JP -. "index mapping pending" .-> MAP360
    CLOUD -. "alternatives relation pending" .-> SUPER
    JP -. "typed relation contract" .-> REL
  end

  subgraph RED["B. Reduction / invariant research"]
    OMEGA["Potential space Ω<br/>F, O, R, M, I"]
    PI["Abstract point vector Pᵢ<br/>dimensions and metric undefined"]
    C["Reference center C<br/>selection and scope unresolved"]
    PROJ["Projection / structural collapse<br/>operator not formalized"]
    INV["Invariant extraction I(Ω)<br/>predicate not executable yet"]
    RES["Structural resonance R=f(C,I)<br/>function / scale undefined"]
    FIX["Fixed-point convergence<br/>S(C)=C; termination unproved"]
    LAYERS["Five reduction layers<br/>semantic · topological · operator<br/>geometric · axiomatic"]
    OMEGA -. "translation into common representation proposed" .-> PI
    PI -. "reference relation requires definition" .-> C
    OMEGA -. "source-described reduction sequence" .-> PROJ
    C -. "projection target described" .-> PROJ
    PROJ -. "invariant stage described" .-> INV
    INV -. "input to proposed measure" .-> RES
    RES -. "stability / convergence proposal" .-> FIX
    LAYERS -. "criteria and ordering unresolved" .-> PROJ
  end

  subgraph EXEC["C. Cognitive execution proposal"]
    CEG["Cognitive Execution Graph (CEG)<br/>directed multigraph proposal"]
    P["Prospectron<br/>candidate expansion"]
    R["Respectron<br/>constraint filtering"]
    X["Cancellation<br/>candidate selection"]
    CRYSTAL["Projection network / Crystal Space<br/>architecture proposal"]
    CEG --> P
    P --> R
    R --> X
    X -. "optional mapping proposal" .-> CRYSTAL
  end

  subgraph OPEN["D. User-identified research targets — source extraction pending"]
    ATZ["World of thought / Atzilut"]
    THREE["Three revealed worlds<br/>described as reflections of the same"]
    RASHASH["Rashash method<br/>full fold / mapping not extracted"]
    ATZ -. "reflection relation to be sourced" .-> THREE
    RASHASH -. "folding into graph to be formalized" .-> JNG
  end

  JNG -. "representation layer" .- REP
  JNG -. "reduction layer" .- RED
  JNG -. "execution layer" .- EXEC
  JNG -. "open source targets" .- OPEN

  classDef proposal fill:#fff3cd,stroke:#9a6700,color:#222;
  classDef pending fill:#fce8e6,stroke:#b3261e,color:#222;
  classDef contract fill:#e8f0fe,stroke:#1a73e8,color:#222;
  class JP,CLOUD,PLACE,MAP360,SUPER,OMEGA,PI,C,PROJ,INV,RES,FIX,LAYERS,CEG,P,R,X,CRYSTAL proposal;
  class ATZ,THREE,RASHASH pending;
  class REL contract;
```

## What this graph currently says

1. The catalog defines a proposed typed Johnson point and related representation concepts.
2. The source extraction describes a separate reduction proposal: Ω, Pᵢ, C, projection, invariant extraction, resonance and fixed-point search.
3. The execution proposal contains CEG and the Prospectron → Respectron → Cancellation sequence.
4. The extraction explicitly warns against collapsing these systems into one ontology without a mapping contract.
5. The Atzilut / three-world reflection structure and Rashash method are now registered as required research targets, but their source-grounded internal structure and exact relations remain open.

## Required next evidence

- Primary source passages defining the world of thought / Atzilut and the three reflected worlds.
- The actual Rashash source material and the exact method or notation to be folded into the graph.
- The canonical project definition of the Johnson Neural Graph, including node types, edge types, graph operations and any invariants.
- Source spans for each proposed cross-layer mapping.
- Counterexamples and tests for projection, invariant preservation and fixed-point termination.

## Existing source records

- `research/JOHNSON_ABSTRACT_POINTS_CATALOG_V1.md`
- `research/JOHNSON_ABSTRACT_POINTS_CATALOG_V2_SOURCE_EXTRACTION.md`
- `logic_wiki/data/articles.json`

**No missing relation has been filled by analogy.** The dashed edges are research questions or proposed mappings, not semantic facts.

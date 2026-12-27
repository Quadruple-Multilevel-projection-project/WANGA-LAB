# Operation Horizon — Programming Languages & Geopolitical Technology Radar
**Version:** 0.1.0  
**Status:** proposed research extension; source registry assembled, not an operational monitor.  
**Scope:** Operation Horizon only. This file does not modify or merge other project workspaces.

## Purpose
Track programming languages and adjacent technologies as strategic systems. Distinguish (1) why a technology originated from (2) the geopolitical/economic significance it acquired later. A language, proof assistant, verification tool, ISA, compiler and GPU platform are different object types and must not be conflated.

## Existing Operation Horizon anchors
- [Operation Horizon research catalogue](../README.md)
- [Hierarchical Pattern Catalogue v0.1 (Hebrew)](../PATTERN_CATALOG_V0_1_HE.md)
- [Pattern Record JSON Schema v1](../../../schemas/operation-horizon-pattern-v1.schema.json)
- [Existing Operation Horizon pattern diagram](../../../diagrams/operation-horizon-pattern-catalog-v0-1.mmd)
- [Existing Operation Horizon CloudMindMaps map](https://cloudmindmaps.app/m/c4TmV9EKzWrMcWXz)

## Link registry by parameter

### 1. Origin & Trigger — מקור והיווצרות
Record creator/team, date, organization, original problem, funding or procurement evidence, and contemporaneous source. Do not infer a geopolitical trigger from later use.
- Ada / SPARK: [AdaCore — SPARK](https://www.adacore.com/about-spark)
- Fortran: [GNU Fortran](https://gcc.gnu.org/fortran/)
- Erlang: [Erlang/OTP](https://github.com/erlang/otp)
- Rust: [Rust compiler and language](https://github.com/rust-lang/rust)

### 2. Sovereignty — ריבונות טכנולוגית
Record who controls source, compiler, standards, governance, release process, licensing and ability to fork.
- RISC-V ISA: [RISC-V ISA Manual](https://github.com/riscv/riscv-isa-manual)
- Mojo: [Modular repository](https://github.com/modular/modular)
- CUDA platform: [NVIDIA CUDA Samples](https://github.com/NVIDIA/cuda-samples)
- Solidity: [Solidity compiler](https://github.com/argotorg/solidity)

### 3. Strategic Dependency — תלות אסטרטגית
Record hardware, cloud, compiler, libraries, toolchain, supply chain, specialist workforce and switching costs.
- CUDA: [NVIDIA CUDA Samples](https://github.com/NVIDIA/cuda-samples)
- RISC-V: [RISC-V ISA Manual](https://github.com/riscv/riscv-isa-manual)
- SystemVerilog tooling: [CHIPS Alliance — Surelog](https://github.com/chipsalliance/Surelog)
- Benchmarks: [C](https://github.com/torvalds/linux), [C++](https://github.com/llvm/llvm-project), [Python](https://github.com/python/cpython), [Java](https://github.com/openjdk/jdk), [Go](https://github.com/golang/go)

### 4. Verification & Security — אימות ואבטחה
Record proof target, proof boundary, trusted computing base, independent audit, compiler assumptions, runtime/hardware model, reproducibility and known exclusions.
- Rattle + AnTT: [Anthropic Rattle repository](https://github.com/anthropics/rattle)
- Verus: [Verus](https://github.com/verus-lang/verus)
- Lean: [Lean 4](https://github.com/leanprover/lean4)
- Agda: [Agda](https://github.com/agda/agda)
- Rocq / Coq: [Rocq Prover](https://github.com/rocq-prover/rocq)
- Ada/SPARK: [AdaCore SPARK](https://www.adacore.com/about-spark)

### 5. Market & Capital — שוק והון
Record measured adoption, production deployments, revenue, procurement, hiring, switching costs, investment and market concentration. GitHub stars/forks are attention signals, not production adoption; stock price is not a language-success metric.
- Solidity: [Solidity](https://github.com/argotorg/solidity)
- Mojo: [Modular](https://github.com/modular/modular)
- CUDA: [CUDA Samples](https://github.com/NVIDIA/cuda-samples)
- Erlang: [Erlang/OTP](https://github.com/erlang/otp)

### 6. Future Trajectory — מסלול עתידי
Track emerging, nascent and mature trends; forecast horizon; adoption thresholds; wild cards; alternative scenarios; Delphi disagreement; conditions for confirmation and falsification.
- [Operation Horizon source catalogue](../README.md)
- [Pattern schema](../../../schemas/operation-horizon-pattern-v1.schema.json)

## Object classification — do not collapse types
| Item | Object type |
|---|---|
| Ada, Fortran, Erlang, Rust, Lean, Agda, Rocq, Mojo, Solidity, C/C++, Python, Java, Go | Programming languages |
| SPARK | Language subset + formal verification ecosystem |
| Verus | Verification tool for Rust; not a standalone general-purpose language |
| Rattle / AnTT | Experimental language + proof assistant/toolchain project |
| CUDA | GPU programming platform/toolchain; not a standalone language |
| RISC-V | Instruction Set Architecture (ISA), not a programming language |
| Verilog / SystemVerilog | Hardware description languages |

## Four signal layers for every record
- **Letters:** identity — name, version, creator, organization, artifact and source identifiers.
- **Tagin:** authority and constraints — ownership, license, governance, standards, export controls, security limitations.
- **Points:** measurable observations — performance, adoption, costs, vulnerabilities, investment, dependencies.
- **Cantillation:** temporal and relational structure — event sequence, causal mechanisms (as hypotheses until evidenced), feedback, delay and cross-system effects.

## Workflow stages
1. Source discovery and provenance.
2. Special Place / Total Place decomposition.
3. Technology profile and LSII evidence capture.
4. Cross-engine causal transmission: Technology, Economy, Market, with geopolitical context.
5. Passig futures cycle: trends, horizons, wild cards, Delphi and scenarios.
6. Validation, backtesting, correction and versioned publication.

## Epistemic and causal rules
Use FACT / EVIDENCE / HYPOTHESIS / UNKNOWN for evidence status. Separate temporal precedence, correlation, mechanism hypothesis and causal evidence. Preserve competing explanations and counterexamples. No LSII composite score until units, denominators, weights, missing-data rules and calibration are defined.

## Link coverage and limits
The connected Wix account was searched for a site named Operation Horizon; no matching site was returned. Existing Wix sites from other projects are deliberately excluded. Slack search returned the following Operation Horizon materials:
- [Operation Horizon Meta-Architecture PDF](https://ai231il.slack.com/files/U0CT6JEPEQK/F0CV7HUF2JX/_______________-_____________________operation_horizon.pdf)
- [Research convergence — RITTAL and Rattle PDF](https://ai231il.slack.com/files/U0CT6JEPEQK/F0CV7HU3SBD/_____________________________rittal___-rattle.pdf)
- [Research Report PDF](https://ai231il.slack.com/files/U0CT6JEPEQK/F0CV7GTGNLT/research_report.0._1_pdf.pdf)
- [Slack message requesting a single link index](https://ai231il.slack.com/archives/D0CTGKPSREG/p1798113565009969)

The list above is the verified set located in the connected sources during this pass, not a claim that every external link in every historical artifact has been exhaustively extracted.

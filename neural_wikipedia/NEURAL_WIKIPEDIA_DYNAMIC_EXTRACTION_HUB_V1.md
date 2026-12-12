# Neural Wikipedia — Dynamic Extraction Hub V1

**מזהה:** NEURAL_WIKIPEDIA_DYNAMIC_EXTRACTION_HUB_V1  
**מאגר:** `Quadruple-Multilevel-projection-project/WANGA-LAB`  
**ענף שנבדק:** `main`  
**מועד רישום:** 2026-12-12  
**בעלות ארכיטקטונית:** Model 1  
**מצב:** חילוץ קטלוגי ראשוני מלא של `logic_wiki/data/articles.json`; חילוץ כל קובצי הוויקיפדיה והמקורות הראשוניים עדיין בתהליך.

## 1. מטרת הדף

זהו שער העבודה הפעיל של הוויקיפדיה הנוירונית. הוא מאגד את מפת החילוץ, את קטלוג הערכים ואת הפניות היחסים לתוך מרחב ידע מתפתח אחד. אין כאן קביעה שהמפה הנוכחית סופית, ואין כאן המרה אוטומטית של קישור קטלוגי לעובדה סמנטית.

הגרף משתנה יחד עם החילוץ: צמתים וקשרים יכולים להתווסף, להשתנות, להתפצל, להתאחד לאחר בדיקה, להידחות או להיפתח מחדש. כל שינוי משמר את הגרסה הקודמת ואת מקורו.

## 2. חמש אקסיומות הפרויקט והאקסיומות התחומיות

חמש אקסיומות סמנטיקה 180 הן כללי העבודה והבקרה של הפרויקט. הן אינן תחליף לאקסיומות פנימיות של תחום ידע מסוים. אקסיומות של תחום ייגזרו מן החומר שלו לאחר חילוץ ובדיקה, ויישארו פתוחות לעדכון כאשר יופיע מקור חדש.

1. **מקור וגבול קודמים להבנה:** כל טענה מעוגנת במקור ובתחום תחולתו.
2. **סמנטיקה קודמת לפרשנות:** נשמרים שלושת המצבים בלבד — סמנטיקה, פרשנות, שקר.
3. **כל רכיב נשמר בגבולותיו וביחסיו:** אין להמיר הבדל בזהות או אנלוגיה בשוויון.
4. **ידיעה ואי־ידיעה מתפתחות יחד:** פערים, סתירות ו-UNKNOWN נשמרים במפורש.
5. **קוגניציה דינמית מחייבת ייצוג דינמי:** המפה, הצמתים, הקשרים והחלוקות מתעדכנים עם התפתחות ההבנה; אין דיאגרמה סופית שנקבעת מראש.

## 3. תמונת מצב שנקראה בפועל

המקור הקנוני שנקרא בשלמותו לצורך רישום זה: `logic_wiki/data/articles.json`.

- ערכי קטלוג: **81**
- רשומות מקורות: **39**
- מזהי יחסים ייחודיים שמופיעים ברשומות הערכים: **74**
- מזהי יחסים שאינם מופיעים כמזהה ערך עצמאי בקטלוג: **0**
- כל יחסי הקטלוג להלן נשמרים כ-`CATALOG_REFERENCE`; אין להסיק מהם כיוון, זהות, הכלה, סיבתיות או entailment.

קובץ הגרף הקיים `neural_wikipedia/graphs/JOHNSON_NEURAL_GRAPH_V0_1.md` הוא שלד מחקרי ולא שחזור מלא. מסמך זה מרחיב את נקודת הכניסה ומחבר את מלאי הקטלוג למנגנון התפתחות אחד.

## 4. אינדקס כל הערכים שחולצו מן הקטלוג

כל שורה היא רשומת ערך כפי שהיא מופיעה בקטלוג, לא הגדרה חדשה שנוצרה כאן.

| מזהה | כותרת | קטגוריה | סטטוס בקטלוג | מקורות | הפניות יחסים |
|---|---|---|---|---|---|
| `logic` | Logic | Foundations | SOURCE_SUPPORTED_SUMMARY | `SRC-SEP-CLASSICAL` | `first-order-logic`, `deduction`, `semantics` |
| `first-order-logic` | First-order logic | Formal systems | SOURCE_SUPPORTED_SUMMARY | `SRC-SEP-CLASSICAL`, `SRC-OLP-FOL` | `logic`, `second-order-logic`, `formal-language` |
| `second-order-logic` | Second-order logic | Formal systems | SOURCE_SUPPORTED_SUMMARY | `SRC-SEP-HIGHER-ORDER` | `first-order-logic`, `meta-logic` |
| `formal-language` | Formal language | Foundations | SOURCE_SUPPORTED_SUMMARY | `SRC-SEP-CLASSICAL`, `SRC-OLP-FOL` | `logic`, `first-order-logic`, `lnl` |
| `deduction` | Deduction | Reasoning | SOURCE_SUPPORTED_SUMMARY | `SRC-SEP-CLASSICAL` | `logic`, `evidence-provenance` |
| `semantics` | Logical semantics | Foundations | SOURCE_SUPPORTED_SUMMARY | `SRC-SEP-CLASSICAL`, `SRC-OLP-FOL` | `formal-language`, `first-order-logic`, `second-order-logic` |
| `meta-logic` | Metalogic | Foundations | SOURCE_SUPPORTED_SUMMARY | `SRC-OLP-METALOGIC` | `logic`, `second-order-logic`, `source-first-contract` |
| `evidence-provenance` | Evidence and provenance | Forensic logic | IMPLEMENTED_CONCEPT_NOT_UNIVERSALLY_VERIFIED | `SRC-WANGA-README`, `SRC-WANGA-LOGIC-KERNEL` | `deduction`, `source-first-contract`, `logic-wiki` |
| `source-first-contract` | Source-first-before-weights contract | WANGA architecture | PROJECT_CONTRACT_REQUIRES_REVIEW | `SRC-WANGA-LOGIC-MINE`, `SRC-WANGA-LNL-DOC` | `evidence-provenance`, `logical-fractal`, `lnl`, `mln-field` |
| `logical-fractal` | Logical fractal | Logic-fractal research | HYPOTHESIS_NEEDS_FORMAL_DEFINITION | `SRC-WANGA-LOGIC-FRACTAL-PLAN` | `fractal-composition`, `logical-primitive`, `logical-relation`, `source-first-contract`, `logical-diamond`, `ark-swarm-logic-trader` |
| `fractal-composition` | Fractal composition rule | Logic-fractal research | SPECIFICATION_REQUIRED | `SRC-WANGA-LOGIC-FRACTAL-PLAN` | `logical-fractal`, `logical-primitive`, `logical-relation`, `logical-diamond` |
| `logical-primitive` | Logical primitive | Logic-fractal research | SCHEMA_DEFINED_SEMANTICS_PENDING | `SRC-WANGA-LOGIC-FRACTAL-PLAN`, `SRC-WANGA-LOGIC-MINE` | `logical-fractal`, `fractal-composition`, `logical-relation`, `logical-diamond` |
| `logical-relation` | Logical relation | Logic-fractal research | SCHEMA_DEFINED_SEMANTICS_PENDING | `SRC-WANGA-LOGIC-FRACTAL-PLAN`, `SRC-SEP-CLASSICAL` | `logical-primitive`, `fractal-composition`, `evidence-provenance`, `logical-diamond` |
| `lnl` | Logic-Native Language (LNL) | WANGA implementation | BUILT_NOT_SEMANTICALLY_VERIFIED | `SRC-WANGA-LNL-DOC`, `SRC-WANGA-LNL-CODE` | `formal-language`, `source-first-contract`, `logical-fractal`, `logical-diamond` |
| `mln-field` | MLN continuous field | WANGA implementation | LOCAL_PROTOTYPE_NOT_YET_INTEGRATED | `SRC-WANGA-MLN-ARCHIVE` | `logical-fractal`, `evidence-provenance`, `model-readiness`, `logical-diamond` |
| `model-readiness` | First model readiness gate | Model lifecycle | CONFIGURED_NOT_EMPIRICALLY_VALIDATED | `SRC-WANGA-LOGIC-FRACTAL-PLAN` | `logical-fractal`, `fractal-composition`, `evidence-provenance` |
| `logic-wiki` | Logic Wiki | Research infrastructure | INITIAL_CATALOG_IN_PROGRESS | `SRC-WANGA-LOGIC-FRACTAL-PLAN` | `evidence-provenance`, `logical-primitive`, `fractal-composition`, `logical-diamond` |
| `typed-logic-fragment` | Typed logic fragment | Logic-fractal research | COMPOSER_IMPLEMENTED_TESTS_PENDING | `SRC-WANGA-LOGIC-FRACTAL-PLAN`, `SRC-WANGA-LOGIC-MINE` | `logical-primitive`, `fractal-composition`, `evidence-provenance` |
| `logical-particle` | Logical particle | Logic-fractal research | PROPOSED_TYPED_UNIT_SEMANTICS_PENDING | `SRC-WANGA-FRACTAL-COMPOSER`, `SRC-WANGA-LOGIC-FRACTAL-PLAN` | `logical-primitive`, `logical-relation`, `logical-fractal`, `fractal-invariant`, `multi-scale-fractal-map` |
| `fractal-invariant` | Fractal composition invariant | Logic-fractal research | CONTRACT_CANDIDATE_REQUIRES_BENCHMARK | `SRC-WANGA-FRACTAL-COMPOSER`, `SRC-WANGA-READINESS-GATE` | `logical-fractal`, `fractal-composition`, `typed-logic-fragment`, `evidence-provenance` |
| `recursive-composition` | Recursive logical composition | Logic-fractal research | PARTIAL_COMPOSER_IMPLEMENTATION_REVIEW_REQUIRED | `SRC-WANGA-FRACTAL-COMPOSER`, `SRC-WANGA-LOGIC-FRACTAL-PLAN` | `logical-fractal`, `fractal-composition`, `fractal-invariant`, `multi-scale-fractal-map` |
| `conversation-evidence-unit` | Conversation evidence unit | Research infrastructure | INTAKE_TOOL_BUILT_REAL_EXPORTS_NOT_REGISTERED | `SRC-WANGA-CONVERSATION-INTAKE`, `SRC-WANGA-LOGIC-FRACTAL-PLAN` | `evidence-provenance`, `source-first-contract`, `autonomous-research-agent`, `longitudinal-research-cycle` |
| `counterexample-case` | Counterexample case | Reasoning | BENCHMARK_DATASET_NOT_YET_REGISTERED | `SRC-WANGA-LOGIC-FRACTAL-PLAN`, `SRC-WANGA-READINESS-GATE` | `deduction`, `logical-relation`, `fractal-invariant`, `model-readiness` |
| `autonomous-research-agent` | Bounded autonomous research agent | Research infrastructure | ROLE_REGISTRY_AND_DETERMINISTIC_CYCLE_EXIST | `SRC-WANGA-AGENT-REGISTRY`, `SRC-WANGA-LOGIC-FRACTAL-PLAN` | `conversation-evidence-unit`, `longitudinal-research-cycle`, `logic-wiki`, `model-readiness`, `ark-swarm-logic-trader` |
| `multi-scale-fractal-map` | Multi-scale logical-fractal map | Logic-fractal research | MAP_SCHEMA_CANDIDATE_NOT_SEMANTIC_ENTAILMENT | `SRC-WANGA-FRACTAL-COMPOSER`, `SRC-WANGA-LOGIC-FRACTAL-PLAN` | `logical-fractal`, `logical-particle`, `recursive-composition`, `fractal-invariant`, `logic-wiki` |
| `longitudinal-research-cycle` | Longitudinal logic research cycle | Research infrastructure | DAILY_AUTOMATION_ENABLED_WITH_ACCESS_BOUNDARIES | `SRC-WANGA-AGENT-REGISTRY`, `SRC-WANGA-READINESS-GATE`, `SRC-WANGA-LOGIC-FRACTAL-PLAN` | `conversation-evidence-unit`, `autonomous-research-agent`, `logic-wiki`, `model-readiness`, `fractal-composition` |
| `logical-diamond` | Logical diamond | Logic-fractal research | USER_SUPPLIED_HYPOTHESIS_NOT_EMPIRICALLY_VERIFIED | `SRC-WANGA-LOGIC-DIAMOND-HYPOTHESIS`, `SRC-WANGA-LOGIC-FRACTAL-PLAN` | `logical-fractal`, `fractal-composition`, `logical-particle`, `fractal-invariant`, `model-readiness`, `evidence-provenance`, `ark-swarm-logic-trader` |
| `ark-swarm-logic-trader` | ARK-Swarm and Logic Trader | WANGA implementation | BOUNDED_RUNTIME_BUILT_SEMANTICS_NOT_VERIFIED | `SRC-WANGA-ARK-SWARM-LOGIC-TRADER`, `SRC-WANGA-AGENT-REGISTRY`, `SRC-WANGA-FRACTAL-COMPOSER`, `SRC-WANGA-LOGIC-FRACTAL-PLAN` | `autonomous-research-agent`, `logical-fractal`, `recursive-composition`, `evidence-provenance`, `model-readiness`, `logical-diamond` |
| `semantic180-metaai-react-artifact` | Semantic 180 — React Artifact Structural Translation | Semantic 180 / Platform Integration | PARTIAL_SOURCE_OBSERVED_NOT_SEMANTICALLY_VERIFIED | `SRC-USER-HTML-2026-12-11`, `SRC-SEMANTIC180-TRANSLATION-ARTIFACT` | `evidence-provenance`, `source-first-contract`, `logic-wiki` |
| `johnson-abstract-point` | נקודת ג'ונסון מופשטת | Johnson Mapping / Abstract Point Ontology | USER_SUPPLIED_HYPOTHESIS_NOT_EMPIRICALLY_VERIFIED | `SRC-RSHSH-CONVERSATION-2026-12-11`, `SRC-RECALL-MAGMA-ARCH-2026-12-10` | `abstract-point-cloud`, `johnson-mapping-processor`, `semantic-relation-assignment`, `evidence-provenance`, `semantics` |
| `abstract-point-cloud` | ענן נקודות מופשטות | Johnson Mapping / Representation | HYPOTHESIS_NEEDS_FORMAL_DEFINITION | `SRC-RSHSH-CONVERSATION-2026-12-11`, `SRC-RECALL-MAGMA-ARCH-2026-12-10` | `johnson-abstract-point`, `semantic-relation-assignment`, `semantic-superposition`, `evidence-provenance` |
| `total-and-particular-place` | מקום כולל ומקום פרטי | Johnson Mapping / Place Model | HYPOTHESIS_NEEDS_FORMAL_DEFINITION | `SRC-RSHSH-CONVERSATION-2026-12-11` | `johnson-abstract-point`, `semantic-relation-assignment`, `360-degree-representation` |
| `360-degree-representation` | מפת 360 מעלות של אפשרויות ייצוג | Johnson Mapping / Coordinate Model | SPECIFICATION_REQUIRED | `SRC-RSHSH-CONVERSATION-2026-12-11` | `johnson-abstract-point`, `total-and-particular-place`, `abstract-point-cloud`, `semantic-superposition` |
| `semantic-superposition` | סופרפוזיציה סמנטית | Johnson Mapping / Uncertainty | HYPOTHESIS_NEEDS_FORMAL_DEFINITION | `SRC-RSHSH-CONVERSATION-2026-12-11`, `SRC-RECALL-MAGMA-ARCH-2026-12-10` | `abstract-point-cloud`, `360-degree-representation`, `semantic-relation-assignment` |
| `semantic-relation-assignment` | הקצאת יחס סמנטי (REL) | Semantic 180 / Relation Model | PROJECT_CONTRACT_REQUIRES_REVIEW | `SRC-RECALL-MAGMA-ARCH-2026-12-10` | `johnson-abstract-point`, `abstract-point-cloud`, `evidence-provenance`, `semantics` |
| `johnson-mapping-processor` | מעבד המיפוי של ג'ונסון | Johnson Mapping / Processor Architecture | SPECIFICATION_REQUIRED | `SRC-RSHSH-CONVERSATION-2026-12-11`, `SRC-RECALL-MAGMA-ARCH-2026-12-10` | `johnson-abstract-point`, `abstract-point-cloud`, `360-degree-representation`, `semantic-relation-assignment` |
| `point-provenance-and-epistemic-state` | מקור ומעמד אפיסטמי של נקודה | Semantic 180 / Epistemic Controls | PROJECT_CONTRACT_REQUIRES_REVIEW | `SRC-RECALL-MAGMA-ARCH-2026-12-10` | `johnson-abstract-point`, `semantic-relation-assignment`, `evidence-provenance`, `abstract-point-cloud` |
| `johnson-point-catalog` | קטלוג נקודות ג'ונסון | Johnson Mapping / Registry | INITIAL_CATALOG_IN_PROGRESS | `SRC-RSHSH-CONVERSATION-2026-12-11`, `SRC-RECALL-MAGMA-ARCH-2026-12-10` | `johnson-abstract-point`, `abstract-point-cloud`, `johnson-mapping-processor`, `point-provenance-and-epistemic-state` |
| `potential-space-omega` | מרחב הפוטנציאל Ω | Johnson Mapping / Reduction Operator | SOURCE_DERIVED_CONCEPT_NEEDS_FORMALIZATION | `SRC-UPLOAD-OBSERVATION-ENGINE` | `johnson-abstract-point`, `johnson-mapping-processor`, `abstract-point-cloud`, `fixed-point-center` |
| `fixed-point-center` | מרכז ייחוס C | Johnson Mapping / Reduction Operator | AXIOM_PROPOSAL_NOT_VALIDATED | `SRC-UPLOAD-OBSERVATION-ENGINE` | `potential-space-omega`, `abstract-point-vector`, `projection-collapse`, `fixed-point-convergence` |
| `abstract-point-vector` | וקטור נקודה מופשטת Pᵢ | Johnson Mapping / Representation | REPRESENTATION_RULE_NEEDS_TYPED_SCHEMA | `SRC-UPLOAD-OBSERVATION-ENGINE` | `johnson-abstract-point`, `abstract-point-cloud`, `fixed-point-center`, `projection-collapse` |
| `projection-collapse` | הקרנה / קריסה מבנית | Johnson Mapping / Reduction Operator | ALGORITHM_SPECIFICATION_REQUIRED | `SRC-UPLOAD-OBSERVATION-ENGINE` | `abstract-point-vector`, `fixed-point-center`, `invariant-extraction`, `semantic-relation-assignment` |
| `invariant-extraction` | חילוץ אינווריאנט I(Ω) | Johnson Mapping / Verification | TESTABLE_DEFINITION_REQUIRED | `SRC-UPLOAD-OBSERVATION-ENGINE`, `SRC-RECALL-MAGMA-ARCH-2026-12-10` | `projection-collapse`, `resonance-score`, `fixed-point-convergence`, `point-provenance-and-epistemic-state` |
| `resonance-score` | מדד רזוננס מבני R | Johnson Mapping / Verification | METRIC_NOT_DEFINED | `SRC-UPLOAD-OBSERVATION-ENGINE` | `fixed-point-center`, `invariant-extraction`, `fixed-point-convergence` |
| `fixed-point-convergence` | התכנסות לנקודת קיבוע | Johnson Mapping / Recursive Reduction | CONVERGENCE_CRITERION_REQUIRED | `SRC-UPLOAD-OBSERVATION-ENGINE` | `fixed-point-center`, `projection-collapse`, `invariant-extraction`, `resonance-score` |
| `five-layer-reduction` | חמש שכבות צמצום | Johnson Mapping / Reduction Operator | LAYER_TAXONOMY_PROPOSAL | `SRC-UPLOAD-OBSERVATION-ENGINE` | `projection-collapse`, `invariant-extraction`, `fixed-point-convergence`, `johnson-mapping-processor` |
| `intelligible-space` | מרחב המושכלים | Epistemic Observation / Interpretive Model | INTERPRETIVE_RECONSTRUCTION_REQUIRES_PRIMARY_TEXT_REVIEW | `SRC-UPLOAD-ABULAFIA-ARCH` | `observation-combination-patterns`, `act-of-intellection`, `intellect-intelligent-intelligible`, `four-causes-analysis` |
| `observation-combination-patterns` | קטגוריות התבוננות ודפוסי צירוף | Epistemic Observation / Pattern Model | PARTIAL_LIST_IN_SOURCE_FULL_ENUMERATION_MISSING | `SRC-UPLOAD-ABULAFIA-ARCH` | `intelligible-space`, `act-of-intellection`, `fixed-point-convergence` |
| `act-of-intellection` | פעולת ההשכלה: מכוח לפועל | Epistemic Observation / Process Model | PROCESS_MODEL_REQUIRES_PRIMARY_TEXT_REVIEW | `SRC-UPLOAD-ABULAFIA-ARCH` | `intelligible-space`, `observation-combination-patterns`, `intellect-intelligent-intelligible`, `four-causes-analysis` |
| `intellect-intelligent-intelligible` | זהות השכל, המשכיל והמושכל | Epistemic Observation / Identity Relation | INTERPRETIVE_RECONSTRUCTION_REQUIRES_PRIMARY_TEXT_REVIEW | `SRC-UPLOAD-ABULAFIA-ARCH` | `act-of-intellection`, `intelligible-space`, `four-causes-analysis` |
| `four-causes-analysis` | ניתוח מושכל בארבע הסיבות | Epistemic Observation / Causal Analysis | INTERPRETIVE_RECONSTRUCTION_REQUIRES_PRIMARY_TEXT_REVIEW | `SRC-UPLOAD-ABULAFIA-ARCH` | `intelligible-space`, `act-of-intellection`, `intellect-intelligent-intelligible` |
| `cognitive-execution-graph` | גרף ביצוע קוגניטיבי (CEG) | Cognitive Architecture / Graph Runtime | SCHEMA_SPECIFIED_IMPLEMENTATION_VALIDATION_PENDING | `SRC-UPLOAD-QUANTUM-ARCH`, `SRC-UPLOAD-MULTILAYER-ARCH` | `johnson-abstract-point`, `johnson-mapping-processor`, `prospectron-expansion`, `respectron-filtering`, `cancellation-collapse` |
| `prospectron-expansion` | Prospectron — הרחבת מצבים | Cognitive Architecture / Field Operators | OPERATOR_CONCEPT_SIMULATION_NOT_PHYSICAL_VALIDATION | `SRC-UPLOAD-QUANTUM-ARCH` | `cognitive-execution-graph`, `respectron-filtering`, `cancellation-collapse`, `semantic-superposition` |
| `respectron-filtering` | Respectron — סינון לפי אילוצים | Cognitive Architecture / Field Operators | OPERATOR_CONCEPT_SIMULATION_NOT_PHYSICAL_VALIDATION | `SRC-UPLOAD-QUANTUM-ARCH` | `prospectron-expansion`, `cancellation-collapse`, `invariant-extraction`, `cognitive-execution-graph` |
| `cancellation-collapse` | Cancellation — צמצום ובחירת מצב | Cognitive Architecture / Field Operators | STOCHASTIC_SIMULATION_NOT_QUANTUM_COLLAPSE_EVIDENCE | `SRC-UPLOAD-QUANTUM-ARCH` | `prospectron-expansion`, `respectron-filtering`, `cognitive-execution-graph`, `projection-collapse` |
| `projection-network-crystal-space` | רשת ההקרנה ומרחב הגביש | Quantum Photonic Architecture / Projection | CONCEPTUAL_MAPPING_OPTIONAL_HARDWARE_LAYER | `SRC-UPLOAD-QUANTUM-ARCH` | `cognitive-execution-graph`, `johnson-mapping-processor`, `abstract-point-vector` |
| `multi-layer-cognitive-pipeline` | צינור עיבוד קוגניטיבי רב־שכבתי | Cognitive Architecture / Pipeline | ARCHITECTURE_PROPOSAL | `SRC-UPLOAD-MULTILAYER-ARCH`, `SRC-UPLOAD-QUANTUM-ARCH` | `cognitive-execution-graph`, `point-provenance-and-epistemic-state`, `respectron-filtering`, `johnson-mapping-processor` |
| `etz-chaim-ai` | Etz Chaim AI: Lurianic-Inspired Cognitive Architecture for LLM Agents | Comparative Architectures / Lurianic AI | PACKAGE_RELEASE_VERIFIED_DETAILED_CAPABILITY_CLAIMS_REQUIRE_SOURCE_AUDIT | `SRC-ETZ-CHAIM-AI-PYPI`, `SRC-ETZ-CHAIM-AI-REPOSITORY` | `johnson-abstract-point`, `johnson-mapping-processor`, `point-provenance-and-epistemic-state`, `cognitive-execution-graph`, `semantic-superposition` |
| `kabbalah-system-theory` | Kabbalah System Theory for Ontological and Knowledge Engineering | Comparative Architectures / Knowledge Representation | PEER_REVIEWED_ARTICLE_IDENTIFIED_SCOPE_LIMITED | `SRC-BURSTEIN-NEGOITA-KST-2013` | `logical-relation`, `logical-primitive`, `evidence-provenance`, `johnson-abstract-point` |
| `informational-kabbalah-ai` | The World is Informational: Kabbalah and AI | Comparative Architectures / Conceptual Research | AUTHOR_DRAFT_AND_PUBLIC_TALK_NOT_TECHNICAL_VALIDATION | `SRC-ALAN-BRILL-KABBALAH-AI` | `kabbalah-system-theory`, `etz-chaim-ai`, `johnson-abstract-point` |
| `lurianic-ai-architecture-comparison` | Comparative Review: Lurianic-Inspired AI, Knowledge Graphs and Johnson Abstract Points | Comparative Architectures / Research Review | SOURCE_GROUNDED_COMPARISON_HYPOTHESES_REQUIRE_BENCHMARKING | `SRC-ETZ-CHAIM-AI-PYPI`, `SRC-ETZ-CHAIM-AI-REPOSITORY`, `SRC-ALAN-BRILL-KABBALAH-AI`, `SRC-BURSTEIN-NEGOITA-KST-2013`, `SRC-YOCHAI-KG`, `SRC-RSHSH-CONVERSATION-2026-12-11`, `SRC-RECALL-MAGMA-ARCH-2026-12-10` | `etz-chaim-ai`, `kabbalah-system-theory`, `informational-kabbalah-ai`, `johnson-abstract-point`, `johnson-mapping-processor`, `point-provenance-and-epistemic-state`, `semantic-superposition`, `logical-relation`, `evidence-provenance` |
| `external-repository-inventory` | External Repository Inventory and Failure-Mode Framework | Comparative Architectures / Research Infrastructure | FIRST_PASS_README_AND_SELECTED_ARCHITECTURE_DOCS_REVIEWED_CODE_AUDIT_PENDING | `SRC-ETZ-CHAIM-AI-REPOSITORY`, `SRC-YOCHAI-KG`, `SRC-BURSTEIN-NEGOITA-KST-2013` | `lurianic-ai-architecture-comparison`, `johnson-abstract-point`, `johnson-mapping-processor`, `point-provenance-and-epistemic-state`, `agi`, `agi-capability-evaluation`, `epistemic-status`, `unknown-preservation`, `semantic-drift`, `source-first-provenance`, `typed-relations`, `unresolved-alternatives`, `pre-action-gate`, `meta-oversight`, `contradiction-preservation`, `human-authorized-signature`, `guardrail-pre-action`, `identity-stability`, `hard-veto`, `confidence-vs-epistemic-status`, `representation-interpretation-fact`, `personas-and-authority` |
| `research-priority-tree` | Research Priority Tree for Johnson Abstract Points | Research Methods / Comparative Architectures | PRIORITIZED_AUDIT_PLAN_NOT_YET_A_FULL_CODE_AUDIT | — | `external-repository-inventory`, `johnson-abstract-point`, `johnson-mapping-processor` |
| `agi` | Artificial General Intelligence (AGI) | AGI and evaluation | DEFINED_CONCEPT_NOT_A_SINGLE_STANDARDIZED_TEST | `SRC-AGI-ARCH-REVIEW` | `agi-capability-evaluation`, `epistemic-status`, `evidence-provenance` |
| `agi-capability-evaluation` | AGI capability evaluation | AGI and evaluation | PROPOSED_EVALUATION_PLAN | `SRC-AGI-ARCH-REVIEW` | `agi`, `model-readiness`, `evidence-provenance` |
| `epistemic-status` | Epistemic status | Epistemic architecture | SCHEMA_PROPOSED_IMPLEMENTATION_TESTS_REQUIRED | `SRC-AGI-ARCH-REVIEW`, `SRC-WANGA-LOGIC-KERNEL` | `evidence-provenance`, `unknown-preservation`, `contradiction-preservation` |
| `unknown-preservation` | Unknown preservation (R7) | Epistemic architecture | CONTRACT_PROPOSED_RUNTIME_ENFORCEMENT_PENDING | `SRC-AGI-ARCH-REVIEW` | `epistemic-status`, `source-first-contract`, `pre-action-gate` |
| `semantic-drift` | Semantic drift tracking (R8) | Epistemic architecture | HISTORY_SCHEMA_PROPOSED_DETECTION_TESTS_PENDING | `SRC-AGI-ARCH-REVIEW` | `identity-stability`, `point-provenance-and-epistemic-state`, `evidence-provenance` |
| `source-first-provenance` | Source-first provenance | Epistemic architecture | PARTIAL_PROJECT_INFRASTRUCTURE_VERIFICATION_REQUIRED | `SRC-AGI-ARCH-REVIEW`, `SRC-WANGA-LOGIC-KERNEL` | `evidence-provenance`, `epistemic-status`, `typed-relations` |
| `typed-relations` | Typed and evidenced relations (REL) | Epistemic architecture | SCHEMA_CONCEPT_EXISTING_IMPLEMENTATION_AUDIT_REQUIRED | `SRC-AGI-ARCH-REVIEW`, `SRC-WANGA-LOGIC-FRACTAL-PLAN` | `logical-relation`, `johnson-abstract-point`, `source-first-provenance` |
| `unresolved-alternatives` | Unresolved alternatives | Epistemic architecture | SCHEMA_PROPOSED_RUNTIME_TESTS_PENDING | `SRC-AGI-ARCH-REVIEW` | `semantic-superposition`, `contradiction-preservation`, `epistemic-status` |
| `pre-action-gate` | Pre-action authorization gate | Agent governance | DESIGN_PROPOSAL_ENFORCEMENT_AND_AUDIT_REQUIRED | `SRC-AGI-ARCH-REVIEW` | `human-authorized-signature`, `hard-veto`, `epistemic-status` |
| `meta-oversight` | Meta-oversight (eye of the eye) | Agent governance | DESIGN_PROPOSAL_INDEPENDENCE_TESTS_PENDING | `SRC-AGI-ARCH-REVIEW` | `pre-action-gate`, `agi-capability-evaluation`, `evidence-provenance` |
| `contradiction-preservation` | Contradiction preservation and LOCK | Epistemic architecture | CONTRACT_PROPOSED_CONFLICT_POLICY_TESTS_PENDING | `SRC-AGI-ARCH-REVIEW` | `epistemic-status`, `unresolved-alternatives`, `hard-veto` |
| `human-authorized-signature` | Human-authorized signature boundary | Agent governance | POLICY_PROPOSED_ENFORCEMENT_AND_LEGAL_REVIEW_REQUIRED | `SRC-AGI-ARCH-REVIEW` | `pre-action-gate`, `hard-veto`, `epistemic-status` |
| `guardrail-pre-action` | Pre-action guardrails | Agent governance | ARCHITECTURE_PROPOSAL_RED_TEAM_TESTS_PENDING | `SRC-AGI-ARCH-REVIEW` | `pre-action-gate`, `human-authorized-signature`, `hard-veto` |
| `identity-stability` | Stable conceptual identity and history | Epistemic architecture | SCHEMA_PROPOSED_MIGRATION_TESTS_PENDING | `SRC-AGI-ARCH-REVIEW` | `johnson-abstract-point`, `semantic-drift`, `source-first-provenance` |
| `hard-veto` | Hard veto and fail-closed relation constraints | Agent governance | POLICY_PROPOSED_RUNTIME_ENFORCEMENT_PENDING | `SRC-AGI-ARCH-REVIEW` | `typed-relations`, `pre-action-gate`, `contradiction-preservation` |
| `confidence-vs-epistemic-status` | Confidence versus epistemic status | Epistemic architecture | DISTINCTION_DEFINED_CALIBRATION_TESTS_REQUIRED | `SRC-AGI-ARCH-REVIEW` | `epistemic-status`, `source-first-provenance`, `agi-capability-evaluation` |
| `representation-interpretation-fact` | Representation, interpretation and fact | Epistemic architecture | TAXONOMY_PROPOSED_LABELING_GUIDELINES_REQUIRED | `SRC-AGI-ARCH-REVIEW` | `semantics`, `epistemic-status`, `typed-relations` |
| `personas-and-authority` | Persona capability versus execution authority | Agent governance | POLICY_PROPOSED_ACCESS_CONTROL_TESTS_REQUIRED | `SRC-AGI-ARCH-REVIEW` | `human-authorized-signature`, `pre-action-gate`, `hard-veto` |

## 5. אינדקס כל הפניות היחסים בקטלוג

הטבלה מאחדת את כל מזהי היחסים שמופיעים בשדה `relations` ומציינת מאילו ערכים יצאה ההפניה. כאשר אין ערך בעל אותו מזהה, ההפניה נשמרת כלא פתורה; אין ליצור עבורה הגדרה.

| מזהה הפניה | כותרת ערך תואם, אם קיימת | ערכים מפנים | מצב |
|---|---|---|---|
| `first-order-logic` | First-order logic | `logic`, `second-order-logic`, `formal-language`, `semantics` | ARTICLE_ID_MATCH |
| `deduction` | Deduction | `logic`, `evidence-provenance`, `counterexample-case` | ARTICLE_ID_MATCH |
| `semantics` | Logical semantics | `logic`, `johnson-abstract-point`, `semantic-relation-assignment`, `representation-interpretation-fact` | ARTICLE_ID_MATCH |
| `logic` | Logic | `first-order-logic`, `formal-language`, `deduction`, `meta-logic` | ARTICLE_ID_MATCH |
| `second-order-logic` | Second-order logic | `first-order-logic`, `semantics`, `meta-logic` | ARTICLE_ID_MATCH |
| `formal-language` | Formal language | `first-order-logic`, `semantics`, `lnl` | ARTICLE_ID_MATCH |
| `meta-logic` | Metalogic | `second-order-logic` | ARTICLE_ID_MATCH |
| `lnl` | Logic-Native Language (LNL) | `formal-language`, `source-first-contract` | ARTICLE_ID_MATCH |
| `evidence-provenance` | Evidence and provenance | `deduction`, `source-first-contract`, `logical-relation`, `mln-field`, `model-readiness`, `logic-wiki`, `typed-logic-fragment`, `fractal-invariant`, `conversation-evidence-unit`, `logical-diamond`, `ark-swarm-logic-trader`, `semantic180-metaai-react-artifact`, `johnson-abstract-point`, `abstract-point-cloud`, `semantic-relation-assignment`, `point-provenance-and-epistemic-state`, `kabbalah-system-theory`, `lurianic-ai-architecture-comparison`, `agi`, `agi-capability-evaluation`, `epistemic-status`, `semantic-drift`, `source-first-provenance`, `meta-oversight` | ARTICLE_ID_MATCH |
| `source-first-contract` | Source-first-before-weights contract | `meta-logic`, `evidence-provenance`, `logical-fractal`, `lnl`, `conversation-evidence-unit`, `semantic180-metaai-react-artifact`, `unknown-preservation` | ARTICLE_ID_MATCH |
| `logic-wiki` | Logic Wiki | `evidence-provenance`, `autonomous-research-agent`, `multi-scale-fractal-map`, `longitudinal-research-cycle`, `semantic180-metaai-react-artifact` | ARTICLE_ID_MATCH |
| `logical-fractal` | Logical fractal | `source-first-contract`, `fractal-composition`, `logical-primitive`, `lnl`, `mln-field`, `model-readiness`, `logical-particle`, `fractal-invariant`, `recursive-composition`, `multi-scale-fractal-map`, `logical-diamond`, `ark-swarm-logic-trader` | ARTICLE_ID_MATCH |
| `mln-field` | MLN continuous field | `source-first-contract` | ARTICLE_ID_MATCH |
| `fractal-composition` | Fractal composition rule | `logical-fractal`, `logical-primitive`, `logical-relation`, `model-readiness`, `logic-wiki`, `typed-logic-fragment`, `fractal-invariant`, `recursive-composition`, `longitudinal-research-cycle`, `logical-diamond` | ARTICLE_ID_MATCH |
| `logical-primitive` | Logical primitive | `logical-fractal`, `fractal-composition`, `logical-relation`, `logic-wiki`, `typed-logic-fragment`, `logical-particle`, `kabbalah-system-theory` | ARTICLE_ID_MATCH |
| `logical-relation` | Logical relation | `logical-fractal`, `fractal-composition`, `logical-primitive`, `logical-particle`, `counterexample-case`, `kabbalah-system-theory`, `lurianic-ai-architecture-comparison`, `typed-relations` | ARTICLE_ID_MATCH |
| `logical-diamond` | Logical diamond | `logical-fractal`, `fractal-composition`, `logical-primitive`, `logical-relation`, `lnl`, `mln-field`, `logic-wiki`, `ark-swarm-logic-trader` | ARTICLE_ID_MATCH |
| `ark-swarm-logic-trader` | ARK-Swarm and Logic Trader | `logical-fractal`, `autonomous-research-agent`, `logical-diamond` | ARTICLE_ID_MATCH |
| `model-readiness` | First model readiness gate | `mln-field`, `counterexample-case`, `autonomous-research-agent`, `longitudinal-research-cycle`, `logical-diamond`, `ark-swarm-logic-trader`, `agi-capability-evaluation` | ARTICLE_ID_MATCH |
| `fractal-invariant` | Fractal composition invariant | `logical-particle`, `recursive-composition`, `counterexample-case`, `multi-scale-fractal-map`, `logical-diamond` | ARTICLE_ID_MATCH |
| `multi-scale-fractal-map` | Multi-scale logical-fractal map | `logical-particle`, `recursive-composition` | ARTICLE_ID_MATCH |
| `typed-logic-fragment` | Typed logic fragment | `fractal-invariant` | ARTICLE_ID_MATCH |
| `autonomous-research-agent` | Bounded autonomous research agent | `conversation-evidence-unit`, `longitudinal-research-cycle`, `ark-swarm-logic-trader` | ARTICLE_ID_MATCH |
| `longitudinal-research-cycle` | Longitudinal logic research cycle | `conversation-evidence-unit`, `autonomous-research-agent` | ARTICLE_ID_MATCH |
| `conversation-evidence-unit` | Conversation evidence unit | `autonomous-research-agent`, `longitudinal-research-cycle` | ARTICLE_ID_MATCH |
| `logical-particle` | Logical particle | `multi-scale-fractal-map`, `logical-diamond` | ARTICLE_ID_MATCH |
| `recursive-composition` | Recursive logical composition | `multi-scale-fractal-map`, `ark-swarm-logic-trader` | ARTICLE_ID_MATCH |
| `abstract-point-cloud` | ענן נקודות מופשטות | `johnson-abstract-point`, `360-degree-representation`, `semantic-superposition`, `semantic-relation-assignment`, `johnson-mapping-processor`, `point-provenance-and-epistemic-state`, `johnson-point-catalog`, `potential-space-omega`, `abstract-point-vector` | ARTICLE_ID_MATCH |
| `johnson-mapping-processor` | מעבד המיפוי של ג'ונסון | `johnson-abstract-point`, `johnson-point-catalog`, `potential-space-omega`, `five-layer-reduction`, `cognitive-execution-graph`, `projection-network-crystal-space`, `multi-layer-cognitive-pipeline`, `etz-chaim-ai`, `lurianic-ai-architecture-comparison`, `external-repository-inventory`, `research-priority-tree` | ARTICLE_ID_MATCH |
| `semantic-relation-assignment` | הקצאת יחס סמנטי (REL) | `johnson-abstract-point`, `abstract-point-cloud`, `total-and-particular-place`, `semantic-superposition`, `johnson-mapping-processor`, `point-provenance-and-epistemic-state`, `projection-collapse` | ARTICLE_ID_MATCH |
| `johnson-abstract-point` | נקודת ג'ונסון מופשטת | `abstract-point-cloud`, `total-and-particular-place`, `360-degree-representation`, `semantic-relation-assignment`, `johnson-mapping-processor`, `point-provenance-and-epistemic-state`, `johnson-point-catalog`, `potential-space-omega`, `abstract-point-vector`, `cognitive-execution-graph`, `etz-chaim-ai`, `kabbalah-system-theory`, `informational-kabbalah-ai`, `lurianic-ai-architecture-comparison`, `external-repository-inventory`, `research-priority-tree`, `typed-relations`, `identity-stability` | ARTICLE_ID_MATCH |
| `semantic-superposition` | סופרפוזיציה סמנטית | `abstract-point-cloud`, `360-degree-representation`, `prospectron-expansion`, `etz-chaim-ai`, `lurianic-ai-architecture-comparison`, `unresolved-alternatives` | ARTICLE_ID_MATCH |
| `360-degree-representation` | מפת 360 מעלות של אפשרויות ייצוג | `total-and-particular-place`, `semantic-superposition`, `johnson-mapping-processor` | ARTICLE_ID_MATCH |
| `total-and-particular-place` | מקום כולל ומקום פרטי | `360-degree-representation` | ARTICLE_ID_MATCH |
| `point-provenance-and-epistemic-state` | מקור ומעמד אפיסטמי של נקודה | `johnson-point-catalog`, `invariant-extraction`, `multi-layer-cognitive-pipeline`, `etz-chaim-ai`, `lurianic-ai-architecture-comparison`, `external-repository-inventory`, `semantic-drift` | ARTICLE_ID_MATCH |
| `fixed-point-center` | מרכז ייחוס C | `potential-space-omega`, `abstract-point-vector`, `projection-collapse`, `resonance-score`, `fixed-point-convergence` | ARTICLE_ID_MATCH |
| `potential-space-omega` | מרחב הפוטנציאל Ω | `fixed-point-center` | ARTICLE_ID_MATCH |
| `abstract-point-vector` | וקטור נקודה מופשטת Pᵢ | `fixed-point-center`, `projection-collapse`, `projection-network-crystal-space` | ARTICLE_ID_MATCH |
| `projection-collapse` | הקרנה / קריסה מבנית | `fixed-point-center`, `abstract-point-vector`, `invariant-extraction`, `fixed-point-convergence`, `five-layer-reduction`, `cancellation-collapse` | ARTICLE_ID_MATCH |
| `fixed-point-convergence` | התכנסות לנקודת קיבוע | `fixed-point-center`, `invariant-extraction`, `resonance-score`, `five-layer-reduction`, `observation-combination-patterns` | ARTICLE_ID_MATCH |
| `invariant-extraction` | חילוץ אינווריאנט I(Ω) | `projection-collapse`, `resonance-score`, `fixed-point-convergence`, `five-layer-reduction`, `respectron-filtering` | ARTICLE_ID_MATCH |
| `resonance-score` | מדד רזוננס מבני R | `invariant-extraction`, `fixed-point-convergence` | ARTICLE_ID_MATCH |
| `observation-combination-patterns` | קטגוריות התבוננות ודפוסי צירוף | `intelligible-space`, `act-of-intellection` | ARTICLE_ID_MATCH |
| `act-of-intellection` | פעולת ההשכלה: מכוח לפועל | `intelligible-space`, `observation-combination-patterns`, `intellect-intelligent-intelligible`, `four-causes-analysis` | ARTICLE_ID_MATCH |
| `intellect-intelligent-intelligible` | זהות השכל, המשכיל והמושכל | `intelligible-space`, `act-of-intellection`, `four-causes-analysis` | ARTICLE_ID_MATCH |
| `four-causes-analysis` | ניתוח מושכל בארבע הסיבות | `intelligible-space`, `act-of-intellection`, `intellect-intelligent-intelligible` | ARTICLE_ID_MATCH |
| `intelligible-space` | מרחב המושכלים | `observation-combination-patterns`, `act-of-intellection`, `intellect-intelligent-intelligible`, `four-causes-analysis` | ARTICLE_ID_MATCH |
| `prospectron-expansion` | Prospectron — הרחבת מצבים | `cognitive-execution-graph`, `respectron-filtering`, `cancellation-collapse` | ARTICLE_ID_MATCH |
| `respectron-filtering` | Respectron — סינון לפי אילוצים | `cognitive-execution-graph`, `prospectron-expansion`, `cancellation-collapse`, `multi-layer-cognitive-pipeline` | ARTICLE_ID_MATCH |
| `cancellation-collapse` | Cancellation — צמצום ובחירת מצב | `cognitive-execution-graph`, `prospectron-expansion`, `respectron-filtering` | ARTICLE_ID_MATCH |
| `cognitive-execution-graph` | גרף ביצוע קוגניטיבי (CEG) | `prospectron-expansion`, `respectron-filtering`, `cancellation-collapse`, `projection-network-crystal-space`, `multi-layer-cognitive-pipeline`, `etz-chaim-ai` | ARTICLE_ID_MATCH |
| `kabbalah-system-theory` | Kabbalah System Theory for Ontological and Knowledge Engineering | `informational-kabbalah-ai`, `lurianic-ai-architecture-comparison` | ARTICLE_ID_MATCH |
| `etz-chaim-ai` | Etz Chaim AI: Lurianic-Inspired Cognitive Architecture for LLM Agents | `informational-kabbalah-ai`, `lurianic-ai-architecture-comparison` | ARTICLE_ID_MATCH |
| `informational-kabbalah-ai` | The World is Informational: Kabbalah and AI | `lurianic-ai-architecture-comparison` | ARTICLE_ID_MATCH |
| `lurianic-ai-architecture-comparison` | Comparative Review: Lurianic-Inspired AI, Knowledge Graphs and Johnson Abstract Points | `external-repository-inventory` | ARTICLE_ID_MATCH |
| `agi` | Artificial General Intelligence (AGI) | `external-repository-inventory`, `agi-capability-evaluation` | ARTICLE_ID_MATCH |
| `agi-capability-evaluation` | AGI capability evaluation | `external-repository-inventory`, `agi`, `meta-oversight`, `confidence-vs-epistemic-status` | ARTICLE_ID_MATCH |
| `epistemic-status` | Epistemic status | `external-repository-inventory`, `agi`, `unknown-preservation`, `source-first-provenance`, `unresolved-alternatives`, `pre-action-gate`, `contradiction-preservation`, `human-authorized-signature`, `confidence-vs-epistemic-status`, `representation-interpretation-fact` | ARTICLE_ID_MATCH |
| `unknown-preservation` | Unknown preservation (R7) | `external-repository-inventory`, `epistemic-status` | ARTICLE_ID_MATCH |
| `semantic-drift` | Semantic drift tracking (R8) | `external-repository-inventory`, `identity-stability` | ARTICLE_ID_MATCH |
| `source-first-provenance` | Source-first provenance | `external-repository-inventory`, `typed-relations`, `identity-stability`, `confidence-vs-epistemic-status` | ARTICLE_ID_MATCH |
| `typed-relations` | Typed and evidenced relations (REL) | `external-repository-inventory`, `source-first-provenance`, `hard-veto`, `representation-interpretation-fact` | ARTICLE_ID_MATCH |
| `unresolved-alternatives` | Unresolved alternatives | `external-repository-inventory`, `contradiction-preservation` | ARTICLE_ID_MATCH |
| `pre-action-gate` | Pre-action authorization gate | `external-repository-inventory`, `unknown-preservation`, `meta-oversight`, `human-authorized-signature`, `guardrail-pre-action`, `hard-veto`, `personas-and-authority` | ARTICLE_ID_MATCH |
| `meta-oversight` | Meta-oversight (eye of the eye) | `external-repository-inventory` | ARTICLE_ID_MATCH |
| `contradiction-preservation` | Contradiction preservation and LOCK | `external-repository-inventory`, `epistemic-status`, `unresolved-alternatives`, `hard-veto` | ARTICLE_ID_MATCH |
| `human-authorized-signature` | Human-authorized signature boundary | `external-repository-inventory`, `pre-action-gate`, `guardrail-pre-action`, `personas-and-authority` | ARTICLE_ID_MATCH |
| `guardrail-pre-action` | Pre-action guardrails | `external-repository-inventory` | ARTICLE_ID_MATCH |
| `identity-stability` | Stable conceptual identity and history | `external-repository-inventory`, `semantic-drift` | ARTICLE_ID_MATCH |
| `hard-veto` | Hard veto and fail-closed relation constraints | `external-repository-inventory`, `pre-action-gate`, `contradiction-preservation`, `human-authorized-signature`, `guardrail-pre-action`, `personas-and-authority` | ARTICLE_ID_MATCH |
| `confidence-vs-epistemic-status` | Confidence versus epistemic status | `external-repository-inventory` | ARTICLE_ID_MATCH |
| `representation-interpretation-fact` | Representation, interpretation and fact | `external-repository-inventory` | ARTICLE_ID_MATCH |
| `personas-and-authority` | Persona capability versus execution authority | `external-repository-inventory` | ARTICLE_ID_MATCH |
| `external-repository-inventory` | External Repository Inventory and Failure-Mode Framework | `research-priority-tree` | ARTICLE_ID_MATCH |

## 6. חוזה הצומת

כל צומת פעיל במפה הדינמית יישא, ככל שהמקור מספק:

- `node_id` — מזהה יציב.
- `label_source` — המונח כפי שנכתב במקור.
- `source_id` ו-`source_locator` — מקור ומראה מקום מדויק.
- `source_layer` — נוסח מקור, ציטוט פנימי, מפרש, תרשים, פרשנות מחקרית או ידע חיצוני.
- `definition_source` — הגדרה מילולית מן המקור; לא פרפרזה לא מסומנת.
- `domain` ו-`scope` — תחום וגבול תחולה.
- `semantic_class` — סמנטיקה / פרשנות / שקר.
- `evidence_state` — מצב תיעודי כגון SOURCE_LOCATED, EXTRACTED, CHECKED, OPEN.
- `representation_address` — כתובת ייצוג במרחב 360, אם הוגדרה; אין להמציא קואורדינטות.
- `version_history` — היסטוריית השינויים.

## 7. חוזה הקשר

כל קשר הוא רשומה עצמאית ולא קו גרפי בלבד:

- `edge_id`, `from_node`, `to_node`.
- `relation_label_source` — שם היחס במקור, אם קיים.
- `relation_type` — רק לאחר שהסוג הוגדר מתוך המקור.
- `direction` — רק אם המקור תומך בכיוון.
- `source_id`, `source_locator`, `source_quote`.
- `semantic_class` — סמנטיקה / פרשנות / שקר.
- `evidence_state` ו-`change_history`.

הפניה בקטלוג בלבד תסומן `CATALOG_REFERENCE`, ללא כיוון וללא משמעות סמנטית נוספת.

## 8. מנגנון ההתפתחות האוטומטי

כל חילוץ חדש מעדכן את המפה הפעילה מיד כמצב עבודה. העדכון אינו מחכה להשלמת התחום ואינו מקפיא את המבנה:

1. קליטת מקור או עמוד חדש.
2. חילוץ מונחים, טענות, גבולות ויחסים לפי סדר המקור.
3. התאמה לצמתים קיימים ובדיקה אם נדרש צומת חדש, פיצול או שינוי.
4. יצירת קשרים מועמדים עם עוגן מקור.
5. עדכון המפה הפעילה ושמירת snapshot קודם.
6. בדיקת קשרים וצמתים שתלויים ברכיב שהשתנה.
7. פתיחה מחדש של מסקנות שנפגעו מן השינוי.
8. עדכון כתובת Johnson/360 רק כאשר כלל המיקום והמשמעות הוגדרו; אחרת הכתובת נשארת UNKNOWN.

הפעולה האוטומטית היא קליטה ועדכון של מצב העבודה. היא אינה הופכת השערה לידיעה ואינה מעניקה אישור סמנטי אוטומטי.

## 9. כללי 360 ונקודות Johnson

- 360 הוא מרחב ייצוג מתפתח, לא רשימה של 360 משמעויות קבועות.
- מזהה נקודה יכול להישאר יציב גם כאשר הקשרים, ההקשר או הכתובת הייצוגית משתנים.
- אין לאכלס נקודה בתכונה מדעית או אונטולוגית ללא מקור וכלל מיפוי מפורש.
- ענן נקודות, סופרפוזיציה, מקום כולל/פרטי ומנוע המיפוי נשארים מושגים בעלי סטטוס המקור הקיים שלהם.
- מיקום גאומטרי אינו מוכיח יחס סמנטי; יחס סמנטי דורש מקור או סימון מפורש כפרשנות/השערה.

## 10. מסלול המשך החילוץ

הסדר התפעולי הנוכחי:
1. כל ערכי `logic_wiki/data/articles.json` — נכללו באינדקס זה.
2. כל דף Markdown/HTML תחת `neural_wikipedia/` — נדרש מיפוי מלא של קבצים, כותרות, צמתים וקשרים.
3. כל קובצי `johnson_axiom_wiki/` — חילוץ מושגים, יחסים, דוגמאות וגבולות.
4. קטלוגי Johnson ו-360 תחת `research/` — התאמה מול מקורות המקור.
5. מקורות ראשוניים: *מילות ההיגיון*, *מורה נבוכים*, כתבי האר״י, הרש״ש, הרמח״ל ואבולעפיה — חילוץ ישיר לפי יחידה ומראה מקום, בלי למזג מסורות.
6. כל יתר מאגרי הפרויקט — איתור קבצים, חילוץ מלא, התאמה לגרף ורישום פערים.

## 11. חסמים פתוחים

- לא התקבלה כאן רשימת קבצים מלאה של כל מאגרי GitHub והאתרים המחוברים.
- לא בוצע עדיין חילוץ מלא של כל דפי `neural_wikipedia/` ו-`johnson_axiom_wiki/`.
- לא אומתו כל הגדרות הערכים מול המקורות הראשוניים.
- ההפניות בקטלוג אינן מוכיחות יחסים סמנטיים.
- כתובות 360 עדיין אינן מוגדרות לכל הנקודות.
- אין לטעון שהוויקיפדיה כולה או כל 400 האתרים נסרקו.

## 12. מקור הרישום

הקובץ נבנה מקריאה של `logic_wiki/data/articles.json`, `neural_wikipedia/README.md`, `neural_wikipedia/graphs/JOHNSON_NEURAL_GRAPH_V0_1.md`, מסמך הקוגניציה הדינמית ופרוטוקול שחזור התרשימים. כל הרחבה נוספת חייבת לשמור על עקיבות זו.

---
**כלל מסכם:** המפה הפעילה מתפתחת מתוך החומר. המקור מזין אותה; היא אינה מכתיבה מראש את המקור. כל צומת וקשר יכולים להשתנות כאשר החילוץ מתקדם, וההיסטוריה נשמרת.

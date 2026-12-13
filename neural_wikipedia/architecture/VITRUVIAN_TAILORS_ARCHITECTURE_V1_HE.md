# ארכיטקטורת החייטים הוויטרובית — ארכיטקטורה של ארכיטקטורות

**מזהה:** VITRUVIAN_TAILORS_ARCHITECTURE_V1_HE  
**גרסה:** 1.0 — מפרט תכנוני  
**מיקום:** Neural Wikipedia → Architecture  
**סטטוס:** SPECIFIED. מחולל תיק החייטים ויחידת המספריים טרם מומשו ואומתו.

## 1. הגדרה

ארכיטקטורת החייטים הוויטרובית (VTA) היא ארכיטקטורת־על הגוזרת ארכיטקטורה ייעודית מתוך הבנה מבוססת־מקורות של נושא מסוים. היא אינה תבנית אוניברסלית ואינה מנוע גרפים נוסף שמפרש גרף באמצעות גרף אחר.

VTA מתחילה בנושא ובמקורותיו, בונה תיאור נאמן של המופעים המתוארים במילים, מחלצת — רק במידה שהמקור מאפשר — תיאור של המנגנון הפנימי, מחברת ביניהם בלי למחוק את ההבדלים, ורק אז גוזרת דרישות, מבנה, רכיבים וממשקים.

**הגדרה תפעולית:** המערכת מקבלת נושא ומקורות, מפיקה מעטפת הבנה עקיבה, גוזרת Blueprint ייעודי, ומייצרת בנוסף תיק חייטים — סט כלים ייעודי הדרוש לגזירה, להרכבה, לבדיקה ולתחזוקה של אותה ארכיטקטורה.

## 2. ההיררכיה — ארבע ישויות שאסור לערבב

1. **VTA:** מערכת־העל שמבינה את הנושא ומחליטה אילו פעולות וכלים נדרשים.
2. **Blueprint / גזרה:** מפרט המבנה של הארכיטקטורה הייעודית.
3. **Generated Tailor's Kit / תיק החייטים:** תוצר ש־VTA מייצרת עבור גזרה מסוימת; הוא אינו ארגז כלים קבוע שמניחים מראש.
4. **Johnson Scissors Unit / המספריים של ג'ונסון:** אופרטור הגזירה המרכזי בתוך VTA. "ג'ונסון" הוא מונח עבודה בפרויקט; אין כאן טענה היסטורית על ממציא המנגנון.

VTA מייצרת גם Blueprint וגם מפרט תיק חייטים. התיק יכול לכלול כלים קיימים שנמצאו מתאימים, כלים שהותאמו וכלים חדשים שתוכננו. הוא ייחודי לגזרה ולגרסה, ויכול להתפתח בנפרד תוך שמירת הקישור לגזרה שיצרה אותו. המספריים אינן התיק כולו; הן יחידת הגזירה.

## 3. שני תיאורים — לא גרף שמסביר גרף

### 3.1 הגרף הנגלה במילים — Manifest Graph
התיאור הסמנטי של המופעים כפי שהם מופיעים במקור: מונחים, שמות, תופעות, מצבים, פעולות, הבחנות ויחסים המתוארים במילים. זהו ייצוג מובנה של הסמנטיקה המתוארת במקור, לא טענה שהמציאות עצמה היא גרף ממוחשב. כל צומת וקשר שומרים מקור, מיקום, הקשר ומעמד ידיעה. קשר שאינו נתמך במקור נשאר פרשנות/הצעה או UNKNOWN.

### 3.2 תיאור המנגנון הפנימי — Internal Mechanism Description
תיאור נפרד של אופן הפעולה הפנימי כפי שהוא מתואר במקורות או נגזר מהם בזהירות. הוא אינו "גרף שמסביר את הגרף" ואינו רשאי לדרוס את תיאור המופעים. הוא יכול להיות טקסט, רצף פעולות, אילוצים, יחסי תלות, תרשים תהליך או מודל פורמלי — לפי המקור והתחום. אם המקור אינו מתאר מנגנון פנימי, לא ממציאים אותו: רושמים UNKNOWN או NOT_SPECIFIED.

### 3.3 מעטפת הבנה משולבת
החיבור שומר יחד: מה מתואר; כיצד המקור מתאר את פעולת המנגנון; אילו יחסים מקשרים ביניהם; מקור כל קביעה; ומה סמנטיקה, פרשנות או לא־ידוע. זו אינטגרציה עם גבולות מפורשים, לא מיזוג שמעלים הבדלים.

## 4. עקרון הגזירה — חייטות מתוך הנושא

**אין לגזור ארכיטקטורה לפני שנוצרה מעטפת הבנה מספקת המבוססת על תיאור המופעים ועל תיאור המנגנון הפנימי הזמין, תוך שימור מקור, הקשר, יחסים, גבולות ולא־ידוע.**

מחזור החייטות: (1) מדידה — מקורות, גרסאות, הקשרים, דרישות ואילוצים; (2) הבחנה — מונחים, מופעים, מצבים, פעולות, יחסים ועמימויות; (3) גזירה — הפרדת יחידות בלי לנתק מקור או קשרים חיוניים; (4) יצירת גזרה — רכיבים, אחריות, ממשקים, זרימות ומדדים; (5) יצירת תיק — בחירת כלים, התאמתם או תכנון חדשים; (6) הרכבה; (7) מדידת התאמה; (8) תיקון וגרסאות ללא דריסת ההיסטוריה.

## 5. יחידת המספריים של ג'ונסון — Johnson Scissors Unit

המספריים הן יחידת גזירה מבוקרת, לא מסכם טקסט ולא מחלק משפטים שרירותי.

**פעולות:** זיהוי מקטעי מקור והקשרם; חילוץ יחידות משמעות (מונח, מופע, מצב, פעולה, יחס, תנאי, חריג או UNKNOWN); זיהוי גבולות בין תיאור מופעים למנגנון; הבחנה בין סמנטיקה, פרשנות והצעה הנדסית; איתור תלות ושמירת קשרים חוצי־גבול; זיהוי כפילויות בלי מיזוג אוטומטי; הפקת יחידות גזירה ל־Blueprint; ודו"ח המסביר מה הופרד, מדוע, מאיזה מקור ומה נשאר מקושר.

**אינווריאנטים לכל פעולת Cut:**
- `source_traceability` — מקור ומיקום לכל יחידה, או `UNKNOWN_SOURCE`.
- `context_retention` — שמירת ההקשר הדרוש להבנה.
- `relation_preservation` — אין השלכה שקטה של קשרים חיוניים.
- `distinction_integrity` — אין מיזוג הבחנות מפורשות ללא הצדקה והרשאה.
- `no_analogy_as_identity` — הקבלה אינה זהות.
- `uncertainty_preservation` — UNKNOWN נשאר UNKNOWN.
- `reversible_cut` — אפשר לשחזר את המקור ואת מבנה הגזירה.
- `versioned_decision` — החלטת גזירה מתועדת וניתנת להשוואה.

כל יחידת גזירה כוללת: `unit_id`, `source_ref`, `source_span`, `context_ref`, `unit_type`, `semantic_status`, `relations`, `boundary_notes`, `confidence`, `unknowns`, `derivation_operation`, `version`.

## 6. מחולל תיק החייטים — Tailor's Kit Generator

מודול עצמאי בתוך VTA. הוא מקבל Blueprint ודרישות מימוש ומפיק סט כלים ייחודי לגזרה.

**זרימת עבודה:** קריאת דרישות; הפקת פעולות נדרשות; מיפוי ליכולות טכניות; חיפוש בקטלוג כלים מאושר; בדיקת חוזה קלט/פלט, תחום, ביצועים, רישוי, אבטחה, provenance ותאימות גרסאות; בחירה; יצירת מפרטים; יצירת קוד/מתאמים רק מתבניות מאושרות; בדיקות; אריזה ושמירת גרסאות.

**סוגי פריטים בתיק:** Tool Specification, Adapter, Parser/Extractor, Validator, Connector, Test Pack, Runbook, Policy/Capability Manifest, ו־Generated Code Artifact (רק כאשר backend מאושר קיים).

| החלטה | משמעות | תנאי |
|---|---|---|
| `REUSE` | שימוש בכלי קיים | החוזה מכסה את דרישות הגזרה |
| `ADAPT` | מתאם/הרחבה | הכלי מתאים חלקית והפער תחום |
| `BUILD` | תכנון כלי חדש | אין כלי מתאים והיכולת מוגדרת |
| `BLOCK` | עצירת יצירה | חסר מקור, הרשאה, דרישה, backend או בדיקה |

המחולל אינו רשאי לטעון שכלי נוצר או נבדק בלי artifact ותוצאת בדיקה בפועל. יצירת מפרט אינה הרשאה להרצת קוד.

## 7. היחס ל־Semantic 180 ול־WANGA-X

VTA אינה מחליפה את WANGA-X ואינה יוצרת מנוע Blueprint מתחרה. היא שכבת גזירה סמנטית/תחומית המזינה את מנוע ה־Blueprint הקיים בדרישות מובנות, ומוסיפה יצירת תיק חייטים.

- **Semantic 180:** מקור, הקשר, הבחנות, Manifest Graph, תיאור מנגנון, מצב הבנה ו־UNKNOWN.
- **Johnson Scissors:** גזירה מבוקרת ושימור יחידות ויחסים.
- **WANGA-X:** נרמול דרישות, גזירת יכולות חישוב, השוואת אסטרטגיות והפקת Blueprint IR.
- **Tailor's Kit Generator:** הפקת תיק כלים ייעודי.
- **NTM / Rational Logic:** ביקורת, דירוג והחלטות לפי חוזים והרשאות.
- **Model Fabric:** קטלוג משאבי מודל/מחשוב; אין להניח endpoint פעיל ללא בדיקה.
- **Evidence / Provenance:** מקורות, החלטות, hashes, בדיקות וגרסאות.
- **Reversible Build Frames:** snapshots, pause, inspect, rollback, rebuild ו־commit.

```mermaid
flowchart TD
  S["נושא ומקורות"] --> M["Manifest Graph"]
  S --> H["תיאור מנגנון פנימי: רק מה שנתמך"]
  M --> U["מעטפת הבנה משולבת"]
  H --> U
  U --> J["Johnson Scissors Unit"]
  J --> R["דרישות ויחידות גזירה עקיבות"]
  R --> W["WANGA-X Requirement / Computation Derivation"]
  W --> B["Architecture Blueprint / IR"]
  B --> K["Tailor's Kit Generator"]
  K --> T["תיק חייטים ייעודי"]
  B --> A["Assembly / Materialization Plan"]
  T --> A
  A --> V["Validation & Evidence"]
  V --> C["Versioned Build / Commit"]
  V --> X["Revise / Rollback / Re-derive"]
  X --> J
```

התרשים מציג חלוקת אחריות מוצעת, לא מימוש מוכח.

## 8. פרוטוקול מקצה לקצה

| שלב | קלט | פעולה | תוצר | שער מעבר |
|---|---|---|---|---|
| P0 Intake | מקורות/בקשה | רישום מקור, גרסה, הרשאה והיקף | Source Envelope | מקור מזוהה או מסומן חסר |
| P1 Describe | מקורות | חילוץ מופעים ותיאור מנגנון נפרד | Dual Description | אין ערבוב שכבות |
| P2 Integrate | שני התיאורים | חיבור יחסים ושימור גבולות | Understanding Envelope | מקור/מעמד לכל יחס |
| P3 Cut | מעטפת הבנה | גזירה מבוקרת | Cut Manifest | אינווריאנטים עוברים |
| P4 Derive | Cut Manifest ודרישות | WANGA-X derives capabilities/candidates | Blueprint IR | כיסוי דרישות ותלויות |
| P5 Kit | Blueprint IR | בחירה/יצירת כלים | Tailor Kit Manifest | לכל כלי החלטה מפורשת |
| P6 Assemble | Blueprint + Kit | הרכבה מאושרת | Build Artifact | הרשאות ותלויות תקינות |
| P7 Validate | Build + tests | בדיקות מבניות, סמנטיות, תפעוליות ואבטחה | Validation Report | קריטריוני קבלה עוברים |
| P8 Commit | דו"ח מאומת | שמירת גרסה | Versioned Architecture | hash ו־provenance |
| P9 Evolve | שינוי דרישה/מקור | ענף חדש, rollback או גזירה מחדש | New Build Lineage | היסטוריה נשמרת |

כשל בשער עוצר את התהליך ומדווח מה חסר; אין להמשיך כאילו הבדיקה עברה.

## 9. חוזי API מוצעים

**אלה חוזים תכנוניים בלבד — לא endpoints קיימים או פרוסים.** Base path מוצע: `/api/v1`; HTTPS; JSON; UUID; כל כתיבה כוללת `Idempotency-Key`; כל אובייקט כולל `schema_version`, `created_at`, `source_refs`, `status`.

| Method | Endpoint | תפקיד |
|---|---|---|
| POST | `/subjects` | פתיחת נושא ומעטפת מקורות |
| POST | `/subjects/{id}/descriptions` | שמירת Manifest ו־Mechanism בנפרד |
| POST | `/subjects/{id}/understanding` | מעטפת הבנה משולבת |
| POST | `/derivations` | הרצת Johnson Scissors |
| GET | `/derivations/{id}` | יומן גזירה ו־Cut Manifest |
| POST | `/blueprints` | העברת דרישות ל־WANGA-X |
| POST | `/tailor-kits` | יצירת תיק כלים מ־Blueprint |
| GET | `/tailor-kits/{id}` | קריאת manifest |
| POST | `/builds` | תכנון/ביצוע הרכבה מאושרת |
| POST | `/validations` | הרצת בדיקות |
| POST | `/builds/{id}/rollback` | יצירת ענף שחזור |
| GET | `/lineage/{id}` | מקור→גזירה→Blueprint→Kit→Build |

דוגמת בקשת גזירה:

```json
{
  "schema_version": "1.0",
  "subject_id": "SUBJECT-UUID",
  "understanding_id": "UNDERSTANDING-UUID",
  "source_policy": "preserve_all_distinctions",
  "unknown_policy": "retain_unknown",
  "requested_outputs": ["blueprint", "tailor_kit_manifest"],
  "constraints": {
    "allow_generated_code": false,
    "require_human_approval_before_build": true,
    "preserve_reversible_history": true
  }
}
```

## 10. מודל נתונים

ישויות נפרדות ומקושרות: `SourceRecord`; `ManifestNode` / `ManifestRelation`; `MechanismElement`; `UnderstandingEnvelope`; `CutUnit` / `CutOperation`; `Requirement` / `Capability`; `Blueprint`; `TailorKit` / `ToolArtifact`; `BuildFrame`; `ValidationReport`.

אין לאחד רשומות רק משום ששמן דומה. איחוד דורש ביסוס זהות סמנטית או החלטה אנושית מתועדת.

## 11. מדדים ובדיקות קבלה

מדדים: Source Coverage; Distinction Preservation; Relation Preservation; Unknown Integrity; Requirement Coverage; Kit Fit; Build Reproducibility; Safety/Permission Compliance; Cost/Latency.

בדיקות חובה: (1) שני מונחים דומים אך לא זהים אינם מתמזגים אוטומטית; (2) מנגנון שאינו מפורט נשאר UNKNOWN; (3) קשר חוצה־גבול נשמר ב־Cut Manifest; (4) כלי שנכשל בחוזה אינו נבחר כ־REUSE; (5) כלי חדש ללא backend מאושר נשאר SPECIFIED_NOT_BUILT; (6) rollback יוצר ענף חדש ושומר frames קודמים; (7) שינוי דרישה מפיק Blueprint חדש עם delta מוסבר; (8) פלט שאינו מכסה דרישה נכשל באימות.

## 12. טכנולוגיות מימוש מומלצות

המלצות ראשוניות; הבחירה הסופית תלויה בניסוי, אבטחה והתאמה לקוד הקיים.

| שכבה | טכנולוגיה | שימוש |
|---|---|---|
| API | Python 3.11+ / FastAPI / Pydantic | REST, ולידציה, OpenAPI |
| Blueprint | הרחבת `wanga_x_v1` | reuse של normalization, ranking ו־Blueprint IR |
| מקור וקבצים | PostgreSQL + object storage | מקורות, גרסאות ו־metadata |
| יחסים | PostgreSQL; graph DB רק אם יידרש | יחסים מטיפוסים מפורשים |
| חיפוש | PostgreSQL FTS; vector index רק למשימות שהוכחו | חיפוש טקסטואלי/וקטורי |
| תורים | Redis Streams או RabbitMQ | עבודות ארוכות, retries, events |
| אריזה | OCI images / ZIP manifests | אריזת תיק |
| בדיקות | pytest + JSON Schema + contract tests | יחידה, מבנה וחוזים |
| Provenance | SHA-256 + signed manifests | שלמות ועקיבות |
| CI | GitHub Actions | lint, tests, schema validation |
| ניטור | OpenTelemetry + structured logs | traces, metrics, audit |

**כלל אינטגרציה:** אין לשכפל את WANGA-X. יש להוסיף adapter שממיר Cut Manifest ודרישות תחום לקלט שהמנוע הקיים מקבל ולתעד את ההמרה. לפי תיעוד WANGA-X הקיים, המנוע מייצר Blueprint ובודק מבנה; הוא אינו מאמן משקולות או יוצר endpoints. מימוש נוירוני נשאר חסום ללא backend מאומת.

## 13. הרשאות ובטיחות

מפרט כלי אינו הרשאה להריץ אותו. יצירת קוד דורשת backend מאושר, sandbox, סקירת אבטחה ובדיקות. התקנה/פריסה דורשת אישור מפורש. פעולות חיצוניות או שליטה בציוד דורשות scope והרשאות ייעודיים. אין להעלות סודות ל־Git. כל פעולה נרשמת עם actor, scope, input/output hashes ותוצאה. UNKNOWN, NOT_SPECIFIED, BLOCKED ו־NOT_VERIFIED הם מצבים תקפים, לא הצלחה.

## 14. עקרונות ויטרוביים

השם "וויטרובי" משמש מסגרת הערכה בהשראת שלושת העקרונות במסורת ויטרוביוס:
- **Firmitas — יציבות:** עקביות, עמידות, עקיבות ושימור גבולות.
- **Utilitas — שימושיות:** התאמה לדרישה ולתפקיד.
- **Venustas — הרמוניה:** שלמות, בהירות ויחסים מאוזנים.

אלה קריטריוני הערכה בהשראה היסטורית; אין טענה שוויטרוביוס ניסח את VTA.

## 15. גבולות ידע ומעמד מימוש

המסמך מגדיר ארכיטקטורה מוצעת וחוזי מימוש; הוא אינו מוכיח שמחולל תיק החייטים, המספריים, ה־API או יצירת הכלים קיימים.

סטטוסים: CONCEPT, SPECIFIED, PROTOTYPED, BUILT, TESTED, VERIFIED, DEPLOYED.

במועד כתיבת המסמך:
- WANGA-X Blueprint Engine V1: קיים כאב־טיפוס ניסיוני לפי תיעוד המאגר.
- VTA: SPECIFIED.
- Johnson Scissors Unit: SPECIFIED AS DESIGN CONCEPT; implementation not verified.
- Tailor's Kit Generator: SPECIFIED; not implemented.
- APIs: PROPOSED CONTRACTS; not deployed.
- Neural materialization: חסום לפי גבולות WANGA-X עד שיהיה backend מאומת.

## 16. מסלול מימוש מדורג

1. חוזי נתונים: JSON Schema ל־Cut Manifest, Blueprint Adapter ו־Tailor Kit Manifest.
2. חיבור WANGA-X: adapter בלבד; בדיקות round-trip ו־provenance.
3. Johnson Scissors MVP: חילוץ יחידות ממקור טקסט עם source spans, גבולות, יחסים ו־UNKNOWN.
4. Tailor Kit MVP: בחירת כלים מקטלוג והפקת manifest, ללא יצירת קוד אוטומטית.
5. יצירת adapters: תבניות מאושרות, sandbox ובדיקות.
6. הרכבה ו־rollback: build artifact ושמירת frames.
7. פיילוט תחומי: baseline, מקרי נגד, מדדי הצלחה ובדיקה אנושית.

## 17. מקורות פנימיים

- [Semantic 180 — המארג הקוגניטיבי](../SEMANTIC_180_COGNITIVE_WEAVE_MAIN_V1.md)
- [מרשם המשאבים](../COGNITIVE_WEAVE_RESOURCE_REGISTRY_V1.md)
- [Neural Wikipedia README](../README.md)
- [Johnson Neural Graph V0.1](../graphs/JOHNSON_NEURAL_GRAPH_V0_1.md)
- [WANGA-X Blueprint Engine](../../wanga_x_v1/README.md)
- [WANGA-X Prototype Boundaries](../../docs/WANGA_X_EXECUTABLE_BLUEPRINT_ENGINE_V1.md)
- [WANGA-X Research Foundations](../../docs/WANGA_X_RESEARCH_FOUNDATIONS.md)
- [WANGA-X Reversible Architecture](../../docs/WANGA_X_REVERSIBLE_ARCHITECTURE.md)
- [Recursive Cognitive Envelopes](SEMANTIC_180_RECURSIVE_COGNITIVE_ENVELOPES_V0_1.md)

**עיקרון מסכם:** לא מתאימים את הנושא לארכיטקטורה מוכנה. מבינים אותו מתוך מקורותיו, גוזרים ממנו Blueprint, ומייצרים עבור אותה גזרה את תיק הכלים הדרוש — תוך שימור ההבדלים, המקורות והלא־ידוע.



## 18. תיקון מיקום ארכיטקטוני — AoA, Cognitive Kernel ו־RDMS

סעיף זה מבהיר את היחס למסמכי היסוד הקיימים במאגר. הוא גובר על כל ניסוח שעלול להשתמע ממנו ש־VTA היא ארכיטקטורת־העל הכוללת של Semantic 180.

**VTA היא תת־ארכיטקטורה ייעודית בתוך Architecture of Architectures (AoA), ולא תחליף ל־AoA.** היא מממשת כשיטת עבודה את פעולת החייטות: גזירת תבנית/Blueprint ויצירת תיק כלים מתוך נושא מסוים.

ההיררכיה והתפקידים:

1. **AoA — Architecture of Architectures:** מסגרת־העל לזיהוי, גזירה, ייצוג, קישור, בדיקה ומימוש של ארכיטקטורות מרובות, תוך שמירת ההבדלים בין תחומי המקור.
2. **Cognitive Kernel:** הפעולה הקודמת לבניית גרף: זיהוי מה נבחן, איזו חוכמה/דיסציפלינה מוסמכת לשאלה, אילו הבחנות המקור עושה, מה מפורש, מה ניתן לגזירה ומה UNKNOWN, ואיזה ייצוג עשוי לשמר את המבנה.
3. **RDMS — Requirement-Derived Model Synthesizer:** מאבחן את דרישת הלמידה, את המושכל המבוקש, את ההבחנות, היחסים, סוג פעולת הלמידה, משטר הראיות ותנאי ההצלחה; ממנו נגזרים דרישות מודל ומועמדים ארכיטקטוניים.
4. **VTA — Vitruvian Tailors Architecture:** מקבלת את מעטפת ההבנה ואת דרישות המודל, מבצעת גזירה מבוקרת באמצעות Johnson Scissors, מייצרת גזרה ארכיטקטונית, ומחוללת את תיק החייטים הייחודי.
5. **WANGA-X:** מקבל דרישות/יכולות מובנות ומפיק Blueprint IR באמצעות מנוע הגזירה הקיים. אין לשכפל את מנועו בתוך VTA.
6. **Vitruvius Orchestrator:** מנהל הקשר של שושלות, משפחות ארכיטקטורה, היסטוריית תאימות ובחירת מודלים לקראת שכבת Rational Logic. הוא אינו Cognitive Kernel ואינו מחולל תיק החייטים.

הקשרים בין המודולים הם חוזים מפורשים. VTA יכולה להחזיר ל־AoA ול־RDMS חלופות, פערים ומדדי התאמה; היא אינה מוסמכת לאשר את עצמה או לשנות את מקור הסמכות.

### 18.1 סדר ההכרעה לפני הגזירה

סדר העבודה המתוקן:

- **Source Envelope:** שימור המקור המדויק, הנוסח, המיקום, ההקשר, המהדורה והסטטוס. מודל נגזר אינו רשאי לשכתב את מקורו.
- **Cognitive Kernel:** בחירת החוכמה הרלוונטית לשאלה וסמכות המקור שלה. אין לבחור גרף או פורמליזם לפני הבחנה זו.
- **Manifest / Phenomenal Description:** תיאור המופעים והיחסים המתוארים במילים או במודל התופעה, בהתאם לתחום.
- **Internal / Semantic Mechanism Description:** תיאור נפרד של המנגנון או המבנה הפנימי כפי שהמקור הרלוונטי מאפשר. אין להפוך אותו לגרף חלופי שדורס את תיאור המופעים.
- **Typed Bridge:** קשרים מפורשים בין התיאורים, עם מקור, סוג יחס, כיוון, מעמד, הנחות ופערים.
- **RDMS Diagnosis:** קביעת דרישת הלמידה, יכולות המודל ותנאי ההצלחה.
- **Johnson Scissors / VTA:** גזירת יחידות, גבולות, תבנית וערכת כלים.
- **WANGA-X Blueprint:** יצירת Blueprint IR.
- **Validation / Human Acceptance:** בדיקת התאמה, ראיות, מקרי נגד, הרשאות ואישור.

### 18.2 הבחנה בין סוגי גרפים וייצוגים

אין לכפות גרף כללי אחד על כל נושא. מסמכי AoA מגדירים את הצורך להבחין בין מבנה טקסטואלי־לשוני של המקור, גרף/פורמליזם מתמטי, והפרשנות הסמנטית שמחברת את הפורמליזם למה שהוא מייצג.

לצורך VTA:
- Manifest Graph הוא תיאור מקור־תחום של המופעים והיחסים המתוארים.
- Internal Mechanism Description אינו חייב להיות גרף; הוא יכול להיות טקסט, רצף, אילוצים, מבנה מקונן או מודל מתאים אחר.
- Mathematical / Phenomenal Graph הוא פורמליזציה אפשרית רק אם דרישות התחום מצדיקות אותה.
- Semantic Interpretation / Typed Bridge מסביר מה מייצגים הצמתים והיחסים ומה גבולות המיפוי.

גרף הוא ייצוג, לא התופעה עצמה. סמיכות בגרף אינה מוכיחה אמת, סיבתיות, זהות, הקבלה או היסק. יש להבחין בין גזירה פורמלית נושאת־הוכחה לבין התאמת דפוס סבירה בלבד.

### 18.3 הכלה רקורסיבית ורשתות פעולה

כאשר המקור מצדיק זאת, רכיב יכול להיות שלם ברמתו ובו בזמן להכיל מבנה פנימי. עומק הקינון אינו נקבע מראש. כל projection לרמה גבוהה יותר חייב לשמר נתיב עקיב למבנה הפנימי שממנו נגזר.

יש לשמור בנפרד את שלוש משפחות רשתות העבודה המופיעות במסגרת AoA:
- Point-and-Place Network — זהות, כתובת, מקום והשתתפות בהקשרים שונים.
- Envelope Network — הכלה, שימור מקור, חילוץ, קינון, פיצול, הרכבה מחדש וגרסאות.
- Pipeline / Tube Network — ניתוב, הסתעפות, התכנסות, משוב, quarantine והעברה מבוקרת.

אין למזג אותן לרשת אחת בלי חוזה שמוכיח אילו יחסים נשמרים.

### 18.4 גבול מקור־תחום

הרש״ש הוא מקור הגזירה המרכזי לעקרון ההכלה הרקורסיבית וההרכבה הפנימית במסלול המחקר הקבלי המתאים; אין להחיל אותו כברירת מחדל על כל תחום. כתבי האריז״ל, ספר יצירה, שיטות אבולעפיה, לוגיקה, מתמטיקה ופיזיקה נשארים תחומי מקור מובחנים. חיבור ביניהם מחייב מיפוי מפורש; הקבלה אינה זהות.

### 18.5 מקורות קנוניים להיררכיה

- [AoA Cognitive Kernel and Rashash Derivation](../../johnson_axiom_wiki/ARCHITECTURE_OF_ARCHITECTURES_COGNITIVE_KERNEL_V0_1.md)
- [Requirement-Derived Model Synthesis](../../johnson_axiom_wiki/REQUIREMENT_DERIVED_MODEL_SYNTHESIS_V0_1.md)
- [Vitruvius Orchestrator Architecture](../../docs/ARCHITECTURE/VITRUVIUS_ORCHESTRATOR_ARCHITECTURE.md)
- [Global Architecture Registry](../../GLOBAL_ARCHITECTURE_REGISTRY.md)
- [WANGA-X Blueprint Engine](../../wanga_x_v1/README.md)

**תיקון מסכם:** AoA היא ארכיטקטורת־העל; Cognitive Kernel מאבחן את החוכמה וההבחנות; RDMS גוזר את דרישת הלמידה ומועמדי המודל; VTA מבצעת את החייטות ומייצרת את תיק החייטים; WANGA-X מפיק Blueprint IR; Vitruvius Orchestrator מנהל הקשר שושלתי ותאימות. אלו תפקידים קשורים אך לא זהים.

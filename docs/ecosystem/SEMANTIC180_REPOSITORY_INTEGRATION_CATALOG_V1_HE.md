# מפת שילובים ואינדקס אקוסיסטם — Semantic 180 / AoA / RDMS / VTA
**גרסה:** 1.0.0 · **תאריך:** 2026-12-13 · **סטטוס:** מיפוי מבוסס-מקורות; הצעות אינטגרציה ממתינות לבדיקה

> זהו שער ניווט בין מאגרי GitHub, אפליקציות, מפרטים ופרויקטי מחקר. הוא אינו מצהיר שכל הרכיבים מחוברים, שהממשקים פועלים או שהיכולות המוצעות מומשו. כל תיאור מבחין בין ממצא שנבדק לבין הצעה.

## 1. מטרת הדף

למקם כל נושא במאגר המתאים לפי התיעוד שנבדק, לשמור על זהות כל מאגר ולתת לכל צוות מסלול השתלבות. העיקרון: כל מאגר שומר על תחום האחריות שלו; החיבור נעשה באמצעות חוזים, קישורים, גרסאות וראיות — לא באמצעות מיזוג סמנטי או טכני אוטומטי.

## 2. מפת הארכיטקטורה

| שכבה / נושא | הבית הקנוני | תפקיד | מצב |
|---|---|---|---|
| Semantic 180 / Neural Wikipedia | [WANGA-LAB](https://github.com/Quadruple-Multilevel-projection-project/WANGA-LAB) | מקורות, חילוץ, הבחנות, יחסים, גרפים ועקיבות | מאגר תיעוד וקוד; הכיסוי אינו מלא |
| Architecture of Architectures (AoA) | [Cognitive Kernel](https://github.com/Quadruple-Multilevel-projection-project/WANGA-LAB/blob/main/johnson_axiom_wiki/ARCHITECTURE_OF_ARCHITECTURES_COGNITIVE_KERNEL_V0_1.md) | מסגרת־העל והבחנה קוגניטיבית לפני בחירת ייצוג | פוסטולטים ומפרט; מימוש כולל לא הוכח |
| RDMS | [מפרט RDMS](https://github.com/Quadruple-Multilevel-projection-project/WANGA-LAB/blob/main/johnson_axiom_wiki/REQUIREMENT_DERIVED_MODEL_SYNTHESIS_V0_1.md) | אבחון דרישת למידה וגזירת דרישות מודל | הצעה ארכיטקטונית |
| VTA | [עברית](https://github.com/Quadruple-Multilevel-projection-project/WANGA-LAB/blob/feature/vitruvian-tailors-architecture-v1/neural_wikipedia/architecture/VITRUVIAN_TAILORS_ARCHITECTURE_V1_HE.md) · [English](https://github.com/Quadruple-Multilevel-projection-project/WANGA-LAB/blob/feature/vitruvian-tailors-architecture-v1/neural_wikipedia/architecture/VITRUVIAN_TAILORS_ARCHITECTURE_V1_EN.md) | חייטות ארכיטקטונית והפקת מפרט תיק החייטים | מפרט; חלקים לא מומשו |
| Johnson Scissors | [תיקיית VTA](https://github.com/Quadruple-Multilevel-projection-project/WANGA-LAB/tree/feature/vitruvian-tailors-architecture-v1/neural_wikipedia/architecture) | גזירה מבוקרת ושומרת-מקור | DESIGN CONCEPT / NOT VERIFIED |
| Tailor's Kit Generator | [תיקיית VTA](https://github.com/Quadruple-Multilevel-projection-project/WANGA-LAB/tree/feature/vitruvian-tailors-architecture-v1/neural_wikipedia/architecture) | הפקת כלי עבודה ייעודיים לכל גזרה | SPECIFIED / NOT IMPLEMENTED |
| WANGA-X | [Blueprint Engine](https://github.com/Quadruple-Multilevel-projection-project/WANGA-LAB/tree/main/wanga_x_v1) | הפקת Blueprint IR מתוך דרישות | אב-טיפוס מבני בר-הרצה; אינו מאמן משקולות |
| AI231 Meta-Agent Factory | [מפרט](https://github.com/Quadruple-Multilevel-projection-project/WANGA-LAB/blob/main/docs/AI231_META_AGENT_FACTORY_V1.md) | חוזי סוכנים, הרשאות, בדיקה ומחזור חיים | מפרט; אינטגרציות שונות בסטטוסים שונים |
| Qualia / AI231 research | [Qualia](https://github.com/Quadruple-Multilevel-projection-project/Qualia) · [AI231.meta.io](https://github.com/Quadruple-Multilevel-projection-project/AI231.meta.io) | מחקר לוגיקה, ייצוג מופשט, סוכנים ומבנים יחסיים | מחקר והצעות |
| ARK Oversight | [ARK-KERNEL-OVERSIGHT](https://github.com/Quadruple-Multilevel-projection-project/ARK-KERNEL-OVERSIGHT) | בקרה, סקירה אנושית, זכויות, ערעור וראיות | דרישות פיקוח מוצעות |
| תשתית פריסה | [ai-agent-terraform](https://github.com/Quadruple-Multilevel-projection-project/ai-agent-terraform) | אפשרות לתשתית פריסה רב-סביבתית | README מזהיר ש-main מיושן |
| גרף גילוי מאגרים | [Neural Johnson Repository Graph](https://github.com/Quadruple-Multilevel-projection-project/WANGA-LAB/tree/main/neural_johnson_repository_graph) | גילוי מאגרים וקישורי מקור | SEED / READ-ONLY |
| מקורות הרש״ש, האר״י, הרמב"ם, 360 וניצוצות | [Neural Wikipedia](https://github.com/Quadruple-Multilevel-projection-project/WANGA-LAB/tree/main/neural_wikipedia) | דפי מקור, חילוץ והבחנות תחומיות | מאגר מחקר; כל מיפוי דורש מקור ואימות |

## 3. פרופילי המאגרים — אפליקציה, יכולות והצטרפות

### 3.1 WANGA-LAB — מאגר הליבה
[פתיחת המאגר](https://github.com/Quadruple-Multilevel-projection-project/WANGA-LAB)

**מהו:** מאגר המחקר וההנדסה המרכזי לעקיבות ראיות, כריית לוגיקה, שחזור provenance, ניתוח סטייה ואימות. הוא מכיל גם מפרטי Semantic 180, Neural Wikipedia, AoA, RDMS, VTA, WANGA-X ורכיבי לוגיקה ניסיוניים.

**תפקיד באקוסיסטם:** הבית הקנוני למפרטי־על, מקורות, סכמות, יחידות גזירה, Blueprint IR, בדיקות, אינדקסים ומתאמים.

**הצטרפות:** Issue/PR ממוקד עם מקור, נתיב קובץ, חוזה קלט/פלט, בדיקות וסטטוס מימוש. מפרט אינו מוצג כקוד עובד.

### 3.2 Qualia — מחקר בקוגניציה סינתטית ובמבנים לוגיים
[פתיחת המאגר](https://github.com/Quadruple-Multilevel-projection-project/Qualia)

**מהו:** יוזמת מחקר המתארת חוקה לוגית מפורשת, יחידות עיבוד סמלים, שערים לוגיים, ייצוג סמנטי מופשט, הפשטה רקורסיבית ואימות לוגי עצמאי. ה-README מציג שאלת מחקר ותוכנית ניסוי, לא הוכחה למעבד נוירוני שלם.

**התאמה:** מקור אפשרי לשאלות מחקר, הגדרות פורמליות, אילוצים לוגיים, מקרי בדיקה ודוגמאות נגד עבור AoA/RDMS. Qualia אינה מחליפה את AoA ואינה הורה של VTA.

**מה אפשר לתרום:** פורמליזציה של יחידה/שער, benchmark, בדיקות גבול, הוכחת תכונה מוגדרת או adapter לקריאה בלבד.

**דף אינטגרציה מוצע:** [Semantic 180 integration note](https://github.com/Quadruple-Multilevel-projection-project/Qualia/blob/integration/semantic180-architecture-map-v1/docs/semantic180-architecture-integration.md).

### 3.3 AI231.meta.io — רשת סוכנים ומסלולי עבודה
[פתיחת המאגר](https://github.com/Quadruple-Multilevel-projection-project/AI231.meta.io)

**מהו:** אמנת רשת סוכנים מוצעת הכוללת תפקידי מחקר, רציפות הקשר, זיכרון יחסי, provenance, גילוי תבניות, בניית מבנים לוגיים, אימות ואבטחה. יעד 2,000 התפקידים הוא יעד תכנוני; האמנה מציינת אפס סוכנים מגויסים ואפס פעילים מאומתים במצב הפרסום שלה.

**התאמה:** צרכן אפשרי של Blueprints מאושרים וחוזי עבודה מוגבלים; מקור למקרי בדיקה לתזמור, זיכרון, handoff וביקורת.

**מה אפשר לתרום:** חוזי Agent_ID, מעטפות משימה, תיעוד handoff, בדיקות רציפות הקשר, הרשאות ורישום תוצאות.

**דף אינטגרציה מוצע:** [Semantic 180 integration note](https://github.com/Quadruple-Multilevel-projection-project/AI231.meta.io/blob/integration/semantic180-architecture-map-v1/docs/semantic180-architecture-integration.md).

### 3.4 ARK-KERNEL-OVERSIGHT — שכבת בקרה ופיקוח
[פתיחת המאגר](https://github.com/Quadruple-Multilevel-projection-project/ARK-KERNEL-OVERSIGHT)

**מהו:** דרישות פיקוח מוצעות לתיקים וסימולציות: מזהה וגרסה, מלאי מקורות, הבחנה בין תצפית/טענה/הסקה/השערה, provenance, שחזור, בדיקה אנושית, פרטיות, נגישות, זכויות, ערעור ועצירה.

**התאמה:** שכבת oversight לתוצרים בעלי השלכות. ARK אינו מנוע סמנטי, מחולל ארכיטקטורות או תחליף לאישור אנושי.

**מה אפשר לתרום:** Evidence Bundle schema, בדיקות replay, בדיקות מעבר מצבים, מסלולי ערעור ובדיקות שהרשאות או תשלום אינם עוקפים הגנות.

**דף אינטגרציה מוצע:** [Semantic 180 integration note](https://github.com/Quadruple-Multilevel-projection-project/ARK-KERNEL-OVERSIGHT/blob/integration/semantic180-architecture-map-v1/docs/semantic180-architecture-integration.md).

### 3.5 ai-agent-terraform — מימוש תשתיות אפשרי
[פתיחת המאגר](https://github.com/Quadruple-Multilevel-projection-project/ai-agent-terraform)

**מהו:** README מתאר פרויקט Terraform לפריסת תשתיות API לסוכני AI בסביבות ואזורים שונים, עם מבנה מודולרי ובדיקות תחביר אוטומטיות.

**התאמה:** שכבת realization אפשרית לאחר אישור ארכיטקטורה ו-Blueprint. היא אינה קובעת סמנטיקה או מעניקה הרשאות לסוכן.

**מגבלה:** README מצהיר ש-main מיושן. לפני שימוש יש לבחור ענף פעיל ולבדוק providers, state, secrets, IAM, network egress ו-CI.

**מה אפשר לתרום:** מודולי Terraform, סביבות מבודדות, policy-as-code, rollback, observability וראיות deploy.

**דף אינטגרציה מוצע:** [Semantic 180 integration note](https://github.com/Quadruple-Multilevel-projection-project/ai-agent-terraform/blob/integration/semantic180-architecture-map-v1/docs/semantic180-architecture-integration.md).

### 3.6 think-thank-you-of-cyber-Department — דוגמת הרכבת תוכן
[פתיחת המאגר](https://github.com/Quadruple-Multilevel-projection-project/think-thank-you-of-cyber-Department)

README מציג דוגמת Python להרכבת מאמר באמצעות שרשור מקטעים פילוסופיים וטכניים. זהו מקרה הדגמה של content composition בלבד, לא הוכחה לסינתזה לוגית תקפה.

**אפשרות תרומה:** לבנות בדיקות שמבחינות בין צירוף טקסט, שימור מקורות, יחסים מפורשים, סתירות והסקה. לא מומלץ להגדירו כרכיב ליבה לפני audit של הקוד והבדיקות.

### 3.7 tribal-archery/-logicl-neural-order — מקור קשור בבעלות חיצונית
[פתיחת המאגר](https://github.com/tribal-archery/-logicl-neural-order)

דוחות WANGA-LAB מזהים אותו כמקור שנבדק עבור Neural Thinking Machine / orchestration. הוא בבעלות אחרת; שיתוף פעולה, העתקה או מיזוג מחייבים בדיקת בעלות, רישיון והרשאות. אין להציגו כמאגר של הארגון הנוכחי.

### 3.8 -logicl-neural-order בארגון — זהות לא פתורה
[פתיחת המאגר](https://github.com/Quadruple-Multilevel-projection-project/-logicl-neural-order)

ה-README בענף master מכיל רק את הכותרת “Nanomathematics”. אין להניח שזה אותו פרויקט כמו המאגר של tribal-archery. סטטוס: IDENTITY / ANCESTRY UNRESOLVED עד להשוואת עצים, commits, רישיון ובעלות.

### 3.9 מאגרים שלא משויכים בשלב זה
- **MNM:** README מינימלי; אין די ראיות לזהות או לתוכן נפרד.
- **globalSpeed:** הרחבת דפדפן לשליטה במהירות מדיה; אין התאמה ישירה לשרשרת AoA/RDMS/VTA.
- **branches-:** README כולל placeholders וקישורים היפותטיים; אין להשתמש בהם כיעדי מוצר מאומתים.
- **glowing-octo-waddle:** קריאת README החזירה 404; התוכן UNKNOWN.
- **GOOGLE_API_KEY:** שם המאגר אינו מעיד על אפליקציה או ממשק; אין להכניס מפתחות או סודות לאינדקס.

## 4. מיפוי הנושאים למקום הנכון

| נושא | מיקום קנוני | מאגר |
|---|---|---|
| אקסיומת היחס והדימוי וגבולות השיתוף בשם | Cognitive Kernel ומקורות הרמב"ם | WANGA-LAB / Johnson Axiom Wiki |
| גרף המופעים הנגלה במילים | Neural Wikipedia / source boundaries | WANGA-LAB |
| תיאור המנגנון הפנימי וחוכמת המקור | דפי מקור תחומיים, לא גרף חלופי | WANGA-LAB |
| חיבור תיאור המופעים והמנגנון | AoA Cognitive Kernel / typed relation bridge | WANGA-LAB |
| גזירת דרישת הלמידה | RDMS / Learning Requirement Envelope | WANGA-LAB |
| גזירת ארכיטקטורה ייעודית | VTA / Architecture Pattern | WANGA-LAB |
| Johnson Scissors | VTA / cutting operator | WANGA-LAB |
| יצירת תיק החייטים | Tailor Kit Generator + Manifest Schema | WANGA-LAB |
| Blueprint IR ובדיקתו | WANGA-X | WANGA-LAB |
| חוזי סוכנים ומחזור חיים | AI231 Meta-Agent Factory | WANGA-LAB + AI231.meta.io |
| מחקר לוגיקה וייצוג מופשט | Qualia | Qualia |
| oversight, זכויות, ערעור ואישור אנושי | ARK | ARK-KERNEL-OVERSIGHT |
| תשתית פריסה | Terraform candidate | ai-agent-terraform |
| עולמות, עיגולים, ניצוצות, גשם וקשת | דפי מקור/מחקר נפרדים ב-Neural Wikipedia | WANGA-LAB |
| מרחב 360 ונקודות מופשטות | Johnson 360 / Place Field Spec | WANGA-LAB |
| תיאום אפליקציות וממשקים | חוזי אינטגרציה ומתאמים | WANGA-LAB כמרשם; מימוש במאגרי הבעלים |

**זהירות סמנטית:** דימוי, אנלוגיה, יחס מתמטי, יחס סמנטי וקשת בגרף אינם מילים נרדפות. אין להמיר מקור דתי/פילוסופי למודל הנדסי כאילו זהות בין התחומים הוכחה. כל מעבר דורש typed mapping עם מקור, תנאים, מגבלות וסטטוס.

## 5. מסלול אינטגרציה בין מאגרים

1. Discover — רישום המאגר, הבעלים, הענף, הרישיון, קבצי המקור וסטטוס הגישה.
2. Read — קריאת README ומסמכים סמכותיים; לא להסיק יכולת משם המאגר.
3. Classify — CORE / RESEARCH PARTNER / OVERSIGHT / INFRASTRUCTURE / EXAMPLE / UNRESOLVED / UNRELATED.
4. Map — הגדרת אחריות, ממשק אפשרי ותלויות.
5. Contract — schema, API, הרשאות, שגיאות, גרסה ו-provenance.
6. Test — בדיקות חיוביות, שליליות, גבול, UNKNOWN, הרשאות ו-replay.
7. Review — סקירת אדם במאגר הבעלים.
8. Integrate — רק לאחר אישור, adapter ובדיקות; שומרים על עצמאות המאגרים.

### שמות ממשקים מוצעים
- GET /integration/manifest — מאגר, גרסה, בעלים, יכולות וסטטוס.
- POST /blueprints/validate — בדיקת Blueprint ללא הפעלה.
- POST /evidence/bundles — קליטת חבילת ראיות עם provenance.
- GET /artifacts/{id}/lineage — עקיבת גרסאות ומקורות.
- POST /adapters/{name}/dry-run — בדיקת תאימות ללא side effects.

אלה שמות מוצעים בלבד, לא endpoints קיימים. כל API עתידי דורש OpenAPI, authentication, scopes, rate limits, idempotency, error model, audit log ובדיקות.

## 6. מסלולי תרומה

אפשר להציע: חבילת חילוץ מקור; schema או API contract; adapter לקריאה בלבד; כלי מתוך Tailor's Kit; benchmark ומקרי נגד; Evidence Bundle ו-replay; מודול תשתית מבודד; בדיקת אבטחה/הרשאות/פרטיות; או ממשק ניווט ל-Neural Wikipedia.

כל הצעה תכלול repo יעד, בעלים, מקור, בעיה, אחריות, תוצר, ממשק, תלות, רישיון, סיכונים, בדיקות, קריטריון קבלה וסטטוס UNKNOWN.

## 7. קישורי הצטרפות
- [WANGA-LAB Issues](https://github.com/Quadruple-Multilevel-projection-project/WANGA-LAB/issues) · [Pull Requests](https://github.com/Quadruple-Multilevel-projection-project/WANGA-LAB/pulls)
- [Qualia Issues](https://github.com/Quadruple-Multilevel-projection-project/Qualia/issues)
- [AI231.meta.io Issues](https://github.com/Quadruple-Multilevel-projection-project/AI231.meta.io/issues)
- [ARK Issues](https://github.com/Quadruple-Multilevel-projection-project/ARK-KERNEL-OVERSIGHT/issues)
- [ai-agent-terraform Issues](https://github.com/Quadruple-Multilevel-projection-project/ai-agent-terraform/issues)

הגשת Issue אינה מעניקה הרשאות, בעלות, גישה למפתחות, התחייבות לקבלה או תגמול. כל שינוי דורש review של בעלי המאגר.

## 8. הצעות אינטגרציה פתוחות
- [Qualia PR #31](https://github.com/Quadruple-Multilevel-projection-project/Qualia/pull/31) — טיוטה.
- [AI231.meta.io PR #24](https://github.com/Quadruple-Multilevel-projection-project/AI231.meta.io/pull/24) — טיוטה.
- [ARK-KERNEL-OVERSIGHT PR #2](https://github.com/Quadruple-Multilevel-projection-project/ARK-KERNEL-OVERSIGHT/pull/2) — טיוטה.
- [ai-agent-terraform PR #89](https://github.com/Quadruple-Multilevel-projection-project/ai-agent-terraform/pull/89) — טיוטה.
- WANGA-LAB: אינדקס זה נוסף לענף feature/vitruvian-tailors-architecture-v1 ול-PR #223.

## 9. כללי שימור
- לא משנים מקור במאגר אחד כדי לשנות בשקט את משמעותו של מאגר אחר.
- לא מעתיקים קוד ללא בדיקת רישיון, בעלות ותלויות.
- קישור אינו מוכיח שיתוף פעולה או אינטגרציה.
- לא משווים גרפים/מונחים ללא יחסים מטיפוס מוגדר וגבולות.
- UNKNOWN אינו מקודם ל-VERIFIED ללא ראיה.
- אין למזג PR אוטומטית.

## 10. מקורות WANGA-LAB
- [AoA Cognitive Kernel](../johnson_axiom_wiki/ARCHITECTURE_OF_ARCHITECTURES_COGNITIVE_KERNEL_V0_1.md)
- [RDMS](../johnson_axiom_wiki/REQUIREMENT_DERIVED_MODEL_SYNTHESIS_V0_1.md)
- [Neural Wikipedia Index](../johnson_axiom_wiki/NEURAL_WIKIPEDIA_INDEX.md)
- [WANGA-X Blueprint Engine](../docs/WANGA_X_EXECUTABLE_BLUEPRINT_ENGINE_V1.md)
- [AI231 Meta-Agent Factory](../docs/AI231_META_AGENT_FACTORY_V1.md)
- [VTA Hebrew](../neural_wikipedia/architecture/VITRUVIAN_TAILORS_ARCHITECTURE_V1_HE.md)
- [VTA English](../neural_wikipedia/architecture/VITRUVIAN_TAILORS_ARCHITECTURE_V1_EN.md)

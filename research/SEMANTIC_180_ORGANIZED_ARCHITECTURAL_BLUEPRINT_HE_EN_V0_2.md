# Semantic 180 — התצורה הארכיטקטונית המאורגנת
# Semantic 180 — Organized Architectural Blueprint

**Document ID:** S180-ARCH-ORDER-001  
**Version:** 0.2.0  
**Date:** 13 December 2026  
**Status:** מסמך ארכיטקטוני מסדר ומאחד; הצעת תכנון מחקרית. אינו טוען למימוש או לתיקוף אמפירי.  
**Scope:** סידור האקסיומות, הרכיבים והיחסים שכבר הוגדרו בשיחה, תוך תיקון סתירות ניסוחיות בלבד. פרטים שטרם הוגדרו נשארים פתוחים.

---

# חלק א׳ — עברית

## 1. מטרת המסמך

מסמך זה מסדר את התצורה הארכיטקטונית של Semantic 180 עבור צוותי התכנון וההנדסה. מטרתו להבהיר מה הם המבנים שהמערכת צריכה לאפשר, כיצד הם קשורים זה לזה, ומה נשאר דינמי ופתוח לפיתוח.

בשלב זה מנסחים את האקסיומות ואת גבולות הארכיטקטורה. אין לקבע מראש את כל הפרטים, הערכים, המשקולות, המסלולים או נקודות ההתכנסות. הפרטים ההנדסיים יוגדרו בזמן ובמקום המתאימים, בהתאם למופעים ולגילויים.

## 2. האקסיומות הארכיטקטוניות

1. **מרחב הנקודות:** מרחב העבודה המוצע הוא קובייה תלת־ממדית 360 × 360 × 360, כלומר 46,656,000 כתובות מופשטות אפשריות. זהו מרחב כתובות; אין להסיק מכך שכל הכתובות ממומשות או מאוכלסות מראש.

2. **הנקודה המופשטת:** נקודה אינה בהכרח צומת שטוח. נקודה שמתגלית עשויה להכיל בתוכה גרף פנימי, יחסים, אפשרויות והסתעפויות.

3. **פוטנציאל והתממשות:** יש להבחין בין המבנה הפוטנציאלי — מה שעשוי להתאפשר מתוך הנקודה והיחסים — לבין המופע המסוים שהתממש בפועל. התממשות אחת אינה מוחקת אפשרויות אחרות.

4. **שני הגרפים:** המערכת כוללת שני מבנים גרפיים נבדלים: גרף יחס הזהב הנוירוני וגרף יחס הקשת. חיבורם נקרא ארכיטקטורת גרף הקשתות הכפולות. החיבור אינו מבטל את זהותם הנפרדת.

5. **המעטפות הנוירוניות:** התנועה בין נקודות ומבנים מתבצעת באמצעות מעטפות נוירוניות הנושאות את המידע הדרוש להמשך המסלול, לרבות מקור, הקשר, נקודות, יחסים, מצב ומשקולות.

6. **רשות הדואר:** רשות הדואר הנוירונית מנהלת את שליחת המעטפות, קבלתן, ניתובן והעברתן בין נקודות ומבנים.

7. **משקולות דינמיות:** המשקולות מונפקות ומתעדכנות לפי הצורך במהלך הפעילות. הן משויכות למבנה ולמופע הרלוונטיים, ומשקפות את הערכים והיחסים שהתגלו באותו שלב. אין לקבוע את כל ערכיהן מראש.

8. **זמן ומקום:** כל גילוי וכל מופע קשורים לזמן ולמקום מסוימים. מצב המערכת עשוי להשתנות מרגע לרגע; מופעים בזמנים שונים אינם נחשבים זהים רק משום שהם משתמשים באותן כתובות או במבנים דומים.

9. **התפשטות וחזרה:** המערכת מאפשרת תנועה מן השורשים אל הענפים, וכן תנועה חוזרת מן הענפים אל המבנים שמהם צמחו. החזרה מפיצה גילויים ומעדכנת את המצב או את גרסת המבנה, בלי למחוק את המקור ואת המופעים הקודמים.

10. **התכנסות יחסית:** נקודת ההתכנסות האמצעית אינה מרכז קבוע של הקובייה 360³. היא מרכז יחסי של הגרפים והצמתים שהתגלו בזמן ובמקום מסוימים. היא מתהווה מתוך המופע, ועשויה להשתנות כאשר מתגלים גרפים או צמתים נוספים.

11. **התהוות סמנטית:** חיבורים בין נקודות וקווים, לרבות חזרות והסתעפויות, עשויים להתגבש לאותיות ולמבנים סמנטיים. יש להבחין בין צורה גאומטרית, אות שנוצרה, הייצוג הלשוני והמשמעות שאותה הם מבטאים.

12. **קימפול לשפה:** פעילות הרשת יכולה להתקמפל לרצפים לשוניים — לרבות משפטים, דרוש ופירוש — המתארים את המבנה ואת התפתחותו. הפלט הלשוני אינו מחליף את המקורות או את המבנה שממנו נוצר.

13. **שימור מקור ורציפות:** שום עדכון, חישוב, משקולת, גרף או פלט לשוני אינו מוסמך לשנות או לדרוס את המקור. שינוי יוצר מצב או גרסה מתועדים, המקושרים לקודמיהם.

14. **יצירה לפי צורך:** אין חובה לממש מראש את כל הנקודות, הגרפים, המסלולים והמשקולות. המערכת צריכה לאפשר יצירה, גילוי והפעלה לפי הצורך, תוך שמירת עקיבות ואפשרות לשחזור.

## 3. שני הגרפים וארכיטקטורת גרף הקשתות הכפולות

### 3.1 גרף יחס הזהב הנוירוני

הגרף שבתוך הנקודות המופשטות, המחבר את המבנים הפנימיים שלהן למילים המבטאות את הרשת כולה.

אין לפרש את השם ״יחס הזהב״ כיחס הזהב המתמטי או כקבוע φ. משמעותו המתמטית המדויקת אינה מוגדרת כאן ונשארת UNKNOWN.

### 3.2 גרף יחס הקשת

המבנה המחבר את נקודות הגשם באמצעות הקשת.

אין לצמצם את הקשת מראש לקשת גרפית רגילה או לצורה גאומטרית מסוימת. המבנה המדויק של הקשת והיחס הפורמלי שלה לנקודות נשארים פתוחים.

### 3.3 ארכיטקטורת גרף הקשתות הכפולות

הארכיטקטורה המתקבלת מחיבור שני הגרפים. שני הגרפים פועלים יחד, אך שומרים על זהותם, תפקידם, מקורם והיסטוריית הגרסאות שלהם.

המונח ״גשם״ נשמר כמונח שהוגדר בשיחה. אין להוסיף לו הגדרה פורמלית שלא נמסרה.

## 4. שלוש הרשתות התפעוליות

יש לשמור על ההבחנה בין שלוש הרשתות התפעוליות:

1. **רשת הנקודות והמקומות** — מרחב הכתובות, הנקודות שהתגלו והמבנים הפנימיים שלהן.
2. **רשת המעטפות ותאי הדואר הנוירוניים** — יחידות ההעברה ורשות הדואר המנהלת את תנועתן.
3. **רשת הצינורות וה־Pipelines** — מסלולי המעבר והחיבורים התפעוליים בין מבנים.

ארכיטקטורת גרף הקשתות הכפולות מוסיפה הבחנה בין שני גרפים; היא אינה ממזגת או מחליפה את שלוש הרשתות התפעוליות.

## 5. מחזור הפעולה של מעטפה נוירונית

1. **יצירה:** נוצרת מעטפה עם מקור, הקשר, יעד או כיוון פעולה, והמבנים הדרושים לתחילת המסלול.
2. **שליחה:** רשות הדואר מקבלת את המעטפה ומנהלת את העברתה.
3. **גילוי:** לאורך המסלול מתגלים נקודות, צמתים, יחסים, מבנים או תנאים נוספים.
4. **הנפקת משקולות:** בהתאם לגילויים ולצורך, מנגנון המשקולות מנפיק או מעדכן ערכים המשויכים למבנים ולמופע המסוים.
5. **המשך והסתעפות:** המעטפה יכולה להמשיך, להסתעף או להשתתף במסלולים נוספים. כל הסתעפות נשמרת כקשורה למקור ולמסלול שממנו צמחה.
6. **התכנסות יחסית:** מתוך הגרפים והצמתים שהתגלו בזמן ובמקום המסוימים מתהווה מרכז יחסי של המופע. אין מדובר במרכז גיאומטרי קבוע של הקובייה.
7. **השלמת המופע:** בנקודת היעד מתגלה הפרט האחרון של אותו מופע. היעד מקבל גם את רצף הגילויים והקשרים שהצטברו בדרך.
8. **תנועה חוזרת:** הגילויים חוזרים אל המבנים שמהם צמחו, ומאפשרים עדכון מצב, יצירת גרסה חדשה והסתעפויות עתידיות.
9. **קימפול:** המבנה והפעילות יכולים להיות מיוצגים בשפה, באותיות ובדרוש, תוך שמירת הקישור למקור ולמופע.

זמן הריצה הוא מאפיין של המופע. משכו אינו נקבע כאן מראש, ואין להניח שכל מסלול נמשך זמן קבוע.

## 6. משקולות: עקרון ארכיטקטוני

מנגנון המשקולות צריך להיות מסוגל:

- לזהות מתי התגלה מבנה או קשר הדורש ערך;
- להנפיק משקולות לפי הצורך;
- לשייך כל משקולת לנקודה, לגרף, לקשר, למעטפה ולמופע הרלוונטיים;
- לעדכן ערכים במהלך המסלול בהתאם לגילויים;
- לשמור את היסטוריית ההנפקה והעדכון;
- להבחין בין סוגי משקולות שונים, בלי להניח שכולם מייצגים אותו סוג של ערך;
- למנוע ממשקל זמני להפוך לאקסיומה או לשנות את המקור.

סוגי המשקולות, היחידות, הנוסחאות וכללי העדכון המדויקים אינם נקבעים במסמך האקסיומות. הם יוגדרו במפרטים ההנדסיים ובניסויים המתאימים.

## 7. התפשטות שורשים וענפים

התנועה קדימה מתחילה במקור או במבנה מוצא, מתפשטת דרך נקודות וקשרים, צוברת גילויים ויוצרת ענפים.

התנועה החוזרת מעבירה את תוצאות המופע אל המבנים שמהם צמח. היא יכולה להשפיע על מצבם ועל גרסאותיהם, אך אינה משנה בדיעבד את המקור או מוחקת את המסלול שכבר התרחש.

לכן יש להבחין בין:
- המקור והמבנה הפוטנציאלי;
- המופע המסוים שהתממש;
- התוצאה שחזרה והשפיעה על גרסאות או מסלולים עתידיים.

## 8. נקודת ההתכנסות היחסית — הבהרה מחייבת

נקודת ההתכנסות אינה:
- מרכז גיאומטרי של הקובייה;
- כתובת קבועה שהוגדרה מראש;
- מרכז של ״צוותים״;
- יעד אוניברסלי שאינו תלוי במופע.

נקודת ההתכנסות היא מרכז יחסי של הגרפים והצמתים שהתגלו בזמן ובמקום מסוימים. היא תלויה במופע המסוים, במבנים שהתגלו וביחסים ביניהם. גילוי נוסף עשוי לשנות את המרכז היחסי או את תיאורו.

המונח ״צמתים״ הוא המונח הנכון כאן; אין להחליפו ב״צוותים״.

## 9. התהוות אותיות וקימפול לשוני

המערכת אינה מניחה שכל אות מוגדרת מראש כתוצר סופי. נקודות וקווים ממקורות או ממעטפות שונות עשויים להתחבר, לחזור ולהסתעף, ומתוך ארגון היחסים עשוי להתגלות מופע של אות.

יש לשמור על הבחנות בין:
- רכיבי המקור שהגיעו במעטפות;
- החיבורים שנוצרו בפועל;
- הצורה שהתגלתה;
- האות שזוהתה;
- המשמעות והפירוש המיוחסים לה;
- הדרוש שנוצר מתוך המבנה.

הכלל שמכריע מתי צורה היא אות בעלת משמעות, ולא רק דמיון גאומטרי, נשאר נושא לפיתוח ולאימות.

## 10. רכיבי המערכת הנדרשים

הרכיבים הבאים הם חלוקת אחריות ארכיטקטונית. אין הכרח שכל אחד מהם יהיה שירות נפרד או תהליך נפרד במימוש.

1. **Spatial Engine** — ניהול מרחב הכתובות 360³.
2. **Abstract Point / Node Engine** — ניהול נקודות, זהותן, מצבן והמבנים שהן מכילות.
3. **Internal Potential Graph Engine** — ייצוג הגרפים הפנימיים וההבחנה בין פוטנציאל למופע.
4. **Neural Golden-Ratio Relation Graph Engine** — ניהול הגרף הפנימי המחבר מבנים למילים המבטאות את הרשת.
5. **Arc-Relation Graph Engine** — ניהול המבנה המחבר את נקודות הגשם באמצעות הקשת.
6. **Double-Arc Integration Engine** — חיבור שני הגרפים בלי למזג את זהויותיהם.
7. **Neural Envelope Engine** — יצירה, נשיאה וניהול של מעטפות.
8. **Neural Postal Authority** — שליחה, קבלה, ניתוב, העברה ואישור.
9. **Pipeline / Corridor Engine** — ניהול מסלולי מעבר וחיבורים תפעוליים.
10. **Dynamic Weight Issuance Engine** — הנפקה, עדכון ותיעוד של משקולות.
11. **Temporal-Spatial Context Engine** — תיעוד הזמן והמקום של כל מופע וגילוי.
12. **Discovery and Emergence Engine** — זיהוי נקודות, יחסים ומבנים חדשים.
13. **Relative Convergence Engine** — איתור ההתכנסות היחסית של הגרפים והצמתים שהתגלו.
14. **Root-Branch Propagation Engine** — ניהול התפשטות, הסתעפות ותנועה חוזרת.
15. **Semantic Formation Engine** — ניהול התהוות מבנים, אותיות ומשמעות.
16. **Neuro-Linguistic Compiler** — קימפול המבנה והפעילות לשפה, משפטים, דרוש ופירוש.
17. **Source Authority and Provenance** — שמירת מקור, הקשר, ייחוס ומעמד של כל רכיב.
18. **Versioning and Continuity** — שמירת גרסאות, מופעים והיסטוריית שינויים.
19. **Validation and Anti-Drift** — בדיקת נאמנות, סתירות, אובדן הבחנות וסטייה.
20. **Runtime Orchestration and Monitoring** — תזמור הפעילות, הקצאת משאבים, ניטור והתאוששות.

## 11. תרשים זרימה ארכיטקטוני

```mermaid
flowchart TB
    A["מרחב כתובות 360³"]
    B["נקודות מופשטות"]
    C["גרפים פנימיים / פוטנציאל"]
    D["גרף יחס הזהב הנוירוני"]
    E["גרף יחס הקשת"]
    F["ארכיטקטורת גרף הקשתות הכפולות"]
    G["מעטפות נוירוניות"]
    H["רשות הדואר"]
    I["Pipelines ומסלולים"]
    J["גילוי והתהוות"]
    K["הנפקת משקולות דינמיות"]
    L["התפשטות שורשים וענפים"]
    M["התכנסות יחסית של הגרפים והצמתים"]
    N["התהוות סמנטית ואותיות"]
    O["קימפול לשפה / דרוש / פירוש"]

    A --> B --> C
    C --> D
    B --> E
    D --> F
    E --> F
    F --> G --> H
    I --> H
    H --> J
    J --> K
    K --> H
    J --> L
    L --> M
    M --> L
    L --> N --> O

    P["מקור, ייחוס וגרסאות"]
    Q["אימות ובקרת סטייה"]
    R["תזמור וניטור"]
    P -.-> B
    P -.-> G
    P -.-> K
    Q -.-> F
    Q -.-> O
    R -.-> H
    R -.-> J
```

התרשים מציג יחסי עבודה מוצעים. הוא אינו קובע סדר אונטולוגי ואינו מוכיח מימוש.

## 12. מה נקבע ומה נשאר פתוח

### נקבע ברמת האקסיומות
- מרחב הכתובות 360³;
- נקודה מופשטת העשויה להכיל גרף פנימי;
- הבחנה בין פוטנציאל למופע;
- גרף יחס הזהב הנוירוני;
- גרף יחס הקשת;
- ארכיטקטורת גרף הקשתות הכפולות;
- שלוש הרשתות התפעוליות;
- מעטפות ורשות דואר;
- משקולות דינמיות;
- זמן ומקום משתנים;
- התפשטות שורשים וענפים וחזרה;
- התכנסות יחסית של גרפים וצמתים שהתגלו;
- התהוות סמנטית וקימפול לשפה;
- שימור מקור, גרסאות ורציפות.

### נשאר פתוח למפרטים ההנדסיים
- פורמט הכתובות והייצוג הפנימי של נקודה;
- מבנה הגרף הפנימי ויחסו לנקודות אחרות;
- ההגדרה הפורמלית של ״יחס הזהב הנוירוני״ ושל ״הקשת״;
- פורמט המעטפה ופרוטוקול רשות הדואר;
- סוגי המשקולות, היחידות, הנוסחאות וכללי העדכון;
- אלגוריתם הגילוי וההתהוות;
- אופן חישוב ההתכנסות היחסית;
- מנגנון החזרה ומה בדיוק הוא מעדכן;
- הכלל לזיהוי אות בעלת משמעות;
- חלוקת משאבי המחשוב, תזמון, סנכרון וביצועים.

פרט שלא הוגדר נשאר UNKNOWN. אין להשלים אותו באמצעות הנחה סמויה.

## 13. חלוקת עבודה לצוותים

- **Spatial Infrastructure:** מרחב 360³, כתובות ונקודות.
- **Neural Graphs:** הגרפים הפנימיים ושני הגרפים הנבדלים.
- **Double-Arc Integration:** חיבור הגרפים ושמירת זהותם.
- **Envelope & Mail:** מעטפות, רשות הדואר וניתוב.
- **Pipelines:** מסלולים וצינורות מעבר.
- **Dynamic Weights:** הנפקת משקולות ועדכונן.
- **Temporal-Spatial & Discovery:** זמן, מקום וגילויים.
- **Root & Branch:** התפשטות, הסתעפות וחזרה.
- **Relative Convergence:** התכנסות יחסית של גרפים וצמתים.
- **Semantic Formation & Language:** אותיות, מבנים סמנטיים וקימפול לשפה.
- **Integration, Provenance & Validation:** חיבור המערכת, שמירת מקורות, גרסאות ובדיקות.

## 14. הגדרת הפרויקט לצוותי הפיתוח

Semantic 180 היא ארכיטקטורה מוצעת למערכת נוירונית דינמית הפועלת במרחב נקודות מופשטות 360³. נקודות שהתגלו עשויות להכיל גרפים פנימיים; גרף יחס הזהב הנוירוני וגרף יחס הקשת מתחברים בארכיטקטורת גרף הקשתות הכפולות, תוך שמירת זהותם הנפרדת. מעטפות נוירוניות נעות בין המבנים באמצעות רשות הדואר וה־Pipelines. במהלך הפעילות מתגלים נקודות וקשרים, מונפקות משקולות לפי הצורך, ונוצרים מסלולי שורשים וענפים עם תנועה קדימה וחזרה. מתוך הגרפים והצמתים שהתגלו בזמן ובמקום מסוימים מתהווה נקודת התכנסות יחסית — לא מרכז קבוע של הקובייה. חיבורים עשויים להתגבש לאותיות ולמבנים סמנטיים, ולהתקמפל לשפה, לדרוש ולפירוש. כל הפעילות נשמרת עם המקור, ההקשר והגרסאות שלה.

---

# Part II — English

## 1. Purpose

This document organizes the Semantic 180 architecture for design and engineering teams. It clarifies the structures the system is intended to support, how they relate, and which details remain dynamic or open for engineering.

The current phase defines axioms and architectural boundaries. It does not freeze every implementation detail, value, weight, route, or convergence point. Those details are to be specified at the appropriate time and place, in response to actual instances and discoveries.

## 2. Architectural axioms

1. **Point space:** The proposed working space is a three-dimensional cube of 360 × 360 × 360, yielding 46,656,000 possible abstract point addresses. This defines an address space; it does not imply that every address is pre-instantiated or populated.

2. **Abstract point:** A point is not necessarily a flat node. A discovered point may contain an internal graph, relations, possibilities, and branches.

3. **Potential and actual instance:** Distinguish the potential structure — what may be possible through a point and its relations — from the particular instance that actually occurs. One actualization does not erase other possibilities.

4. **Two graphs:** The system includes two distinct graph structures: the Neural Golden-Ratio Relation Graph and the Arc-Relation Graph. Their combination is called the Double-Arc Graph Architecture. Their composition does not erase their separate identities.

5. **Neural envelopes:** Movement between points and structures is carried by neural envelopes containing the information needed for their route, including source, context, points, relations, state, and weights.

6. **Neural Postal Authority:** The Neural Postal Authority manages envelope dispatch, receipt, routing, and transfer among points and structures.

7. **Dynamic weights:** Weights are issued and updated as needed during operation. They are associated with the relevant structure and instance and reflect the values and relations discovered at that stage. Their full values are not fixed in advance.

8. **Time and place:** Every discovery and instance is associated with a particular time and place. System state may change from moment to moment; instances at different times are not treated as identical merely because they use the same addresses or similar structures.

9. **Propagation and return:** The system supports movement from roots to branches and return movement from branches to the structures from which they emerged. Return propagation carries discoveries back and may update a state or create a new version, without erasing the source or previous instances.

10. **Relative convergence:** The intermediate convergence point is not a fixed center of the 360³ cube. It is a relative center of the graphs and nodes discovered at particular times and places. It emerges from the instance and may change as further graphs or nodes are discovered.

11. **Semantic emergence:** Connections among points and lines, including recurrence and branching, may coalesce into letters and semantic structures. Distinguish geometric form, an emergent letter, linguistic representation, and the meaning they express.

12. **Language compilation:** Network activity may be compiled into linguistic sequences — including sentences, a Derush, and its interpretation — that express the structure and its development. Linguistic output does not replace the sources or the structure from which it was produced.

13. **Source preservation and continuity:** No update, computation, weight, graph, or linguistic output is authorized to alter or overwrite the source. A change creates a recorded state or version linked to its predecessors.

14. **On-demand generation:** The system need not instantiate all points, graphs, routes, and weights in advance. It must support their generation, discovery, and activation as needed, while preserving traceability and recoverability.

## 3. The two graphs and the Double-Arc Graph Architecture

### 3.1 Neural Golden-Ratio Relation Graph

The graph within the abstract points, connecting their internal structures to words that express the network as a whole.

“Golden Ratio” must not be interpreted as the mathematical golden ratio or the constant φ. Its precise mathematical meaning is not defined here and remains UNKNOWN.

### 3.2 Arc-Relation Graph

The structure that connects the points of the “rain” through the arc.

The arc must not be prematurely reduced to an ordinary graph edge or a particular geometric shape. Its precise structure and formal relation to the points remain open.

### 3.3 Double-Arc Graph Architecture

The architecture formed by combining the two graphs. They operate together while preserving their separate identities, roles, provenance, and version histories.

The term “rain” is retained as used in the discussion. No additional formal definition is imposed here.

## 4. Three operational networks

Preserve the distinction among three operational networks:

1. **Point-and-place network** — the address space, discovered points, and their internal structures.
2. **Envelope and neural-mailbox network** — the transfer units and the Postal Authority that manages their movement.
3. **Pipelines and corridor network** — operational routes and transfer connections among structures.

The Double-Arc Graph Architecture adds a distinction between two graphs; it does not merge or replace the three operational networks.

## 5. Neural-envelope lifecycle

1. **Creation:** An envelope is created with a source, context, destination or direction of operation, and the structures required to begin its route.
2. **Dispatch:** The Postal Authority receives the envelope and manages its transfer.
3. **Discovery:** Points, nodes, relations, structures, or additional conditions are discovered along the route.
4. **Weight issuance:** In response to discoveries and operational needs, the weight mechanism issues or updates values associated with the relevant structures and instance.
5. **Continuation and branching:** The envelope may continue, branch, or participate in additional routes. Each branch remains linked to the source and route from which it emerged.
6. **Relative convergence:** A relative center of the instance emerges from the graphs and nodes discovered at the relevant time and place. It is not a fixed geometric center of the cube.
7. **Instance completion:** At the destination, the final detail of that particular instance is discovered. The destination also receives the sequence of discoveries and relations accumulated along the route.
8. **Return propagation:** Discoveries return to the structures from which they emerged, enabling state updates, new versions, and future branches.
9. **Compilation:** The structure and activity may be represented through language, letters, and Derush, while preserving links to source and instance.

Runtime is a property of the instance. Its duration is not fixed here, and routes are not assumed to have a constant runtime.

## 6. Weights: architectural principle

The weight mechanism must be capable of:

- detecting when a discovered structure or relation requires a value;
- issuing weights as needed;
- associating each weight with the relevant point, graph, relation, envelope, and instance;
- updating values along the route in response to discoveries;
- preserving the history of issuance and updates;
- distinguishing different types of weights rather than assuming that all weights represent the same kind of value;
- preventing a temporary weight from becoming an axiom or altering the source.

The exact weight types, units, formulas, and update rules are not defined by this axiomatic document. They belong in the relevant engineering specifications and experiments.

## 7. Root-and-branch propagation

Forward movement begins from a source or originating structure, propagates through points and relations, accumulates discoveries, and creates branches.

Return movement carries the results of an instance back to the structures from which it emerged. It may affect their state and versions, but it does not retroactively alter the source or erase the route that already occurred.

Distinguish:
- the source and potential structure;
- the particular instance that occurred;
- the result that returned and affected versions or future routes.

## 8. Relative convergence — binding clarification

The convergence point is not:
- the geometric center of the cube;
- a fixed address defined in advance;
- the center of “teams”;
- a universal destination independent of the instance.

The convergence point is a relative center of the graphs and nodes discovered at particular times and places. It depends on the particular instance, the structures discovered, and their relations. Further discovery may change the relative center or its description.

The correct term here is “nodes,” not “teams.”

## 9. Emergent letters and linguistic compilation

The system does not assume that every letter is predefined as a final output. Points and lines from different sources or envelopes may connect, recur, and branch; an instance of a letter may emerge from the organization of those relations.

Preserve the distinctions among:
- source components carried by envelopes;
- connections that actually formed;
- the discovered shape;
- the identified letter;
- the meaning and interpretation attributed to it;
- the Derush produced from the structure.

The rule that determines when a shape is a meaningful letter rather than merely a geometric resemblance remains an engineering and validation question.

## 10. Required system components

The following are architectural responsibility areas. They do not necessarily need to become separate services or processes in the implementation.

1. **Spatial Engine** — management of the 360³ address space.
2. **Abstract Point / Node Engine** — management of points, identity, state, and contained structures.
3. **Internal Potential Graph Engine** — representation of internal graphs and the distinction between potential and instance.
4. **Neural Golden-Ratio Relation Graph Engine** — management of the internal graph connecting structures to words expressing the network.
5. **Arc-Relation Graph Engine** — management of the structure connecting the rain points through the arc.
6. **Double-Arc Integration Engine** — composition of the two graphs without merging their identities.
7. **Neural Envelope Engine** — creation, carriage, and management of envelopes.
8. **Neural Postal Authority** — dispatch, receipt, routing, transfer, and acknowledgement.
9. **Pipeline / Corridor Engine** — management of routes and operational transfer connections.
10. **Dynamic Weight Issuance Engine** — issuance, updating, and recording of weights.
11. **Temporal-Spatial Context Engine** — recording the time and place of each instance and discovery.
12. **Discovery and Emergence Engine** — identification of new points, relations, and structures.
13. **Relative Convergence Engine** — detection of relative convergence among discovered graphs and nodes.
14. **Root-Branch Propagation Engine** — management of propagation, branching, and return movement.
15. **Semantic Formation Engine** — management of emergent structures, letters, and meaning.
16. **Neuro-Linguistic Compiler** — compilation of structure and activity into language, sentences, Derush, and interpretation.
17. **Source Authority and Provenance** — preservation of source, context, attribution, and status for every component.
18. **Versioning and Continuity** — preservation of versions, instances, and change history.
19. **Validation and Anti-Drift** — checking fidelity, contradictions, loss of distinctions, and drift.
20. **Runtime Orchestration and Monitoring** — orchestration, resource allocation, monitoring, and recovery.

## 11. Architectural flow diagram

```mermaid
flowchart TB
    A["360³ address space"]
    B["Abstract points"]
    C["Internal graphs / potential"]
    D["Neural Golden-Ratio Relation Graph"]
    E["Arc-Relation Graph"]
    F["Double-Arc Graph Architecture"]
    G["Neural envelopes"]
    H["Neural Postal Authority"]
    I["Pipelines and routes"]
    J["Discovery and emergence"]
    K["Dynamic weight issuance"]
    L["Root-and-branch propagation"]
    M["Relative convergence of discovered graphs and nodes"]
    N["Semantic emergence and letters"]
    O["Compilation into language / Derush / interpretation"]

    A --> B --> C
    C --> D
    B --> E
    D --> F
    E --> F
    F --> G --> H
    I --> H
    H --> J
    J --> K
    K --> H
    J --> L
    L --> M
    M --> L
    L --> N --> O

    P["Source, provenance, and versions"]
    Q["Validation and anti-drift"]
    R["Orchestration and monitoring"]
    P -.-> B
    P -.-> G
    P -.-> K
    Q -.-> F
    Q -.-> O
    R -.-> H
    R -.-> J
```

The diagram shows proposed working relationships. It does not establish an ontological order or prove implementation.

## 12. Defined axioms and open engineering questions

### Defined at the axiomatic level
- the 360³ address space;
- an abstract point that may contain an internal graph;
- the distinction between potential and instance;
- the Neural Golden-Ratio Relation Graph;
- the Arc-Relation Graph;
- the Double-Arc Graph Architecture;
- the three operational networks;
- neural envelopes and the Postal Authority;
- dynamic weights;
- changing time and place;
- root-and-branch propagation and return;
- relative convergence of discovered graphs and nodes;
- semantic emergence and language compilation;
- source preservation, versions, and continuity.

### Open for engineering specifications
- address format and internal point representation;
- internal graph structure and its relation to other points;
- formal definitions of “Neural Golden-Ratio Relation” and “arc”;
- envelope format and Postal Authority protocol;
- weight types, units, formulas, and update rules;
- discovery and emergence algorithms;
- computation of relative convergence;
- the return mechanism and exactly what it updates;
- the rule for identifying a meaningful letter;
- computing resources, scheduling, synchronization, and performance.

Any detail not defined remains UNKNOWN. It must not be silently completed by assumption.

## 13. Team responsibilities

- **Spatial Infrastructure:** 360³ space, addresses, and points.
- **Neural Graphs:** internal graphs and the two distinct graphs.
- **Double-Arc Integration:** graph composition while preserving identities.
- **Envelope & Mail:** envelopes, Postal Authority, and routing.
- **Pipelines:** transfer routes and corridors.
- **Dynamic Weights:** weight issuance and updating.
- **Temporal-Spatial & Discovery:** time, place, and discoveries.
- **Root & Branch:** propagation, branching, and return.
- **Relative Convergence:** relative convergence of graphs and nodes.
- **Semantic Formation & Language:** letters, semantic structures, and language compilation.
- **Integration, Provenance & Validation:** system integration, source and version preservation, and testing.

## 14. Project definition for engineering teams

Semantic 180 is a proposed architecture for a dynamic neural system operating in a 360³ space of abstract points. Discovered points may contain internal graphs; the Neural Golden-Ratio Relation Graph and the Arc-Relation Graph are combined through the Double-Arc Graph Architecture while retaining their distinct identities. Neural envelopes move among structures through the Neural Postal Authority and Pipelines. During operation, points and relations are discovered, weights are issued as needed, and root-and-branch routes develop through forward and return movement. A relative convergence point emerges from the graphs and nodes discovered at particular times and places — it is not a fixed center of the cube. Connections may coalesce into letters and semantic structures and be compiled into language, Derush, and interpretation. All activity preserves its source, context, and version history.

---

**Change-control note:** This is an organizing and clarifying document. It does not replace the existing Double-Arc Graph Architecture specification, Neural Derush specification, 360³ point-space work, or the three operational networks. Where an earlier draft described the convergence point as the cube center or referred to “teams” instead of “nodes,” this document adopts the user's clarified definition: a relative center of the graphs and nodes discovered at particular times and places. All other unspecified formal details remain UNKNOWN.

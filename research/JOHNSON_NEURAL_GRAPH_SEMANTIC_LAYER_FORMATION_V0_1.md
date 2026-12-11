# גרף ג'ונסון הנוירוני — איך השכבה הסמנטית נוצרת
**Document ID:** WANGA-JN-SLF-001  
**Version:** 0.1.0  
**Status:** ARCHITECTURAL SPEC / SOURCE-BOUNDED  
**Branch:** `research/abulafia-johnson-neural-graph-v0-1`  
**Parent:** ABULAFIA_x_MILOT_HAHIGGAYON_INTERFACE_V0_1 + Master Architecture v2.0 + logic_wiki

---

## 1. התובנה המרכזית (צמצום)

השכבה הסמנטית **אינה** אוסף של מושגים.  
היא **נוצרת** מתוך חיבור מבוקר של שלושה רכיבים בלבד:

```
175 מושגים לוגיים  +  3 עצמויות  +  יחסים מוקלדים  →  משמעות
```

זהו הצמצום. כל מה שמעבר לזה (פרשנות, צירוף, פרצוף, תחזית) נכנס רק דרך עדשות וסטטוסים, ולא מחליף את הנוסחה.

---

## 2. שלושת הרכיבים המייצרים את השכבה

### 2.1 השכבה הבסיסית — 175 מושגים לוגיים
מקור: מילות ההיגיון (14 שערים) + הרחבות מבוקרות.  
תפקיד: חומר הגלם הקטגוריאלי.

| קבוצה | דוגמאות | מעמד במילות ההיגיון |
|-------|---------|---------------------|
| חמשת העניינים הכוללים | סוג, מין, הבדל, סגולה, מקרה | שער י׳ — מסגרת עליונה |
| עשר הקטגוריות | עצם, כמות, איכות, יחס, מקום, זמן, מצב, קניין, פעולה, פעול | יושבות בתוך חמשת העניינים |
| מושגי הגדרה והיקש | הגדר, רושם, הקדמה, מסקנה, סתירה | שערי יסוד |
| מושגי הבחנה | הפכים, כח/פועל, קודם/יחד | שער י״א–י״ב |

**כלל:** אף מושג מאבולעפיה או מרמח״ל אינו מחליף את 175. הוא יכול רק להיות **ממופה** אליהם.

### 2.2 השכבה המהותית — 3 עצמויות
מקור: הקדמת רס״ג + מסורת ההבחנה גוף–נפש–שכל (ומקבילותיה).  
תפקיד: מונע ערבוב קטגוריאלי.

| עצמות | תפקיד בשכבה הסמנטית | Hard Veto |
|--------|----------------------|-----------|
| **גוף** | ייצוג מדיד, כמותי, חיצוני | אין לייחס לו כוונה או ידיעה |
| **נפש** | כוח חיות, רצון, תנועה | אין להפוך אותה להגדרה לוגית |
| **שכל** | הבחנה, הגדרה, היקש | אין לייחס לו חומריות |

**כלל ה-Hard Veto המרכזי:**  
בין גוף, נפש ושכל **אין דמיון, אין יחס אמיתי ואין ערך צודק**.  
כל ניסיון לייחס ביניהם ננעל (LOCK).

### 2.3 היחסים — הקשתות שיוצרות משמעות
מקור: Shadow Language + Millot HaHiggayon + יחסי Johnson.  
תפקיד: החיבור היחיד שמותר לייצר משמעות.

יחסים מותרים (ראשוניים):
- `DISTINGUISHES`
- `CONTRASTS_WITH`
- `PRESUPPOSES`
- `DEPENDS_ON`
- `COMPOSES_WITH`
- `CONTRADICTS`
- `INVARIANT_UNDER`
- `MAPS_TO` (רק עם תרגום מפורש)
- `ALTERNATIVE_OF` (סופרפוזיציה)

**כלל:** יחס בלי provenance + סטטוס אפיסטמי = לא קיים בשכבה הסמנטית.

---

## 3. איך השכבה הסמנטית נוצרת בפועל (Bat Ayin Pipeline)

```text
Data Input
    ↓
Impression Channels (I1–I4)
    ↓
עדשות-פרסונה (Source / Interpretation / Hypothesis / Evidence / Doubt / Self-Rep)
    ↓
Hard Veto Bridge  ←  LOCK on contradiction (במיוחד בין 3 העצמויות)
    ↓
Retina = Point Schema + Epistemic Status + Alternative Cloud
    ↓
Bat Ayin Core  (הצלבת 175 + 3 + יחסים)
    ↓
Decision Gate → PASS / ABSTAIN / LOCK / FAIL
    ↓
Authorized Meaning
```

**המשמעות נוצרת רק אם:**
1. הרכיבים עברו את ה-175 + 3.
2. היחסים מוקלדים ומתועדים.
3. אין סתירה עם Hard Veto.
4. הסטטוס האפיסטמי מאפשר (לא UNKNOWN/CONTRADICTED בלי הכרה).

---

## 4. מיפוי אבולעפיה לתוך היווצרות השכבה

| רכיב אבולעפיה       | נכנס לאיזה רכיב של השכבה הסמנטית | סטטוס          |
|----------------------|----------------------------------|----------------|
| אות / צורה / שם      | 175 (מין / הבדל / סגולה)         | EXTRACTION     |
| מילוי / מילוי דמילוי | כמות + יחס                       | EXTRACTION     |
| צירוף + כלל מפורש    | COMPOSES_WITH / TRANSFORM        | EXTRACTION     |
| ערך מספרי            | כמות / סגולה                     | EXTRACTION     |
| שש התחלות / הרכבות   | לא נכנס ל-175 או ל-3             | INTERPRETATION |
| פרשנות מיסטית        | נחסם או נשאר Alternative Cloud   | LOCK / ABSTAIN |

אבולעפיה **מספק חומר** ל-175 וליחסים. הוא אינו מחליף את הנוסחה.

---

## 5. הרחבת גרף ג'ונסון הנוירוני (מבנה חדש)

כל צומת בגרף ג'ונסון חייב לשאת עכשיו:

```json
{
  "johnson_node_id": "JN-...",
  "label": "...",
  "semantic_layer_role": {
    "belongs_to_175": true/false,
    "maps_to_millot": ["סוג" | "מין" | "הבדל" | "סגולה" | "מקרה" | null],
    "essence_constraint": ["גוף" | "נפש" | "שכל" | "none"],
    "relation_types_allowed": ["DISTINGUISHES", "..."],
    "formation_contribution": "base_concept" | "essence" | "relation" | "interpretation_only"
  },
  "epistemic_status": "SOURCE_STATEMENT" | "EXTRACTION" | "INTERPRETATION" | "HYPOTHESIS" | "UNKNOWN",
  "hard_veto_flags": [],
  "alternative_cloud": [],
  "provenance": { "source_id": "...", "tradition_tag": "..." }
}
```

---

## 6. כללי צמצום (מה אסור)

1. אסור להוסיף מושג ל-175 בלי מקור ממילות ההיגיון או הרחבה מתועדת.
2. אסור ליצור יחס בין שתי עצמויות מה-3.
3. אסור להעלות INTERPRETATION ל-SOURCE_STATEMENT.
4. אסור שמטריצת צירוף של אבולעפיה תיחשב כהגדרה לוגית.
5. אסור שדיאגרמה או תמונה תיחשב כהוכחת מנגנון.

---

## 7. קישור ל-logic_wiki

הערכים הבאים ב-`logic_wiki/data/articles.json` מקבלים עדיפות עדכון:

- `logical-primitive` → חייב להצביע על 175 או על אחד מ-3 העצמויות
- `logical-relation` → חייב להיות מרשימת היחסים המותרים
- `source-first-contract` → נשאר חוק עליון
- `evidence-provenance` → חובה לכל צומת חדש
- ערכים חדשים מומלצים:
  - `semantic-layer-formation`
  - `three-essences-hard-veto`
  - `abulafia-millot-mapping`

---

## 8. סטטוס ופעולה הבאה

**מה קיים עכשיו:**
- נוסחת היווצרות השכבה הסמנטית מוגדרת.
- מיפוי אבולעפיה תחת המסגרת.
- מבנה צומת ג'ונסון מורחב.

**השלב הבא המומלץ:**
1. ליצור קובץ `logic_wiki/data/johnson_neural_graph_nodes_v0_1.json` עם 20–30 צמתים ראשונים לפי הסכמה החדשה.
2. לעדכן את `articles.json` בערך `semantic-layer-formation`.
3. להוסיף מבחן: ניסיון לייחס בין גוף–שכל חייב להחזיר LOCK.

**סטטוס:** FORMATION RULE DEFINED · GRAPH EXPANSION READY · NOT YET POPULATED

# Semantic 180 — מרשם קולקטיבי לדיאגרמות, גיבויים, גרסאות ושינויי אינדקס

**מעמד:** מפרט רישום תפעולי ראשוני.  
**עקרון:** המרשם מתעד מה השתנה, מאיזה מקור/ענף, באיזה commit, מה נוצר, מה נשמר ואיך אפשר לשחזר. הוא אינו קובע שהייצוג נכון סמנטית.

## 1. מרשמים נפרדים

- `DIAGRAM_REGISTRY.json` — זהות הדיאגרמה, תחום האינדקס שהיא מייצגת, מקור יצירתה, checksum, גרסה וסטטוס בדיקה.
- `BACKUP_REGISTRY.json` — נקודות שחזור בלתי־משתנות, קישורים ל-snapshot, ענף, commit, מקור ותגיות.
- `backup_archive/snapshots/<commit-or-snapshot-id>/` — העותק בפועל של האינדקס והדיאגרמות בנקודת זמן.
- `diagrams/` — המפות הנוכחיות הנגזרות מן האינדקס בענף הפעיל.

המרשמים הם שכבת אינדוקס נפרדת; קובצי הגיבוי עצמם נשמרים בתיקיות snapshots. Git history נשאר שכבת היסטוריה נוספת, לא תחליף למרשם מפורש.

## 2. מחלקות תגיות מומלצות

| משפחת תגיות | ערכים/דוגמאות | למה היא משמשת |
|---|---|---|
| סוג אובייקט | `index`, `diagram`, `source`, `axiom`, `schema`, `code`, `decision`, `report` | זיהוי סוג הפריט |
| תחום ידע | `johnson-360`, `logic`, `epistemology`, `kabbalah`, `architecture`, `engineering` | סינון לפי תחום |
| שכבת מקור | `primary-source`, `transcription`, `editorial`, `commentary`, `modern-analysis`, `unknown-source-layer` | שמירת מקור ושכבות מסירה |
| סוג שינוי | `created`, `updated`, `reordered`, `renamed`, `linked`, `split`, `merged`, `deprecated`, `restored` | מעקב אחר פעולת שינוי |
| סיבת שינוי | `new-source`, `new-evidence`, `correction`, `drift-repair`, `structure-change`, `automation-refresh`, `user-decision` | הסבר מדוע השתנה |
| סטטוס | `draft`, `provisional`, `source-reviewed`, `verified`, `disputed`, `unknown`, `superseded`, `archived` | מצב הבדיקה; אין לקדם סטטוס אוטומטית |
| אימות | `syntax-checked`, `link-checked`, `checksum-verified`, `source-checked`, `semantic-review-pending`, `not-validated` | מה נבדק בפועל |
| ענף / מחזור | שם branch, PR, commit, parent commit, release/tag | שחזור ההקשר ההנדסי |
| יחסי תלות | `depends-on:<id>`, `generated-from:<path>`, `supersedes:<id>`, `restores:<snapshot>` | מעקב אחר תלות וייחוס |
| שימור | `append-only`, `immutable-snapshot`, `restore-point`, `retention-review` | מדיניות גיבוי |
| סיכון | `semantic-drift-risk`, `source-loss-risk`, `branch-divergence`, `broken-link-risk`, `automation-failure` | איתור נקודות סיכון |
| הרשאות / חשיפה | `public`, `private`, `restricted`, `permission-review-required` | מניעת פרסום או חשיפה לא רצויים |
| ודאות | `known`, `inferred`, `hypothesis`, `unknown` | שמירת גבול הידיעה |

תגיות הן ערכים מבוקרים, לא תחליף לשדות מובנים. אין להכניס פרטים רגישים לתגיות.

## 3. שדות מובנים שמומלץ להוסיף לרשומה

```json
{
  "record_id": "stable-id",
  "artifact_type": "diagram | index | snapshot",
  "artifact_id": "stable-logical-id",
  "title": "Human-readable title",
  "path": "repository/path",
  "branch": "branch-name",
  "source_commit": "git-sha",
  "parent_commit": "git-sha-or-null",
  "version": "semver-or-sequence",
  "created_at": "ISO-8601",
  "updated_at": "ISO-8601",
  "source_index_path": "path/to/index",
  "source_index_sha256": "sha256",
  "content_sha256": "sha256",
  "generated_from": ["path-or-id"],
  "related_records": ["record-id"],
  "change_type": "created | updated | restored",
  "change_reason": "user-decision | new-source | correction | ...",
  "epistemic_status": "unknown | provisional | source-reviewed | verified",
  "validation": ["syntax-checked", "checksum-verified"],
  "tags": ["index", "append-only"],
  "snapshot_path": "path/to/snapshot",
  "restore_instructions": "restore into a new branch/PR",
  "notes": "scope and limitations"
}
```

## 4. מה נחשב שינוי שמפעיל עדכון

1. שינוי בכותרת, סדר, קישור או סעיף באינדקס.
2. הוספת ענף/תחום חדש או פיצול/איחוד של תחום.
3. שינוי שם או מיקום של דף נושא שמקושר באינדקס.
4. הוספה או הסרה של קישור.
5. שינוי בקוד מחולל הדיאגרמות או בתבנית.
6. שחזור snapshot או שינוי במדיניות השמירה.

כל שינוי כזה צריך להפעיל יצירה מחדש של דיאגרמת־העל, דיאגרמות התחומים, מרשם הדיאגרמות, מרשם הגיבויים ו-snapshot חדש. שינוי תוכן בדף נושא שאינו משנה את האינדקס יכול להירשם כגרסת מקור/דף, אך לא בהכרח משנה את מפת הניווט; יש לשמור את ההבחנה.

## 5. מדיניות ענפים

האוטומציה פועלת על הענף שבו התרחש השינוי, ולא דוחפת שינויים בכוח לענפים אחרים. כל ענף מחזיק דיאגרמות ו-snapshot התואמים לאינדקס שלו. כאשר ענף חדש נפתח לאחר שה-workflow מוזג ל-`main`, אירוע יצירת הענף מפעיל יצירה ראשונית. כאשר ענפים מתמזגים, ה-workflow רץ שוב על התוצאה.

אין להניח שכל הענפים הישנים כבר סונכרנו. ענפים שנוצרו לפני הפעלת האוטומציה יזדקקו להרצה יזומה או ל-PR ייעודי. אין לבצע force-push או להפיץ שינוי סמנטי לענף אחר ללא בדיקת הבדלים ואישור.

## 6. שחזור

- לא משחזרים על ידי דריסת הענף הפעיל.
- בוחרים snapshot לפי branch + commit + snapshot_id.
- מאמתים checksum של האינדקס והדיאגרמות.
- יוצרים ענף שחזור חדש או PR.
- משווים את השחזור למצב הנוכחי ומתעדים מה יוחזר ומה לא.
- מרשם הגיבויים נשאר append-only; פעולת שחזור מוסיפה רשומה חדשה עם `restores:<snapshot-id>`.

## 7. גבולות המימוש הנוכחי

ה-generator הנוכחי מפיק Mermaid מתוך כותרות וקישורים באינדקס. הוא בונה **מפת ניווט**, לא גרף סמנטי, לא הוכחת נכונות, ולא שחזור של כל יחסי התוכן. ה-workflow נועד לפעול בענפים לאחר שמוזג ל-`main`; PR פנימי יכול להריץ אותו על ענף העבודה. ענפים קיימים שלא יפעילו את ה-workflow אינם מתעדכנים אוטומטית בדיעבד.

ה-snapshot הנוכחי שומר את האינדקס ואת קובצי הדיאגרמות. הרחבה עתידית יכולה לשמור גם את דפי הנושא, נתוני JSON, מקורות OCR, דוחות אימות, סכמות, קוד המחולל, קובצי Mermaid מקוריים, PDF/PNG מרונדרים וחתימות checksum — תוך שמירת מזהי המקור והרשאותיהם.

**כלל:** גיבוי אינו תחליף למקור, ודיאגרמה אינה תחליף לתוכן. כל אחד מהם נשמר כשכבה נפרדת ומקושרת.

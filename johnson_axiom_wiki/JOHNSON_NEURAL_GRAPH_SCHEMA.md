# Johnson Neural Graph — סכמת ידע רב־שכבתית

**מזהה:** JNG-SCHEMA-001

## סוגי צמתים
- `SourceDocument`, `SourcePassage`, `Edition`
- `Term`, `Definition`, `Claim`, `Inference`
- `Domain`, `Theory`, `Experiment`, `Measurement`, `Particle`
- `PlaceAddress`, `DepthLayer`, `LensProjection`
- `Interpretation`, `Unknown`, `AuditFinding`

## סוגי קשתות
`quotes`, `defines`, `occurs_in`, `supports`, `entails`, `contradicts`, `interprets`, `analogous_functionally_to`, `maps_to`, `projects_as`, `located_at`, `precedes`, `surrounds`, `larger_than`, `source_of`.

## חוזה נתונים
לכל צומת: מזהה יציב, שם, תחום, סוג, טקסט מקור/הגדרה, מראי מקום, סטטוס אפיסטמי, אי־ודאות, גרסה וחותמת זמן חילוץ.
לכל קשת: מזהה, צומת מקור ויעד, סוג קשר, כיווניות, הגדרה, מקור, תחום תקפות, מגבלות וסטטוס.

## כתובות Johnson
- P000–P359: כתובות זוויתיות.
- ציר מרכזי: מזהה נפרד.
- עומק: `depth_layer_id` לכל הקרנה/קשר.
- נקודה יכולה להכיל כמה ישויות; אין להניח יחס חד־חד־ערכי בין כתובת לבין מושג.

## מניעת דריפט
1. קשרים שונים אינם מתמזגים.
2. אנלוגיה אינה זהות.
3. טענה אינה מקור.
4. סיכום אינו טקסט מקור.
5. UNKNOWN נשאר UNKNOWN.
6. כל שינוי בגרף נושא גרסה, זמן, מקור וסיבת שינוי.

# Semantic 180 — Network Communication as a Candidate Cognitive Architecture
## רשת תקשורת כמבנה קוגניטיבי אפשרי — דף מחקר ראשי

**Record ID:** S180-NETWORK-COMMUNICATION-001  
**Version:** 0.1.0  
**Date:** 2026-12-13  
**Status:** RESEARCH PROPOSAL / ARCHITECTURE TO BE SPECIFIED  
**Repository:** `Quadruple-Multilevel-projection-project/WANGA-LAB`

> **Core proposal:** Begin by studying and recording how distinct points in a network communicate, how messages are routed between regions, and how repeated communication relates to observable network organization. The mail-system analogy is an explanatory starting point. It is not proof that a communication network is a brain, that routing is cognition, or that the network understands the messages it carries.

---

# חלק א׳ — עברית

## 1. למה זה דחוף עכשיו

עד כה Semantic 180 עסק בשימור מקור, הבחנות, יחסים, מעטפות, רשתות נקודה־ומקום, ורשתות של ניתוב והעברה. השלב הבא שאנו מציעים לבדוק הוא הקשר בין שלושת הדברים האלה בפעולה ממשית: נקודות, ערוצי קשר והודעות שעוברות ביניהן.

הדימוי הפשוט הוא מערכת דואר: יש נקודות קצה ואזורים, יש ערוצי העברה, יש הודעות, ויש מנגנון שמנתב כל הודעה ליעדה. כאשר הודעות רבות עוברות בין אזורים, ניתן לתעד את דפוסי התקשורת ואת היחסים שנוצרים או נעשים נראים באמצעותה.

ההשערה המחקרית היא שמערכת כזאת עשויה לספק בסיס לבחינת ארגון מורכב יותר של פעילות, ואולי גם תכונות קוגניטיביות. אין לקבוע זאת מראש. צריך לבנות תחילה שכבת תצפית ורישום שמאפשרת לדעת מה באמת מתרחש.

## 2. האנלוגיה — ומה היא אינה אומרת

| רכיב באנלוגיית הדואר | תפקיד תפעולי אפשרי ברשת | גבול הטענה |
|---|---|---|
| נקודת דואר / כתובת | צומת או נקודת קצה מזוהה | זהות הצומת אינה מעידה על תפקיד קוגניטיבי |
| קו או ערוץ | קשר תקשורת אפשרי בין צמתים | קיום קשר אינו מוכיח שהקשר פעיל |
| מכתב / הודעה | יחידת מידע המועברת | תוכן ההודעה נפרד מנתוני ההעברה |
| מיון וניתוב | בחירת מסלול או יעד | ניתוב אינו כשלעצמו הבנה |
| אזור / תחום | קבוצה או תחום רשת מוגדר | חלוקה לאזורים אינה מוכיחה חלוקה מוחית |
| רישום משלוח ומסירה | יומן אירועים עם מקור וזמן | רישום אינו הסבר סיבתי |

ההשוואה למוח היא שאלה למחקר, לא מסקנה. ברשת תקשורת רגילה הודעות עשויות לעבור לפי כתובות וכללי ניתוב. במערכת קוגניטיבית, הקשרים עשויים להשתתף גם בעיבוד, בשינוי מצב, בלמידה וביצירת תגובות. יש לבדוק אילו מהתכונות האלה קיימות בכל מערכת, ולא להניח שהן זהות.

## 3. מה אנחנו צריכים לבנות קודם

העדיפות הראשונה אינה לבנות מיד ״מוח מלאכותי״, אלא לבנות **שכבת רישום של פעילות תקשורתית ברשת** — תשתית שתוכל לתעד את המעבר בין נקודות בלי לאבד את מקור המידע ואת ההקשר.

החתך הראשון המוצע:

1. **מזהי נקודות:** זיהוי יציב של צומת, נקודת קצה או אזור, תוך שמירת ההבדל בין זהות, כתובת ותפקיד.
2. **מפת קשרים:** תיעוד קשר אפשרי, קשר פעיל, כיוון, סוג ערוץ ותנאי שימוש — כשדות נפרדים.
3. **מעטפת הודעה:** מזהה הודעה, מקור, יעד, תוכן או הפניה לתוכן, זמן יצירה, זמן שליחה וזמן קבלה, ככל שזמינים.
4. **אירועי ניתוב:** כל מעבר בין צמתים נרשם כאירוע בפני עצמו; אין להסתפק במסלול מסוכם.
5. **צילום מצב:** שמירת מצב הרשת לפני ואחרי רצף תקשורת, כאשר אפשר למדוד אותו.
6. **יומן מקור בלתי־ממוזג:** שמירת הרשומות הגולמיות, הגרסאות, חותמות הזמן והקישורים למקורות.
7. **שכבת ניתוח נפרדת:** רק לאחר הרישום, אפשר להציע דפוסים, יחסים, אזורים פעילים או הסברים.

## 4. מה חייבים להפריד

יש לשמור בנפרד לפחות את הממדים הבאים:

- **הודעה:** מה נשלח.
- **העברה:** כיצד ומתי המידע עבר.
- **קשר:** איזה ערוץ או יחס אפשרו את המעבר.
- **מצב הרשת:** מה היה מצב הצמתים והקשרים בזמן נתון.
- **תגובה:** מה השתנה או הופק לאחר קבלת ההודעה.
- **פרשנות:** מה אנו חושבים שמשמעות הפעילות.
- **הסבר מנגנוני:** כיצד, אם בכלל, הפעילות גרמה לשינוי.

אין להסיק סיבתיות מסמיכות בזמן. אין להניח שהודעה ששינתה פלט שינתה גם את מבנה הרשת. אין לזהות תנועה של מידע עם הבנה של מידע.

## 5. סכמת רישום ראשונית

כל אירוע תקשורת יקבל רשומה עצמאית עם קישור למקורות:

| Field | Meaning |
|---|---|
| event_id | מזהה אירוע ייחודי |
| network_id | מזהה הרשת הנבדקת |
| source_node_id | הצומת שממנו יצאה ההודעה |
| destination_node_id | הצומת שאליו נשלחה |
| message_id | מזהה ההודעה |
| channel_id | ערוץ התקשורת, אם ידוע |
| route_step | שלב מסוים במסלול |
| event_type | יצירה / שליחה / העברה / קבלה / דחייה / כשל |
| timestamp | זמן האירוע ודיוקו |
| payload_reference | הפניה לתוכן המקורי; אין להעתיק או לשנות תוכן בלי צורך |
| network_state_before | הפניה לצילום מצב קודם, אם קיים |
| network_state_after | הפניה לצילום מצב מאוחר, אם קיים |
| observed_result | תוצאה שנצפתה, ללא הסבר |
| source_version | מקור, גרסה ותצורת המערכת |
| verification_status | RAW / REPRODUCED / VERIFIED / UNKNOWN |
| interpretation | פרשנות נפרדת, עם ייחוס למחבר |
| causal_status | UNKNOWN / ASSOCIATED / CONTROLLED_TEST / ESTABLISHED |

שדות חסרים נשארים חסרים. אין להמציא מזהים, זמני מעבר, תוכן או קשרים. יש לשמור את הרשומה המקורית לצד כל נרמול או עיבוד מאוחר.

## 6. שאלות המחקר

1. כיצד נקודות מזוהות מתקשרות זו עם זו?
2. כיצד הודעה עוברת בין אזורים, ומה קובע את מסלולה?
3. אילו דפוסי תקשורת חוזרים ניתנים לתצפית?
4. האם פעילות תקשורתית קודמת קשורה לשינוי מאוחר יותר במצב הרשת?
5. האם ניתן להבחין בין קשר סטטי, ערוץ פעיל, העברת מידע והשפעה על מצב?
6. אילו תכונות נוספות נדרשות כדי לדבר על עיבוד קוגניטיבי ולא רק על תקשורת?
7. מה נשאר UNKNOWN משום שאין לנו גישה למצב הפנימי או לנתוני המקור?

## 7. תוצר ראשון וקריטריוני קבלה

**תוצר ראשון:** אב־טיפוס תיעוד קטן, מוגבל וניתן לשחזור, שמקליט רשת דוגמה אחת, מספר צמתים, קשרים מוגדרים ומספר אירועי הודעה.

האב־טיפוס ייחשב מוכן לבדיקה רק אם:
- ניתן לזהות כל צומת ואירוע באופן יציב;
- ניתן לשחזר את מסלול ההודעה מתוך אירועי המקור;
- ניתן להפריד בין תוכן, ניתוב, מצב ופרשנות;
- ניתן להציג רצף כרונולוגי בלי להסיק ממנו סיבתיות;
- שינוי ברשומה נגזרת אינו משנה את הרשומה המקורית;
- נתונים חסרים ויחסים לא ידועים נשארים UNKNOWN;
- קיימים מקרי בדיקה של מסלול תקין, מסלול שנכשל, הודעה שלא נמסרה, וקשר שאינו פעיל.

הצלחת אב־טיפוס כזה תדגים יכולת רישום ושחזור מוגבלת בלבד. היא לא תוכיח קוגניציה, למידה, תודעה או AGI.

## 8. היחס לארכיטקטורת Semantic 180

היוזמה הזאת אינה מחליפה את מסמכי Semantic 180 הקיימים ואינה מאחדת רשתות שונות למבנה אחד. היא מציעה שכבת מחקר ממוקדת שמתחברת אליהם:

- **Point-and-Place Network:** זהות נקודה, כתובת, מקום והשתתפות.
- **Envelope Network:** שימור מקור, מעטפות, הקשר, פיצול, שילוב וגרסאות.
- **Pipeline / Tube Network:** ניתוב, הסתעפות, התכנסות, משוב, העברה והסגר.
- **Network Communication Observation:** רישום אירועי תקשורת בפועל והקשרם למצב הרשת.

הקשרים בין השכבות צריכים להיות מפורשים ומבוססי מקור. אין להניח שהן אותה רשת או שאחת ניתנת לצמצום לאחרת.

## 9. גבול כלכלי ומרשם השתתפות — שלב נפרד

המסמך הזה מגדיר את שכבת התקשורת והתצפית בלבד. הוא אינו מגדיר חלוקת דיבידנדים, זכויות כלכליות, בעלות, תגמול, רישום משתתפים או מנגנון חברות. אלה דורשים מפרט נפרד: מי משתתף, מה נחשב תרומה, מהו מקור הזכות, כיצד נמדדת הכנסה, מי מאשר רישום, ומהן זכויות הבקרה והערעור. אין להסיק זכויות או חלוקה כלכלית מעצם קיומו של צומת או מהעברת הודעה.

## 10. סטטוס

- **SPECIFIED HERE:** הצעת מחקר, אנלוגיית הדואר, גבולות הטענה, שכבת רישום ראשונית וקריטריוני קבלה.
- **NOT YET BUILT / NOT VERIFIED:** אב־טיפוס ייעודי, איסוף נתוני רשת, שחזור מסלולים והוכחת השפעה על מצב הרשת.
- **HYPOTHESIS:** שדפוסי תקשורת ויחסים בין נקודות עשויים לתרום להבנת ארגון קוגניטיבי.
- **NOT CLAIMED:** זהות בין רשת דואר למוח, הבנה סמנטית של הודעות, תודעה או AGI.

---

# Part B — English

## 1. Why this is the immediate next step

Semantic 180 already distinguishes source preservation, points and places, envelopes, relations, and routing/transfer networks. The next research step proposed here is to observe how these elements operate together: distinct points, communication channels, and messages moving between them.

The simplest explanatory analogy is a postal system. It has endpoints and regions, transmission channels, messages, and routing procedures. When many messages move between regions, their paths and recurring communication patterns can be recorded.

The research hypothesis is that such a system may provide a basis for studying more complex forms of organization and possibly cognitive properties. This must be tested. The first engineering task is to build an observation and logging layer that records what actually happens without losing source data or context.

## 2. The postal analogy — and its limits

| Postal analogy | Possible network role | Claim boundary |
|---|---|---|
| Post office / address | Identified node or endpoint | Node identity does not establish a cognitive role |
| Route or channel | Possible connection between nodes | A possible connection is not necessarily active |
| Letter / message | Information unit being transferred | Message content is distinct from transport metadata |
| Sorting and routing | Route or destination selection | Routing alone is not understanding |
| Region | Defined network group or domain | Regional grouping does not prove brain-like organization |
| Dispatch and delivery record | Time-stamped event log with provenance | A log is not a causal explanation |

The comparison with a brain is a research question, not a conclusion. A conventional communication network may route messages according to addresses and rules. In a cognitive system, connections may also participate in processing, state change, learning, and response formation. Each property must be investigated rather than assumed.

## 3. What to build first

The first priority is not to build a complete artificial brain. It is to build a **network communication observation layer**: infrastructure that records transfers between points while preserving the origin and context of the information.

The proposed first vertical slice:

1. **Node identity:** stable identifiers for nodes, endpoints, and regions, keeping identity, address, and role distinct.
2. **Connection registry:** record possible connections, active connections, direction, channel type, and operating conditions as separate fields.
3. **Message envelope:** message ID, source, destination, content or content reference, creation time, dispatch time, and receipt time where available.
4. **Routing events:** record each hop as an independent event; do not store only a summarized route.
5. **State snapshots:** preserve network state before and after a communication sequence when measurable.
6. **Source-preserving event log:** retain raw records, versions, timestamps, and source references.
7. **Separate analysis layer:** only after recording, propose patterns, relations, active regions, or explanations.

## 4. Required separations

Keep at least these dimensions distinct:

- **Message:** what was sent.
- **Transfer:** how and when information moved.
- **Connection:** which channel or relation enabled the transfer.
- **Network state:** the state of nodes and connections at a given time.
- **Response:** what changed or was produced after receipt.
- **Interpretation:** what we think the activity means.
- **Mechanistic explanation:** how, if at all, the activity caused a change.

Temporal proximity is not causation. A message changing an output does not prove that it changed the network structure. Information movement is not equivalent to information understanding.

## 5. Initial event record

Each communication event receives its own record linked to its sources:

| Field | Meaning |
|---|---|
| event_id | Unique event identifier |
| network_id | Network under observation |
| source_node_id | Originating node |
| destination_node_id | Intended destination |
| message_id | Message identifier |
| channel_id | Communication channel, if known |
| route_step | One step in the route |
| event_type | Create / dispatch / forward / receive / reject / fail |
| timestamp | Event time and precision |
| payload_reference | Reference to original content |
| network_state_before | Prior state snapshot reference, if available |
| network_state_after | Later state snapshot reference, if available |
| observed_result | Observation without explanation |
| source_version | Source, version, and system configuration |
| verification_status | RAW / REPRODUCED / VERIFIED / UNKNOWN |
| interpretation | Separate interpretation with authorship |
| causal_status | UNKNOWN / ASSOCIATED / CONTROLLED_TEST / ESTABLISHED |

Missing fields remain missing. Do not invent identifiers, timestamps, message content, or connections. Preserve the original record alongside any later normalization or processing.

## 6. Research questions

1. How do identified points communicate?
2. How does a message move between regions, and what determines its route?
3. Which recurring communication patterns are observable?
4. Is prior communication activity associated with later changes in network state?
5. Can we distinguish a static connection, an active channel, information transfer, and an effect on state?
6. What additional properties would be required to discuss cognitive processing rather than communication alone?
7. What remains UNKNOWN because internal state or source data is inaccessible?

## 7. First deliverable and acceptance criteria

**First deliverable:** a small, bounded, reproducible logging prototype for one example network, a limited set of nodes, defined connections, and a set of message events.

The prototype is ready for testing only if:
- every node and event has a stable identifier;
- a message route can be reconstructed from source events;
- content, routing, state, and interpretation remain separate;
- chronology can be displayed without inferring causality;
- changing a derived record does not change the original record;
- missing data and unknown relations remain UNKNOWN;
- test cases cover successful routing, failed routing, undelivered messages, and inactive connections.

Passing this prototype demonstrates only bounded logging and reconstruction. It does not prove cognition, learning, consciousness, or AGI.

## 8. Relationship to Semantic 180

This initiative does not replace existing Semantic 180 documents or collapse distinct networks into one structure. It adds a focused research layer connected to them:

- **Point-and-Place Network:** point identity, address, place, and participation.
- **Envelope Network:** source preservation, envelopes, context, splitting, recombination, and versioning.
- **Pipeline / Tube Network:** routing, branching, convergence, feedback, transfer, and quarantine.
- **Network Communication Observation:** actual communication events and their relation to network state.

Relations between these layers must be explicit and source-grounded. Do not assume that they are one network or that one can be reduced to another.

## 9. Economic dividends and participation registry — separate workstream

This document specifies only the communication and observation layer. It does not define dividend distribution, economic rights, ownership, compensation, participant registration, or membership. Those require a separate specification: who participates, what counts as a contribution, the source of each entitlement, how revenue is measured, who authorizes registration, and what review and appeal rights apply. No economic right or allocation can be inferred merely from being a node or transmitting a message.

## 10. Status

- **SPECIFIED HERE:** research proposal, postal analogy, claim boundaries, initial logging layer, and acceptance criteria.
- **NOT YET BUILT / NOT VERIFIED:** dedicated prototype, network data collection, route reconstruction, and demonstrated effect on network state.
- **HYPOTHESIS:** communication patterns and relations among points may contribute to understanding cognitive organization.
- **NOT CLAIMED:** identity between a postal network and a brain, semantic understanding of messages, consciousness, or AGI.

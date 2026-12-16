---
title: Team Calendar System (build bible + rules)
bubble: work
tags: [calendars, zoho, ics, atl, scheduling, playbook]
sources: [archive/projects/babypunk-the-lore-machine/calendar-build-bible-v5.md (Oct 26 2026), handoff-sep-28-2026.md, archive/claude-memory.md (calendar-building, through Dec 3 2026)]
updated: 2026-12-05
---
# Team Calendar System

> Visual first, .ics second. Honest, approvable blocks only. If a block can't be justified, it doesn't go on the calendar.

Paolo builds the social team's weekly Zoho calendars as ATL. Shannon and Thomas approve. Newer instructions from Oscar or Shannon beat the bible; the bible beats older rulebooks (v2-v4 are superseded).

## How Paolo wants it run
1. Bottom line first. No essays.
2. Never guess. Ask ONE question at a time, before building, not after.
3. On a fix, re-give the WHOLE thing.
4. Show the visual inline and get approval before any .ics.
5. Read every file fully; say so if it looks cut off.
6. Never stretch a block to fill time. Open gaps are fine; Oscar fills them.
7. Paolo's own calendar gets squeezed, never stretched.
8. Specialists see Eastern, Paolo sees Pacific. Always name the zone.
9. Never rebuild the current day. Never put a deadline due this week on next week.
10. Kayla's hours were confidential between Paolo and Oscar.

## Who gets built (latest, Dec 2026)
- Paolo builds **Maria, Khristopher and himself**. Oscar handles Vivian's (and earlier Khristopher's shared training times). Oscar is never built.
- Nov 25 list was Aurora, Maria, Vivian, Khristopher, Stephanie + Paolo. Rosters change constantly; always use the newest board. See [[team-people]].

## Reading the Zoho PDFs
- Header: `pdftotext -layout FILE.pdf - | head -9`. Username = person. `GMT -07:00` Pacific, `GMT -04:00` Eastern.
- pdftotext scrambles overlapping blocks, so render: `pdftoppm -png -r 160 FILE.pdf page`. Page 1 midnight-9AM, page 2 9AM-8PM.
- PIL crop Mon-Fri columns (x 24%-87.5% of width), stitch the workday, split into halves A.png/B.png, view them.
- Write each day's blocks out. Flag duplicates (Kayla's morning blocks were doubled, GMB tripled) as DELETE, flag overlaps, note what's missing.

## Hours
- Paolo: 7:00 AM-3:00 PM Pacific, lunch ~12:15 PT. Bible time overlaps Paolo's lunch, accepted.
- Specialists (Oct): 9:00-4:00 Eastern. Under 7 hours: same end time Mon-Thu. Wednesday WFH.
- Nov 30 content week: Maria 7 hrs/day; Vivian and Khristopher 8 hrs Tue-Fri; Stephanie Mon and Thu only, 8 hrs.
- Lunch is paid, never recurring (built fresh weekly), within 4 hours of start, staggered for the Orlando office (15-min offset OK).

## Fixed blocks
| Block | When |
|---|---|
| Morning Mashup (See Remote Team) | 10:00 ET daily |
| Team Huddle | Mon 10:15-10:45 ET |
| Strategy Time | Mon 10:45-11:45 ET |
| Leadership Meeting | Tue 10:30-12:00 ET (barely happens by Dec; Paolo's blocks can overlap it) |
| Client Strategy Meeting | **Thursdays only**, 12:00-1:00 ET |
| Bible time | Friday, 15 min (30 for Paolo), goes in the .ics |
| EOD Recap in Connect & Submit Time | Always the LAST block. Only TAL company events after it |
| Close of day | Ad Checks and Adjustments, Pillar Role, EOD Recap. Ad Checks once a day only |

## Shannon's schedule-builder events
- Daily: Agorapulse Leads + Checks Due (15 min, early), GA4 Check (15), Lunch (30).
- Weekly: Client Calls (2 x 30, different days; filler rule allows one 30-min Client Calls per day max), Social Ads Check & Adjustments (2 x 60 with 4+ ad clients, 2 x 30 fewer; Paolo's 30), Buffer (15, max 2/week, non-consecutive, never after lunch), Ad Revision (15, separate from Buffer), Clean Desk / To Dos / Timesheet (Fri 30), Like & react to TAL LinkedIn posts (Tue 15), Update Notes & Documents | Basecamp (15, twice a week).
- To make Thursday/Friday room for peptide recaps, Buffers, GA4 Check and Agorapulse checks can be deleted.

## Week types
| Week | Focus | Adds |
|---|---|---|
| 1 (starts the 2nd) | Analytics | 45-min "[Client] Analytic Report" per non-peptide client. Reports outrank engagement |
| 2 | Content | Content creation blocks; Agorapulse Scheduling and Basecamp (1 hr max, Oscar Dec); Monday 100% content, Friday AM content, Friday PM scheduling |
| 3 | Ad strategy / proposals | ~45-60 min per client, every client gets one even without ads |
| 4 | Engagement + maintenance | Bursts, recaps |
- Engagement clients keep engagement blocks even in content week (Dec 2026).
- Peptide clients: 15-min Thursday analytics block each.

## Engagement bursts
4 / 8 / 12 / 16 per month for Small / Medium / Large / XL, 15 min each, `[Client] Engagement`, Mon-Thu, not stacked. Older table by hours/week: XL 2 hrs, L 1.5, M 1, S 30 min, Ads only 30 min. Existing recurring blocks count. Rename rather than delete-and-re-add. Pair engagement right after the client's content block.

## Friday
Social Ads Check, recap block (Engagement Recaps 60 min; Peptide Ad Analytics + Engagement Recaps 90 min), Clean Desk, end-of-day Ad Checks, Pillar Role, EOD Recap. End-of-week items go on the person's last working day.

## Calls
Every client video call gets `[Client] Pre Call Check In` (15 min) right before. Internal meetings don't. Known recurring: Kinotype Mon 11:30-12:30 PT, Lumineris every other Friday 12-1 ET, Kate Voss every other Wed 1-1:30 ET, NVHS every other Tue 12-1 ET, Vitas Tue 2:30-3:30 ET.

## Approved names only
Google My Business; Check Email, Connect, Agorapulse, & Basecamp | Morning Admin; Daily Ad Checks; [Client] Engagement; [Client] Analytic Report; [Client] Ad Proposal; Lunch; Client Calls; Content Revisions (Week 2 only); Pillar Role; Calendars [Name]; WPE [Name]; S2S with [Name]; Benchmarking; Friday Tasks; Engagement Recaps; Team Ad Checks; Team Help; Buffer.
Fillers (exact, with a client): Evergreen Content Curation | [Client] (15, max 1/day), Social Media Text Document Update | [Client] (15, max 1/day), Graphic/Video Creation | [Client] (30, needs description, not WFH Wed), Client Handoff Review | [Client] (15), Optimizing New Clients | [Client] (60-90, brand-new pages only), Read Standards & Best Practices (new hires).
**Banned:** Social Media Research, Check Client's Inbox For Leads, Analytic Report Review, Post Reports to Basecamp, Facebook Groups | [Client], per-client recap blocks.

## Zoho colors
Purple group calls (locked), light green routine, pink ATL work, blue client engagement, red lunch/emergencies, orange deliverables. No two greens side by side.

## Paolo's ATL frame
Mon all WPEs + Team Ad Checks; Tue Calendars [Name] (15 each); Wed S2S with [Name] (30 each) + Notes from the S2S (15); Thu Team Help; Fri spend tracker.

## Build order
Fixed blocks and calls, pre-calls, lunch, Friday structure, daily Leads + GA4, second Social Ads, Client Calls, Like & react, Notes & Docs x2, week-type blocks, handoff reviews, bursts, Buffer/Ad Revision, Graphic/Video, fillers, leave the rest OPEN. Only allowed overlap: Bible time.

## The visual
Inline Visualizer, one widget, a button per person, summary line (zone, bursts, reports, open hours), 5-column grid, blocks by minute, OPEN gaps as dashed orange. Colors: purple meetings, green routine, blue engagement, amber client work, pink ATL, red lunch.

## The .ics
- New events only, one file per person `[Name]_[MonDD-DD]_[YYYY].ics` (`_v2` on revisions, delete v1 first).
- TZID with VTIMEZONE, unique UID, DTSTAMP, exact SUMMARY, DESCRIPTION for fillers/pre-calls, escape commas/semicolons, CRLF. Validate with python `icalendar`.
- Plus a per-person DELETE / MOVE / SHORTEN / ADD fix list in the zone they see.
- After import, Paolo sends a fresh PDF to verify.
- Manual entry only for new hires who can't log in yet (Maria and Paola's first week).

## New hires
Orientation day, then a handoff study block per client before work. Maria's first week was Paolo's first week condensed. "...with Trainer" blocks belong to Paolo.

## Past mistakes to never repeat
Fake blocks (Social Media Research, inbox-for-leads, revisions in analytics week), invented meeting times, misreading screenshots and claiming gaps, carrying a 90-min recap into a 60-min week, building a calendar for someone who left (Matheus, Oct 23).

## Related
- [[atl-role]]
- [[team-people]]
- [[daily-operating-rhythm]]
- [[peptide-recaps]]

## Week 4 build, Dec 21 to 25 2026 (holiday week)
- Off: Paolo and Oscar Thu Dec 24 + Fri Dec 25. Maria and Khristopher WFH Thu Dec 24, off Fri Dec 25 (Shannon's email, per Oscar).
- Friday items move to the last working day (Paolo Wed, specialists Thu). OOO all-day events go in the .ics.
- Engagement scaled to 4 days for Maria (NVHS 6, JBC 5, Pretty 5, VIA 5, FabC 3, Planter 2, FW 2 = 28, packed, 0 open). Khris full 17. Paolo TAL LV 4 + Aaron 2.
- Dan Brown is not a client: his recurring engagement blocks on Paolo's calendar get RENAMED (Tue/Wed to Aaron Graves, Thu to TAL Las Vegas), not deleted.
- Paolo's peptide analytics (Ascend, Lumineris, Middleman, Highlander, Vitas, PinWRX) went Tue/Wed. Pure Aminos paused by Oscar, PexRit stop work.
- Shorties got "Optimizing New Clients | Shorties Agency" (60, brand-new pages).
- Flags raised: Agape call Tue 12:30 ET overlaps Maria's NVHS call; Ascend recurring call lands on Christmas; Client Strategy Meeting on Christmas Eve.
- Files: deliverables/cal-week4-*.png, deliverables/*_Dec21-25_2026.ics, tools in deliverables/calendar-tools-week4/.
- Week 4 visualizer published as an artifact (HTML files sent via SendUserFile show as code on Paolo's phone, so always PUBLISH visualizers as artifacts): https://claude.ai/artifact/Sm4T9pxYenpSK4dcyokinx

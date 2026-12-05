# CALENDAR BUILD BIBLE v5 (READ ALL OF THIS BEFORE TOUCHING A CALENDAR)
**For the AI chat that builds the Social Media team's weekly calendars for Paolo Sarnataro (Social Media Assistant Team Leader, The AD Leaf).**
**Updated Oct 26, 2026. This replaces CALENDAR_RULEBOOK v2, v3 and v4. If anything conflicts, this file wins, and newer instructions from Oscar or Shannon beat this file.**

---

## 0. READ THIS FIRST: HOW PAOLO WORKS (these are the things he has already yelled about)
1. **Give the bottom line first,** then details. No essays.
2. **Never guess.** If something isn't in the PDF, this doc or what he told you, ask him. **Ask ONE question at a time.**
3. **When he asks for a fix, re-give the WHOLE thing** with the fix applied, never just the changed piece.
4. **Visual first, .ics second.** Never hand him .ics files before he has approved the visual.
5. **Show visuals INLINE in the chat** using the Visualizer (show_widget). Don't make artifacts, HTML files or downloads for calendar visuals.
6. **Read every file fully** before saying something isn't there. If a file looks cut off (it ends in "..."), say so and ask for the rest.
7. **Never stretch a block to fill time.** Honest, approvable events only. Leftover gaps are fine, because Oscar fills them.
8. **Paolo's own calendar gets SQUEEZED, never stretched.**
9. **Time zones:** specialists see **Eastern.** Paolo sees **Pacific.** Always say which one you're using.
10. **Matheus Portinho no longer works here** (left Oct 23, 2026). Never build him a calendar. His clients were reassigned (some went to Paolo; check the latest assignment board).
11. **Kayla's hours are confidential** between Paolo and Oscar. Never mention her hours or any opinion about her in anything the team or Kayla sees.

---

## 1. WHO GETS A CALENDAR
- **Kayla Marrero, Maria Moura, Paola Malpica:** specialists Paolo builds every week.
- **Paolo Sarnataro:** his own calendar (the ATL calendar).
- **Aurora Beaver:** Paolo does her WPE and S2S, but only build her calendar if Paolo asks.
- **Oscar Nunez** (Team Leader) is NOT built by us.
- **Client assignments change constantly.** Always use the newest Client Assignments board or sheet Paolo gives you. Never assume a client still belongs to someone. **New peptide clients go to Paola.**

---

## 2. HOW TO READ THE ZOHO CALENDAR PDFS (this is where new chats get lost)
The PDFs are Zoho Calendar week-view exports, 3 pages of A4. **pdftotext scrambles the events** because blocks overlap. Use text only for the header, and read the events **visually.**

**Step 1: the header (person + time zone):**
```bash
pdftotext -layout FILE.pdf - | head -9
```
- The username shows the person (e.g. `kayla.marrero`, `maria.moura`, `paola.malpica`, `paolo.sarnataro`).
- **`GMT -07:00` = Pacific. `GMT -04:00` = Eastern.** This changes where the workday sits on the pages.

**Step 2: render the pages:**
```bash
pdftoppm -png -r 160 FILE.pdf page
```
Page 1 is midnight to about 9 AM, page 2 is about 9 AM to 8 PM, and page 3 is the evening.

**Step 3: crop to the work hours and Mon to Fri, stitch, and split into two halves:**
```python
from PIL import Image
s = 160/72
p1 = Image.open('page-1.png'); p2 = Image.open('page-2.png')
w = p1.size[0]; x0, x1 = int(w*0.24), int(w*0.875)   # Mon..Fri columns
# PACIFIC PDFs (GMT-7): workday spans bottom of page 1 + top of page 2
a = p1.crop((x0, int(553*s), x1, p1.size[1]))
b = p2.crop((x0, 0, x1, int(395*s)))
m = Image.new('RGB', (x1-x0, a.size[1]+b.size[1]), 'white'); m.paste(a,(0,0)); m.paste(b,(0,a.size[1]))
# EASTERN PDFs (GMT-4): use m = p2.crop((x0, 0, x1, int(620*s))) instead
H = m.size[1]
m.crop((0,0,m.size[0],H//2+20)).save('A.png')     # first half of the day
m.crop((0,H//2-20,m.size[0],H)).save('B.png')     # second half of the day
```
**Step 4: view A.png and B.png** with the image viewer. The columns are **Mon, Tue, Wed, Thu, Fri.** Faint lines mark every 30 minutes and darker ones every hour. Many blocks print their own time. For short blocks, read the time from where the block sits against the hour lines.

**Step 5: write out each day's blocks in order** (name, start to end) before building. Then:
- **Flag duplicates.** The same block twice side by side is common (Kayla's morning blocks were doubled and Google My Business was tripled). List them as DELETE.
- **Flag overlaps** between recurring blocks and calls.
- **Note what's missing** (e.g. Bible time was removed as a group event, so it has to go in the .ics).

---

## 3. HOURS AND TIME ZONES
| Person | Hours | Notes |
| --- | --- | --- |
| Specialists (Maria, Paola) | **9:00 AM to 4:00 PM Eastern** (6:00 AM to 1:00 PM Pacific), 7 hrs | Aim close to 8 hrs of real work |
| Kayla | Set by Oscar, **confidential** | Week of Oct 26: Mon to Thu 9:00 AM to 3:00 PM Eastern, full Friday |
| Paolo | **7:00 AM to 3:00 PM Pacific** (10:00 AM to 6:00 PM Eastern), 8 hrs | Lunch around 12:15 PT (3:15 ET) |

- **Fewer than 7 hours a day:** the day ends at the **same time Monday to Thursday.** Friday can run longer or full.
- **Wednesday is work-from-home.**
- **Pacific to Eastern is +3 hours.** Specialists' fix lists always go in **Eastern.**
- **.ics files use a TZID,** so imports convert automatically. After the first import, have Paolo open one event to confirm the time.

---

## 4. THE STANDARD DAY FRAME (the recurring blocks already on their calendars)
**Specialists, Pacific (add 3 hrs for Eastern):**
- 6:00 to 6:30 **Check Email, Connect, & Basecamp** (Kayla's version is "Morning Checks")
- 6:30 to 7:00 **Google My Business**
- 7:00 to 7:15 **Morning Mashup** (See Remote)
- **Monday:** 7:15 to 7:45 **Team Huddle**, 7:45 to 8:45 **Strategy Time**
- **Wednesday:** 7:15 **Benchmarking** (shorten it to **15 min**)
- **Thursday:** 9:00 to 10:00 **Client Strategy Placeholder** (Paolo's version is "Client Strategy Call")
- **Friday:** 7:15 to 8:00 **Update Spend Tracker | Check To-dos | Update Benchmarking Sheet | SEE NOTES** (Kayla and Paola's version is "Friday Tasks (To-dos, Spend Tracker, Benchmark, etc.)"), plus "Submit your time"
- **Close of every day (1:00 PM end):** 12:15 **Ad Checks and Adjustments** → 12:30 **Pillar Role** → 12:45 to 1:00 **EOD Recap** (always the LAST block)
- **Kayla's Friday close:** 11:45 Send Review Email to Oscar → 12:00 Ads Check and Adjusts → 12:15 Bible time → 12:30 Pillar Role → 12:45 EOD Recap

**One-off company events seen recently** (they come from Zoho, so don't create them): Art of Asking Questions (Mon 11:00 PT), team presentations (Thursday). Company trainings can come **after** EOD Recap; that's the only exception to "EOD is last." **The Thursday "Ads Reels Presentation" was Matheus's and is cancelled.**

**Paolo's frame (Eastern, from his PDF):**
- **Daily:** 10:00 Morning Mashup, then his Check Email block (10:15 to 11:00 on most days), Daily Ad Checks, Google My Business. Close: 5:15 Ad Checks and Adjustments → 5:30 Pillar Role → 5:45 to 6:00 EOD Recap.
- **Monday:** Team Huddle, Strategy Time, Check Email 11:45 to 12:30, **all WPEs** (one per person: Aurora, Paola, Kayla, Maria, Paolo, plus anyone new), Team Ad Checks
- **Tuesday:** Daily Ad Checks 10:15, **Leadership Meeting 10:30 to 12:00**, **Calendars [Name]** blocks (one 15-min block per person)
- **Wednesday:** **S2S with [Name]** (30 min each), then **Notes from the S2S** (15 min)
- **Thursday:** Team Help, Client Strategy Call 12:00 to 1:00
- **Friday:** the spend tracker block 11:00 to 11:45
- **Lunch:** 3:15 to 3:45 Eastern

---

## 5. SHANNON'S SCHEDULE BUILDER EVENTS (always included)
**Daily (everyone):**
| Event (exact name) | Length | Placement |
| --- | --- | --- |
| Agorapulse Leads + Checks Due | **15 min max** | As early as possible |
| GA4 Check | 15 min | Morning |
| Lunch | 30 min | Within 4 hrs of start, staggered (see below) |

**Weekly:**
| Event (exact name) | Length | Rule |
| --- | --- | --- |
| Client Calls | 2 × 30 min | Two different days |
| Social Ads Check & Adjustments | 2 blocks | **2 × 60** with 4+ ads clients, **2 × 30** with fewer, **none** with 0. **Paolo's are 30 min.** One block sits **right before the Friday recap.** |
| Buffer | 15 min | Max 2 a week, non-consecutive days |
| Ad Revision | 15 min | Its own event, separate from Buffer |
| Clean Desk / To Dos / Timesheet | 30 min | **Friday, right before** the end-of-day Ad Checks |
| Like & react to TAL LinkedIn posts | 15 min | Tuesday, everyone |
| Update Notes & Documents \| Basecamp | 15 min | **Twice a week** (e.g. Mon and Thu). Description: "Update client notes and docs in Basecamp, including where each client is in the ramp-up." |
| Bible time | 15 min (30 for Paolo) | Friday. Oscar removed the group event, so **it goes in the .ics** |

**Buffer and Ad Revision: never combined, and NEVER directly after lunch.**

**Lunch rules:**
- Within 4 hours of their start time, and no earlier than 8:30 AM Pacific (11:30 Eastern) for specialists.
- **Stagger them:** Orlando-office people (Kayla, Maria, Paola) shouldn't all be out at once. A 15-minute offset between people is fine.
- **Thursday:** lunches split around the 9:00 to 10:00 PT Client Strategy Placeholder (some at 8:30, some at 10:00).
- Paolo keeps his around 12:15 PT.

---

## 6. WEEK TYPES (what changes week to week)
| Week | Focus | Adds |
| --- | --- | --- |
| **Week 1** | Analytics & Reporting | **Monthly Analytics Report \| [Client]: 45 min per NON-peptide client.** Peptide clients get no report block (their ad analytics go inside the Friday recap). Paolo's can be 30 min if needed. |
| **Week 2** | Content Creation & Scheduling | Scheduling Due per client, Agorapulse Scheduling and Client Revisions (Friday) |
| **Week 3** | Ad Strategy & Ad Proposals | Ad proposal work |
| **Week 4** | Engagement & Maintenance | Engagement and recaps |

- **Shannon's tool counts every week except Week 2 as an engagement week,** so bursts and the Friday recap run in Weeks 1, 3 and 4.
- **No revision blocks on engagement weeks.**
- **Shannon's tool also adds "Monthly Social Ads Due" (30 min per client needing new ads) in the last engagement week of the month.** Ask Paolo before adding it.
- **The New Hire Binder still shows an older rotation** (Engagement / Scheduling / Engagement / Scheduling, with bi-weekly recaps). **Ignore it. The four week types above win.**

---

## 7. ENGAGEMENT BURSTS
- **Rate (Shannon):** 4 / 8 / 12 / 16 a month for **Small / Medium / Large / XL** clients, spread across that month's engagement weeks. With 4 engagement weeks that's **1 / 2 / 3 / 4 a week.** **Never exceed it.**
- **Client size comes from the Client Assignments sheet** (the Size column). Only clients with Engagement checked get bursts.
- **Name:** `[Client] Engagement`, 15 min each
- **Spread them Monday to Thursday,** and don't stack the same client back to back unless there's no other room.
- **Recurring engagement blocks already on the calendar count toward the total.** If someone has more than the rate (Paolo once had 4 Dan Brown blocks when the rate was 2), DELETE the extras.

**Recent rates (check the current sheet, because these change):**
- **Kayla:** NVHS (XL) 4, TAL Orlando 2, Aaron Graves 1
- **Maria:** JBC 3, Funner 2, Pottery King 1, Planter Resource 1, Florida Warehousing 1
- **Paola:** Pretty Peptides 3, Explorations Groveland 2, Explorations NJ 2, SKR 1, Certified Plumbing 1
- **Paolo:** TAL Las Vegas 2, TAL Franchise 2, Dan Brown 2, Best Popcorn 1, plus whatever he inherited from Matheus

---

## 8. FRIDAY RECAP BLOCK
- **One block for all clients.** Never per-client recap blocks.
- **"Peptide Ad Analytics + Engagement Recaps": 90 min** for anyone carrying peptide ad clients (Paolo and Maria). **"Engagement Recaps": 60 min** for everyone else.
- **Order on Friday:** Social Ads Check & Adjustments → recap block → (anything) → Clean Desk / To Dos / Timesheet → end-of-day Ad Checks → Pillar Role → EOD Recap
- **Recap format (binder):** per client, **2 specific + 3 general actions per platform,** ending with a **"Facebook Ad Check-In"** section. The binder says a Facebook Ad Check-In happens on recap day, which is why an ad check sits right before the recap.

---

## 9. PRE-CALLS AND CALLS
- **Every client video meeting gets a 15-min pre-call RIGHT before it,** named **`[Client] Pre Call Check In`.** If something sits in the slot, **move it** (e.g. move Benchmarking or Daily Ad Checks). "We're not going to jail" over a missing pre-call.
- **Recurring client calls to know:** NVHS (Kayla, every other Tuesday, 12:00 to 1:00 ET), the Lumineris recurring call (Paolo, Wednesday, 12:00 to 1:00 ET), PexRit (now on Paolo's calendar, recurring), Middleman (pre-call now on Paolo's calendar), the Ascend weekly call (Fridays), and Pure Aminos (biweekly, next Thu Oct 29).
- **Internal meetings (Team Huddle, Leadership, S2S, trainings) don't get pre-calls.**

---

## 10. NEW CLIENTS AND HANDOFFS
- **Brand-new social pages only** (not clients we've had a month or more): **`Optimizing New Clients | [Client]`** 60 to 90 min plus **`Google My Business Optimization | [Client]`** 60 min.
- **Inherited clients:** **`Client Handoff Review | [Client]`, 15 min max,** once or twice in the first week.

---

## 11. APPROVED FILLERS (use these EXACT names, with a client on every block)
| Block | Max | Rules |
| --- | --- | --- |
| Evergreen Content Curation \| [Client] | **15 min** | **Max 1 a day per person.** Description: "Collect timeless posts for future scheduling." |
| Social Media Text Document Update \| [Client] | 15 min | Max 1 a day per person |
| Graphic/Video Creation \| [Client] | 30 min | **Must have a description** of what's being made (e.g. "TAL Orlando: team interview clips"). **Never on WFH Wednesday** if it needs the office. **Maria and Kayla get NONE.** |
| Client Handoff Review \| [Client] | 15 min | Inherited clients |
| Read Standards & Best Practices | 1 hr max | New hires only |
| Training with Kayla \| [Topic] | 1 hr max | Prep block right before |
| Check X ads - Peptides clients | | |

**Evergreen and Graphic/Video time was cut in half on Oct 21.** Keep fillers lean. **It's fine to leave OPEN time.**

**BANNED:** Social Media Research, Facebook Groups | [Client], per-client Engagement Recap blocks, engagement above the burst rate.

---

## 12. PERSON-SPECIFIC RULES
**Kayla**
- Hours set by Oscar and confidential.
- Her calendar often has **duplicated morning blocks.** Always check and list them as deletes.
- **No Graphic/Video blocks.** Evergreen only.
- Her Social Ads blocks are 2 × 30 (she runs the NVHS and Explorations ads).
- When a company training runs at the end of her short day, her close (Ad Checks, Pillar, EOD) moves so EOD finishes right before or right after the training.

**Maria**
- **No Graphic/Video blocks.**
- Carries NuPeps and HP Compounds (peptide media buying), so she gets the **90-min** Peptide recap.
- She translates Portuguese on NuPeps calls.

**Paola**
- **Future peptide clients go to her.** She owns Pretty Peptides content and Explorations content.
- She had a 30-min **Peptide Training with Oscar** (Tue 9:00 to 9:30 PT, week of Oct 26).

**Paolo**
- Gets squeezed: **30-min Social Ads blocks,** analytics reports can drop to 30 min, and fillers get cut first.
- **Every call gets a pre-call.**
- **Bible time is 30 min.**
- **Peptide recap is 90 min.**
- ATL blocks: WPEs on Monday, Calendars on Tuesday, S2S plus Notes from the S2S on Wednesday, Team Help on Thursday.
- He doesn't need a "Calendars Paolo" block in a week where we're building his calendar for him.

---

## 13. THE BUILD WORKFLOW (do it in this order every time)
1. **Collect inputs:** each person's PDF for next week, the latest client assignments, the week type, and any new calls or trainings.
2. **Read each PDF** (Section 2). List every recurring block, duplicate and overlap.
3. **Place blocks in this order:**
   1. Fixed blocks and calls
   2. Pre-calls
   3. Lunch
   4. Friday structure (Social Ads, recap, Clean Desk)
   5. Daily Leads + Checks and GA4
   6. The second Social Ads block
   7. Client Calls
   8. Like & react (Tuesday)
   9. Notes & Documents (2×)
   10. Week-type blocks (e.g. reports)
   11. Handoff reviews
   12. Engagement bursts
   13. Buffer and Ad Revision (not after lunch)
   14. Graphic/Video (with descriptions)
   15. Max 1 Evergreen and 1 Text Doc a day
   16. Leave the rest OPEN
4. **Check for overlaps.** Bible time is the only allowed overlap.
5. **Show the inline visual** (Section 14) and wait for Paolo's approval. Expect changes, and re-render the whole thing each time.
6. **Make the .ics files** (Section 15): new events only.
7. **Write the DELETE / MOVE / SHORTEN / ADD list per person,** in the time zone they see.
8. **After import,** have Paolo send a fresh PDF and verify it with Section 2.

---

## 14. THE INLINE VISUAL (exact spec)
Build it with the **Visualizer (show_widget),** loading its read_me first. **One visual for everyone,** with a button per person to flip between them.
- **Buttons across the top,** one per person. The selected one is highlighted.
- **A summary line:** time zone, number of engagement bursts, number of reports, hours open.
- **A 5-column grid,** Mon to Fri with dates, plus a time axis labeled hourly.
- **Blocks** are positioned by start and end minute, with the name inside (ellipsis if long) and a hover tooltip showing the full name and times. Overlapping blocks go side by side.
- **OPEN gaps** show as dashed orange boxes.
- **Colors:**
  - Meetings and calls: purple
  - Routine: green
  - Engagement: blue
  - Client work, reports and recaps: amber
  - Paolo's ATL blocks: pink
  - Lunch: red
- **Data format inside the script:** `{"Kayla":{"s":360,"d":{"Mon":[[360,390,"Morning Checks","routine"], ...]}, "f":{"Mon":[[start,end]]}}}`. Minutes are counted from midnight in Pacific; add an offset of 180 when displaying Eastern.

---

## 15. THE .ICS FILES (exact rules)
- **ONLY the new events.** Never include recurring blocks they already have (Check Email, GMB, Mashup, Team Huddle, Strategy Time, Benchmarking, Client Strategy, the Friday spend tracker block, Ad Checks, Pillar, EOD, company events like Art of Asking Questions, or existing calls).
- **One file per person:** `[Name]_[MonDD-DD]_[YYYY].ics`. If you revise one, add `_v2` and tell Paolo to delete the v1 events first.
- **Use a TZID.** Use America/Los_Angeles if you built in Pacific minutes, or America/New_York for Paolo's Eastern build, with a matching VTIMEZONE block.
- **A unique UID per event, a DTSTAMP, and SUMMARY set to the exact event name.** Add a DESCRIPTION for Graphic/Video, pre-calls, trainings, Notes & Documents and Evergreen.
- **Escape commas and semicolons** in text fields. Use CRLF line endings.
- **Validate it before delivering:** parse it with the python `icalendar` library and count the events.
- **Present the files** with present_files, along with the fix list.

**Python skeleton:**
```python
import uuid
VTZ = """BEGIN:VTIMEZONE
TZID:America/Los_Angeles
BEGIN:DAYLIGHT
TZOFFSETFROM:-0800
TZOFFSETTO:-0700
TZNAME:PDT
DTSTART:19700308T020000
RRULE:FREQ=YEARLY;BYMONTH=3;BYDAY=2SU
END:DAYLIGHT
BEGIN:STANDARD
TZOFFSETFROM:-0700
TZOFFSETTO:-0800
TZNAME:PST
DTSTART:19701101T020000
RRULE:FREQ=YEARLY;BYMONTH=11;BYDAY=1SU
END:STANDARD
END:VTIMEZONE"""
def t(m): return f"{m//60:02d}{m%60:02d}00"
def esc(s): return s.replace('\\','\\\\').replace(',','\\,').replace(';','\\;')
L = ["BEGIN:VCALENDAR","VERSION:2.0","PRODID:-//The AD Leaf//Calendar Build//EN","CALSCALE:GREGORIAN","METHOD:PUBLISH",VTZ]
for date, start, end, name, desc in events:      # date like '20261026', minutes from midnight
    L += ["BEGIN:VEVENT", f"UID:{uuid.uuid4()}@theadleaf-calendar", "DTSTAMP:20261026T120000Z",
          f"DTSTART;TZID=America/Los_Angeles:{date}T{t(start)}",
          f"DTEND;TZID=America/Los_Angeles:{date}T{t(end)}", f"SUMMARY:{esc(name)}"]
    if desc: L.append(f"DESCRIPTION:{esc(desc)}")
    L.append("END:VEVENT")
L.append("END:VCALENDAR")
open(path,'w',newline='').write("\r\n".join(L)+"\r\n")
```

---

## 16. THE FIX LIST FORMAT (for blocks already on their calendars)
Write it per person, in the time zone **they** see, grouped by day:
- **DELETE:** duplicates, extra engagement over the rate, blocks that moved elsewhere, cancelled events
- **MOVE:** close-of-day blocks for short days, engagement that collides with calls, S2S blocks that collide with client calls
- **SHORTEN:** Benchmarking to 15, Leads + Checks to 15
- **ADD:** anything Zoho-only that isn't in the .ics

Example: *"Mon and Thu: Ads Check → 1:15 to 1:30, Pillar Role → 2:30 to 2:45, EOD Recap → 2:45 to 3:00 (Eastern)."*

---

## 17. FINAL CHECKLIST BEFORE SENDING ANYTHING
- [ ] No overlaps (except Bible time)
- [ ] Every client call has a 15-min pre-call directly before it
- [ ] Engagement equals the burst rate exactly, with extra recurring ones deleted
- [ ] Leads + Checks, Benchmarking, Evergreen and Handoff Review are 15 min max
- [ ] Buffer and Ad Revision are separate, never right after lunch, and Buffer is on non-consecutive days
- [ ] Graphic/Video has descriptions, none on WFH Wednesday, and none for Maria or Kayla
- [ ] Max 1 Evergreen and 1 Text Doc per person per day
- [ ] Friday: Social Ads → recap → … → Clean Desk → Ad Checks → Pillar → EOD; Bible time is in
- [ ] Notes & Documents ×2, Like & react on Tuesday, Client Calls ×2
- [ ] Week-type blocks are in (Week 1: 45-min reports for non-peptide clients only)
- [ ] Days with fewer than 7 hrs end at the same time Monday to Thursday
- [ ] EOD Recap is last (company trainings can come after)
- [ ] The visual was approved before the .ics went out
- [ ] The fix list is in the person's time zone
- [ ] No calendar for Matheus; his clients are on their new owners' calendars

---

## 18. MISTAKES ALREADY MADE (never repeat them)
- Using pdftotext for the events, or saying "I can't read the PDF." Use Section 2.
- Reading a Pacific PDF as Eastern, or the reverse.
- Giving a specialist a fix list in Pacific.
- Missing duplicated recurring blocks.
- Stretching blocks, like 60-min Social Ads on Paolo's calendar or hour-long filler, to fill time.
- Missing a pre-call because something already sat in that slot. Move the other block.
- Putting Buffer or Ad Revision right after lunch, or combining them.
- Leaving 4 engagement blocks for a client whose rate is 2.
- Giving analytics report blocks to peptide clients.
- Making Graphic/Video blocks for Maria or Kayla, or on WFH Wednesday, or without a description.
- Sending .ics files before the visual was approved.
- Making a downloadable file or artifact for the visual instead of showing it inline.
- Using a client list from memory instead of the newest assignment board.
- Building anything for Matheus.

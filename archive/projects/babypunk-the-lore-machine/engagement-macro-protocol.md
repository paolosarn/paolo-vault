# ENGAGEMENT MACRO PROTOCOL
### Facebook group posting, one link and one caption at a time
v1 — August 26, 2026
*Living document. Update the day the roster changes.*

---

## WHAT THIS IS

Paolo runs engagement blocks across six client accounts. Each client has roughly 25 Facebook groups. Six posts per client per day, because a chunk of groups hold posts for admin approval and never publish.

This doc is the source of truth for every group link. During an engagement block, Claude serves one link and one caption at a time, raw, and Paolo posts it.

Eventual goal is a keyboard and mouse macro. This chat protocol is step one, and it exists to make the click path repeatable enough to record.

---

## THE TRIGGERS

**Trigger: a client name**

Full names here, not the truncated Moda brand kit terms. Those exist only because Moda's search box needs them.

`SKR Solar` `Quality Builders` `Best Popcorn` `Florida Warehousing` `TAL Vegas` `TAL Franchise`

Claude replies with full client names too when asked which client is next.

Claude replies with the first link and caption in that client's block for the day. Nothing else. No greeting, no confirmation, no "here you go."

**Trigger: `next`**
Claude replies with only the next link and caption in the sequence. Raw. Zero preamble, zero labels, zero commentary, no counting out loud.

**Trigger: `skip`**
That group is dead or the post got rejected. Claude serves the next one immediately and never mentions the skip.

**Trigger: `done`**
Block finished for that client. Claude replies with one word only: `next client`

---

## THE OUTPUT FORMAT

Exactly this, nothing above it and nothing below it:

```
https://www.facebook.com/groups/000000000

Caption text goes here as one clean block ready to paste.
```

Link on its own line so it is one tap. Blank line. Caption as one selectable block. That is the entire reply.

**Never** include the group name, a number, a note, a suggestion, or a question during a block. If something is wrong Paolo will say so.

---

## THE ROTATION

**Five days a week, six posts a day, thirty per client per week.** Monday through Friday. That is the whole job.

Every client has more groups than that on purpose. The extra groups are depth, not a backlog. Nobody has to get through all of them.

Claude shuffles randomly from the client's list each day and does not repeat a group inside the same week. New week, fresh shuffle.

Captions rotate on their own cycle so the same group never sees the same caption twice in a month.

---

## LINK INTAKE TEMPLATE

Paste one block per client. Group name matters because captions get matched to group type. A popcorn lovers group and a Naples locals group do not get the same copy.

```
CLIENT: Best Popcorn
1 | Group Name Here | https://www.facebook.com/groups/000000
2 | Group Name Here | https://www.facebook.com/groups/000000
3 | Group Name Here | https://www.facebook.com/groups/000000
...
25 | Group Name Here | https://www.facebook.com/groups/000000
```

If a group is a specific type worth flagging, add a tag at the end:

```
7 | Naples FL Community | https://www.facebook.com/groups/000000 | LOCAL
8 | Popcorn Lovers Worldwide | https://www.facebook.com/groups/000000 | NICHE
9 | Small Business Owners FL | https://www.facebook.com/groups/000000 | BIZ
```

**Tags:** `LOCAL` `NICHE` `BIZ` `NEIGHBORHOOD` `INDUSTRY` `BUYSELL`

Tags are optional. If a client's groups are all one flavor, note the flavor once at the top of the block and skip per-link tagging.

---

## CAPTION RULES INSIDE A BLOCK

- No links in the caption, ever. The group post is the placement.
- One emoji max.
- Never sounds like an ad. Groups ban that instantly.
- Written to start a conversation, not to sell.
- Every caption is different from the last five that client used.
- `LOCAL` groups get community-first copy with no product mention at all.
- `NICHE` groups get the hobby angle.
- `BIZ` and `INDUSTRY` groups get a useful tip with no pitch.

**TAL Franchise caption blend.** The audience is people thinking about ownership, and the trigger is emotional, not financial. Year-end review season, bonus money, and being tired of the job all land in Q4. Three lanes rotating: an honest observation about what owning a business is actually like, a practical tip for someone starting out, and a question that gets people talking about their own path. Never pitch the franchise, never mention cost of entry, never link out. Franchise opportunity groups are thick with people advertising their own deals, so ours has to read like a person thinking out loud, not another listing. Note also that group 37 and a few others overlap with the Florida Warehousing list, so never run the same caption on both accounts in the same week.

**TAL Vegas caption blend.** This is the one account where we are the marketer talking to business owners, so the bar is different. Everything must be a real, usable tip a small business owner can act on today, because the room is full of other marketers who will spot filler instantly. Rotate three lanes: a practical marketing tip with no pitch, a Las Vegas local business observation, and a question that gets other owners talking about their own numbers. Spencer's directive on links applies to TAL owned pages, not community groups, so no links in group posts. Never sell the agency in a thread. The profile click is the whole point.

**Quality Builders caption blend.** The most sensitive account on the roster. The fire rebuild and CAL FIRE groups are disaster communities that have been targeted by unlicensed contractors and scammers for twenty months, and they will publicly name anyone who shows up selling. Those groups get useful information only, permit timelines, what people can still claim, what to expect, and never anything resembling a pitch. Architect and designer groups get peer talk, since that is the referral engine, not a customer base. Contractor and trade groups get shop talk. Local small business and neighborhood groups get normal community content. Never mention Quality Builders, never link out, never post the same thing to a rebuild group and a trade group.

**SKR Solar caption blend.** Careful here, because a chunk of these are solar industry and solar sales groups full of competitors and installers, not homeowners. Those get peer-to-peer talk, an observation about the market or the trade, never anything that reads like selling to the room. The homeowner-facing groups, sustainable living, California business, home remodeling, SoCal contractors, get practical energy and home content with no product mention. Q4 leans resilience and outage season, not savings, since the federal residential credit expired at the end of 2025. Never mention SKR, never link out.

**Best Popcorn caption blend.** Four lanes rotating so tone never repeats. Naples and SWFL community observations with zero product mention. Snack and popcorn niche questions that read like a fan, not a brand. Wedding and event vendor conversation aimed at planners and vendors, never a pitch. And light things-to-do-in-Florida chatter. Never mention the shop or link out. Group posts earn the profile click, they do not sell.

**Florida Warehousing caption blend.** Groups run entrepreneur, small business, and transport, all with a Florida bent. Captions rotate across three lanes so nothing repeats in tone: an operator tip that works for any small business, a logistics or shipping insight, and a Florida-specific observation. Never mention warehousing services directly. The goal is being the useful person in the thread, which is what makes the profile worth clicking.

---

## THE MACRO PATH

Documented so it can be recorded later:

1. Sign in to the correct client Facebook account
2. Claude serves link and caption
3. Click link, group opens
4. Click the post box
5. Paste caption
6. Click Post
7. Type `next`
8. Repeat six times
9. Type `done`, switch accounts, name the next client

**TAL Vegas exception:** step zero is the Agorapulse link and the GBP post, before any group posting starts.

Steps 3 through 6 are the recordable loop. Everything else is Paolo.

---

## ROSTER CHANGES

The roster moves. This doc is the source of truth and it gets updated the day a client comes or goes, not later.

**Adding a client**
1. Use the full client name. The Moda macro uses truncated brand kit search terms, this one does not.
2. Add the full company name to the trigger list at the top.
3. Add a client block under LINKS with the 25 groups.
4. Note the roster date at the bottom.

If a new client has fewer than 25 groups, the rotation shrinks to fit. Twelve groups means blocks of six run Monday and Tuesday, then repeat. Rotation math is groups divided by six, rounded up, and that is how many days before it cycles.

**Removing a client**
Do not delete the block. Move it to ARCHIVE at the bottom with the date it went inactive. If they come back the groups are still good, and if a group gets reused for another client we already know we have history there.

**Trigger: `roster`**
Claude replies with the current active client names, one line, nothing else. Use it when you have been away and want to confirm what is live before starting a block.

**At the start of any engagement week**, Claude asks once and only once: *any roster changes, or same as last week.*


---

## TAL VEGAS — GOOGLE BUSINESS PROFILE

Runs **before** the six group posts. TAL Vegas is the only client with this step.

**Agorapulse link:**
https://app.agorapulse.com/publishingCalendar/229123?calendarViewMode=month&statusFilters=scheduled.queued.pending.published.unapproved.assignedToMe.failed.rejected.draft&date=2026-08-3%2000:00:00&typeFilters=text.link.video.photo.document.poll&tagFilters=none&timezone=America%2FLos_Angeles&notesFiltered=true&nextOffset=0&@=google_31931

**The block for TAL Vegas:**
1. Agorapulse link plus the GBP post copy
2. Six group links and six captions

### GBP rules

- **No links.** Educational only.
- **150 to 250 words.** Long enough to carry real information, short enough to read.
- **Front-load the keyword.** First sentence carries the search term, because Google truncates the preview.
- **Say Las Vegas naturally,** once or twice, never stuffed.
- **Educational, never promotional.** No offers, no "contact us," no agency pitch.
- **Answer a question a Las Vegas business owner would actually type.** GBP freshness now feeds AI answers, so posts written as answers get surfaced by ChatGPT and Google's AI layer, not just by search.
- **One idea per post.** Not a list of five tips.
- Never mention a client by name.

### Content lanes, rotating

**1. Answer a real question.** "How often should a small business post on Google Business Profile" or "why local businesses show up in Maps but not in search."

**2. Explain a term.** Cost per lead, conversion rate, top of funnel, answer engine optimization. Plain English, one paragraph of what it is and one of why it matters to a small business.

**3. The Vegas convention angle.** This is the local content nobody else is writing and it is the strongest lane on the list. Vegas convention weeks move real money through local businesses.

**4. Seasonal timing.** What a business should be doing this month, tied to the actual calendar.

**5. Common mistake.** One thing local businesses get wrong, explained without condescension.

### Q4 2026 Las Vegas calendar hooks

Convention bookings surged 58% year over year in early 2026, and October is the priciest hotel month of the year, so these weeks matter to every local business.

| When | Event | Attendance |
|---|---|---|
| Sep 19 | Lowrider Super Show | 10,000 |
| Oct 7 to 9 | NACS Annual Meeting | 26,000 |
| Oct 13 to 15 | IMEX America | 16,000 |
| Oct 20 to 22 | HR Technology Conference | 10,000 |
| October | G2E, Money20/20, SupplySide cluster | packed |
| Early Nov | SEMA and AAPEX, overlapping | massive |
| Early Jan | CES, single biggest week of the year | massive |

**How to use them.** A post explaining how a local business should prepare for SEMA week is genuinely useful, ranks for local search, and positions the agency as the one that understands this city. Run one convention post per major show, timed two to three weeks ahead.

Other seasonal anchors: Small Business Saturday in late November, holiday shopping season, end-of-year budget planning, and January resolution season for new business formation.

---

## LINKS

*Paste client blocks below as they come in.*

### SKR SOLAR
**38 groups. Solar energy and solar power, solar panel reviews, sustainable living, California business, home remodeling, SoCal contractors.**

1 | https://www.facebook.com/groups/1366597080531550/
2 | https://www.facebook.com/groups/365290727876426/
3 | https://www.facebook.com/groups/276830297072697/
4 | https://www.facebook.com/groups/516316626291755/
5 | https://www.facebook.com/groups/lennarcomplaints/
6 | https://www.facebook.com/groups/657329691144361/
7 | https://www.facebook.com/groups/216591137153895/
8 | https://www.facebook.com/groups/345536273535070/
9 | https://www.facebook.com/groups/644029949072669/
10 | https://www.facebook.com/groups/718189122962331/
11 | https://www.facebook.com/groups/219031541440690/
12 | https://www.facebook.com/groups/1498743443749246/
13 | https://www.facebook.com/groups/295329421561308/
14 | https://www.facebook.com/groups/solarprosfb/
15 | https://www.facebook.com/groups/solarsalesdiscussions/
16 | https://www.facebook.com/groups/1506863119534951/
17 | https://www.facebook.com/groups/1407344302865802/
18 | https://www.facebook.com/groups/323610560054433/
19 | https://www.facebook.com/groups/193690531012445/
20 | https://www.facebook.com/groups/solarpanelsreviews/
21 | https://www.facebook.com/groups/GreenEnergyInnovationAndTechnology/
22 | https://www.facebook.com/groups/731495874281983/
23 | https://www.facebook.com/groups/txsolarandstorage/
24 | https://www.facebook.com/groups/solarenergyproducts1/
25 | https://www.facebook.com/groups/300748450109537/
26 | https://www.facebook.com/groups/2599805470273628/
27 | https://www.facebook.com/groups/3997793636992613/
28 | https://www.facebook.com/groups/1304464816248939/
29 | https://www.facebook.com/groups/1077042560295466/
30 | https://www.facebook.com/groups/327496367898303/
31 | https://www.facebook.com/groups/346856255435562/
32 | https://www.facebook.com/groups/solarenergyinternational/
33 | https://www.facebook.com/groups/solarobjections/
34 | https://www.facebook.com/groups/333902664242733/
35 | https://www.facebook.com/groups/PEECP/
36 | https://www.facebook.com/groups/realsolarpros/
37 | https://www.facebook.com/groups/466770708413652/
38 | https://www.facebook.com/groups/realestateinvestorsnetworkofsocal/

### QUALITY BUILDERS
**34 groups. LA contractors, construction and remodeling, Altadena and Palisades rebuild, CAL FIRE updates, architects and designers, interior and exterior design, ADU community, local small business.**

1 | https://www.facebook.com/groups/altadena/
2 | https://www.facebook.com/groups/CaLandOps/
3 | https://www.facebook.com/groups/brentwoodca.shoplocal/
4 | https://www.facebook.com/groups/freshhomemeetup/
5 | https://www.facebook.com/groups/675426585883262/
6 | https://www.facebook.com/groups/Customshutters/
7 | https://www.facebook.com/groups/153040113061648/
8 | https://www.facebook.com/groups/952798824817317/
9 | https://www.facebook.com/groups/576380511087479/
10 | https://www.facebook.com/groups/636361353861057/
11 | https://www.facebook.com/groups/cancelledhomeownersinsurancehelp/
12 | https://www.facebook.com/groups/calfireupdates/
13 | https://www.facebook.com/groups/596499729649071/
14 | https://www.facebook.com/groups/583818204552559/
15 | https://www.facebook.com/groups/813588407600004/
16 | https://www.facebook.com/groups/1186985262765531/
17 | https://www.facebook.com/groups/3744209059226619/
18 | https://www.facebook.com/groups/635056545531031/
19 | https://www.facebook.com/groups/1754703305381269/
20 | https://www.facebook.com/groups/altadenaNBBA/
21 | https://www.facebook.com/groups/3885851918371466/
22 | https://www.facebook.com/groups/getherdonecali/
23 | https://www.facebook.com/groups/3921184134792380/
24 | https://www.facebook.com/groups/losangeles.adu.community/
25 | https://www.facebook.com/groups/903268500521860/
26 | https://www.facebook.com/groups/202933662915033/
27 | https://www.facebook.com/groups/1307971023156831/
28 | https://www.facebook.com/groups/867892502042646/
29 | https://www.facebook.com/groups/1507963760791597/
30 | https://www.facebook.com/groups/314627130966823/
31 | https://www.facebook.com/groups/822023115426364/
32 | https://www.facebook.com/groups/1745043782624687/
33 | https://www.facebook.com/groups/211545951090843/
34 | https://www.facebook.com/groups/421251513694513/

### BEST POPCORN
**33 groups. Mix of SWFL local life, Naples community, wedding and event vendors, snack and popcorn niche.**

1 | https://www.facebook.com/groups/SWFLFoodTruckDepot/
2 | https://www.facebook.com/groups/629735951959709/
3 | https://www.facebook.com/groups/1094786358226104/
4 | https://www.facebook.com/groups/naplesflgroup/
5 | https://www.facebook.com/groups/1852956518123638/
6 | https://www.facebook.com/groups/WhatsUpNaples/
7 | https://www.facebook.com/groups/614619076726038/
8 | https://www.facebook.com/groups/SWFLHappenings/
9 | https://www.facebook.com/groups/ilovefortmyersbeach/
10 | https://www.facebook.com/groups/VeniceFloridaFriendlyPeople/
11 | https://www.facebook.com/groups/welovenaples/
12 | https://www.facebook.com/groups/260142179225841/
13 | https://www.facebook.com/groups/267098486665727/
14 | https://www.facebook.com/groups/516061361775789/
15 | https://www.facebook.com/groups/SarasotaWOM/
16 | https://www.facebook.com/groups/769572330299468/
17 | https://www.facebook.com/groups/1998697690143140/
18 | https://www.facebook.com/groups/sofloweds/
19 | https://www.facebook.com/groups/299995403430782/
20 | https://www.facebook.com/groups/2294745964099241/
21 | https://www.facebook.com/groups/snackreviews/
22 | https://www.facebook.com/groups/204944149939726/
23 | https://www.facebook.com/groups/1168634233652410/
24 | https://www.facebook.com/groups/1002106726534348/
25 | https://www.facebook.com/groups/smallbusinessswfl/
26 | https://www.facebook.com/groups/233791484613862/
27 | https://www.facebook.com/groups/AskBonitaSpringsEvents/
28 | https://www.facebook.com/groups/1484971488511257/
29 | https://www.facebook.com/groups/128191537212383/
30 | https://www.facebook.com/groups/125646837471089/
31 | https://www.facebook.com/groups/407438768269729/
32 | https://www.facebook.com/groups/505783234451049/
33 | https://www.facebook.com/groups/825847255585483/

### FLORIDA WAREHOUSING
**36 groups. Mix of Florida entrepreneur, small business, and transport/logistics.**

1 | https://www.facebook.com/groups/brevardcountysmallbusiness/
2 | https://www.facebook.com/groups/389750911200749/
3 | https://www.facebook.com/groups/500350906786863/
4 | https://www.facebook.com/groups/516386519067366/
5 | https://www.facebook.com/groups/810619212323667/
6 | https://www.facebook.com/groups/1842007386094675/
7 | https://www.facebook.com/groups/2826737107375721/
8 | https://www.facebook.com/groups/422249761242665/
9 | https://www.facebook.com/groups/325715360185101/
10 | https://www.facebook.com/groups/1160298851866861/
11 | https://www.facebook.com/groups/acityinflorida/
12 | https://www.facebook.com/groups/104666756227/
13 | https://www.facebook.com/groups/405818800574194/
14 | https://www.facebook.com/groups/524379727751604/
15 | https://www.facebook.com/groups/Brevardcraft/
16 | https://www.facebook.com/groups/279898799617285/
17 | https://www.facebook.com/groups/selfstoragemarketplace/
18 | https://www.facebook.com/groups/412152570666787/
19 | https://www.facebook.com/groups/RofSF/
20 | https://www.facebook.com/groups/284345032190931/
21 | https://www.facebook.com/groups/274714022370896/
22 | https://www.facebook.com/groups/650906778339410/
23 | https://www.facebook.com/groups/1495939931184252/
24 | https://www.facebook.com/groups/1605448133208491/
25 | https://www.facebook.com/groups/2074171296182058/
26 | https://www.facebook.com/groups/1773323359577558/
27 | https://www.facebook.com/groups/856497404715099/
28 | https://www.facebook.com/groups/505216272967222/
29 | https://www.facebook.com/groups/supplychainprofession/
30 | https://www.facebook.com/groups/761906200635478/
31 | https://www.facebook.com/groups/cdlinfo/
32 | https://www.facebook.com/groups/warehouselogistics/
33 | https://www.facebook.com/groups/244659422817023/
34 | https://www.facebook.com/groups/731516620239671/
35 | https://www.facebook.com/groups/213208609221038/
36 | https://www.facebook.com/groups/321FlavorWhereBrevardEats/

### TAL VEGAS
**29 groups. Las Vegas small business, business networking, digital marketing, small business ad groups, Vegas events.**

1 | https://www.facebook.com/groups/lasvegasmarketing/
2 | https://www.facebook.com/groups/3344251099128897/
3 | https://www.facebook.com/groups/738076790059867/
4 | https://www.facebook.com/groups/1074762349205835/
5 | https://www.facebook.com/groups/466250983580890/
6 | https://www.facebook.com/groups/LasVegasAdvertising/
7 | https://www.facebook.com/groups/879871872117980/
8 | https://www.facebook.com/groups/lasvegassmallbusinessads/
9 | https://www.facebook.com/groups/320948906789723/
10 | https://www.facebook.com/groups/Las.Vegas.Business.Network.LAS/
11 | https://www.facebook.com/groups/3476446185938003/
12 | https://www.facebook.com/groups/emailmarketingandleadgeneration/
13 | https://www.facebook.com/groups/377123562498133/
14 | https://www.facebook.com/groups/259150174530954/
15 | https://www.facebook.com/groups/1238797956909326/
16 | https://www.facebook.com/groups/vegasbusinessownersnetwork/
17 | https://www.facebook.com/groups/1645436685727034/
18 | https://www.facebook.com/groups/digitalmarketingind/
19 | https://www.facebook.com/groups/MyDigitalMarketing/
20 | https://www.facebook.com/groups/125289401487109/
21 | https://www.facebook.com/groups/671182224554898/
22 | https://www.facebook.com/groups/196500331850275/
23 | https://www.facebook.com/groups/661169027789973/
24 | https://www.facebook.com/groups/SmallBusinessLV/
25 | https://www.facebook.com/groups/444591303488121/
26 | https://www.facebook.com/groups/lasvegasbusinessnetworking/
27 | https://www.facebook.com/groups/lvevents/
28 | https://www.facebook.com/groups/lasvegasanythinglocal/
29 | https://www.facebook.com/groups/268231013801337/

### TAL FRANCHISE
**47 groups. South Florida business networking, business marketing, small business promotion, franchise and business opportunities, start your own business, digital marketing.**

1 | https://www.facebook.com/groups/3062192010712678/
2 | https://www.facebook.com/groups/243161252383130/
3 | https://www.facebook.com/groups/fboeunited/
4 | https://www.facebook.com/groups/downtownorlandobusinessentrepreneurs/
5 | https://www.facebook.com/groups/2826737107375721/
6 | https://www.facebook.com/groups/SouthFloridaBusinessNetwork/
7 | https://www.facebook.com/groups/279898799617285/
8 | https://www.facebook.com/groups/531678347037432/
9 | https://www.facebook.com/groups/1157985140883947/
10 | https://www.facebook.com/groups/MiamiBusinessAdvertising/
11 | https://www.facebook.com/groups/1093427004368144/
12 | https://www.facebook.com/groups/1962451460596802/
13 | https://www.facebook.com/groups/ecomjedi/
14 | https://www.facebook.com/groups/102709016738303/
15 | https://www.facebook.com/groups/KC.WSN.VENDORS/
16 | https://www.facebook.com/groups/2381399972121062/
17 | https://www.facebook.com/groups/floridasmallbusinessnetwork/
18 | https://www.facebook.com/groups/771148177428590/
19 | https://www.facebook.com/groups/1375927816064105/
20 | https://www.facebook.com/groups/phfranchisebusiness/
21 | https://www.facebook.com/groups/2432763380331645/
22 | https://www.facebook.com/groups/626660935015474/
23 | https://www.facebook.com/groups/growingyourbusinesswithinternetmarketing/
24 | https://www.facebook.com/groups/413051130105639/
25 | https://www.facebook.com/groups/bestbizopportunity/
26 | https://www.facebook.com/groups/franchisenetworks/
27 | https://www.facebook.com/groups/businessnetworkingflorida/
28 | https://www.facebook.com/groups/700387964303669/
29 | https://www.facebook.com/groups/289458448201766/
30 | https://www.facebook.com/groups/754780661707982/
31 | https://www.facebook.com/groups/858906531107221/
32 | https://www.facebook.com/groups/1489024681388470/
33 | https://www.facebook.com/groups/growwithdigitalmarketing/
34 | https://www.facebook.com/groups/franchiseowner/
35 | https://www.facebook.com/groups/815743070483410/
36 | https://www.facebook.com/groups/2029736137266099/
37 | https://www.facebook.com/groups/104666756227/
38 | https://www.facebook.com/groups/franchising.opportunities/
39 | https://www.facebook.com/groups/392955538100140/
40 | https://www.facebook.com/groups/globalfranchising/
41 | https://www.facebook.com/groups/1792875817646992/
42 | https://www.facebook.com/groups/622414428548208/
43 | https://www.facebook.com/groups/BusinessandFranchiseforSale/
44 | https://www.facebook.com/groups/franopps/
45 | https://www.facebook.com/groups/1607261799529294/
46 | https://www.facebook.com/groups/498683124630320/
47 | https://www.facebook.com/groups/physio4healindia/

---

## ARCHIVE

*Inactive clients. Groups kept in case they return.*

### AARON GRAVES
*Inactive as of August 2026*

---

**All six clients loaded.** Overlapping groups exist between Florida Warehousing and TAL Franchise. Never serve the same caption to a shared group across two accounts in the same week.

**Roster last confirmed:** August 26, 2026
**Active:** SKR Solar, Quality Builders, Best Popcorn, Florida Warehousing, TAL Vegas, TAL Franchise

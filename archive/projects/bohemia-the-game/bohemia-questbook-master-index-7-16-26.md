# BOHEMIA QUESTBOOK — MASTER INDEX
Generated 7/16/26. THE ENTRY POINT. Read this file first in any new session before touching the questbook.

## THE OUTPUTS FOLDER HAS TWO SEPARATE TRACKS — DO NOT CONFUSE THEM
1. BOHEMIA_QUESTBOOK_##_*.md  = RESEARCH (this index). Teardowns of OTHER games' quests. 124 files.
2. BOHEMIA_QUEST_0##_*.md     = PRODUCTION. Bohemia's OWN written quests. 53 files, 13,850 lines, 132,215
   words, numbered 1-53 with no gaps or collisions (verified 7/16/26). Plus BOHEMIA_QUEST_VAULT.md,
   BOHEMIA_QUEST_BIBLE_INDEX.md, BOHEMIA_QUEST_PRODUCTION_LAW_7_10_26.md. This track is PARKED until Paolo
   explicitly reactivates it. It is NOT research and must never be folded into the questbook compile.

## WHAT THIS IS
124 research deep-dives into the craft of great RPG quests, torn down for parts and ported to Bohemia
systems. Reference material only. Paolo does not read these; Claude reads them. No Bohemia quest content is
written in any questbook file (Bohemia's own quests live in BOHEMIA_QUEST_001-053 + BOHEMIA_QUEST_VAULT.md,
a separate track).

## THE NUMBERS
- 124 files, 29,797 lines, ~410,000 words, 2.9 MB
- 56 are INDIVIDUAL-QUEST deep-dives (the current standing directive, files ~95-124 plus extractions)
- 67 are older WHOLE-GAME teardowns (files ~01-94), still live as a mining pool
- 1 is an ENGINE/production file (#114, the Yakuza substory factory)
- Plus 2 research addenda (see ADDENDA below)

## FORMAT (every individual-quest file)
Header (game, studio, quest) -> ## 0 CORE IDEA -> ## 1 FULL EVENT FLOW (stage by stage) ->
## 2 HONEST FLAWS (banked) -> ## 3 WHY IT WORKS (W1-W10, EXACTLY 10 craft points) ->
## 4 BOHEMIA PORTS (tied to Bohemia systems, cross-referenced to other questbooks) -> SOURCES (heavy,
with FUTURE deeper-pull notes). ~320-420 lines each.
BUILD METHOD: web_search -> bash heredoc -> verify md5 + wc -l + `grep -cE '^W[0-9]+\.'` (MUST equal 10;
the craft-point gate catches truncation) -> cp to outputs -> present_files -> closing message to Paolo.

## KNOWN NUMBERING FACTS (do not "fix" without reading this)
- #40 SINNERMAN and #122 SINNERMAN are the same quest. #40 is an early thin pass; **#122 supersedes it.**
- #79 COME FLY WITH ME and #123 COME FLY WITH ME are the same quest. #79 is an early thin pass;
  **#123 supersedes it.**
- #102 was ONCE two files (NOCTURNE_OP55N1 + EMIL_UNDERGROUND_FACILITY). The EMIL file was LOST from
  outputs and was RECOVERED VERBATIM FROM /mnt/transcripts/ on 7/16/26 and renumbered **#124**. The
  collision no longer exists. See INCIDENT below.
- Files are numbered 1-124 with NO gaps and NO collisions as of 7/16/26.
- Files 01-16 run 11-13 craft points (early format). Everything from #17 on runs exactly 10.

## INCIDENT LOG — THE #102 LOSS (7/16/26)
A carried-forward session note recorded "two files at #102, fix the collision at compile." That note was
WRONG in the most dangerous way: it described a COLLISION when the reality was a LOSS, and deferring it to
"compile" meant nobody looked. Audit on 7/16 found only ONE #102 on disk. Transcript grep
(/mnt/transcripts/2026-07-16-14-50-49-*.txt) proved the EMIL file had been built, verified at 10 craft
points, copied to outputs, and presented. It was gone anyway. Full text was recovered from the logged
heredoc in the transcript and re-shipped as #124.
LESSONS, BANKED:
1. NEVER-LOSE-FILES LAW works. The transcript is the only real memory. It paid for itself here.
2. A deferred fix ("at compile") is a fix that never happens. Fix on discovery.
3. Same-number-different-filename does NOT collide at the filesystem level, so it silently survives until
   someone counts. **Audit by NUMBER, not by filename.**
4. Never trust a carried note about file state over `ls`.

## THE FILES

### INDIVIDUAL-QUEST DEEP DIVES (the current directive)
| # | Quest | Game | Lines |
|---|-------|------|-------|
| 95 | The Last Wish | The Witcher 3 | 320 |
| 96 | Priority: Tuchanka / Mordin | Mass Effect 3 | 243 |
| 97 | Investigate Doomed Commercial Area | Disco Elysium | 278 |
| 98 | Isidor's Body | Pathologic 2 | 371 |
| 99 | The Ghost Haunts at Midnight (Ocean House) | VtM: Bloodlines | 315 |
| 100 | Vault City Citizenship | Fallout 2 | 341 |
| 101 | Reilly's Rangers | Fallout 3 | 338 |
| 102 | Nocturne Op. 55 N. 1 | Cyberpunk 2077 | 323 |
| 103 | The Purification | Oblivion | 334 |
| 104 | Vault 11 | Fallout: New Vegas | 378 |
| 105 | The Sierra Madre Vault | FNV: Dead Money | 376 |
| 106 | Mysterious Ways | Kingdom Come: Deliverance | 369 |
| 107 | The Londoners Arc | Frostpunk | 418 |
| 108 | Elisa Katsenja | Papers, Please | 325 |
| 109 | Pay Ethan's Tab | Citizen Sleeper | 361 |
| 110 | The Cannibal Cage | Kenshi | 379 |
| 111 | The Quantum Moon | Outer Wilds | 361 |
| 112 | The Hanged Man | Disco Elysium | 414 |
| 113 | Isidor's List / The Bound | Pathologic 2 | 379 |
| 114 | The Substory Engine (ENGINE FILE, not a quest) | Yakuza 0 | 374 |
| 115 | The Coin Toss | SOMA | 392 |
| 116 | The 'Ton Hotel Raid | Deus Ex | 357 |
| 117 | Papyrus | Undertale | 323 |
| 118 | Angela's Staircase | Silent Hill 2 | 364 |
| 119 | Mikhaila's Father | Prey (2017) | 339 |
| 120 | Deionarra | Planescape: Torment | 343 |
| 121 | Legion: A House Divided | Mass Effect 2 | 359 |
| 122 | Sinnerman (supersedes #40) | Cyberpunk 2077 | 353 |
| 123 | Come Fly With Me (supersedes #79) | Fallout: New Vegas | 375 |
| 124 | The Underground Facility (Emil) — RECOVERED | NieR Replicant | 355 |

Earlier individual-quest-shaped files also live at #01-04, #07, #09-12, #14, #16, #40, #62-63, #68, #70-79.

### WHOLE-GAME TEARDOWNS (the mining pool — extract their single best quest)
01 Bloody Baron (Witcher 3) · 02 Beyond the Beef (FNV) · 03 There Stands the Grass / Vault 22 (FNV) ·
04 The Whispering Hillock (Witcher 3) · 05 Disco Elysium model + The Tribunal · 06 Suicide Mission +
Loyalty (ME2) · 07 Whodunit? (Oblivion) · 08 Kingdom Come immersive-sim quest · 09 Dream On / Peralez
(CP2077) · 10 I Know You / Strange Man (RDR) · 11 Anju & Kafei (Majora's Mask) · 12 What Can Change the
Nature of a Man? (Planescape) · 13 Yakuza substory model · 14 Lady Boyle's Last Party (Dishonored) ·
15 Escape from Fort Joy + surfaces (DOS2) · 16 The Nightsong / Shadowheart (BG3) · 17 Four-pillar mission
(Deus Ex HR/MD) · 18 Knowledge-as-progression (Outer Wilds) · 19 The Deduction Engine (Obra Dinn) ·
20 The Golden Rule (Forgotten City) · 21 You Can't Save Everyone (Pathologic 2) · 22 Side quests as
philosophical despair (NieR: Automata) · 23 The no-marker questline (Elden Ring) · 24 The Reactivity Engine
(Alpha Protocol) · 25 Favor & Wrath (Tyranny) · 26 The Unsolvable Accusation (Pentiment) · 27 Illusion of
choice (Spec Ops) · 28 Mercy as a mechanic (Undertale) · 29 The Book of Laws (Frostpunk) · 30 Civilian
perspective (This War of Mine) · 31 The Iron Cage (Papers, Please) · 32 You Are the Villain (KOTOR) ·
33 Would You Kindly (BioShock) · 34 The coin toss is a lie (SOMA) · 35 The town as psyche (Silent Hill 2) ·
36 The betraying guide-voice (Portal) · 37 Directions, not markers (Morrowind) · 38 Choice-chance-consequence
(Fallout 1&2) · 39 Haunted house + clan reactivity (Bloodlines) · 40 Sinnerman (SUPERSEDED by #122) ·
41 Stress & affliction (Darkest Dungeon) · 42 The Origin story (DA:O) · 43 The party as a powder keg (BG2) ·
44 The AI storyteller (RimWorld) · 45 Losing is Fun (Dwarf Fortress) · 46 The dynasty simulator (CK3) ·
47 Death as progression (Hades) · 48 The Nemesis System (Shadow of Mordor) · 49 The heir roguelite (Rogue
Legacy) · 50 New Game Plus (Chrono Trigger) · 51 You start as nobody (Gothic) · 52 Deckbuilding roguelite
(Slay the Spire) · 53 Mechanics wedded to meta-horror (Inscryption) · 54 Pure deduction (Golden Idol) ·
55 The pure sandbox (Kenshi) · 56 Handwritten story through deep sim (Caves of Qud) · 57 Metafiction horror
(DDLC) · 58 Mental illness from the inside (Hellblade) · 59 Assist Mode (Celeste) · 60 Perfect information
(Into the Breach) · 61 The bottom-up rise (Mount & Blade) · 62 The Phasmid ending (Disco Elysium) ·
63 Judy + the endings (CP2077) · 64 Is the system itself unjust? (Mask of the Betrayer) · 65 Dice, clocks &
a decaying body (Citizen Sleeper) · 66 Fuel, terror & a legacy (Sunless Sea) · 67 The first generational
saga (Phantasy Star III) · 68 The pilgrimage + refuse the cycle (FFX) · 69 A whole life, birth to fatherhood
(Dragon Quest V) · 70 The Faustian pact (Hearts of Stone) · 71 Ranni's questline (Elden Ring) · 72 Let go,
begin again (Dead Money) · 73 Arthur Morgan (RDR2) · 74 The prophecy might be a lie (Morrowind main quest) ·
75 The Dark Brotherhood (Skyrim) · 76 Shadowheart (BG3) · 77 Phantom Liberty (CP2077) · 78 Tranquility Lane
(Fallout 3) · 79 Come Fly With Me (SUPERSEDED by #123) · 80 Final Fantasy XII · 81 Final Fantasy Tactics ·
82 Vagrant Story · 83 Ultima VII · 84 Dragon's Dogma · 85 S.T.A.L.K.E.R. · 86 Arcanum · 87 Outward ·
88 Project Zomboid · 89 Death Stranding · 90 Subnautica · 91 Dark Souls · 92 Bloodborne · 93 Rust ·
94 EVE Online

### ADDENDA (research, not teardowns)
- BOHEMIA_ADDENDUM_QUEST_CRAFT_RESEARCH_7_13_26.md
- BOHEMIA_ADDENDUM_BEST_QUESTS_COLLECTION_7_13_26.md

## THE THEME — CROSS-CUTTING FINDINGS (the actual payload)

### AMALGAMATION
Built to HELP; harm is structural, not malicious. The uploaded dead as legal loophole and as a PRODUCT with
a maintenance drug and a repossession clock (Q109 Citizen Sleeper, Q102 Mikoshi, Q115 SOMA). SOMA = the most
direct interior. Q120 Deionarra = the dead person ENGINEERED to be useful (love as a component). Q122
Sinnerman = the MARKET that produces data-portraits (a corp buys a man's filmed death). Q121 A House Divided
= the GROWTH MODEL (folding converted minds + memories into a collective, flagged as a future problem while
called virtuous). Q124 Emil = the trauma that is a SPEC SHEET (his shame is a failsafe someone installed).
The uploaded dead can leave a CURRICULUM (Q111 Outer Wilds) or an unexplained LIST OF NAMES (Q113).
SPECTRUM: Solanum (Q111, delighted to see you) / Simon (Q115, devastated to be left behind) / Deionarra
(Q120, devastated and used).

### THE FOLD / INHERITANCE
Inheritance is a DEBT, an ACCUSATION, a corpse (Q98), or a LIST OF CHILDREN with no reason given (Q113).
Best ending: next gen isn't blood; the house fills with people the ancestor protected (Q113).
Respawn/succession as a degenerative disease you cannot audit (Q120).

### [READ] / RECORDED-VS-UNRECORDED
The RECORD holds reality in place (Q111 photograph = the ceiling). It NEEDS A FLOOR — a minimum truth
everyone gets — proven by Q112 (Legendary check), Q120 (stat gate 11 CHA/12 INT), Q118 (invisible knife
counter), Q123 (Speech 50). The record admits its own gaps (Q112 autopsy N/A; Q118 per-person world).
Evidence isn't proof until said aloud (Q112). Key detail buried in a joke (Q112). Query the uploaded dead by
workshopping wording (Q115). Truth as a two-button PLAY/DELETE decision made alone (Q119). The record should
NOT always contain the motive (Q122). The truth option unlocks only once you know enough to be angry (Q123).
[READ] AS LEVEL DESIGN: the dungeon is his mind, every document a memory returning (Q124).

### CONSCIENCE SYSTEM — FINAL
NO KARMA BAR. Proven necessary by Q121: put "+30 PARAGON" on a button and the dilemma becomes a build
decision. Consequence as RELATIONSHIPS. Mercy as a line item costing a named person's heat (Q108). The
humane option priced out by arithmetic (Q107, Q113). Passing a skill check that is the wrong answer (Q105,
Q106). A choice the game hands you and scores nothing (kill your copy, Q115). Optimal play is the cruel
option (Q120 lie, Q122 participate). Favor with an ideological price tag (Q112). The game REMOVES THE VERB
(Q118, Q122, Q123). Loot that is an accusation (the unrecyclable ring, Q119). The honest kind answer that
DETONATES (Q123). The quest that succeeds completely and ruins the client (Q124).

### SURVIVAL ACCOUNTING / MEDICINE
Coups fought over food/water/power (Q104, Q107). When a dynast loses, WHERE do they wake up (Q110, Q114).
Medicine as a real-time clock; the pharmacy through the wound (Q119). All-at-once triage of finite medicine
(Q113). The miracle assembled from retail inventory (Q123 — fuel inside gift-shop toys).

### PACIFIST LAW
Final boss beaten by his own greed (Q105). Win by becoming an absence (Q109). Travel by refusal in the dark
(Q111). The scariest enemy cannot run, so every fight is consent; rob him asleep (Q114). A boss who cannot
kill you and spares you first (Q117). Surrender as the winning move; hide in a closet (Q116). Drawing a
weapon FAILS the objective (Q106). Mercy shows up in the PASSENGER MANIFEST (Q123 — spared enemies become
passengers). The enemy faction LEAVES if you fix their logistics (Q123 Stealth Boys).

### FACTIONS-ARE-CHARACTERS (validates 13)
A community that gave its atrocity a PROCEDURE (Q104). People you saved who organize against you (Q107). A
monstrous-but-internally-consistent faction (Q110). An enemy who is a MINORITY OPINION / schism (Q121). A
belief blocked on a BILL OF MATERIALS (Q123).

### METHOD / FACTORY LAW
100 quests are shippable at volume with a typed spec (Q114). COUNT BRANCHES before scoping volume (Q117).
BUILD THE CONSEQUENCE BEFORE THE CONTENT (Q123 — the cut crashed rocket and ghoul prisoners; scope kills the
payoff first).

### QUEST FACTORY
Content found by WALKING — YOU CANNOT MISS IT. Hide content in the city, never behind a lock (Q114, the fix
for every theme-in-optional flaw, now ~17 confirmations). Never make the price of admission be *not
objecting* (Q122). Never make a victim's legitimate pain a prerequisite to dismiss (Q122 Bill Jablonsky,
Q123). Quest hooks can be FORGERIES sent by people who love the target (Q124 Sebastian).

### DESPAIR-WITH-A-THREAD-OF-HOPE
The good ending happens on screen to someone else who doesn't know you exist (Q115 Simon-4). A dead person
delighted to see you (Q111 Solanum). The next gen moving into the dead father's house (Q113). A man beaten
daily giving you the power to see danger (Q114). A good thing in the corner while the labor doesn't stop
(Q108). Hope expressed as a 12.5% trajectory improvement (Q123). INVERSE also banked (Q115, Q120).

### ART PHILOSOPHY
The thesis as a small correction about room temperature (Q118 — the best demonstration in the book). The
horror is the CLIPBOARD, not the cross; the atrocity with a production department (Q122). A hotel named
after a broken sign (Q116). The miracle assembled from gift-shop merch; the man who thinks he's a corpse
because he went bald (Q123). The room list AS the atrocity (Q124 — "bedrooms, storage areas, and offices
with tubes big enough to fit children in them"). Carries weight WITHOUT rendering the wound (Q118, Q122,
Q123).

## RECURRING FLAW LAWS (the negative space — what NOT to do)
1. THEME-IN-OPTIONAL IS MISSED (~17x). Q114 is the fix. Q122 is the worst case: the filter isn't skill, it's
   whether the player kept agreeing.
2. [READ] NEEDS A FLOOR (~10x). Q112, Q118, Q120, Q123.
3. PERSISTENT-CONSEQUENCE FLAGS NEED A REGRESSION GATE (~3x). Q116 bugged 25 years; Q119 bugged; Q123
   save-corruption from faction scoring.
4. A MORAL ENFORCED BY A STAT OR KARMA BAR IS A PUZZLE, NOT A DILEMMA. Q105, Q107, Q121.
5. IF TWO GUIDES CONTRADICT WHETHER YOUR CHOICE PAID, IT ISN'T A CONSEQUENCE (~3x). Q119, Q121, Q122.
6. A PROTAGONIST WHO WON'T LEARN IS A DEVICE. The dynast must be as smart as the player and lose anyway (Q115).
7. IF MORALITY PAYS THE BEST XP, GUIDES CALL IT A FARM. Q113, Q120.
8. ART PHILOSOPHY CARRIES WEIGHT WITHOUT RENDERING THE WOUND. Q118, Q122, Q123.
9. A CONSEQUENCE THAT ONLY PAYS IN A SEQUEL IS A PROMISSORY NOTE. Q121.
10. SILENT SEQUENCING REQUIREMENTS ARE BUGS IN DESIGN COSTUMES (~6x).
11. IF A CHARACTER EXISTS ONLY TO ILLUMINATE THE PROTAGONIST, GIVE HER A PLOT THAT WOULD RUN WITHOUT HIM IN
    THE BUILDING. Q118.
12. THE MUSIC REPO'S MOST EMOTIONAL CUE MUST HAVE A KILL PATH. Q123. SCREECH LAW exists for exactly this.
13. IF THE THESIS IS IN SUPPLEMENTAL MATERIAL, YOU WROTE FOR THE FANS YOU ALREADY HAVE (~12x). Q124.
14. FETCH-CHAIN LAW (~9x): great writing does not redeem keycard hunting. Q124.
15. IF A CHARACTER ASKS THE PLAYER FOR SOMETHING, LET THE PLAYER BE ASKED FOR REAL. An unfulfillable promise
    is a line, not a choice. Q124.

## STATE / NEXT ACTIONS
- STANDING DIRECTIVE: INDIVIDUAL QUESTS ONLY, full enchilada. Expect "more" each turn.
- TARGET: 90+ individual-quest deep-dives before a master compile. Currently 56.
- DO NOT START THE MASTER COMPILE until Paolo signals the research phase is done.
- UNMINED CANDIDATE POOL: FNV other quests; Skyrim Daedric (Boethiah/Molag Bal/Sheogorath); Vampyr citizen
  chains; Witcher 3 Whispering Hillock (note: #04 exists, thin); BG3 Raphael's deal; Disco Elysium other
  single cases; Sunless Sea; Undertale Sans; Spec Ops; Mask of the Betrayer; Tyranny; Tali's trial (ME2 —
  the evidence that clears her convicts her father); Eddie Dombrowski (SH2 foil); plus the whole-game
  teardown pool above.
- PARKED: the Bohemia quest-PRODUCTION track (BOHEMIA_QUEST_001-053, three endings) is PAUSED until Paolo
  explicitly reactivates.
- AT COMPILE: fold #40 into #122 and #79 into #123 (superseded, don't delete).

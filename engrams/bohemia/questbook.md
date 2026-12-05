---
title: The Bohemia Questbook (quest research corpus)
bubble: bohemia
tags: [bohemia, quests, research, writing, format-law]
sources: [archive/chats/2026-07-10_questbook-index-7-10-26.md, archive/chats/2026-07-16_questbook-index-7-16-26.md, archive/chats/2026-07-07_tile-pipeline-hd-repo-master-loop-wired-7-8-26.md, archive/claude-memory.md]
updated: 2026-12-05
---
# The Bohemia Questbook
> A numbered library of 138 teardowns of the greatest RPG quests ever written, mined for laws, ported into Bohemia, kept strictly apart from Paolo's own 53 production quests.

## Origin
- Opened at the end of 7/7/26: research into Witcher 3, Fallout: New Vegas, Planescape: Torment, Disco Elysium, then BioWare / Baldur's Gate 3. Design DNA collected in `BOHEMIA_QUEST_VAULT.md`.
- Ran as its own chat lineage: "questbook index 7-10-26", "questbook index 7-16-26" (Paolo opens with lines like "bohemia the game chat 7.10.26").
- Standing directive: individual-quest deep-dives at **"full enchilada" depth**.

## Two tracks, never mix them
1. **Research teardowns**: `BOHEMIA_QUESTBOOK_###_NAME.md`, numbered 01 to 138 (67 whole-game teardowns, rest individual quests).
2. **Bohemia's own production quests 001-053**, plus QUEST_VAULT, QUEST_BIBLE_INDEX, PRODUCTION_LAW, addenda. Parked, waiting.

## Sample of the corpus
- Early whole-game: 01 Bloody Baron, 03 There Stands the Grass, 04 Whispering Hillock, 05 Disco Elysium, 10 Strange Man, 12 Planescape, 17 Deus Ex, 18 Outer Wilds, 19 Obra Dinn, 21 Pathologic, 28 Undertale, 31 Papers Please, 35 Silent Hill 2, 44 RimWorld, 46 Crusader Kings 3, 48 Nemesis System, 55 Kenshi, 61 Mount and Blade, 73 Arthur Morgan, 78 Tranquility Lane, 89 Death Stranding, 94 EVE Online.
- 7/10 session: **#122 Sinnerman** (Cyberpunk 2077; "the horror is the clipboard not the cross"), **#123 Come Fly With Me** (New Vegas; mercy scored as passengers in the manifest, hope as a 12.5% trajectory improvement, the truth option that unlocks once you know enough to be angry), **#124 Emil / Underground Facility** (NieR Replicant, recovered from transcripts).
- 7/16 mining: #127 Hearts of Stone O'Dimm, #128 Anju and Kafei, #129 Tenpenny Tower, #130 Paranoia/Glarthir, #131 Boethiah's Calling, #132 Arl of Redcliffe, #133 Taste of Death, #134 House of Horrors, #135 Mind of Madness, #136 Landsmeet, #137 Suicide Mission, #138 Pamela's Father.

## FORMAT LAW v2 (7/16)
Every quest file carries: CAST + WHAT EACH WANTS; CONVERSATIONS as node trees with gates, TRAPs, SILENCE, NOVERBs; a BRANCH MAP with counted branches; 10 craft points, 10 honest flaws, 5 Bohemia ports; 200 to 300 lines. All 42 individual files backfilled to v2 (files 1-125). Target raised above 90 individual quests.

## Tooling
- `.bq` plain-text quest format; parser `bohemia_bq.js` (29 tests passing); single-file iPhone editor `BOHEMIA_QUEST_LAB.html`; sample Tribunal port.
- **STAT and KARMA GATES are banned at the parser level.**
- Auto-rebuilt every ship turn: CRAFT / FLAWS / PORTS / CONVERSATIONS masters, a searchable archive HTML, a gap matrix.

## Quest laws locked (with confirmation counts)
- COMPREHENSION IS A BRANCH (11 confirmations)
- AUTHOR-CANNOT-DELEGATE + HEIR-CANNOT-DELEGATE (one law)
- ABSENT-PARTY DECISION (3)
- RESCUE-DENIAL register: grief / comprehension / investigation / love
- Truth-delivery grid: unasked / begged-against / pre-authorized
- Honest-devil set: buys / collects / exchanges / hosts / dominates
- Exit design: last / first / no-exit unfailable
- THE FINALE IS A LEDGER-READ (theater and arithmetic renders)
- Persuasion trilogy: deserved / written / midwifed
- HELP DECLARED IS HELP DENIED; NO KARMA BAR
- Singleton registry: one Strange-Man, one Papyrus-class, one Sheogorath-class per game

## The file-loss incidents (7/10)
- A carried note said "two files at #102, fix the collision at compile". Wrong: it was a **loss**. Emil had been built, presented, and vanished; grep of `/mnt/transcripts/` recovered it verbatim as #124.
- Paolo asked for one more double-check before closing; the wrap zip had globbed only `BOHEMIA_QUESTBOOK_*` and silently dropped **57 files of Paolo's own writing** (all 53 production quests etc.). Rebuilt: 186 .md files verified.
- Five FILE-LOSS LAWS: (1) grep transcripts before claiming loss; (2) a deferred fix never happens, fix on discovery; (3) audit by number not filename; (4) never trust a carried note over `ls`; (5) a wrap zip globs by directory then subtracts. See [[chat-handoff-protocol]].
- At GitHub launch the CARRY gate caught the registry dropping live questbook files #40 and #79.

## Open forks (as of 7/16)
- When to stop research and compile (target 90, was at 56 individual).
- Relationship-gating of the three arcs; the Amalgamation mindscape-therapy centerpiece; the Emil/Halua origin.

## Related
- [[bohemia/lore-and-factions]]
- [[github-and-repo]]
- [[chat-handoff-protocol]]
- [[blueprint/_index]]

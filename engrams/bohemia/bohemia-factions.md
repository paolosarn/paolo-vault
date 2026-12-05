---
title: BOHEMIA — Factions
bubble: bohemia
tags: [bohemia, factions, lore, faction-graph, music]
sources: [archive/projects/bohemia-the-game/bohemia-gdd-v2.md, archive/projects/bohemia-the-game/bohemia-faction-graph.md, archive/projects/bohemia-the-game/bohemia-gdd-v5.md, archive/chats/2026-07-03_faction-sound-bible-factory-law-combat-facing-rules-locked-7.md, archive/chats/2026-07-04_overmap-complete-logistics-3-currencies-locked-7-6-26.md]
updated: 2026-12-05
---
# BOHEMIA — Factions
> 14 selectable factions plus a Custom player faction, four racial-supremacist "social forces" that live inside the others, and one manufactured faction hiding a god.

## The 14 + Custom (selection screen) — with power ranks (1 = weakest of 14) and faction music genre
| Faction | What they are | Act1 → Act3 power | Sound (7/3 genre bible, LOCKED) |
|---|---|---|---|
| **Reds** | Capitalists; economic engine; compound interest; "deep reverence for All In podcast philosophy"; adjacent to the Network; not military | 8 → 11 | capitalist country-core |
| **Blues** | Socialists; environmentalist (absorbed the eco faction); big headcount; collective decision-making = strength and tactical liability | 7 → 6 | radio pop |
| **Anarchists** | Absorbed the Rockstar faction; loud, creative, chaotic; founding-personality energy; culturally huge, territorially inconsistent; overwhelming when provoked; pirate radio | 6 → 4 | ska-punk |
| **Colorful** | LGBTQ faction; smallest selectable; community not territory; members across friendly factions; pragmatic survivors | 1 → 1 | drag-race / gay-club camp |
| **Church** | Evangelical; complex, sometimes toxic, capable of real love and real harm; best crisis organization; ceiling drops as world heals; hymns and sermons on radio | 9 → 5 | SATB choir |
| **Network** | The psyop faction; presents as comms utility; Amalgamation's manufactured protection; see [[bohemia-amalgamation-and-network]] | 11 → 13 | apocalyptic tech-bro |
| **Trades** | Skilled-worker guild; never takes a public position (sides cost clients); best for vehicles/solar/construction; best civilian drones | 5 → 7 | country / Mexican norteño |
| **Caravans** | Neutral outside-world trade; everyone but the Cartel wants them alive; "neutrality is survival, not philosophy" | 10 → 8 | Fallout New Vegas wasteland-Americana |
| **Volunteers** | Nonprofit; HQ at the college (UNLV); healthcare/education/food/knowledge; resource-poor by design; universally respected, even the Cartel stays hands-off | 3 → 3 | jazz-core |
| **Remnants** | Military + law enforcement survivors incl. Nellis; "the floor of civilization"; refuse to be a government; biggest Act 1 head start; continental emergency broadcast; permanent war with Cartel | 14 → 10 | militaristic parade |
| **Cartel** | The only faction the game frames as straightforwardly evil; predation organized efficiently; routes mirror the Caravans'; rigged vehicles | 12 → 9 | evil Team Rocket villain-strut |
| **Mob** | Controls the Strip; ownership/protection/tribute; historic early-police DNA; honor code = stability; professional respect with Remnants | 13 → 12 | casino rat-pack lounge |
| **Homeless** | Sewer/storm-tunnel HQ under King Hobo; most Amalgamation-resistant (barely use the feed, talk face to face); live above the Network's servers without knowing; key Act 3 liberation ally | 2 → 2 | kitchen-utensil found-object music |
| **Custom** | Player faction; draw your own flag; identity emerges from three generations of action | 4 → n/a | — |

Act 1 order weakest→strongest: Colorful, Homeless, Volunteers, Custom, Trades, Anarchists, Blues, Reds, Church, Caravans, Network, Cartel, Mob, Remnants.
Act 3 unattended: Colorful, Homeless, Volunteers, Anarchists, Church, Blues, Trades, Caravans, Cartel, Remnants, Reds, Mob, Network.

## Locked relations (faction graph, engine-read)
- Remnants ↔ Cartel: permanent war (war lock clamps standings in code, 7/8 master loop).
- Mob ↔ Remnants: professional respect.
- Cartel → Caravans: prey/tax (wants to control routes, not destroy them).
- Cartel → Volunteers: hands-off.
- Reds ↔ Network: adjacent.
- Faction looks never shuffle across seeds; only placement changes.

## Social forces (NOT on the selection screen)
- **Pures** (white supremacist), **Panthers** (black supremacist), **La Familia** (Latino supremacist), **Triads** (Asian supremacist). Members live inside other factions; quests and characters built around them; no map tile. Larger in Act 1 (the crash drove identity clustering), fixed ceiling, stagnant after.
- **Mercenaries:** a couple of buildings and a job board. Not a faction; available labor (also where bounty hunters get hired).

## Faction ground on the overmap (7/6)
- Mob = the Strip. Network = the data fortress + robotics factory. Homeless = the storm tunnels (entrances on the wash). Remnants hold THE ARSENAL (Battlefield Vegas analog: tanks + helicopters, one block off the Strip) at game start, contested with the Cartel ("the fight is quest material"). Volunteers = UNLV/CSN.
- The last operational golf course is held by a **Karen community**, "remnants of Remnants and Reds."
- 3 COMPOUND neighborhoods (whole block organized) — factions notice them; lone homesteads (~4%) are not faction targets.
- [PENDING]: Homeless storm-territory vs Network-adjacent Loop as underground faction canon; the guarantor/banker seat (whoever plays banker for trade gains "terrifying power") is unassigned.

## Faction music bible (7/3 session)
- ~13 rounds of remakes for all 14 factions; voice bank grew 309 → "383" (later corrected to 137 distinct synth voice kinds by file count, 7/6).
- Dual ranking: S/A/B/C tiers + vibe tags (TENSION/COMBAT/TRIUMPH) pooled via `MUS.pool()`/`pickFromPool()`.
- Paolo's reminder mid-cook: "Remember this game is based in a economic apolocolypse caused by tech where people are still trying to hold civilization together."
- Full sound detail in [[sound-bible]] and [[bohemia-music-laws]].

## Faction behavior in the sim
- 7/24: factions own territory and can expand or fight, "but that's dialed way back, it's not supposed to feel like constant war, more like something that shifts when the story pushes it."
- Master loop (7/8): each selectable faction seated deterministically at a worldMap slot, nearest district claimed as founding territory; every standing write clamped to canon (war locks, protected floors, pair caps).

## Related
- [[bohemia-amalgamation-and-network]]
- [[bohemia-characters]]
- [[bohemia-overmap-and-world-scale]]
- [[bohemia-city-builder-and-succession]]
- [[sound-bible]]

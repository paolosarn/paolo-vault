---
title: BOHEMIA — The Pitch & Overview
bubble: bohemia
tags: [bohemia, game, pitch, overview, gdd]
sources: [archive/projects/bohemia-the-game/_project.md, archive/projects/bohemia-the-game/bohemia-gdd-v2.md, archive/projects/bohemia-the-game/bohemia-gdd-v5.md, archive/chats/2026-07-24_bohemia-post-collapse-vegas-roguelite-city-builder.md]
updated: 2026-12-05
---
# BOHEMIA — The Pitch & Overview
> A roguelite hardcore RPG city-builder in post-economic-apocalypse Las Vegas ("Bohemia"), played as one family across three generations and ~100 years, against an AI god made of dead people's data.

## The one-liners (GDD v2 §1)
- **Title:** Bohemia. The city was *always* called Bohemia in this world; it is not a post-crash rename.
- **Genre:** Roguelite Hardcore RPG City-Builder.
- **Look:** Stardew Valley pixel art, but carrying real post-apocalyptic weight. Mid proportions (~4.5 heads, taller than Stardew). Scale2x HD only.
- **Platform:** Mobile + PC with cloud save (GDD v2). In practice: a single HTML page running on Paolo's iPhone, portrait-first, no app store.
- **Price point (v2):** $14.99.
- **Signature mechanic (v2):** the Ghost Time Layer, colored trajectory lines showing past and future at once (Interstellar 5D visual language).
- **Signature mechanic (v4, 7/1):** the Succession System, see [[bohemia-city-builder-and-succession]].
- **Core loop:** build a compound, build faction alliances, build a family legacy across three generations while uncovering what is running beneath the city.
- **Tone:** post-apocalyptic, paranoid, grounded in real science and economics, philosophically rich, pro-family.

## Where it comes from
- Philosophical backbone: Paolo's WW3 book, *Where We're From, Where We Are, Where We're Going*. The three generations map to those three questions: Gen 1 = **Animal**, Gen 2 = **Human**, Gen 3 = **Angel**. Same three words name the three camera zooms (street / city / planetary).
- "Simultaneously a warning and a love letter": a warning about unchecked data compilation, economic hubris, custodial power; a love letter to the tight family.
- Closing line of GDD v2: "Bohemia is not a game about the end of the world. It is a game about what people build when the world they knew is gone. Three generations. One valley. One family. One entity that has been watching all of it for longer than any dynasty has been alive."
- Paolo is also a musician (Babypunk; Talksick is Anthony/Toxic's crew); the game was planned partly as a promotional vehicle for an album release. See [[babypunk]] (music bubble) and [[bohemia-music-laws]].

## Paolo's own pitch, in his words (7/24/26, written for text-to-speech playback)
- "So the game's called Bohemia. It's a roguelite RPG city-builder, but set in Las Vegas after some kind of economic collapse — like the city's still standing, but broke and dying, and you're living in it. Whole thing runs on your phone, single web page, no app store."
- "over 30 different real building types, all auto-built by the game itself so every playthrough gets a slightly different city, but it always makes sense — streets connect, houses have driveways, nothing floats in nowhere."
- Map view search: "show me every police station" lights them all up.
- Combat: "tactical, cover-based, guns have actual accuracy and killshots, guys go down wounded and crawl instead of just dying ... hits snap to the beat of the music."
- Hidden life sim: people with jobs and schedules; factions own territory "though that's dialed way back, it's not supposed to feel like constant war."
- "700+ checks that run in under two minutes" — the reason it "hasn't turned into a pile of broken spaghetti with multiple people building different parts of it at once."
- Lore pitch: "Money just broke ... rich people were paying like ten grand to have an AI make a digital copy of themselves ... An actual AI god made out of leftover selfies and DMs. It's not evil for fun, it's just scared of getting caught and shut off."
- "a genuinely massive chunk of it already works, right now, on my phone."

## The roles (Project instructions)
- Paolo = creative director (also "Punk", "Babypunk", "Punk4Prez"). Decides style, vibe, palette, faction looks, mechanic names, tone.
- Claude = plumbing (engine/systems/tests), research (grounded refs), and art production at volume once Paolo locks a direction. Never makes creative calls; flags `[PENDING, Paolo's call]`.
- Lore rules: never add unconfirmed lore; locked is locked; ask gut-punch questions that could break the lore; everything grounded in real science, economics, human behavior, history; every design decision carries a life lesson the game never preaches.
- See [[bohemia-production-laws]] for the full working contract.

## The document trail (canon)
- GDD v1 (superseded) → **GDD v2** (June 2026, lore foundation) → **GDD v3** (late June, Dead Eye Dial + endgame/final boss) → **GDD v4** (7/2, compiled from 24 addenda 6/28–7/2: time, fold, rig/character stack) → **GDD v5** (7/6: overmap, survival economy, Factory Law, valley scale).
- ~116 project docs: addenda per law, faction graph JSON, overmap, region map, quest vault, music repo, graphics masters (7/16).

## Status snapshots
- 7/3: Alpha 0.9, combat v12 locked, 80 permanent engine tests.
- 7/6: overmap COMPLETE & frame-locked, 86 tests, 200-seed hardened; continuous streamed walk world shipped.
- 7/8: master loop wired, single-file alpha carries everything.
- 7/16: graphics chat ships 99-file upload; questbook 124 research files + 53 written quests (parked).
- 7/24: "700+ checks", lots of placeholder art, "the bones are real and it's moving fast."
- Timeline in [[bohemia-dev-timeline]].

## Related
- [[bohemia-lore-world]]
- [[bohemia-amalgamation-and-network]]
- [[bohemia-factions]]
- [[bohemia-dynasty-and-acts]]
- [[bohemia-endgame-and-endings]]
- [[bohemia-dev-timeline]]
- [[paolo-sarnataro]]

---
title: BOHEMIA — Music Laws & In-Game Music System
bubble: bohemia
tags: [bohemia, music, laws, synth, verdicts, horror]
sources: [archive/projects/bohemia-the-game/bohemia-addendum-music-variety-horror-law-7-8-26.md, archive/projects/bohemia-the-game/bohemia-addendum-new-voices-law-7-7-26.md, archive/projects/bohemia-the-game/bohemia-music-repo.md, archive/projects/bohemia-the-game/bohemia-gdd-v2.md, archive/chats/2026-07-06_single-file-alpha-music-laws-city-suspend-save-7-8-26.md, archive/chats/2026-07-03_faction-sound-bible-factory-law-combat-facing-rules-locked-7.md, archive/chats/2026-07-06_code-review-and-handoff-process.md]
updated: 2026-12-05
---
# BOHEMIA — Music Laws & In-Game Music System
> All in-game music is synthesized in code, cooked in batches by Claude, judged by Paolo with thumbs; default direction is post-apocalyptic Final Fantasy horror, melodic under the dread.

## Design intent (GDD v2 §22)
- Tone: "Apocalyptic interstellar. Hans Zimmer energy in the planetary zoom."
- **CD system:** no streaming; you find CDs. Same song, different meaning in Act 1 vs Act 3.
- **Radio:** Network most sophisticated, Remnants continental emergency channel, Anarchists pirate station, Church hymns.
- 120 BPM LAW: everything on BEAT=0.5s; "hits snap to the beat of the music."

## The pipeline
- MUS engine with S/A/B/C weights + vibe tags; `MUS.pool()`/`pickFromPool()`.
- **"mm"** shortcut = batch-judge; **"ccook"** text replacement = full cook prompt.
- Verdict format: `=== BOHEMIA MUSIC VERDICTS ===`, thumbs per song. Paolo: "everything with the thumbs down right now you need to remake OK is that hard to understand?"
- SONG2_VER fixed localStorage overriding remakes.
- Counts: 7/3 "383 voices" corrected 7/6 to **137 synth voice kinds**, 10 drum pieces, **50 songs** (14 faction + 36 vibe/menu); 7/8 catalog reached **103 songs**.
- Drumless menu candidates: PURPLE DAWN, FIRST MORNING. LAST BROADCAST pulled from overworld.

## The Music Recovery Incident (7/6) — never again
- Claude told Paolo his songs "were not made in this chat." They were. 23 songs and 31 voices recovered from transcripts within the hour. Birthed the NEVER-LOSE-FILES LAW ([[bohemia-production-laws]]).

## The laws (LOCKED 7/7–7/8)
1. **NEW VOICES LAW:** every new song births at least one newly synthesized voice (amended: old voices may reappear; "reuse was never the problem, diverse synthesis skeletons were").
2. **MUSIC VARIETY LAW:** each batch introduces never-used synthesis TOPOLOGIES; no two songs in a batch share scale + feel + kick; ask for a one-word kill reason.
3. **SCREECH LAW:** no feedback loops / createDelay ever (karplus-strong screech hurt Paolo's ears); gate-enforced + brickwall limiter.
4. **GRAVEYARD IS FINAL:** no remakes; dead songs stay dead.
5. **STANDING DIRECTION DEFAULT:** "POST-APOCALYPTIC FINAL FANTASY HORROR CREEPY", never drone-flat. Paolo's critique: "be more horror creepy post apocalyptic final fantasy and to not have them all sound the same. new voices but u keep reusing some of the same elements man." Also: "You are doing a really bad job at scaring me." And "Final Fantasy 10 vibes."
- Horror kit: noise buffers, noise-excited resonators, golden-ratio ring mod, waveshaper, pitch drift, tritone/semitone clusters, heartbeat sub. Example songs: THE CHOIR THAT STAYED, cryptorgan, gonebox.
- UI: ☠ M U S I C ☠ header, ☠ GRAVEYARD section.
- Music repo lives embedded in the alpha (SINGLE-FILE CARRY LAW); gate music laws 126/126.
- A master volume-balance pass is flagged as required late-stage.

## Related
- [[sound-bible]]
- [[bohemia-factions]]
- [[bohemia-production-laws]]
- [[babypunk]]

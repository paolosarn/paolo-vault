---
title: Bohemia on GitHub (the repo launch and repo structure)
bubble: bohemia
tags: [bohemia, github, repo, claude-code, migration, launch]
sources: [archive/chats/2026-07-17_bohemia-github-launch-strategy.md, archive/chats/2026-07-16_graphics-chat-restart.md, archive/chats/2026-07-16_questbook-index-7-16-26.md, archive/claude-memory.md, archive/routines/]
updated: 2026-12-05
---
# Bohemia on GitHub
> 7/16 to 7/17/26: Paolo moved Bohemia out of chat-era master zips into `github.com/paolosarn/bohemia`, driven by Claude Code; git became the permanent memory.

## Why the move
- The graphics chat exploded from context size; Paolo spent ~3 hours recovering it ("THE FULL CHAT THAT GOT EXPLODED IVE SPENT THE LAST THREE HOURS TRYING TO RECOVER").
- Project storage hit 91%; the HD tile repo (172 MB) could never fit.
- Paolo works across **three devices** (phone, work laptop, home laptop): "a huge part of how I find time to do Bohemia at all as I flip from my phone, my work laptop and my regular laptop".
- Paolo: "Let me ask you should I be building this game in Claude code or no?" then "Let's just put everything on a Claude code session and call it a day."
- Clarified: Claude Code sessions live in Paolo's account, reachable from all devices, keep running when devices close; three parallel sessions are normal; lore "yap" sessions with no code are a first-class session type. Lost feature: tapping HTML files in-app (replaced by home-screen bookmarks / the published site).

## The three-chat relay
1. Graphics chat produced master parts + `CLAUDE.md` + handoff.
2. Questbook chat did a merge pass and built its own seed (313 files in BOHEMIA_MASTER_part1-3_of_3.zip).
3. A dedicated **"BOHEMIA GITHUB LAUNCH"** chat (Paolo pasted a long "assembly desk" prompt: VERIFY never rebuild, check every md5) assembled the final seed.

## What got merged
- Graphics seed 318 files (gates, slices, engines, banks) + questbook seed 312 files = **534-file verified master**.
- 11 conflicts resolved by content, not by filename date.
- Six inherited bugs fixed: hardcoded chat-era paths (`/mnt/project/`), a gate reading a dead registry, a purity assertion breaking on data change, engine sync drift, a skip glob eating chunk manifests, the alpha excluded from the master builder.
- Three new gates: **GDD LINEAGE, CARRY, BUNDLE**.
- **The GDD near-miss**: two inherited registries falsely said GDD v2/v3/v4 were superseded by v5. Deleting them would have killed the three-dynasty arc, the Amalgamation's origin, the endgame and the fold. Caught only because Paolo asked: "did you read the gdds to make sure nothing is missing?"

## The upload saga
- Batch commits failed; GitHub's web uploader worked one file at a time. Claude wanted to rechunk into 25 files; Paolo: "bro im going to use the 17 files dont stop me wtf is wrong with you" ... "IT JUST UPLOADED AND WORKED DUMBASS I HAVE TO DO ONE AT A TIME".
- "re present all the files im not scrolling up bro".
- Claude Code first tried to go through Google Drive ("WHY DOES IT KEEP WANTING TO USE GOOGLE DRIVE BRO").
- Then **the missing 54** ("ZIP INCIDENT, third bite"): manifest promised 534, zips carried 480; missing pieces included `bohemia_engine.js`, the graphics laws master, LIVE_SLICE_V11. Re-sent and resolved.
- Push returned 403: the Claude GitHub app had read-only access; write permission had to be granted. First commit name: **`BOHEMIA REPO BORN 7/16/26`**.

## Final state at launch
534 files; 15 gates ALL GREEN (359 checks); `bohemia_engine.js` 105/105; `bohemia_tests.js` 80/80; bq parser 29/29; 138 questbook research files; 53 production quests; all 4 GDDs live.

## Repo anatomy (how it is organized)
- `CLAUDE.md`: the "soul transfer" document; every law and convention; read first every session. Holds the **TRUTH HIERARCHY** for merges.
- `00_START_HERE_NEXT_SESSION.md`: the handoff, always at root, sorts first, rewritten every session. (`000_START_HERE_LAUNCH_HANDOFF_7_16_26.md` for launch.)
- `BOHEMIA_CODE_DAY_ONE_7_16_26.md`: the first paste message for Claude Code.
- `bohemia_canon_index.py`: newest-date-wins map across all 127 canon files (answers "will it be smart about addendum layering").
- `bohemia_superseded.txt`: curation registry; never deletes, registry only.
- `bohemia_master.py --parts`, `bohemia_chunk.py` (25 MB door), `bohemia_gates.py`.
- By Oct-Dec 2026 the repo grew folders: `laws/`, `records/`, `handoffs/` (one per lane), `engine/`, `slices/` (e.g. `BOHEMIA_ALPHA_0_9.html`, `BOHEMIA_CITY_WORLD.html`), `reference/library/grok/` (fed from a separate `grok` branch), `records/target/bb/` (Battle Brothers targets), a VOTE tab, a published site with a 900 MB cap.
- Branch discipline: lanes work on branches and merge to main; the coordinator never pushes to main.

## Related
- [[routines-system]]
- [[chat-handoff-protocol]]
- [[file-size-and-storage]]
- [[graphics-pipeline]]
- [[questbook]]
- [[tools-stack]]

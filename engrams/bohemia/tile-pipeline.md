---
title: Bohemia Tile Pipeline (HD Tile Repo, Cutter, Judging)
bubble: bohemia
tags: [bohemia, graphics, tiles, pipeline, assets, judging]
sources: [archive/chats/2026-07-07_tile-pipeline-hd-repo-master-loop-wired-7-8-26.md, archive/chats/2026-07-16_graphics-chat-file-size-issue.md, archive/chats/2026-07-16_graphics-chat-restart.md, archive/claude-memory.md]
updated: 2026-12-05
---
# Bohemia Tile Pipeline
> 7/7/26: one enormous production day turned bought pixel packs into 8,674 cut HD tiles, a judging system on the iPhone, and a 172 MB repo that would later break project storage.

## Where the art came from
- Paolo uploaded the apocalypse pixel asset packs (the "Wasteland Survivor Kit" packs and siblings).
- 294 apocalypse-appropriate packs kept; everything off-theme quarantined later (PIRATE / FANTASY-MEDIEVAL / VOLCANO / ATLANTIS families).

## The cutter
- Old method: even-pitch grid slicing. Produced 87 BAD CUTs on the validation set.
- New method: **connected-components tile cutter**. Validated at 139 GOOD / 1 BAD CUT.
- Output: **8,674 HD master tiles** across 294 packs.
- Every tile also embedded as a **28px light copy** in the alpha across **24 categories**; confirmed loading on iPhone with the alpha at **31 MB**.

## The HD tile repo
- HD masters stored as four ~45 MB text chunks: `BOHEMIA_HD_TILE_REPO_part1-4.txt` (~172 MB total). This is the re-cut source of truth.
- Too fat for the Claude Project: hitting the storage cap is what spawned a separate **Bohemia Graphics** project and the **one-alpha law** (only one real alpha at a time; whichever session touched it last owns it).
- Later (7/16) Paolo confirmed: the HD repo cannot live in project storage at all; it gets re-uploaded per session doing tile work. Uploads have per-file limits, which is why it is four parts.
- For GitHub, `bohemia_chunk.py` was written to split the 45 MB parts through GitHub's 25 MB web-upload door.

## The judging system (in-world and menu)
- Verdicts: **GOOD / NOT IT / BAD CUT**.
- One-tap TYPE shortlist: GROUND / OVERLAY / PROP / STANDING / WALL / DOOR / MULTICELL.
- Expanding notes field at font-size 16px (prevents iOS auto-zoom).
- **75-slot graveyard** with restore.
- Export-to-chat routed through the parent modal for iOS safety.
- This is the ancestor of the later VOTE tab / [[judge-queue-voting]] system.

## Ground that does not look like Minecraft
- **Patch-scatter buffet**: ground categories tile district-matched with feathered overlap, killing the grid look.
- Later laws built on this: Desert Dominance (TP22 Soil and dirt #3, ~85%, coherent noise clusters), Weather Rarity (parents 88% / weather variants 12%). See [[graphics-pipeline]].

## The Great Sweep and verdict banks
- Paolo's Great Sweep produced **2,604 verdicts**; a 7/16 cross-check confirmed every one resolves to real tile art, zero orphans.
- **1,927 upvoted tiles**; ~473 named through vision passes, 1,454 pre-rendered as sheets 13-49 waiting.
- 848 TOO-BIG / TOO-SMALL flags from Paolo became the **ITEM SCALE LAW**: hand objects (jars, bottles, food) at 1 cell read too big.
- **Family consumer rules v2** (7/10): all 90 families, 2,503 multicell tiles, 0 held. Content states: USABLE, MAYBE, UNSCHEDULED, NEVER-SEE, ACT-2?/ACT-3, NIGHTMARE-ONLY, quarantines, STYLE-MISMATCH, DEAD (Paolo deletes only).
- Engine rule: spawn eligibility = usable OR (no flag AND family rule allows).

## Same day, other domains (7/7/26)
- Music batch 7 and 8 (see [[music/bohemia-soundtrack]]): THE LAST DEALER FOLDS and WHAT THE MIRRORS KEPT canonized; batch 8 THE PIT BOSS IS GONE, SALT ON THE HIGHWAY, WHAT GROWS IN THE VAULT, THE LAST TABLE STANDING; new voices rouletteghost, windpsaltery, moldorgan, emberharp.
- Master game loop wired: bootFactions / bootEconomy / bootEntities poured; loop gate 31/31; engine self-test 80/80.
- Quest research thread opened (Witcher 3, New Vegas, Planescape, Disco Elysium) which became the [[questbook]].

## Lessons
- "Processed-Banks-Are-Truth": never re-derive from raws when finished pixels exist.
- Paolo's feedback is training data: one flag generalizes across the whole library (LEARNING DIRECTIVE).
- Storage pressure shaped the whole architecture; see [[file-size-and-storage]].

## Related
- [[graphics-pipeline]]
- [[art-style]]
- [[github-and-repo]]
- [[file-size-and-storage]]
- [[judge-queue-voting]]

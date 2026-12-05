---
title: The Routines System (scheduled Claude Code lanes for Bohemia)
bubble: workflows
tags: [workflows, claude-code, routines, coordinator, lanes, automation, bohemia]
sources: [archive/routines/, archive/routines/_runs.json, archive/routines/bohemia-coordinator-check-in.md, archive/routines/bohemia-sweep-rule-121-every-three-hours-four-lanes.md]
updated: 2026-12-05
---
# The Routines System
> From July to December 2026 Paolo ran Bohemia as a fleet: one COORDINATOR Claude Code session reading the rulebook, and dozens of named LANE sessions (COMBAT, WORLD, PLUMBER, EYES...) woken by scheduled prompts, all bound by numbered VAMILY rules.

## The numbers
- **372 routine prompts** archived (plus `_runs.json`).
- Created: 1 in July (7/25 coordinator), 4 in October, **338 in November**, 28 in early December 2026.
- Almost all are **one-shot** (`run_once_at`, fired 2 to 60 minutes after creation): the coordinator writes a prompt to a lane and schedules it to land minutes later. Bursts of 8 to 13 fired in the same minute (e.g. 11/14 17:34, 11/29 09:08).
- Only one recurring cron: **"Bohemia sweep (rule 121: every three hours, four lanes)"**, `29 */3 * * *`, created 10/17, disabled 10/26.
- `_runs.json`: 893 recorded runs, all succeeded, 10/17 to 12/5/26. One (now-deleted) routine fired 389 times; the 3-hour sweep 99 times.

## Roles
- **Coordinator** (`laws/BOHEMIA_SESSION_BRIEF_COORDINATOR_7_24_26.md`): read-only across every lane; plain-English status rollups; flags collisions; drafts but never sends next-prompts (later it did schedule them); never touches engine/tools/gates/slices; never pushes to main. Reconstructs active sessions via `git branch -a` and `git log origin/main --merges -100`. Ends with "one short plain-English rollup Paolo can read standing in line somewhere".
- **Lanes**: one Claude Code session per area, numbered as they are reopened (COMBAT TWO ... COMBAT 8, WORLD 9 ... WORLD 19, PLUMBER 4 ... PLUMBER 11, UI 3 ... UI SIX). Each has `handoffs/<LANE>.md`.

## Lanes and counts (prompts by prefix)
- WORLD (~42): the map, towns, zones, road network, "ONE MAP" (rule 429), towns refilling on a clock.
- COMBAT (~37): AUTO combat, fight boards (casino floor, flood tunnels, parking garage), retreats (rule 413), "every fight costs an hour".
- PLUMBER (24): performance, crashes, memory, 60 fps, site size (900 MB cap).
- JOBS (24): contracts, beast hunts, renown "at Battle Brothers' pace".
- HOME BASE (24): Paolo's settlement, buildings integrated not floating.
- UI (21), CHARACTER (18), EYES (17), BESTIARY (17), FIXES (16), FIGHT SCREEN (16), BOSSES (16: a boss ladder, each boss a building that hands the player a verb; the Smith was 18th), ECONOMY (13), COOK (12: art), STAFF (11: camp servants, followers, recruiter), WORDS (10: dialogue), CAMP (9), MOTION, ARMORY, SOUNDS, WEAPONS, TUNING, PERKS, SCAVENGE, DYNASTY, RUN FIVE/SIX/SEVEN.
- **EYES** is the QA lane: plays the real game "on the glass" (alpha and demo, phone upright and sideways), marks lines SEEN. **TUNING** runs many AUTO fights counting stupid moves by class.

## How a prompt reads
Typical: "VAMILY. You are BOSSES. Rule 461 THE WHOLE ENCHILADA (Paolo 11/20: 'full sweep, whole enchilada, dont forget nothing'). Read the VAMILY front page and handoffs/BOSSES.md ... KEEP GOING: do not end your turn after a ship ... Rule 441 on every ship ... If your context is past 700k, write your handoff and say so on its first line."
Recurring clauses:
- Starts with the word **VAMILY** (the one-word trigger that makes a session read the rulebook; see [[vamily-rules]]).
- Quotes Paolo verbatim with date: "Paolo 12/1, angry: 'this game is crashing way too fucking much now...'".
- Names rule numbers and sub-letters, ask lines/rows to mark, build ids like "BUILD 11/20za".
- `git fetch origin main` first; ship with a **VOTE card**.
- "never call a tool that waits for a tap; gates in the foreground with a timeout" (461(c) amended).
- "past 700k context: write your handoff and end with HANDOFF READY".
- Budget awareness: "until the budget reads warning or rejected"; "week's budget is nearly spent: one tight batch"; resets at 05:00 UTC.
- "Never idle on a background check or a CI rerun."

## Cadence and waves
- Rule 409 / 411: lanes open in waves, two or three at a time; the coordinator re-arms a check-in about an hour out while lanes run.
- Rounds: "next round", "turn up" (rule 447, Paolo: "run a full suite, turn up, 20% left"), "full sweep" (rule 453: "lotta tokens this week"), "whole enchilada" (rule 461, 11/20).
- The 3-hour sweep (rule 121) also pulled Grok research pages from the `grok` branch (rule 49b), kept 3 OPEN rows per lane, reopened any lane whose lines were not SEEN (rule 160), archived finished lanes.

## What they were building (Nov-Dec 2026)
Bohemia had shifted toward a **Battle Brothers-style** company game: a crew of killers roaming the Vegas map, jobs with renown, towns with recruits that recharge, camps after fights, AUTO combat, bosses, a bestiary, armory (the dog, the Lone Wolf's blade, the drone), home base. Paolo: "always think about how battle brothers did it and then we add to it." A record `BOHEMIA_PAOLO_PLAYS_BATTLE_BROTHERS_FROM_THE_TOP_11_30_26` and BB wiki tables (`bb_all/1679_Renown`) set targets. Rule 500: HARD NEVER IMPOSSIBLE.

## Pain points
- Crashes: 11/27 "combat keeps crashing"; 12/1 crash rule 507 with a two-fights-ten-towns iPhone-budget gate.
- Lanes that measured and never made things; fixed by "every round ships a real thing Paolo can see".
- Shared-file clobbering (bots overwriting handoffs); fixed by one file per lane.

## Related
- [[vamily-rules]]
- [[judge-queue-voting]]
- [[github-and-repo]]
- [[tools-stack]]
- [[how-paolo-likes-claude-to-work]]

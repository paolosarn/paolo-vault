---
title: BOHEMIA — Time, Persistence & Engine Laws
bubble: bohemia
tags: [bohemia, laws, time, save, fold, engine, determinism]
sources: [archive/projects/bohemia-the-game/bohemia-gdd-v4.md, archive/projects/bohemia-the-game/bohemia-addendum-time-model-imove-youmove-7-1-26.md, archive/projects/bohemia-the-game/bohemia-addendum-persistence-v1-7-7-26.md, archive/projects/bohemia-the-game/bohemia-addendum-fold-determinism-7-1-26.md, archive/projects/bohemia-the-game/bohemia-addendum-master-loop-wired-7-8-26.md]
updated: 2026-12-05
---
# BOHEMIA — Time, Persistence & Engine Laws
> The world waits for you but never freezes; one clock owns time; the save stores only what you changed; the whole 100-year dynasty is a pure function of seed and choices.

## "I Move, You Move" (LOCKED 7/1, "A ABSOLUTELY A")
- RF4/WazHack roguetime: the world advances only when you act. Refinement: **only GRID POSITION waits; animation NEVER stops.** Walkers walk in place; nobody is a statue.
- Two clocks: HEARTBEAT (120 BPM render clock, never gated) and SCHEDULER (one world-turn per committed player action; player = actor #0). Energy model: STEP_COST 100.
- Animation taxonomy: LOOP, RETURN, TERMINAL. Terminal deaths play live on their own beats, not gated by player moves.
- **The Sun:** no wall clock; time-of-day = turns elapsed. [PENDING: mechanical vs cosmetic.]
- **120 BPM LAW:** BEAT = 0.5s; everything quantizes to it. Extended 7/6 to the Request Law (movement is a request).

## Two-scale camera & variable time-step (LOCKED)
- Zoomed in = fine grain, creepy up close, carried by music. Zoomed out = living city (Pocket City 2-style, alive; "you SEE the thing to do two grids over").
- Zoomed out, one step = a big chunk of time. "focus on the big picture and you literally can't see the little things."
- Camera zooms = LOD selector: Street/Animal = HOT, City/Human = WARM, Planetary/Angel = COLD (quest log ONLY at planet zoom).
- Fused consequences with a warning window: "you're gonna wanna pull up soon."
- Scripted scenes Bethesda-style; cutscenes cheap because the rig poses them.

## Determinism & saves
- **Five Architectural Laws:** separate data/logic/render; the clock owns time; determinism; save versioning (schema v3→v7+, never break old saves); systems are islands.
- **SEED-REGENERATES, DELTAS-PERSIST** (Minecraft model). Save scales with what you DID, not world size.
- **Fold determinism:** fold = pure f(seed, choiceLog); 200/200 identical dynasties under shuffles.
- **SUSPEND SAVE (7/7):** ONE slot, auto-overwritten (XCOM Ironman law); reload resumes exactly. Parent owns storage; iOS law: Safari 7-day eviction, home-screen install shields, file:// throws SecurityError, EXPORT as `bohemia_save.txt` is the guaranteed line.
- Hardcore default; the bedroll saves anywhere hidden.

## Offline sim fork [PENDING, "the biggest feel decision"]
- A "world waits" vs B "world turns" (SoD1 players hated it) vs hybrid (default A + opt-in telegraphed real-time events).

## Master loop (7/8)
- Nine engine islands booted into one loop: factions seated, canon clamps wired, one DistrictEconomy per district, spawner on (seed, DeltaStore). Gate 31/31; engine self-test 80/80 across 13 modules. Remaining gaps: Layer 5 render (art pipeline) and Layer 6 player shell.
- Master Systems Map (7/1) labels every system SOLID/ISLAND/STUB/GAP. Paolo's lesson: never go in blind, never backtrack again.

## Related
- [[bohemia-dynasty-and-acts]]
- [[bohemia-amalgamation-and-network]]
- [[bohemia-production-laws]]
- [[bohemia-combat-dead-eye-dial]]

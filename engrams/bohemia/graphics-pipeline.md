---
title: Bohemia Graphics Pipeline (Act 1 world, laws, live slices, gates)
bubble: bohemia
tags: [bohemia, graphics, worldgen, laws, gates, act1]
sources: [archive/chats/2026-07-10_bohemia-graphics-7-10-26.md, archive/chats/2026-07-16_graphics-chat-file-size-issue.md, archive/chats/2026-07-16_graphics-chat-restart.md, archive/claude-memory.md]
updated: 2026-12-05
---
# Bohemia Graphics Pipeline
> The "graphics chat" (7/10 to 7/14/26) built Act 1's streets, city fabric, light and doors under dozens of locked laws, then got so fat it exploded and had to be rebuilt from a PDF.

## The 7/10 to 7/14 graphics chat
Claude ran as an autonomous pipeline worker: "do what's next, know what's next after that, ship more per turn". Paolo was sole approver, judging by export files and voice notes.
1. Vision-channel naming of ~473 of 1,927 upvoted tiles (rest pre-rendered as sheets 13-49).
2. Street generation certified: asphalt pools, markings, crosswalks, lamps, wrecks, weather variants.
3. City fabric: suburb, commercial, industrial plots; seven district character types.
4. Interactive walkable **live slices V8 to V10** of real canonical overmap cells.
5. Animation banks: **30 door clips, 39 fire flicker clips, 5 particle loops**.

## Laws locked (graphics / world)
- **Light Philosophy**: whole-frame multiply pass only.
- **World Clock Walk Law**: 6h23m to cross the valley, 1.9 s per walk-step.
- **Vegas Lane Research**: arterials 3/dir, Strip 3/dir, I-15 5/dir; LANE WIDTH = 2 tiles.
- **Desert Dominance**: TP22 ~85% in coherent noise clusters.
- **Sidewalk Sanctity**: sidewalks hold lamps and street furniture only; buildings live past the sidewalk. (Born when Paolo killed "ruin flanks" on sidewalks.)
- **Cell-Is-Plot**: each overmap grid cell IS its assignment, wall to wall (commercial = parking lot + storefront).
- **Walled Suburbs**: decent neighborhoods have perimeter walls; most walled-not-gated.
- **Wall Height Law**: minimum 2 tiles. **One Wall Per Community**: one seeded style per plot.
- **District Merge Law**: adjacent same-type cells may merge, up to 2x2.
- **Gates Touch Streets** and **Gated-Is-Rich**.
- **Parking Geometry Law**: strip-space-space-strip, shared dividers, 2-tile interiors, rows 4 deep, aisles max 4.
- **Markings-30yr Law**: whites and yellows washed toward asphalt (~0.55 + 0.40). Paolo kept pushing that Act 1 must look 30 years dead, not fresh.
- **Weather Rarity**: parents 88% / variants 12%; uniform sibling draw banned.
- **Door Frame Law**: E/W/N borders never animate; the leaf swings inside over a dark opening.
- **Unlit-No-Flicker**: unlit fuel gets no idle animation; flames locked to 16 fps.
- **Lamp Height Law**: arterial 4 tall, small streets 3 tall, dead by default.
- **Clustered Power Law**: 12% of street circuits live (10-15% band), every live circuit owned (settlement / faction / NETWORK / lone solar), light equals territory, NETWORK zones eerily perfect.
- **MAP LAW**: Claude does not design layouts; spatial design is Paolo's or proc-gen running Paolo's rules.

## Engines built
- `bohemia_blockgen.js`: block spec to semantic cell grid; lamps on sidewalk rows 0 and H-1, staggered every 8 cells.
- `bohemia_powergrid.js`: valley carved into feeder circuits. Bug (7/16): it used district names `street/residential/beltway` that do not exist in `bohemia_overmap.js`, silently cutting suburbs (2,337 cells) and commercial (489). Fix: circuits 1,662 to **1,594**, live 12.9%, coverage 38.7% to 69.4%. Canonical LT0 route moved from (33,6)-(36,6) to **(24,10)-(27,10)** at seed 12345.
- **BOH_PATROL**: owners patrol what they light, nobody patrols the dark, NETWORK patrols eerily exact, settlement patrols human and pausing, lone solar survivors do not patrol. Seed 12345: 688 patrol bodies across 527 lit cells.
- Universal damage-reveal system (from the NeuroLink reveal): anyone shot progressively reveals, engine-level not one-off.

## The V10 disaster
- First V10 attempt was written from scratch instead of patching V9, deleting **21 of V8's 24 functions** (light pass, world clock, 120 BPM movement, survivors, doors, 16 fps flame lock). Paolo caught it instantly.
- Rebuilt as a three-point surgical patch of `BOHEMIA_LIVE_SLICE_V9_7_14_26.html` (the "everything blessed today" bake).
- Still wrong: lamps as a vertical column at x=3/x=20, doors in the street, invisible walls, door vanishing after its animation. Paolo: "ah hell nah bro you fucking up the whole program... theres lights in the middle of the street and shit and doors in the street."
- V9 anatomy recovered: B2 (H=13) + B0 (21) + B5 (7) + B1 (19) = 60 rows, cells (33,6)-(36,6). The H=62 mismatch came from a patch using V8's dimensions.
- Lesson: patch, never rewrite; see [[how-paolo-likes-claude-to-work]].

## Gates (7/16 restart)
Nine new machine gates: graveyard, engine sync, sidewalk, line color, tan wall, item scale, light registry, purity, leaf-pixel, plus patrol. Finding: **six of nine laws were already being violated**, including 29 live references to graveyarded assets in the laws master itself. Hence "a law without a machine gate is not enforced".

## After the move to Claude Code
By Nov 2026 graphics work ran as COOK lanes in the [[routines-system]] ("analog horror at the source, compared to the world before it is called done"), with the published site near its 900 MB cap (894 of 900 at one point).

## Related
- [[tile-pipeline]]
- [[art-style]]
- [[github-and-repo]]
- [[chat-handoff-protocol]]
- [[bohemia-overmap-and-world-scale]]

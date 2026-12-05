---
title: BOHEMIA — Development Timeline
bubble: bohemia
tags: [bohemia, timeline, dev-log, alphas]
sources: [archive/projects/bohemia-the-game/_project.md, archive/chats/2026-06-26_bohemia-gd-6-26-26.md, archive/chats/2026-06-28_bohemia-gd-6-27-26.md, archive/chats/2026-06-30_bohemia-gd-06-29-26.md, archive/chats/2026-07-01_bohemia-gd-06-30-26.md, archive/chats/2026-07-01_bohemia-gd-7-1-26.md, archive/chats/2026-07-02_bgd-7-1-26-2.md, archive/chats/2026-07-02_depth-law-rig-law-locked-alpha-0-2-merge-app-7-2-26.md, archive/chats/2026-07-02_ragdoll-physics-gun-laws-contralateral-buildkit-reborn-7-2-2.md, archive/chats/2026-07-02_skin-editor-face-ramps-rig-width-law-alpha-0-9-7-2-26.md, archive/chats/2026-07-02_death-shuffle-n-freeze-fix-sprites-in-combat-7-3-26.md, archive/chats/2026-07-03_faction-sound-bible-factory-law-combat-facing-rules-locked-7.md, archive/chats/2026-07-04_overmap-complete-logistics-3-currencies-locked-7-6-26.md, archive/chats/2026-07-06_code-review-and-handoff-process.md, archive/chats/2026-07-06_single-file-alpha-music-laws-city-suspend-save-7-8-26.md, archive/chats/2026-07-24_bohemia-post-collapse-vegas-roguelite-city-builder.md]
updated: 2026-12-05
---
# BOHEMIA — Development Timeline
> From a lore bible in June 2026 to a phone-playable streamed Vegas with 700+ tests by late July: one month of all-day, often all-night sessions.

## Pre-history (June 2026)
- GDD v1 → GDD v2 (lore foundation). Earlier ideation in the Bohemian Blueprint chats (6/8, 6/16, 6/22) — see [[bohemian-blueprint]].
- Late June: Dead Eye Dial prototypes (combat v9), 5 killshot cameras, `bohemia_engine.master.js`; GDD v3.

## Session log
- **6/26** — Claude Project "BOHEMIA | The Game" created. Handoff check; perks first mentioned (never documented).
- **6/27** — Run animation across 8 directions; DEPTH editor; Paolo moves depth controls into the Rig Lab. Hit context limit mid-work.
- **6/29** — Bohemian Rig: 56x56 paint tool, 3-point waist, rigid skinning, 12 layers. Paolo lost two nights of sleep.
- **6/30** — Fuel-gauge protocol; master loop; generational fold (619 bytes); pseudo-mayor; threat logic; two-ledger; Master Systems Map; 239 tests.
- **7/1** — "I move you move" ("A ABSOLUTELY A"); scheduler; corpse-delta permadeath; Pocket City 2 model; **Succession System** named signature mechanic; save v7.
- **7/1–7/2** — Rig declared finished; Wardrobe module; ALPHA_EXTRACTS; nude base v6. Paolo stops hand-painting.
- **7/2 "DEPTH LAW + RIG LAW LOCKED, ALPHA 0.2 MERGE APP"** — "paper shredder" garments; RIG/DEPTH/BINDING/MIRROR laws; GDD v4.
- **7/2 skin editor, alpha 0.9** — nine alphas 0.1→0.9 in a day; garment contact, contralateral, WIDTH LAW, 19 clips, combat v12 tab.
- **7/2 "RAGDOLL PHYSICS, GUN LAWS, CONTRALATERAL, BUILDKIT REBORN"** — first Fable 5 session; Verlet ragdoll; gun laws; FrameCache; 80 tests; **fuel gauge killed**.
- **7/3 "DEATH SHUFFLE + N-FREEZE FIX, SPRITES IN COMBAT"** — real sprites in combat; Death Shuffle Law; Verdict Workflow Law; juice research; `BOHEMIA_COMPLETE_7_3_26.zip`; open bug: combat crashes on Paolo's laptop (~15MB postMessage suspected).
- **7/3–7/4 "FACTION SOUND BIBLE, FACTORY LAW, COMBAT FACING RULES LOCKED"** — 14-faction genre bible; Factory Law; resolution model; facing math.
- **7/4–7/6 "OVERMAP COMPLETE, LOGISTICS, 3 CURRENCIES LOCKED"** — 96x96 Vegas closed and frame-locked; 86 tests, 200 seeds; ended with the **music recovery incident** → Never-Lose-Files Law.
- **7/6 code review & handoff** — CITY tab on the bus; 120 Request Law; music extracted (50 songs, 137 voices). Unresolved: DROP IN broken on device; no pinch-zoom.
- **7/6** — GDD v5; Valley Scale Law (128); continuous streamed world shipped.
- **7/7** — Persistence v1 suspend save (overnight build while Paolo slept).
- **7/6–7/8 "SINGLE-FILE ALPHA, MUSIC LAWS, CITY SUSPEND SAVE"** — 103 songs; New Voices / Variety / Screech / Graveyard-Final; horror default; Single-File Carry; master loop wired; Tier Ascent; HD tile repo (8,674 tiles, 294 packs).
- **7/10** — Pacifist Path Law; Quest Production Law; graphics chat starts.
- **7/13** — Best-quests collection, quest-craft research; Act 1 completion pipeline.
- **7/16** — Graphics masters (99 files, 83/83); questbook index (124 research files; 53 written quests, PARKED). See [[graphics-pipeline]], [[questbook]].
- **7/17** — GitHub launch strategy → [[github-and-repo]].
- **7/24** — Paolo's spoken pitch: "700+ checks," mostly placeholder art, multiple people building.
- Later blueprint chats (8/5, 8/17, 9/8, 9/28) may carry Bohemia updates → [[bohemian-blueprint]].

## Patterns
- Chats named by outcome with locked laws in the title.
- Hard sessions: late nights, all-caps corrections. Biggest wounds: the rig regressions and the "lost" songs.
- Open threads (7/8): perks undocumented; multi-enemy dial; offline sim fork; instant vs constructed buildings; exodus split; guarantor seat; gloves, female/child rigs.

## Related
- [[bohemia-overview]]
- [[bohemia-production-laws]]
- [[github-and-repo]]
- [[bohemian-blueprint]]

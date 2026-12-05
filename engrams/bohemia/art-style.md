---
title: Bohemia Art Style and Visual Identity
bubble: bohemia
tags: [bohemia, art, style, ui, analog-horror, pixel-art]
sources: [archive/claude-memory.md, archive/chats/2026-07-10_bohemia-graphics-7-10-26.md, archive/chats/2026-07-06_code-review-and-handoff-process.md, archive/artifacts/428bd7ab-ae18-4856-9c7b-e55c3378c18c/latest.html, archive/routines/]
updated: 2026-12-05
---
# Bohemia Art Style
> Stardew-scale pixel art in a 30-years-dead Las Vegas, lit like territory, with analog horror at the source and a UI that must never look vibe-coded.

## The core look
- **Stardew Valley pixel art aesthetic** applied to post-economic-apocalypse Las Vegas.
- **Ghost time layer** is the signature visual identity (memory: "Ghost time layer is the signature visual identity").
- **Analog horror at the source**: by Nov 2026 every COOK art lane prompt says it; there is an "analog horror bible" in the repo. Art is "compared to the world before it is called done".
- Reference games for feel: Stardew Valley (rule 343, "Stardew's feel only" for the home base), Battle Brothers (cards, renown, map), Rogue Fable IV (the Danger School tutorial, 83 screenshots, mined verbatim), Valheim (rule 243, half the map).
- Act 1 is the base all later acts build on; it must look aged. Markings washed 30 years, lamps dead by default, only ~12% of the valley lit.

## Light is meaning
- Light Philosophy: one whole-frame multiply pass, no per-sprite glows.
- Light equals territory (Clustered Power Law): if a street is lit, someone owns it and patrols it. NETWORK-lit zones look eerily perfect, which is the tell of the Amalgamation.
- Fire flicker at 16 fps; unlit fuel never flickers.

## Character art
- 8-direction idle / walk / run sprites baked from Paolo's own rig; face portraits rendered with `renderFace(buildSpec(), {ramp: portraitRamp()})`.
- **Sacred regions (HARD RULE)**: Paolo painted 12 body-part regions in all 8 directions; Claude never reshapes, mirrors, normalizes or bounding-box-fills them. Clothing re-fits to regions; regions never change.
- Garment pixels bind to Paolo's CANDD side-locked per-direction bone map (BINDING LAW).
- Palette bug (7/6): decoder read 3-byte RGB while packIdx wrote 4-byte RGBA, producing rainbow characters; Paolo flagged character colour repeatedly.

## Early UI palette (combat / city, July 2026)
- Dark `#141210` button faces, `#2a2418` borders, `#b89a6a` text, Space Grotesk, radial-gradient round mode button.
- Paolo wanted the city UI to match combat exactly, REROLL top-right next to KEY, face portrait bottom-right "exactly like combat module".

## Dead Eye Dial art directions (first try at a permanent direction)
`dead_eye_dial_directions.html`, four switchable looks, Paolo to pick:
0. COLLAPSE: falling red market numbers, gauge dial, SELL button.
1. FIFTH: tesseract grid, violet vital, white-light killshot, time-echo arcs, NOW button.
2. AMALGAM: drifting glyph columns of uploaded selves, iris/eye dial, magenta, SEVER button.
3. ASH: desert dust, bone and ember, almost no glow, FIRE button.

## Later UI law: do not look vibe-coded (fall 2026)
From the Judge Queue playbook distilled out of Bohemia. Paolo: "People can look at it and be like, yep, that was coded."
- Banned tells: default fonts (Inter, Poppins, Space Grotesk, Geist), dark mode as reflex, 1px grey borders, rounded cards in rounded cards, purple-blue gradients and glow, tiny letter-spaced caps labels, three feature cards in a row, emoji icons. A gate counts the tells.
- The look comes from the world: labels painted, stamped, scratched or lit; panels have thickness; corners cut at 45 degrees.
- **Gold = you** (your objective, your verbs). **Cold teal = the machine** (counts, timestamps, places). People are plain ink. Never information by colour alone.
- Rule line 2px at 3.78:1 contrast; 44px touch targets at 390px width; **SUN MODE by default**, judged on a phone in daylight; nothing pops up.

## Things Paolo hated (verbatim)
- "I dont like how u made the new battery shit like 3 batteries thats so fucking ugly" (11/20)
- "did u add some dogshit billboards wtf is that" (11/20)
- "the footprints around the city are ugly as fuck"
- "I hate when you add my buildings and they look like they're floating on top of the map rather than actually being integrated" (rule 479)
- Confetti: equal-weight variety (desert tiles, weather siblings) reads as noise; one wall style per community.

## Related
- [[graphics-pipeline]]
- [[tile-pipeline]]
- [[judge-queue-voting]]
- [[bohemia-combat-dead-eye-dial]]
- [[how-paolo-likes-claude-to-work]]

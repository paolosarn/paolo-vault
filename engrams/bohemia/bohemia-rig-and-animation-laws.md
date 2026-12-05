---
title: BOHEMIA — Rig, Depth, Garment, Gun & Ragdoll Laws
bubble: bohemia
tags: [bohemia, rig, animation, depth-law, rig-law, gun-laws, ragdoll, laws]
sources: [archive/projects/bohemia-the-game/bohemia-gdd-v4.md, archive/chats/2026-07-02_depth-law-rig-law-locked-alpha-0-2-merge-app-7-2-26.md, archive/chats/2026-07-02_ragdoll-physics-gun-laws-contralateral-buildkit-reborn-7-2-2.md, archive/chats/2026-07-02_skin-editor-face-ramps-rig-width-law-alpha-0-9-7-2-26.md, archive/chats/2026-06-30_bohemia-gd-06-29-26.md, archive/chats/2026-06-28_bohemia-gd-6-27-26.md]
updated: 2026-12-05
---
# BOHEMIA — Rig, Depth, Garment, Gun & Ragdoll Laws
> Paolo built the Bohemian Rig by hand over sleepless nights; it is the law of the land, and every pixel of every animation answers to it.

## How the rig was born (6/27–7/2)
- 6/27: run-animation war across 8 directions (mirrored arms, skinny torso, jumping-jack S/N). Per-direction DEPTH table born.
- 6/29: pivot from joint-dragging to a **56x56 paint tool**; Paolo's **3-point waist bar** spec ("I don't want it to be a point. I want it to be a straight line"). Rigid skinning (one bone per pixel), inverse sampling (no holes), 12 per-part layers.
- Paolo, 6/29: "ive lost two nights of sleep trying to better this bro idk why u didnt tell me earlier ... idk why you dont have foresight fr."
- 7/1–7/2: rig declared finished; five-block save rule (skeleton + layers + pose + layerOverride + swingAmt always together). Paolo then stopped hand-painting pixels: "all art production is Claude's job."
- 7/2: Paolo, all-caps: "I DIDNT SPEND TWO DAYS BUILDING A WHOLE NEW RIG FROM THE GROUND UP FOR YOU TO HAVE IT SECONDARY." Then: "WE FIXED THE DEPTH ISSUE AND ARMS ARE COORDINATED CORRECTLY!"

## Core laws (LOCKED)
- **SACROSANCT RULE:** Claude never reshapes Paolo's painted regions (12 parts, 8 directions).
- **RIG LAW (7/2):** BAKED.pose (6 hand-posed dirs; S/N at rest) is the base for ALL rendering, NOT BAKED.skeleton. Art binds at rest, deforms to pose + clip delta in one shot. All 8 dirs verified within 1px.
- **DEPTH LAW (7/2):** layerOverride — LOWEST index = NEAREST (earlier builds had it inverted). Torso cloth never buries a near arm. S arms+hands nearest; SE/NE B-arm near; NW/W/SW A-arm near. Fix matched Paolo's observed screen, not textbook draw order.
- **BINDING LAW:** everything binds via Paolo's CANDD side-locked per-direction map (3px spill).
- **A/B chains are screen-side** (A = screen-left always).
- **MIRROR RULE:** arm rotations negate on W/SW/NW.
- **ONE PACKAGE LAW:** rig edits propagate everywhere live (postMessage, 700ms debounce).
- **CONTESTED CELL CHAIN (7/3):** FACE > HEAD > NECK > TORSO.
- **HEAD RIGID STAMP LAW (7/2):** the head never changes shape; integer translation only.

## Motion & anatomy laws
- IDLE = breathing, feet never move. HEAD BOB (N/S, 1px). N/S CRUNCH: legCompress walk 0.72 / run 1.0 / crouch 0.38. N/S ARM CRUNCH. CONTRALATERAL LAW (diagonals fixed via ARMSIDE flip table 7/2). PIXEL SNAP. SWING LAW. WIDTH LAW.
- ANATOMY LAW v2: one base tone + one darker, NO black shadows; per-limb-group contours; anatomically correct, no censor blocks. Skin ramp #1C1618 / #967662 / #C2A48E / #E9D2C0 / #F2E0D0 + #BA8E78.
- FAR-ARM LAW, SEATED LAW, HAND LAYER LAW.

## Garment laws
- 9 slots → ~13 (body, facial, glasses, hair, hat, jacket, pants, shirt, shoes). Garments 24x50 at (16,3).
- GARMENT CONTACT LAW: pants legs+feet; shoes ≤2px below knee; shirt/jacket torso+arms; hat upper head — "THE DURAG IS THE ULTIMATE SKELETON."
- JACKET OPEN FRONT; HAIR COVER (N/NE/NW); ramp-index colors ("one jacket becomes fifty").

## Gun laws (7/2)
- IK stretch killed: straight arm at exact segment lengths.
- **GUN ELBOW GRAVITY LAW:** IK picks the elbow that hangs LOWER on screen.
- **HAND OWNS THE GUN:** weapon anchored to the resolved hand joint (worst gap 0.38px).
- **GUN-UNIT LAYER LAW:** both hands + weapon = one unit; nearest when aiming toward camera, behind when aiming away.
- Beat-locked breathing on pistol and two-hand.

## Ragdoll laws (7/2)
- Verlet ragdoll with Paolo's **three body laws: limb lag, waist tension spring-back, arm curl**. Joint resistance (head never pendulums); heave toned down to "a subtle flex."
- HINGE LIMIT LAW, ANTI-JACKKNIFE LAW (if the neck comes toward the legs, bounce back).
- **HEADSHOT spec:** head snaps back (0–0.08), torso + knees fold (0.10–0.45), arms hold up on inertia (0.15–0.35), torso falls back (spine ≥ -0.55), arms in last (0.72–1).
- Ragdoll exemption: terminal clips never cached or beat-bucketed.
- Death shuffle in [[bohemia-combat-dead-eye-dial]].

## Clip set (19)
idle, walk, run, pistol, two-hand, deadeye, melee, reload, hurt, crouch, kneel, lean, lean-x, lean-p, lean-2h, sleep, headshot, ragdoll, death.

## Related
- [[bohemia-characters]]
- [[graphics-pipeline]]
- [[bohemia-production-laws]]
- [[bohemia-combat-dead-eye-dial]]

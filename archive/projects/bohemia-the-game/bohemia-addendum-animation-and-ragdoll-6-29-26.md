# BOHEMIA — ADDENDUM: ANIMATION MODULE, RAGDOLL & MOTION RULES
### Updated 7/2/26: RAGDOLL EXEMPTION locked (the one off-beat element).
### 6.29.26 · Babypunk / Punk4Prez
### Folds into the rig/zones canon. Read BOHEMIA_ADDENDUM_RIG_AND_ZONES_6.29.26.md first.

This logs the Animation module direction and two new gameplay-mechanic ideas. Tags:
**[LOCKED]** = decided, build to it. **[BUILT]** = exists in the prototype now.
**[IDEA]** = someday, NOT a committed mechanic yet. **[PENDING]** = needs an answer.

---

## ANIMATION MODULE — what it is
A dedicated **Animation** screen off the 0.1 home menu (its own module, not inside Rig
Lab). It exists to LET PAOLO JUDGE motion, not tune it. Everything renders through the
same HD path as the Character Lab and runs on the 120 grid.

### Hard rules carried in
- **[LOCKED 7/2/26] GUN CLIP LAWS (the dial-game clips, the whole reason the rig exists).**
  Paolo: the gun-holding clips were always the weak ones and they matter most.
  Root causes found by measurement and fixed at source (bohemia_retarget.js +
  build23 clips), verified by an 8-direction gun suite:
  1. **STRETCH BUG (the big one):** solveIK's out-of-reach branch scaled the
     elbow along the UNCLAMPED target vector, stretching the upper arm by
     dist/reach on every aim whose grip point sat past arm's length. Fixed:
     straight arm at exact segment lengths. Arm integrity now conserved within
     1px on every gun clip, every direction.
  2. **GUN ELBOW GRAVITY LAW:** bend='auto' in IK picks whichever elbow
     solution hangs LOWER on screen. Fixed bend signs were chicken-winging the
     mirrored family. Gravity is the same in every direction; let it decide.
  3. **HAND OWNS THE GUN:** the weapon renders anchored to the RESOLVED hand
     joint, never the requested grip target. Hand-posed dirs (S, SE) had the
     gun floating 3.5 to 4px off the hand; now worst gap 0.38px across all 8.
  4. **ALIVE ON THE BEAT:** pistol and two-hand were statues (ph unused). Now
     beat-locked breath: aim-hand sway, tiny chest rise, both rifle grips
     riding the SAME breath so the weapon stays rigid (measured).
  5. **SEGMENT TRUTH:** IK measures limb lengths from the current posed chain,
     not raw rest, so Paolo's hand-posed dirs keep their authored proportions.
  Suite: arm-length conservation, no-chicken-wing, beat-life delta, rigid-rifle
  grip correlation, all 8 dirs x pistol/two-hand/deadeye.

- **[LOCKED 7/2/26] RAGDOLL BEHAVIOR SPEC (Paolo's direction, verbatim intent).**
  The death fall is not a uniform collapse. Three laws of the body:
  1. **LIMB LAG:** when the body drops, the limbs STAY PUT (inertia) until the
     torso falls beneath them, then they follow. The torso leads, everything
     else is dragged.
  2. **WAIST TENSION on front falls:** falling toward the stomach, the body
     hits, almost SPRINGS BACK UP at the waist (tension), then settles back
     down. One bounce, elastic, human.
  3. **ARM CURL at rest:** after the body settles, the arms slowly curl
     inward a little. The last thing that moves. Then stillness, then corpse
     delta.
  4. **[LOCKED 7/2/26] JOINT RESISTANCE, THE HEAD NEVER SWINGS:** Paolo's
     tuning verdict on the first live build: the whip at impact is right, but
     after it the head must NOT keep swinging around, and all limbs want more
     resistance between them. Implemented as joint friction: after the impact
     window every limb damps toward its parent joint's motion (applied after
     the constraint pass so it bleeds real relative velocity), the head gets
     the stiffest neck (0.5, rising to 0.75 after the waist heave: one whip
     with the shot, then it rides the body). Enforced by test: max one
     direction flip of head-relative motion after settle, no pendulum ever.
  5. **[LOCKED 7/2/26] HEAD STANDS WITH THE BODY (built + measured):** the
     head stands up straight with the body through the fall, aligned with the
     spine, never twirling. Two mechanisms, both live in the alpha:
     (a) neck joint resistance raised to 0.88 falling / 0.95 after the heave
     (was 0.5/0.75); (b) SPINE CONE: after the whip window (t>0.12s) headTop
     is angularly clamped onto the waC->neck spine line, cone ~20deg while
     falling, ~8deg once the heave has fired, pull strength 0.85 to the cone
     edge. The correction moves p AND prev together: rigid repositioning,
     zero velocity injected, never fights the solver. The impact whip is
     untouched (impulse fires before the t>0.12 gate).
     MEASURED (headless harness `_hstest_head.js`, runs the SHIPPED hsStep
     verbatim, both knock directions): whip 6.5-7.2deg at impact, falling max
     21.4deg, settled max 0deg, rest alignment 1.3-1.5deg, zero pendulum
     flips, corpse freezes. 12/12 checks. Heave already softened (waist +1.0,
     chest +0.8, pelvis +0.3, no bunny hop).
  Multiple death variants are wanted, not one canned fall. [PENDING, Paolo's
  call: how many variants and which trigger contexts (headshot vs body kill vs
  fall direction).]

- **[LOCKED 7/2/26] THE RAGDOLL EXEMPTION — the ONE thing allowed off the beat.**
  Paolo's words: the headshot ragdoll death is the only element in the game permitted
  to run off the 120 grid. It runs on REAL ragdoll physics time, per-frame Verlet
  integration, unquantized. Reason, and this is the design, not a compromise: if the
  ragdoll is beat-snapped it looks ugly and fake; a real physical death deliberately
  POPS out of the metronome world "like a sore thumb" because a death IS important
  and should read as a rupture in the rhythm. Everything else stays on the grid.
  Engine consequences: the terminal ragdoll frames are NEVER phase-bucketed, never
  FrameCached, never quantized to heartbeat buckets — they are one-shot physical
  simulation drawn per frame. The clip STARTS on the beat the kill lands (the shot
  itself is still on the grid); everything after impact is free physics until rest,
  then the corpse is a static delta. FrameCache is for looping clips only; any future
  cache/bake pass must exclude TERMINAL ragdoll animation by law.

- **[LOCKED] 120 BPM is the law, scrub included.** One clock, BEAT=0.5s. Every clip
  cycle is measured in beats. Nothing in the game, visual or audio, runs off the grid.
  Do not ask about this again.
- **[LOCKED] HD = scale2x, same as the Character Lab.** Author 1x (24x50), DISPLAY 2x
  via the lab's exact scale2x to 48x100. Never nearest-neighbor blow-up (the "poop").
  The anim module now renders body AND every limb at 48x100.
- **[LOCKED] Hallucinate holes, never flat-fill.** Any time a limb/leg/torso moves and
  exposes pixels (arms swinging, hip pivoting up/down in walk, kneel, etc.), inpaint
  the hole from nearest neighbors, weighted vertical >2x so the WAISTLINE reconstructs
  the torso-into-legs gradient. Flat averaged fill is banned.
- **[LOCKED] Camera never zooms into a body part.** Whole body, stable scale, always,
  every pose including horizontal ones (sleep, ragdoll). The old auto-fit that zoomed
  into the upper torso on falls/sleep was a bug and is removed.
- **[LOCKED] Paolo does NOT tune animations.** No nudge/aim/raise/export UI. That row
  is removed as wasted space. Paolo stays in the loop for COLORING and pixel/graphic
  fixes only, never animation timing. Claude owns all animation work.
- **[LOCKED] Notes box stays pinned and never moves the screen.** Typing a comment must
  not zoom or jump the view (16px input kills iOS zoom; box is fixed with its own
  scroll, COPY/CLEAR).
- **[LOCKED] Use the skeleton to its fullest.** The 8-direction rig was built for a
  reason. Build as many realistic animations as possible; Paolo judges them all. More
  good animation only helps the game.

### [BUILT] Clips currently in the module
idle, walk, run, pistol, two-hand, dead eye, melee, reload, hurt, crouch, kneel, lean,
lean+crossed, lean+pistol, lean+two-handed, sleep, ragdoll (interactive), headshot
(ragdoll death). 8-direction dial, wear toggles, play/pause, beat-locked scrub, Amalgam
title card, autoplaying 120 theme.

## ONE SKELETON DRIVES EVERYTHING [LOCKED architecture]
The ragdoll's bone renderer (each limb a solid piece drawn along its bone vector) was the
only thing that looked right, so **every animation now runs through that same renderer.**
Kinematic clips set joint angles via forward kinematics; aiming/gripping uses **two-bone
IK** so the arms truly articulate shoulder→elbow→hand and both hands can grip a gun.
- No more separate janky arm path, no floating pixels (every limb is a solid bone piece).
- **[LOCKED] Verify by rendering, never ship blind.** Poses are rendered to frames and
  eyeballed before shipping. The earlier bad poses came from shipping code that merely
  "ran." That era is over.
- **[LOCKED] Real drawn weapons:** a two-handed gun spans both hands along the barrel; a
  pistol sits in the dominant hand. Dead-shot = two-hand grip + recoil kick + muzzle
  flash + dial on the beat.
- z-order flips by facing so the far arm sits behind the torso, near arm in front.

---

## THE RAGDOLL — real-body, light physics [LOCKED direction]
Replaces the old stiff headshot drop, which was garbage. **Feel target: a real body,
not rubber.** Weighty, stiff joints, falls and settles like a corpse.

- **[BUILT] Verlet ragdoll on the rig skeleton** (head, neck, shoulders, elbows, hands,
  hip, knees, feet). Rigid torso triangle = weighty trunk; soft angular springs on
  elbows/knees so limbs resist like real mass instead of noodling. Gravity, floor
  collision + friction, settles flat. Verified stable (no blow-ups) and settling on the
  floor across all 8 facings.
- **[LOCKED] Falls respect all 8 facings.** A headshot drops the body BACKWARD relative
  to the way it was facing (E tips left, W right, SE up-left, SW up-right, etc.), not a
  left/right tip-over. This is WHY the 8 directions exist.
- **[LOCKED] Realistic headshot death:** torso pitches back, knees buckle, hands fly up
  from inertia, body collapses and settles. Not a stiff rotation.
- **[BUILT] Drag-to-fling:** thumb-grab any joint and throw the body; the rest follows
  through the constraints. Paolo can play with the skeleton directly.
- **[IDEA→OK to pursue] Lightest-of-light physics in the live game is acceptable** to
  Paolo. Don't go overboard; a real-body death/impact ragdoll is welcome.

---

## NEW GAMEPLAY MECHANICS (logged, judge later)

### [IDEA] Dual pistols / akimbo — risk vs reward
Paolo wants to explore carrying TWO pistols instead of one as a risk/reward mechanic.
NOT designed yet. The shape to figure out later: more output/coverage in exchange for a
real cost (e.g., harder dial, no support hand for cover/reload, accuracy or wound
penalty). Flagged for a dedicated design pass. **[PENDING]** the exact trade.

### [LOCKED] Grid movement lands on the 120 grid
We haven't built tile movement yet, but lock the rule now: **moving one tile in any
direction completes exactly on a beat** — you arrive dead-center on the next tile on the
120 grid. Footfalls, arrival, and the walk cycle all quantize to 120. This matters a lot
once positioning is built.

---

## THE DEPTH ILLUSION — faking toward/away in a 2D paper-doll [LOCKED]
A 2D rig can only TIP left/right in-plane. Toward-camera and away-from-camera falls
and the four diagonals are sold with a **scale + foreshorten trick** (the same insight
as the crouch shrink), driven by facing:
- `depth = sin(faceAngle)` (+1 faces camera / S, -1 faces away / N).
- `lateral = cos(faceAngle)` (+1 E, -1 W).
- **Lateral** is handled by the in-plane physics tip (E tips left, W right).
- **Depth** is handled at render time: as the body falls, scale the whole figure UP +
  slide DOWN when falling toward the camera, scale DOWN + slide UP when falling away,
  with a vertical foreshorten (squash) as it goes flat. Diagonals blend both.
- A headshot drops the body BACKWARD relative to facing, so a south-facer (facing you)
  falls away and shrinks; a north-facer falls toward you and grows. Verified in render.
- **[LOCKED] Same trick belongs in walk and any "toward/away" motion** — never literally
  translate the character to fake depth; scale/foreshorten + a planted-foot shuffle. The
  walk reads as walking toward you on S without the character actually leaving its spot
  (the world will scroll later).

## POSE FIXES FOLDED IN [BUILT]
- **Idle:** legs stay planted; only the upper body breathes. No whole-body float.
- **Walk:** legs are clean solid pieces that TRANSLATE (lift + shuffle), not rotate
  (rotation was spawning the floating pixels). Seam inpainted. Forward-sell via the
  depth scale on the stepping leg. No more detached pixels.
- **Dead Eye:** both arms actually animate, raise to a two-handed dead-shot aim, recoil
  kick + muzzle flash on the beat, dial needle snaps to center on fire. Real shooting.
- **Crouch:** keeps the shrink, plus a small facing-depth foreshorten.
- **Lean-crossed:** real crossed forearms over the chest (body arms removed, two
  forearms posed crossing). **Lean-pistol / lean-2H:** body's flat arms removed, posed
  arms actually hold the weapon. No more goofy flat arms.
- **Sleep:** the horizontal body is centered and rotated within the scene buffer so the
  "invisible square window" no longer chops it.
- **Ragdoll spring resistance [LOCKED]:** when the torso tries to crunch down onto the
  legs, a human-like spring snaps it back the other way (neck/shoulders repelled from
  the foot point below a threshold). Death no longer folds flat like a deck chair.

---

## STILL OPEN
- **[PENDING]** Dual-pistol risk/reward trade — full design pass.
- Pose polish is Claude's job, not Paolo's: aim/lean/kneel angles are v1 and will be
  refined by Claude (Paolo judges, doesn't tune).
- Dead Eye Dial in the anim module is a first attempt (arc + sweeping needle firing on
  the beat); the real dial visuals live in the combat build and will reconcile later.
- More animations to come (Paolo: as many realistic ones as possible).

---
*Addendum 6.29.26 — folds into the rig/zones canon. File is the memory.*

---

## OMNIDIRECTIONAL FALLS (7/2/26, built, Paolo's eyeball pending)
Paolo's call: bodies must fall backward/forward too, not just screen left/right.
Verdict adopted: YES omni, via ONE canonical physics sim projected onto the
knock axis, NOT eight physics models. All locked fall laws (limb lag, waist
tension, arm curl, joint resistance, head-stands-with-body, ragdoll exemption)
run untouched in fall space; a projection layer owns the direction:
- Sim always topples +u. Knock direction = screen vector K=(cos th, sin th*FALL_YC).
- FALL_YC=0.55, the standard 3/4 depth compression. E/W = identity projection
  (today's falls exactly). N/S topple up/down-screen foreshortened. Diagonals mix.
- Body WIDTH comes from the rest pose per joint, so shoulders keep their spread
  on depth-axis falls (measured: S-knock corpse lies down-screen, 8px shoulder
  width preserved, head stays on the fall column).
- KNOCK selector in the alpha: AUTO (opposite facing, the shot-from-the-front
  default) plus all 8 compass dirs for eyeballing.
**[LOCKED 7/2/26] Paolo's verdict: omni fall approach APPROVED ("I like the
direction with the headshots"). The one-sim-plus-projection architecture is
the law for any future physics or lying animation that needs a direction.**
[PENDING, Paolo's eyeball: FALL_YC 0.55 tune; whether face-down falls should
swap to back-facing sprites mid-fall or keep the facing sprites (currently
keeps facing).]

## SLEEP / LYING ORIENTATION (7/2/26, answered)
Does omnidirectional lying break the engine: NO. Clips are per-direction pose
data; a lying pose is just numbers. Sleep orientation is BED-DRIVEN, so lying
poses get authored per orientation a bed actually needs, on demand. Cheap.
No engine change required.

## CANDIDATE CLIP BATCHES #1 + #2 (7/2/26, in review, 24 total, batch closed per Paolo: no more until verdicts)
Batch #2 (12): sneak, limp, drunk, jump, eat, drink, smoke, talk, nod,
look-around, stumble, fistpump. Gait candidates (sneak/limp/drunk) obey
headOn/nsGait, contralateral, and mirror laws like walk/run.
ALL-8 REVIEW GRID (7/2/26, built per Paolo: "I need to see it all eight
angles"): the alpha now shows every clip in all 8 directions simultaneously,
a labeled 8-tile grid animating in phase lockstep, ON by default, ALL 8
button toggles back to single view. Terminal clips (headshot/ragdoll/death)
fall back to single view because the ragdoll sim is one body.
Batch #1 (12): 12 new 8-directional clips shipped for thumbs-up/down review, marked * orange
in the CLIP list: wave, point, cheer, clap, sit-ground, pickup, hammer, carry,
shrug, hands-up, dance, pray. All 12 measured finite + bounded across 8 dirs x
16 phases before shipping (24/24 across both batches).
REVIEW PROTOCOL (locked): the source STRING is the single truth, it runs
(eval'd into POSE) and exports verbatim via COPY EXPORT, so the paste-back is
exactly what Paolo judged. Thumbs up = string moves into POSE permanently next
build. Thumbs down = DELETED from sources, never re-added (the Dead Eye
deletion law now covers animation candidates too). Votes persist in the app;
COPY EXPORT is triple-redundant (clipboard API, execCommand fallback, visible
selectable textarea).

---

## DIRECTION-SIGN LAW (7/2/26, LOCKED after Paolo caught wrong-direction arms in the candidate batch)
The retargeter's rotation angles are SCREEN-signed, with NO auto-mirroring
anywhere in applyPose: below the pivot + swings screen-LEFT (arms, legs);
above the pivot + swings screen-RIGHT (head, spine). A raw angle therefore
means opposite things on E vs W. HARD RULE: gesture clips NEVER use raw
angle signs. They use the rig-derived helpers (live in the alpha next to
gunT): gR(d)/gL(d) = the natural raise sign for that arm (toward facing on
profiles and diagonals, OUTWARD from the body midline on head-on views,
read from the rig's own shoulder positions); fwdS(d) = swing toward facing;
spF(d) = forward-lean spine sign, 0 on head-on because 2D cannot lean into
depth. Gait clips keep using the walk/run mirror law (RUNMIR x depthFlip x
ARMSIDE) which was always correct.
All 13 raw-signed candidates were rewritten on the law and visually verified
(wave, cheer, carry, hands-up, dance, shrug, talk, fistpump, stumble,
hammer, pickup, nod, look-around).

## SHEET HARNESS IS NOW THE RENDER-VERIFY RULE MADE PERMANENT (7/2/26)
`_pose_harness.js` runs any clip through the REAL pipeline (RT.applyPose +
Paolo's baked RIG) and dumps skeletons; `_sheet.py` renders labeled contact
sheets (8 dirs x 4 phases, color-coded limbs: body-L arm blue, body-R arm
red, screen-L leg yellow, screen-R leg purple, rest ghost gray). NO clip
ships without Claude viewing its sheet. The bounds-only numeric check that
let the wrong-direction batch through is demoted to a supplement, never the
gate. Both harness files are build-kit members now.

---

## N/S ARM WIDTH LAW (7/2/26, LOCKED, ENGINE-ENFORCED FOREVER)
Paolo's rule: on head-on views (N/S) arms NEVER swing wide off the body. This
is not a clip convention, it is enforced by the pipeline itself so no clip,
present or future, can violate it: `RT.nsArmClamp` (lives in
bohemia_retarget.js, one definition shared by the app and the sheet harness)
runs inside posedSkel for every head-on frame. Lateral spread from the
shoulder is clamped: OUTWARD budget 3.5px (calibrated just above locked
crouch's swing, so every locked clip passes through untouched, 80/80 goldens
green), INWARD budget 8px (the crunch law and clap live there). Excess
lateral is scaled out and traded for a depth TUCK: the arm compresses toward
the shoulder (30% of the removed spread), selling the motion as toward/away
from camera. Wide gestures (cheer, wave, hands-up) become raised-close-to-
body on N/S, exactly the head-on depth language of the crunch law.
Exempt: sleep, ragdoll, death, headshot (lying and terminal clips keep their
spread; the ragdoll exemption extends here).
MEASURED: all 25 clips x N,S x all phases through the real pipeline, worst
outward spread 3.4px, zero violations. The law assertion is part of the
sheet-harness verification flow.
The E/W direction-sign law from earlier today stays consistent forever, per
Paolo's confirmation.

---

## N/S LAW TUNE + HAND VISIBILITY LAW (7/2/26, Paolo's verdicts, LOCKED)
1. TUCK SOFTENED: the depth-tuck in nsArmClamp drops from 0.3 to 0.15 of the
   removed spread, per Paolo: less dramatic. Width law re-measured after the
   change: worst outward spread unchanged, law holds.
2. HAND VISIBILITY LAW (LOCKED): on head-on views (N and S) the hands are
   ALWAYS visible and nearest to camera. Facing S the palms face the camera;
   facing N the same rule applies per Paolo. Implemented at order-resolution
   time in paoloOrder: parts 7/8 (HAND-L/HAND-R) are promoted to the front of
   the draw order, keeping their relative authored order. The baked
   layerOverride data itself is UNTOUCHED (sacrosanct); this is a pipeline
   law, N and S only, all other facings keep Paolo's authored order exactly.
   PIXEL-VERIFIED: N carry pose had 0 visible hand pixels without the law
   (hands fully buried behind the torso), 24 with it; S carry 13 to 21.
   Goldens unaffected (the suite hashes with orderOverride null), 80/80 green.

---

## HAND LAYER LAW CORRECTED (7/2/26, Paolo's call, LOCKED, supersedes the
## "hands nearest on N and S" entry above)
Claude misread the first instruction and made hands nearest on BOTH head-on
views. Paolo's actual law: facing S the hands are NEAREST to camera (palms
face the viewer, always visible). Facing N the hands are the FARTHEST (they
hang in front of a body that faces away from camera; the body hides them).
Implemented: parts 7/8 promoted to draw-order front on S, demoted to the back
on N, relative authored order kept both ways, baked layerOverride untouched.
PIXEL-VERIFIED on the carry pose: S = 21 hand pixels visible on top of the
torso; N = 0 hand pixels (body correctly hides them). Goldens 80/80.

---

## MINIMUM HAND SLIVER LAW (7/2/26, Paolo, LOCKED)
On head-on views (N AND S) each hand shows AT LEAST a thin rectangle, 8px
minimum, of hand skin tone AT ALL TIMES. The layer depth is NOT changed:
S hands stay nearest, N hands stay farthest per the hand layer law. But if a
pose buries a hand below the 8px minimum, buildFrame stamps a 2x4 sliver of
that hand's part id at the hand joint so a hint of hand always reads through,
painted in the same hand skin tone by the normal ramp. Fires only when
needed: natural poses (idle 11-13px per hand) never get stamped. Exempt clips
same as the width law (sleep/ragdoll/death/headshot).
MEASURED: N carry (the zero-visible-hands worst case) now guarantees 8px per
hand; all four checked combos (N/S x carry/idle) pass, goldens 80/80.

---

## NE/SW HAND SWAP (7/2/26, Paolo, LOCKED)
On NE and SW the hand layering was reversed for every animation. Fix: the two
hands SWAP draw-order positions on these two facings only (part 7 takes part
8's authored rank and vice versa), applied at order-resolution time in
paoloOrder. Baked layerOverride untouched as always. All other facings keep
their exact order: S hands nearest, N hands farthest, SE/NW/E/W pure authored.
VERIFIED: contested-cell dominance flips on both facings through the real
skinner (NE clap: near hand's 8 claimed cells surrendered after the swap; SW
mirrored). Goldens 80/80.
This completes the full hand layer stack: width clamp + soft tuck + S nearest
+ N farthest + 8px sliver on head-on + NE/SW swap.

---

## HAND SPECIAL TREATMENT PHILOSOPHY (7/2/26, Paolo's words, filed the turn he said it)
Why hand layering lives in CODE, not the rig: the default rig layer order is
exactly how Paolo wants it for standing and simple animations, possibly all
animations at rest. But animations demand logical, per-situation hand
layering that is more complicated than one static rig order. His stated
logic examples, verbatim intent: think about whether the right hand goes in
front of the body when an animation faces northeast, whether the left hand
goes in front of the body when it faces southwest. Left and right hands
ALWAYS get special treatment on north and south facing animations (built:
S nearest, N farthest, 8px sliver).
LOCKED PRINCIPLE: the hands are the one body part permitted to move NEARER
or FARTHER through the layer stack as animation logic demands. Every other
part keeps Paolo's authored order.
CURRENT STATE: NE/SW ship with a full static swap (every animation including
standing).
[PENDING, Paolo's call: whether NE/SW should stay a static full swap, or go
DYNAMIC per pose (hand renders near/far based on where the animation puts it
relative to the body, standing keeps the rig default order). His message
leans dynamic ("hands can go nearer or farther through the layers") but the
static swap is what he explicitly ordered and it shipped. His eyeball on the
build decides.]

---

## DYNAMIC HAND LOGIC N/S (7/2/26, Paolo: "absolutely", LOCKED, resolves the fork above)
The N/S hand layer is resolved PER FRAME from the pose, not frozen per
facing. Architecture: buildFrame captures the pose's present flags and calls
handOrder(d,present) every frame; the skinner's claim order AND the paint
RANK both use the per-frame result. Default stays the anatomical truth
(hands in front of the body: S nearest, N farthest). A clip that puts hands
BEHIND the body declares _handsBack:true in its pose and the layer flips
that frame (S hands drop back, N hands come forward). Rig default remains
the standing truth; NE/SW keep the static swap (Paolo's dynamic ruling named
N and S).

## HEADSHOT: STATIC SHOULDERS + HAND INERTIA (7/2/26, Paolo, LOCKED)
1. STATIC SHOULDERS: shoulders ride the torso rigidly through the whole
   fall, zero independent flail. Shoulder kicks removed from the impulse;
   every sim step both shoulders are pinned back onto the torso frame (rest
   offsets rotated by the current spine orientation, p and prev moved
   together, no energy injected). Measured drift off the torso frame: under
   0.6px for the entire fall.
2. HAND INERTIA: when the body drops, the hands stay in the air and are
   visibly ABOVE the torso mid-fall, then get dragged down late. Hands
   nearly freeze (damp 0.10) for 0.34s, elbows follow sooner (0.30 for
   0.28s), legs keep the original limb lag. Measured: hands peak above the
   torso center mid-fall on both knock directions.
3. Consequence tune: the head spine-cone pull went 0.85 to 1.0 (hard clamp
   to the cone edge) because the pinned shoulders transmit the whip harder;
   whip now snaps 29.5deg at impact (reads as a harder headshot), then
   falling max 20.1deg, settled and rest exactly 8.0deg, zero pendulum
   flips. 16/16 ragdoll harness checks, goldens 80/80.

---

## ALL-DIRECTION DYNAMIC HAND LAW (7/2/26, Paolo, LOCKED, supersedes the N/S-only ruling)
Left and right hands are dynamic in EVERY animation, EVERY direction. HANDS
ONLY: Paolo raised making arms or all parts dynamic and ruled it out himself,
it goes against the rig; the arms remain his authored per-direction depth
art. Per frame, per hand:
- N/S: geometry is blind on the depth axis, so the anatomical default holds
  (S nearest, N farthest), flipped per frame by the clip's _handsBack flag.
- E/W and all four diagonals: the screen X axis IS the front/back axis, so
  the hand's lateral position vs the chest decides. In FRONT of the body
  along the facing: toward-camera facings render that hand NEAREST, away
  facings FARTHEST. BEHIND the back: the opposite. Deadband of 2.5px keeps
  the authored baseline (including the NE/SW swap) when the pose says
  nothing, so rest and idle keep Paolo's rig order exactly.

## HEADSHOT TRACKING CAMERA (7/2/26, Paolo's bug call, FIXED)
The omni fall pushed the body out of the preview frame (S-knock corpse
extended ~18px below the canvas) and the hand-inertia hands made it worse.
Fix: per-frame tracking shift in hsPose keeps the whole body inside the
canvas at STABLE SCALE, pure pan, never zoom, honoring the camera law. The
per-frame body span always fits because the body folds as it falls; the pan
absorbs the travel. MEASURED: zero out-of-frame joints on E/W/S/N/SE knocks
across the entire fall.

## JUMP FIX + HAMMER GRAVITY + LIFE PASS (7/2/26)
- JUMP (kept per Paolo): was missed in the direction-sign rewrite, raw signs
  flung arms backward on W. Rewritten on gL/gR/spF; measured: arms fling
  toward the facing on every lateral dir.
- HAMMER: the chop now ends DOWN, hitting a nail with gravity: raise up-back
  1.1 rad, strike drives to near-hanging forward-down with a forearm snap,
  body weight drops 1px on impact. Measured at the strike frame: hand below
  elbow, elbow at shoulder or below, all 8 dirs.
- LIFE PASS on the statics Paolo flagged as not-even-animations: hands-up
  (breath sway + alternating forearm tremble + weight bob), carry (load bob,
  weight shifts, head nod), sit-ground (breathing, slow head glance),
  point (extend-hold-jab-retract cycle instead of a static hold). All on the
  120 BPM grid, all through the direction-sign and width laws.

---

## DIAGONAL HAND LAW (7/2/26, Paolo's corrections from the build, LOCKED,
## "the new law for all animations going forward")
Per-facing hand-depth corrections, each the FLIP of where the previous laws
put that hand, FIXED for every animation, winning over both the authored
baseline and the dynamic per-pose logic on these four facings (the other
hand keeps the existing laws):
- NE: LEFT hand (part 7) to the BACK
- NW: LEFT hand (part 7) to the BACK
- SW: LEFT hand (part 7) to the FRONT
- SE: RIGHT hand (part 8) to the BACK
VERIFIED against the shipped handOrder: named hand sits at its forced
extreme across spread, crossed, stacked, and null poses, all four facings;
E/W/N/S untouched. A null-pose hole (early return skipping the law) was
caught by the probe and fixed before shipping. Goldens 80/80.

## ALL CLIPS ON THE TABLE (7/2/26, Paolo, LOCKED)
The thumbs review now covers the ORIGINAL animations too, everything is on
the chopping block. The REVIEW row shows for every clip, tagged [cand] or
[orig]. COPY EXPORT now emits: candidate keeps with paste-ready source,
candidate kills, ORIGINALS KEEP list, ORIGINALS KILL list (killed originals
get deleted from sources, never re-added, deletion law applies), and the
combined unjudged list.

---

## PAOLO'S RIG LAYER RE-AUTHORING ADOPTED (7/2/26, SUPERSEDES the swap law,
## the DIAG_HAND_LAW, and the static S/N hand promotions)
Paolo re-authored the hand layers in the rig itself and exported. The new
export is the baked truth: SE right hand rank 0 NEAREST, NE left hand rank
11 FARTHEST, all 8 facings re-tuned, plus head/neck cell touch-ups on 7
facings. Adopted into _baked.json (his data, verbatim). The stacked pipeline
corrections that patched the OLD data are RETIRED: the NE/SW blanket swap,
the DIAG_HAND_LAW forced extremes, and the hardcoded S-nearest/N-farthest
promotions are all gone from paoloOrder/handOrder. His authored
layerOverride IS the baseline for every facing now, exactly.

## DYNAMIC HAND SIGNAL BUG FOUND + FIXED (7/2/26, the real diagonal culprit)
The baseline-fidelity probe caught it: the dynamic per-pose logic measured a
hand's position against the CHEST, and diagonal rest hands sit ~6px wide,
permanently past the 2.5px deadband, so the dynamic law was silently
bulldozing Paolo's authored diagonal layering on every frame including rest.
This is why the diagonals kept reading wrong through every previous fix.
FIX: the signal is now REST-RELATIVE, how far the hand has MOVED from its
own rest position along the facing. At rest f=0 everywhere, authored
baseline holds exactly on all 8 facings (probed and exact); a pose that
actually throws a hand forward/behind past 2.5px still trips the dynamic
move (probed live). _handsBack flip and the 8px sliver law unchanged.
Goldens 80/80, ragdoll 16/16.

---

## CLIP VERDICTS EXECUTED (7/2/26, Paolo's full judgment, the enchilada session)
KEPT + PROMOTED (20 candidates, now permanent POSE entries, verbatim as
judged): sneak, drunk, jump, eat, drink, smoke, talk, nod, look-around,
stumble, fistpump, point, cheer, sit-ground, pickup, carry, shrug, hands-up,
dance, pray.
ORIGINALS KEPT (6): idle, walk, run, pistol, two-hand, lean.
KILLED FOREVER (deletion law, never re-add): limp, wave, clap, hammer,
melee, reload, hurt, crouch, kneel, lean-x, lean-p, lean-2h, ragdoll, death.
(ragdoll/death were the old scripted placeholders; the headshot sim IS the
death now. The lean-gun variants died with their base clips.)

## KILL POST-MORTEMS (Claude's analysis, filed so similar clips never repeat
## the failure; Paolo judges outcomes, not autopsies)
- limp: subtle per-leg asymmetry reads as GLITCH, not injury, at 56px. Lesson:
  injury needs one big readable cue (body dip, slump), not small leg deltas.
  Replacement: tired-walk (symmetric slump trudge, can't read broken).
- wave: an arm held horizontal with a forearm wiggle reads stiff semaphore,
  not a greeting. Lesson: social gestures read through the IK-to-face family
  (eat/smoke/drink all passed). Replacement: salute (IK to brow, crisp).
- clap: two hands IK'd to the same midline point become one pixel blob at
  56px. Lesson: never target both hands within ~3px of each other.
  Replacement: beckon (single forearm curl, zero overlap).
- hammer: a tool swing without the tool reads as flailing. Lesson: tool work
  anims wait for the weapon/prop layer, or read through the whole BODY like
  pickup (which passed). Replacement: dig (spine+both-arms body drive).

## DEADEYE SWEEP (7/2/26, built for judgment)
The aim arm now sweeps the dial arc live in the preview: aim oscillates
facing +-90deg (180 of aim), gun and both grips track via gunTA (explicit-
angle gun target), fire ticks on the beat, 4 beats per full sweep. Physical
arm coverage measured: full 180 on profiles, 112deg on head-on facings (one
arm cannot fully cross the body); complete circle coverage comes from the 8
facings, the Gungeon weapon-layer model. [PENDING, Paolo's call: should the
LEFT arm take over when the aim crosses the body on head-on facings.]

## SLEEP DIRECTION FIX (7/2/26)
Raw screen-signed pose laid every facing to screen-right. Now spF-signed:
the body lies TOWARD the facing on laterals, mirrored correctly, measured on
all 6 lateral facings.

## HEADSHOT ROLLBACK + TWO REAL BUGS KILLED (7/2/26, Paolo's verdict: the
## inertia experiment fucked it)
Rolled back: hand freeze (damp 0.10/0.34s) is now a subtle linger (0.38/
0.22s), elbows barely behind. Whip capped at ~21.8deg by engaging the spine
cone EARLY (t>0.05) instead of weakening the shot; full topple energy kept
(head 3.6, neck 2.6, waist 1.0 kicks; the topple lives in the torso).
Static shoulders and the tracking camera stay.
BUGS the debug trace exposed: (1) LANDING TRIGGER never fired: a lying
body's waist floats ~1px above the ground line and the strict contact check
missed it every time, so the waist tension, the tightened head cone, and the
settle chain silently never ran. Fixed: lands when the waist is within
2.5px of ground. (2) ENERGY PUMP: the shoulder pin jiggled against the bone
solver after landing, sliding the corpse sideways forever. Fixed: DEAD THUD
law, after landing all joints damp 0.90 per frame, bodies are meat, not
springs. 18/18 ragdoll checks, goldens 80/80.

## BATCH #3 IN REVIEW (4 replacements): salute, beckon, dig, tired-walk.
Gated: sheet-rendered + predicate-measured (salute hand at head height,
beckon forearm curl, dig drives toward facing, tired-walk slumps forward,
all lateral facings).

---

## GLUE LAW (Paolo 7/2/26, LOCKED, supersedes every head-cone rule above)
In the headshot ragdoll, headTop + neck + shL + shR are ONE rigid unit. They
do not move relative to each other, at all, ever. The whole assembly is
pinned onto the spine frame every step (rest offsets rotated by current
spine orientation, p and prev together, zero energy injected). All whip and
cone logic RETIRED. The shot kicks are torso-only now (neck 3.4, waist 1.2):
the head carries no separate energy because the head IS torso. MEASURED:
head-assembly drift off the spine frame 0.00deg for the entire fall, both
knock directions.

## HINGE LIMIT LAW (Paolo 7/2/26, LOCKED)
Limbs cannot bend in a way they are not supposed to. Elbows and knees are
one-way hinges with anatomical fold sides derived from the rest skeleton
(L elbow cross-negative, R elbow cross-positive, both knees cross-positive
in canonical sim space). Enforced TWICE: inside every constraint solver
iteration (position-level, violations never survive a solve) and once as
the FINAL WORD at the very end of the step after the curl phase (rigid,
p+prev). MEASURED: worst wrong-way bend under half a pixel-unit of cross
product, invisible. 12/12 ragdoll checks, goldens 80/80.

## SIT-GROUND EAST FIX (7/2/26)
Below-pivot positive rotates screen-LEFT, so the lateral leg fix needs
MINUS spF: legs and resting arms now extend toward the facing on all 6
lateral facings (measured), head-on keeps the approved raw signs exactly,
byte-identical S.

## DEADEYE v2 (7/2/26, redo per Paolo: v1 windmill killed)
Steady two-hand stance. Slow eased sweep +-63deg around the facing, one
full pass per 4 beats. The BODY aims with the arms: spine and head lean
into the aim, hips shift, slight leg brace. Fire once per center crossing
with a short recoil. Measured: readable arc on all facings, body lean
tracks the aim. [UNJUDGED: Paolo eyeballs.]

## POSE EDIT TOOL (Paolo 7/2/26, BUILT: rig-for-the-animation)
The feature he asked for: while on any animation, POSE EDIT turns the
preview into a rig. Toggling freezes the phase, yellow joint handles appear,
dragging a joint moves it AND its down-chain (shoulder drags elbow+hand,
knee drags foot, neck drags the whole head assembly), and the delta applies
to EVERY frame of that clip+facing as a static offset layer applied under
the pixel-snap law. Autosaves to localStorage on every release. RESET EDITS
clears the current clip+facing. Edits ride COPY EXPORT as a JSON block so
they get baked into sources (the file is the memory; localStorage is only
the working copy). Frame caches invalidate automatically via an edit
version folded into the frame hash. Terminal clips excluded, the sim owns
them. Grid-of-8 disabled while editing, single view only.

---

## GRAVEYARD LAW (Paolo 7/2/26, CORRECTS the deletion law everywhere above)
Rejected clips are NEVER deleted from the sources. They move to the
GRAVEYARD block in the build: out of the game (never in CLIPS, never
selectable, never shipped), source + post-mortem preserved, so that when
building anything similar the rejected attempt is right there to improve
on. Names still never return to the game as-is. Populated now: limp, wave,
clap, hammer (sources recovered verbatim from the 7/2 transcript), salute
(killed this session). The killed originals (melee, reload, hurt, crouch,
kneel, lean-x, lean-p, lean-2h, ragdoll, death) are listed in the graveyard
by name and reason; they were trivial placeholders, sources in the 7/2
transcript.

## BATCH #3 VERDICTS (7/2/26): beckon, dig, tired-walk KEPT and promoted to
permanent POSE verbatim. salute KILLED to the graveyard. No batch in review.

## BAKED POSE EDITS (Paolo 7/2/26): his first hand-authored joint edits from
the POSE EDIT tool are now the DEFAULT, baked into sources verbatim:
run/NW upper-body shift, pistol S/NE/E left-hand grip corrections, sneak
SW/W upper-body lean with extra head drop on SW. Applied as a BAKED_EDITS
layer under any live session edits; live editing keeps working on top.

## RIGID LIMB LAW (Paolo 7/2/26, headshot only, LOCKED)
The headshot is the one off-BPM animation, and its limbs must NEVER grow,
shrink, or change shape on screen, on ANY facing including N and S. After
the omni projection (which foreshortens by design), the rendered skeleton is
re-normalized bone by bone from the waist outward: every bone forced to its
exact REST screen length, direction kept. Angles are the only thing that
moves. MEASURED across E/W/S/N/SE knocks, entire falls: worst bone-length
deviation 1.3px, which is integer-pixel rounding only (sub-pixel exact),
zero out-of-frame joints, tracking camera intact. 12/12 ragdoll checks,
goldens 80/80.

---

## ANTI-JACKKNIFE LAW (Paolo 7/2/26, LOCKED)
If the neck comes toward the legs, the body is folding in a way real
falling bodies do not. Waist hinge in the ragdoll: the angle between the
spine and the leg line may never close below ~100deg. A violation rotates
the neck back to the limit moving p ONLY, which injects outward velocity:
the body BOUNCES BACK FLAT on the floor, exactly Paolo's rule. Runs before
the glue pin so the head assembly rides the corrected spine the same step.
Paolo's verdict on facings: diagonals all really good; the cardinals were
where the fold read. The law caps the fold in the one canonical sim, so
profiles (the worst readers) flatten and diagonals keep their look.
MEASURED: body never folds past the limit, whole run, both knock
directions. 14/14 ragdoll checks.

## SLEEP REBUILT v3 (Paolo 7/2/26: "they don't know that people are sleeping")
Sleep is now a true side-lying body via the locked one-projection law, not
a rotated standing pose: heights become distance along the facing, joints
stack just off the ground with side-lying thickness, knees bent, arms
tucked, head toward the facing. Directions authored on the TRUE axis (the
compressed axis crumpled N/S); the normalization chain owns every bone
length (rigid, rest truth, corpse-family consistent). Breathing on the 120
grid, chest rises ~1.2px, applied inside a frame clamp computed from the
breathless pose so the shift can't cancel it. MEASURED all 8: lying span
39-47px, head toward facing, visible breath, zero out-of-frame joints.

## FACE LAW (Paolo 7/2/26: "it didn't show their face")
The headshot must show the face. A body knocked down lands face-up: if the
facing at death is a back view (N, NE, NW), the ragdoll reseeds AND renders
in the mirrored front direction (N to S, NE to SW, NW to SE). The knock
direction stays true to the ORIGINAL facing. Front facings unchanged.

## OUTFIT VARIETY (7/2/26, first pass)
The wardrobe has exactly one garment per slot today, which is why one
outfit existed. Added: OUTFIT preset row (PUNK / ASH / NETWORK / HEAT:
tint palettes + hat on/off over the real garments) plus RANDOM TINTS.
Preset looks are placeholders. [PENDING, Paolo's call: real outfit
designs; describe the looks and Claude produces the garments at volume.]

---

## ARM NATURAL FOLD LAW (Paolo 7/2/26, headshot, LOCKED)
On screen, the arms can ONLY bend the way they naturally bend for each
direction. Elbows fold toward the body's FRONT: on lateral facings that is
the facing's screen side (allowed elbow cross sign = minus the facing's
lateral sign, both arms); on head-on facings the natural fold points
toward/away from camera with no lateral screen component, so rendered arms
stay near straight. Enforced THREE deep: in the sim solver, on the
normalized rendered skeleton, and as the INTEGER FINAL WORD after pixel
rounding (three joints round independently, the pixel grid itself can tip
a fold, so the final integer hand pixel is walked to the nearest legal
spot, forearm within a pixel of rest length). MEASURED: every frame legal
across render dirs E/W/S x knocks E/W/S, worst forearm length error 1.4px
(pixel grid). 14/14 ragdoll, goldens 80/80.

## CANDIDATE BATCH #4 (7/2/26, 20 clips, in review)
march, run-scared, wander, push, haul, kneel-work, cough, laugh, argue,
mourn, greet, search, brace, stretch, shiver, throw, dodge, beg, preach,
sit-chair. All on the surviving law families: nsGait head-on gaits,
contralateral mirror gaits, gunT IK-to-face/ground, spF/fwdS/outL/outR
sign helpers, sit-chair on the sit-ground minus-spF leg convention.
Graveyard lessons enforced: no tool swings (weapon layer pending), beg
hands kept 3px+ apart (clap lesson), greet is a raise+bounce+nod not a
horizontal wiggle (wave lesson), no static holds (salute lesson), no
subtle-asymmetry gaits (limp lesson). Sheet-rendered + predicate-gated
(leans, drives, alternation, lowness, hand separation) before shipping.

---

## HEAD RIGID STAMP LAW (Paolo 7/2/26, GLOBAL, LOCKED, the polish law)
The head is NOT a limb. It never expands, shrinks, or changes shape, not a
single pixel, in ANY animation. Implementation at the sampling level: every
pixel bound to the head bone (body parts 1+2 AND all head garments through
skinColorLayer) renders as ONE rigid stamp, the head bone's posed frame
replaced by a pure INTEGER TRANSLATION anchored at the head midpoint, so
tilts and curls become shifts and the painted head block copies verbatim.
Seam refinement skipped for the head (a translation has no seams). PROVEN
pixel-exact in pure node: under tilt, stretch, and nod poses on all 8
facings, every rendered head pixel is exactly the translated stamp pixel,
zero strays; pixels lost only to legitimate occlusion by nearer parts.
Lives in _skinner.js (ships with the kit from now on; the restore-loop
truncation trap that briefly zeroed it is fixed by shipping it).

## NO N/S FALLS LAW (Paolo 7/2/26, LOCKED)
Headshot bodies NEVER fall straight north or south. Forbidden knocks snap
to the nearest diagonal (N to NE, S to SE), AUTO included, and the KNOCK
selector no longer offers N or S.

## SPINE PARALLEL LAW (Paolo 7/2/26, LOCKED)
The corpse spine, waist to neck, ends PARALLEL to the knock direction on
screen. Sim-horizontal projects to exactly K, so the settle locks a target
side once at curl entry (no flip-flop), nudges gently so the solver never
fights, runs BEFORE the glue pin so the head rides along, and the freeze
frame snaps exact. MEASURED: 0.00deg off parallel at freeze, both knock
directions. 14/14 ragdoll.

## SEATED LAW (Paolo 7/2/26, LOCKED)
On all south-facing directions, seated clips render the LEGS NEARER than
the torso (legs to the front of the layer order). On straight N or S the
only thing represented is the KNEE JOINT AND BELOW: thighs point at the
camera (knees placed 2px below the hips), shins full rest length straight
down. Applies to sit-chair and sit-ground; any future seated clip joins
the SEATED map. MEASURED: thigh foreshortened and shin full-length on N
and S for both clips.

## BATCH #4 VERDICTS + BATCH #5 (7/2/26)
PROMOTED (14): wander, push, cough, laugh, argue, greet, search, brace,
stretch, shiver, throw, dodge, preach, sit-chair. GRAVEYARDED (5, sources
preserved): march (redundant gait, candidates must be visibly distinct),
haul (dragging without the object, the hammer lesson extends to all
interactions), kneel-work, mourn, beg (the KNEEL FAMILY: three casualties,
legCompress squats read as blobs at 56px; kneeling is BANNED until real
knee-down geometry exists). BATCH #5 in review (11 + run-scared):
listen, facepalm, whistle, bow, flex, panic, kick, shadowbox, sigh,
crossed-arms, yawn. Predicate-gated: seated geometry, bow lean, kick snap
(thighR maps to the screen-A leg on front facings, the retargeter's law),
flex fold, panic and crossed-arms hand separation on all facings.

---

## CANDIDATE BATCH #6 (7/2/26, 10 clips, in review alongside batch #5)
startle (backward flinch hop, arms snap up), shove (two-hand burst, distinct
from push's sustained drive), wipe-brow (IK swipe + sag), checkwatch (left
forearm up, head drops to glance), taunt (lean back, chin up, arms flared),
swagger (gait built to read NOTHING like walk: heavy dip bounce, arm splay,
chin up), balance (one-leg lift + arm wobble, 3.6px lift at peak measured),
stomp (leg raise + slam with body drop), shout (head back, chest out, arms
flared back), headshake-no (head oscillation + one raised refusing palm).
Banned families honored: no kneeling, no object interactions. Predicate-
gated: shove drive, taunt lean-back, swagger bounce, balance lift at peak,
checkwatch forearm, headshake oscillation, all lateral facings.
NOTE: Paolo's batch #5 verdict export and his neck rig update pasted this
session came through EMPTY; both are pending re-paste, nothing executed or
baked from them, no guesses made.

---

## NECK SHADOW LAW (Paolo 7/2/26, GLOBAL, LOCKED)
The neck skin (part 3) renders very subtly darker than the body skin, the
head's shadow living on it: the neck's base-tone pixels get the skin tone
at 90% brightness, everywhere, every clip, every direction, every skin
tone (computed from the active ramp, so tone changes carry it). Enforced
in BOTH coloring paths: the main body pass and the skin-detail overlay
(which would otherwise repaint neck cells back to base). Anatomy border
pixels keep their tone.

---

## FIRST ALPHA RUNTIME BUG: POST-MORTEM + TWO NEW PROCESS LAWS (7/2/26)
THE BUG: changing facing to N or S threw a red runtime error. ROOT CAUSE:
Claude's turn-start restore overlay skipped bohemia_retarget.js, so the
build inlined the KIT's old retarget (pre-nsArmClamp) and every head-on
frame threw "RT.nsArmClamp is not a function". The bug was introduced by
an incomplete restore, not by any of Paolo's changes. FIXED: retarget
restored from outputs, rebuilt, verified.
TWO LAWS SO IT NEVER REPEATS:
1. RESTORE MANIFEST LAW: the turn-start restore overlays this EXACT list
   from outputs over the kit, guarded ([ -f ] so a missing source can never
   truncate a kit file): _build23.py, BOHEMIA_ALPHA_0_9.html, the animation
   addendum, _hstest_head.js, _pose_harness.js, bohemia_retarget.js,
   _baked.json, _skinner.js, _smoke.js. Every one of these also SHIPS to
   outputs whenever touched.
2. SMOKE GATE LAW: _smoke.js is a permanent headless gate: it evals the
   SHIPPED alpha with DOM stubs and runs buildFrame for EVERY clip x all 8
   directions x 3 phases, zero throws required. Runs before every ship,
   same standing as goldens and the ragdoll suite. It catches exactly the
   class of bug that just happened: builds that are syntactically clean but
   throw at runtime on specific clip/direction paths. Current: 90 clips x
   8 dirs x 3 phases, zero throws.

---

## EXPORT ESCAPE LAW (7/2/26, the empty-paste bug KILLED)
ROOT CAUSE of every empty export paste this session: the rig runs inside a
srcdoc IFRAME in the alpha, and iOS Safari blocks BOTH clipboard writes and
blob downloads from srcdoc iframes, frequently while reporting the copy
succeeded. Paolo copied real exports; the clipboard held nothing.
THE FIX, both sides:
1. BOHEMIAN_RIG.html: Copy JSON and Download both post the full export
   payload to the parent page (postMessage, harmless when standalone).
2. The alpha listens top-level: a rig export pops the EXPORT modal with the
   payload in a selectable textarea, a working COPY, and a new DOWNLOAD
   FILE button that saves a real file via a top-level blob anchor (reliable
   on iOS, lands in Files, attach it in chat and it cannot arrive empty).
3. The verdicts COPY EXPORT gained the same DOWNLOAD FILE button
   (bohemia_clip_verdicts.txt).
Verified inside the shipped alpha: the embedded rig carries the escape, the
listener and download button exist, smoke 90x8x3 zero throws, goldens
80/80. STILL PENDING PAOLO RE-SEND: the thinner-neck rig export and the
batch #5 verdicts, both eaten by this bug; use DOWNLOAD FILE and attach.

---

## SHARE FILE EXPORT (7/2/26, the export pipe, final form)
Blob downloads can also die on iOS local pages, so the export hub gained
the one path that works from EVERY context: the native share sheet with an
actual File (navigator.share, files). SHARE FILE is now the primary green
button in the alpha's export modal AND in the rig's export panel (both the
standalone rig and the embedded one, which still posts up to the top-level
modal first). The share sheet can save to Files or hand the file DIRECTLY
into the chat app. Fallback chain: SHARE FILE, DOWNLOAD FILE, COPY,
selectable textarea. Verified present in the shipped alpha and inside the
embedded rig. Smoke 90x8x3 zero throws, goldens 80/80.

---

## EXPORT MODAL BUG, THE REAL ONE (7/2/26, FIXED, iOS misdiagnosis retracted)
Correction on the export saga: platform was never the point, Paolo is on
desktop. The srcdoc-iframe restriction is real on desktop Chrome too
(clipboard denied, downloads disallowed from the frame), so the escape
architecture stands, BUT the escape itself shipped blind: the exportModal
markup lived INSIDE the anim panel, and .panel{display:none} hides
position:fixed children too. From the rig tab, Copy JSON posted the export
up correctly and the modal opened INVISIBLE. FIXED: the modal now lives at
BODY level, outside every panel, structurally proven in the shipped HTML
(walker asserts it is a descendant of no panel). It overlays every tab.
Desktop flow: rig tab, Copy JSON, the modal actually appears, COPY works
top-level, DOWNLOAD FILE saves a real .json, SHARE FILE where supported.
Smoke 90x8x3 zero throws, goldens 80/80. STILL PENDING PAOLO: thinner-neck
export + batch #5 verdicts through the now-visible modal.

---

## THINNER NECK BAKED (7/2/26, Paolo's export, the file pipe works)
The export finally landed as a FILE attachment (the paste channel stays
dead, files are the pipe from now on). Baked verbatim as the default:
neck (part 3) thinned on every direction (S 8 cells reshaped, SE/SW 10 to
8, E/W 9 to 6, N 12 to 8, NE 6 to 7, NW 6 to 8), trimmed cells reassigned
to torso, small face-cell touch-ups on E/W, and a 1px neck+headTop lift on
the NW pose. His export also carried layer-rank retunes on ALL 8 facings
beyond the neck (face/head deeper, legs nearer on fronts, HANDS untouched,
his hand laws intact); baked verbatim per the rig-is-truth law, he
eyeballed it good to go. RENDER SAFETY GATE passed: every direction still
shows head/face/neck pixels (face 48-68px on fronts, 0 on pure N as
correct), and the HEAD RIGID STAMP stays pixel-exact on the new data.
Smoke 90x8x3 zero throws, goldens 80/80, ragdoll 14/14. The NECK SHADOW
LAW rides the new thinner cells automatically.

---

## SCROLL SNAP-BACK BUG (7/2/26, FIXED)
The anim panel scrolled itself back to the top constantly, pinning the view
at the direction buttons. ROOT CAUSE: three per-frame DOM churns at 60fps:
(1) drawChar reset every canvas's width/height EVERY frame (buffer nuke +
forced relayout, and with the 8-grid that is 8 canvases a frame), (2) the
grid8/animCv display toggles were re-set every frame, (3) animInfo text
rewrote every frame including a live phase readout. Browser scroll
anchoring fought the relayout and snapped the panel to the top. The panel
only recently grew tall enough to scroll, which is why an old churn became
a visible bug now. FIX: canvas resize only on actual size change, display
toggles and info text only on change, phase readout dropped from the info
line (pure churn, no value). Smoke 90x8x3 zero throws, goldens 80/80.

---

## FLOATING DIRECTION BUTTONS BUG (7/2/26, FIXED, my cut, my miss)
The FACING row (S/SE/E/NE/N/NW/W/SW) floated unclickable in the top-left
over the tab bar on every screen. ROOT CAUSE: the export-modal relocation
regex ran PAST the modal's close and swallowed the FACING row along with
it, dumping both at body level; the verification only checked the modal
and never checked what rode along. FIXED: FACING row rehomed inside the
anim panel, ABOVE the OUTFIT row per Paolo's call. The audit is now a
WHOLE-BODY structural pass: dirBtns proven inside p-anim and above OUTFIT,
the modal proven alone at body level, zero stray rows outside panels,
across all four panels. Smoke 90x8x3 zero throws, goldens 80/80.
LESSON FILED: markup surgery verifies the whole document, never just the
piece that moved.

---

## VERDICT EXECUTION 7/2/26 (batch #5+#6, arrived via the file pipe)
PROMOTED (12): whistle, bow, kick, shadowbox, sigh, startle, shove, taunt,
swagger, balance, stomp, shout. GRAVEYARDED (10, sources preserved):
run-scared, listen, facepalm, flex, panic, crossed-arms, yawn, wipe-brow,
checkwatch, headshake-no. Pattern reads [mine]: the IK face-touch family is
SATURATED (eat/smoke/whistle own it, five casualties), static arm displays
die, head-only motion is too small at 56px, object-less glances need props.
ORIGINALS: beckon, dig, tired-walk confirmed KEEP. The deadeye, sleep, and
headshot thumbs-down read as REJECTED CURRENT VERSIONS, the systems stay:
deadeye redone this turn per Paolo's layer note (below), sleep v3 and the
current headshot rejected [PENDING, Paolo's call: what reads wrong in each
so the redo hits the target]. POSE EDITS baked: run SW/W/NW headTop deltas
merged additively into BAKED_EDITS.

## GUN-UNIT LAYER LAW (Paolo 7/2/26, the deadeye layer fix, LOCKED)
Hands holding a weapon are ONE unit with it, never independently dynamic.
The dynamic hand law is for empty hands. Gun clips (present._gun) layer
both hands together, decided by the AIM: toward camera or across the
screen, the unit renders nearest; aiming away, behind the body. Covers
deadeye, pistol, two-hand, every future weapon clip. Deadeye motion itself
unchanged pending Paolo's read.

## EXCLUSIVE CELL LAW (7/2/26, LOCKED) + THE 908 DEDUPE
A cell belongs to ONE part, ever. The NW invisible-neck bug was double-
assigned cells (rig tweak-out artifact): 15 neck doubles fixed neck-owned,
plus 908 legacy doubles found data-wide, deduped by rank-winner (visuals
identical by construction). Three walls now: the rig strips a cell from
all other parts on assign (brush AND flood), the build ASSERTS zero
doubles before shipping, and the neck renders 8/8 on every direction,
proven on all facings.

## CLIPBOARD HARDENED (7/2/26)
COPY runs execCommand synchronously inside the click gesture, the only
path alive on file:// pages, readonly lifted during select, async API as
second attempt, text stays selected so ctrl+C is always the floor.

## CANDIDATE BATCH #7 (7/2/26, in review)
cradle-arm (injured read without gait asymmetry, dodges the limp lesson),
fan-self (Vegas heat), swat (alternating fly swipes), rage (trembling
clenched fists staggered so profiles never blob), shoulder-carry (one arm
up hauling, the carry family which passed), dust-off (brushing the
jacket), crack-neck (side lean pops with shoulder rolls). Predicate-gated
on the lean peaks, no banned families, zero face-touch.

---

## VERDICT EXECUTION 7/2/26 SECOND ROUND (batch #7) + BATCH #8
PROMOTED (2): rage, crack-neck. GRAVEYARDED (5, sources preserved):
cradle-arm (static hold), fan-self, swat, dust-off (the ARM-SWIPE family is
now DEAD, three casualties: swipes without a visible target read as
flailing at 56px, banned going forward), shoulder-carry (carrying without
the load, the hammer lesson again). deadeye/sleep/headshot moved back to
UNJUDGED in Paolo's ledger; systems live, earlier version rejections
stand [PENDING his notes on what reads wrong].
POSE EDIT PERSISTENCE, filed for the record: live edits save to browser
localStorage (bohemia_pose_edits_v1) instantly, survive reloads on the
same browser, are NOT in the alpha file, and become permanent only when
exported (POSE EDITS line in COPY EXPORT) and baked into BAKED_EDITS.
BATCH #8 in review (6): punch-heavy (haymaker envelope, distinct from
shadowbox's jab cycle), duck (vertical drop, dodge's lateral sibling),
haggle (merchant offer-retract, NPC commerce), stagger-hit (combat hit
reaction, torso snaps back and recovers, combat-critical), dash (forward
lunge burst), inspect-ground (bent-over scavenger peer). Predicate-gated
at the burst peak frames.

---

## COPY EXPORT RELOCATED (7/2/26)
Paolo could not find COPY EXPORT because it lived inside the candidate-only
REVIEW row, invisible whenever a permanent clip was selected, even though
exports cover originals and pose edits too. Moved to the end of the FACING
row in the ANIMATION tab, green border, ALWAYS visible. The thumbs stay in
the review row (candidates only). Audited: one instance, inside the anim
panel, listener wired. Note for future audits: TWO facing rows exist by
design, the character tab has its own (dirBtnsC), the anim tab owns
dirBtns.

---

## VERDICTS 7/2/26 THIRD ROUND + IDLE EDITS BAKED + BATCH #9
rage and crack-neck CONFIRMED keeps (56 permanent clips). Batch #8 still in
review unjudged. Paolo's idle S arm pose edits BAKED into BAKED_EDITS
(shL/elL/handL/shR/elR/handR deltas, his hand-tuned idle arms are the
default now).
BATCH #9 in review (7, riding alongside batch #8, 13 candidates total):
winded (hands-on-knees heaving recovery), overwatch (crouched combat scan),
pat-pockets (searching own pockets, alternating, self-contact but not
face), heave (two-hand overhead throw, distinct from throw's one-arm),
dizzy (stationary post-hit wobble, distinct from drunk's gait),
lunge-stretch (one leg forward hold with bob), psych-up (boxer bounce with
shoulder shakes). Gated: the standard grid predicates plus DIRECT SOURCE
EVAL at true envelope peaks for pat-pockets and psych-up, whose action
frequencies fall between the dump grid's four phases (the grid is coarse,
the runtime plays everything).

---

## SHOULDER TWEAK-OUT KILLED: THE SEAM SYSTEM REBUILT (Paolo 7/2/26, LOCKED)
Paolo flagged garbage behind the upper arm at the shoulder and suspected
the hole-filler. MEASURED: he was right, and the bigger criminal was the
SPUR-DROPPER: over a 13-frame arm swing it DESTROYED 102 real painted
pixels (the crack's far side read as spurs), and the filler cascaded two
passes, bulging past the silhouette differently every frame. Painted art
vanishing and reappearing per frame IS the tweak-out.
THE REBUILD, three laws, truth over invention:
1. JOINT WELD LAW: the crack at a rotating joint closes with TRUE pixels:
   arm pixels within 2.6px of the shoulder/elbow also stamp under the
   parent frame (torso for upper arms, upper arm for forearms).
   Deterministic, source-faithful.
2. EVERY PIXEL LANDS LAW: inverse sampling can miss painted pixels under
   rotation; every unrepresented source now forward-splats under its own
   bone into the nearest free cell. No painted pixel ever fails to render.
3. DROPPER RETIRED + ONE-PASS FILL: with cracks welded and coverage
   complete, the spur-dropper was destroying art to prevent a ghost
   (isolated tears measured 0.04 per frame across all 8 directions, 4
   pixels in 104 frames). It is off. The hole-filler runs ONE pass, no
   cascades, invents under 1px per frame, part-colored.
NUMBERS: destroyed pixels 102 to ZERO by construction, inventions capped
one-pass deterministic, shoulder-region temporal churn down 354 to 305
(the remainder is the arm legitimately swinging through the box). All
gates green: goldens 80/80, smoke 86x8x3 zero throws, ragdoll 14/14, neck
8/8, HEAD RIGID STAMP still pixel-exact. New permanent diagnostic:
_flicker.js (temporal stability meter, ships with the kit).

---

## EXCLUSIVE CELL LAW REPEALED: OVERLAP IS ART (Paolo 7/2/26, my mistake, FIXED)
Paolo flagged the E/W far arm invisible. ROOT CAUSE: my 908-cell
rank-winner dedupe. A cell painted as both arm AND torso was NOT an error:
it was the FAR ARM'S ART sitting occluded behind the torso at rest,
waiting to swing out. The dedupe handed those cells to the torso
permanently, gutting the far arm's paint. My "visuals identical by
construction" claim held at REST only; motion exposed the loss. THE
CORRECTION, all three walls rebuilt on the true principle:
1. OVERLAP IS ART: occluded limbs own their hidden cells. The bake is
   Paolo's export VERBATIM. Far arm restored: 83 painted cells per arm on
   E and W, and it swings into view again (58px visible at full swing on
   E, 36px on W, measured).
2. NECK OWNERSHIP RULE, the one reserved region: a neck cell belongs to
   the neck. Self-healing at build (strips contested neck cells from other
   parts automatically, so a rig tweak-out can never hide the neck again),
   and the rig strips other parts only when painting NECK. The NW neck fix
   stands: 8/8 renders on every direction.
3. The blanket build assert is gone with the law it enforced.
All gates green after the rebake: goldens 80/80, smoke zero throws,
ragdoll 14/14, head stamp pixel-exact.

## BATCH #10 (7/2/26, in review; batches #8 and #9 still on the table)
headbang (album energy, vertical slam on the beat), air-guitar (FLAGGED
GAMBLE: object-less instrument, but the mime is universal, Paolo judges),
chest-thump (fist to own chest, chin up), retch (post-apocalypse drinking
consequences, pairs with drunk), twist-stretch (torso rotation warmup),
slump (sustained dejection loop, distinct from sigh's one-shot).
NOTE: Paolo's newest verdicts file did not land on disk (only the already-
executed batch #5/#6 export is present); re-attach and they execute.

---

## BATCH #11 (7/2/26, in review; the table now holds #8, #9, #10, #11 = 26)
cower (full shrink away, the away-facing sibling of brace's toward-guard),
jumping-jacks (exercise, arms arc with airborne hop), stretch-back (chest
opener, arms behind, the reverse of stretch), weave (boxing defense sway,
pairs shadowbox), howl (skyward cry, head thrown back, the vertical
sibling of shout), hail (one arm full vertical with tiptoe bounce),
scratch-back (FLAGGED GAMBLE: over-shoulder reach crosses the head
region, Paolo judges). Gated: grid predicates plus direct source eval at
true peaks for jumping-jacks and weave (frequencies between grid frames).
STANDING: the newest verdicts file still is not on disk; re-attach and the
table clears.

---

## DEATH ANIMATION FAMILY LAW (Paolo 7/3/26, CANON)
The headshot is ONE of many. When an enemy is shot dead, the death pulls
RANDOMIZED from a pool of shot-death animations (the headshot ragdoll is
the first member, its physics still not final). NO DEATH ANIMATION EVER
PULLS FROM NORTH OR SOUTH, the No N/S Falls law covers the entire death
family, present and future. A separate MELEE death family is coming
[PENDING, Paolo's direction on its members]. The combat death pipeline
already draws from a sequence store per look, so new death animations
drop in as more baked sequences, no structural change.

## ENEMY FACING LAW (Paolo 7/3/26, LOCKED) + THE ORDER-TABLE BUG
Enemies face the player, always: south of you looks NORTH, north of you
looks SOUTH, verified in the math on all 8 bearings. THE BUG: the alpha's
DIRS table (S-first) and the dial's direction table (N-first) disagreed,
and the look pool was indexed by POSITION, so a south enemy wore the
south-baked look. FIXED: looks are indexed by their SHIPPED FACING NAME,
order tables can never disagree again. COVER FACING: crouched enemies
face the player too, except a seeded third of them shuffle to their
nearest E/W side (Paolo's floated variant, deterministic per enemy, no
flicker). Death keeps the look's own facing and rides the death-family
law.

---

## CONTESTED CELL CHAIN (7/3/26, LOCKED, replaces every earlier neck rule)
Paolo turned the hair off and the S head shape was wrong. MEASURED: the
old neck heal had eaten his chin-row FACE cells (S 4, SE 2, SW 2), and
under his export's layer ranks the neck and head were beating the face
for contested cells. THE LAW: a cell painted in several of
face/head/neck/torso belongs to the OUTERMOST: FACE > HEAD > NECK >
TORSO. Anatomy: the chin covers the throat, the face covers the skull,
the neck peeks over the collar. Everything else keeps free overlap
(OVERLAP IS ART). Enforced three places: the bake, the build self-heal,
and the rig's paint. PROVEN: every painted face cell renders as FACE on
all front facings, the neck stays fully visible on all 8, bald head now
matches the rig's paint exactly.

---

## RANDOMIZED DEATH SHUFFLE LAW (Paolo 7/3/26, LOCKED)
A death is NEVER tied to the facing. Two southwest-facing shooters must
not die the same way. Every kill ROLLS a fall from the shuffle: each look
bakes THREE directional falls (one east-side knock, one west-side, one
wild from the remaining pool: NE/E/SE/SW/W/NW, N and S were never
options), and the dial rolls one of the three at kill time, at every kill
path. Persistent corpses remember which fall they rolled. Future death
animations (new shot deaths, the melee family) join this same shuffle as
more baked variants; the roll is the law, the pool just grows. Gate:
every variant proven to fall, variants proven to differ pairwise, every
build.

---

## THE N-FAMILY FREEZE FIX (7/3/26)
The south-of-the-player standing dead, found at the SOURCE: hsReset
stored the Face-Law-REMAPPED direction as HS.key, so asking the sim for
an N/NE/NW headshot mismatched the key every frame and re-reset the
ragdoll before it could take a single step. Every N-family death, baked
and live, was 12 copies of frame zero: a standing corpse. FIX: HS.key is
the REQUESTED facing; HS.renderD alone carries the Face Law remap for
rendering. One line. GATE: the enemy factory smoke now proves ALL 8
facings fall on every variant, every build; the N-family can never
silently freeze again.

## GUN IN THE HAND [PENDING, Paolo's direction]
The dial's ghost-flash weapon block predates real sprites and is not
translating. Real weapon sprites in the player's and enemies' hands are
coming; not being touched yet per Paolo. Needs his call on weapon art
direction when we get there.

---

## MOVEMENT TIMING SKETCH (Paolo 7/3/26, canon direction, spec PENDING)
Paolo's design, filed in intent for the grid build:
- Moving OUT of cover under fire is a TIMED action, same skill family as
  the pop timing: leave at the right moment or eat the shot.
- COVER-TO-COVER along continuous cover (the long counter: sliding left
  or right behind it) is SAFE, no exposure, but still COSTS THE TURN.
- Movement therefore shares the read-the-rhythm identity with shooting:
  when to move is the same muscle as when to pop.
Full spec (distances, what counts as continuous cover, diagonals)
[PENDING, Paolo's call, lands with the grid].

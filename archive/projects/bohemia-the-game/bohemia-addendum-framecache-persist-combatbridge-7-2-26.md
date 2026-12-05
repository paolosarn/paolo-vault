# BOHEMIA — ADDENDUM: FRAME CACHE + APP-OWNED PERSISTENCE + COMBAT BRIDGE
### By Paolo Alexandre Sarnataro (Babypunk / Punk4Prez)
### Living document — updated every working session. The file IS the memory.
### 7.2.26 — big plumbing session. Three engine systems built, tested, wired. All PLUMBING under existing locked laws; zero new creative direction taken. Everything here is BUILT and GREEN unless tagged otherwise.

---

## WHY THIS FILE EXISTS

The handoff's three named next actions were frame caching, combat-native integration, and app-owned persistence. All three shipped this session as engine modules with test suites, and two of the three are already wired live into Alpha 0.9. Each was built with forward hooks so the systems on the horizon (gloves, female/child rigs, city-view walker crowds, perks/abilities difficulty mods, cloud saves) drop in without rework.

---

## 1. FRAME CACHE — [BUILT, wired into Alpha 0.9]

**What it is.** Animation frames are deterministic: the same (direction, clip, phase bucket, look) always composes the same pixels. So each frame is built once and replayed forever.

**Engine module:** `BohemiaEngine.FrameCache` — generic LRU frame cache. `FrameCache({buckets, max})`, `.get(dir, clip, ph, lookHash, buildFn)`, `.stats()`, plus a standalone `lookHash(parts)` FNV-1a helper.

**Alpha wiring:** `buildFrameCached()` wraps `buildFrame()` inside the app; `drawChar` now goes through the cache.

**The laws it obeys:**
- **120 BPM LAW:** clips are beat-locked, so a cycle quantizes cleanly. 24 buckets per cycle; with the PIXEL SNAP LAW a 56px sprite at 24 steps/cycle is visually identical to continuous phase. A full clip tops out at 24 cached frames per direction.
- **Frames build at bucket CENTER** so the cached representative is stable, never an edge case.
- **LOOK HASH:** outfit + tints + swing + body rig + skin tone + hair + face params + skin-detail brush work fold into one hash. Any edit anywhere naturally busts the key and rebuilds. Future look systems (gloves, female/child rigs, mirrored-logo garments) just feed the hash — zero cache rewrites.
- **LRU BUDGET:** 768 frames in-app (512 default engine-side). City view with dozens of walkers stays memory-flat.

**Measured:** 7.3x faster on cycle replay in the harness; steady-state cached frames are near-free. Cached output verified pixel-identical to direct builds.

**Foresight hooks:** payload-agnostic (stores whatever buildFn returns — px arrays today, ImageData or GPU textures later); `stats()` exposes hit rate for tuning; buckets/max are constructor options when city-view LOD wants coarser walkers.

## 2. APP-OWNED PERSISTENCE — [BUILT, wired into Alpha 0.9]

**The problem it kills:** Alpha 0.9 persisted NOTHING. Every skin edit, face ramp, outfit, tint, and skin-detail brushstroke vanished on reload.

**Engine module:** `BohemiaEngine.Persist` — namespaced (`bohemia:` prefix), versioned, migratable slot store.
- **SLOTS:** named saves — `save/saveNow/load/remove/slots`.
- **SCHEMA VERSION + MIGRATION CHAIN:** every slot carries `v`. `register(fromV, fn)` chains upgrades so a save from any old build loads in any new build. Same fold-forward philosophy as the generational fold: old state is never invalid, only older.
- **DIRTY + THROTTLE:** `save()` marks dirty, `flush(now)` writes only changes, at most once per interval — heartbeat-friendly.
- **BACKENDS pluggable:** localStorage in-app, MemoryBackend for node tests, anything with getItem/setItem later (cloud sync = new backend, zero call-site changes).
- **QUOTA-SAFE:** every failure surfaces as `{ok:false, reason}` — never throws mid-game.
- **EXPORT/IMPORT:** one JSON blob of every slot, with overwrite flag, for the download-and-carry workflow between devices and chats.

**Alpha wiring:** `PERSIST` object in-app. Autosaves the full look (equipped, tints, swing, dir, pface, hairColor, skin tone by name, SKIN_DETAIL) every 1.5s max, only on change, riding the existing draw loop. `PERSIST.restore()` at boot brings the last look back before the first frame. Corrupt saves boot clean defaults, no crash — tested.

**NOTE ON SEC 17 (skin detail exports baking into build defaults):** persistence now carries brush work across reloads on the SAME device. Baking exports into the next build's shipped defaults is still the separate `_build23.py` bake step — unchanged, still the DO-NOT-LOSE item when Paolo sends exports.

## 3. COMBAT BRIDGE — [BUILT engine-side; dial-side hookup pending the combat file]

**What it is.** The contract that makes combat native: the engine owns the encounter, the Dead Eye Dial owns the shot. One boundary, both sides testable alone.

**Engine module:** `BohemiaEngine.CombatBridge`.
- **SHOT CONTRACT (data only):** `beginShot({shooter, target, weapon, packageId, difficultyMods, greedAllowed})` → token with shotId. The dial never touches sim state; the sim never touches canvas state.
- **RESOLUTION CONTRACT:** `resolve(shotId, {outcome: killshot|hit|miss, zone, greedMult, patMeta})` → fires the sim callback. Feeds Combat.resolveShot, corpse-delta permadeath, and the two Amalgamation ledgers without the dial knowing those systems exist. Unknown outcomes coerce to miss; double-resolution rejected.
- **PACKAGE HOOK:** difficulty package (EASY 0 → BOHEMIAN 4, clamped) is decided sim-side per the locked package laws; perks/abilities bend difficulty through `difficultyMods` without touching pattern code.
- **ASYNC-SAFE:** shots correlate by shotId so the "I move you move" scheduler can freeze grid time during the dial and resume on resolution. `pending()` + `voidPending()` — dangling shots (app closed mid-dial) auto-void on next boot.
- **HEADLESS RESOLVER:** `resolveHeadless(shotId)` — statistical resolution for LOD crowds, tests, and autoresolve. Same contract, no dial. Deterministic under the injected seeded RNG (Core's sfc32 in-game). Killshot/hit odds ordered by package tier.

**[PENDING — next session]:** wire the dial side. `bohemia_combat_v9.html` was not in this session's zip; when it's back in hand, its FIRE resolution path calls `bridge.resolve(...)` with the real zone/greed/pattern data, and the shared motion engine receives the resolved pattern pool + speed factor from the package hook.

**[PENDING, Paolo's call]:** headless odds table (killshot 45/30/20/12/7 percent by package, hit 92/85/75/62/50) is a placeholder for statistical LOD only — the real dial is always the authority when on-screen. Numbers need Paolo's eye when LOD battles become visible in city view.

---

## TEST LEDGER (this session)

- 29/29 new-module tests (FrameCache 7, Persist 13, CombatBridge 9)
- 4/4 cache-wiring tests in the alpha (pixel-identity, hit, bust, speed)
- 7/7 persistence-wiring tests (two simulated app sessions + corrupt-save boot)
- 13/13 run-clip verify suite still green post-wiring (hole fill, nsGait v2, elbow mirror, mirror symmetry)
- Engine bundle loads clean in node with all modules exported

## EARLIER THIS SAME SESSION (filed here so the day is one record)

- **BIND COHERENCE + SEAM CLEANUP** ported into rig + both Skinner copies (alpha + engine): flyaway pixels killed, joint pinholes closed while posed, per-pixel source guard so thin intentional art can never be eaten. Rest pose renders regions byte-exact.
- **INTERIOR HOLE FILL LAW [LOCKED]:** any empty cell fully enclosed inside the composed body silhouette gets color-matched from neighbors and filled. Flood-from-border first: armpits, crotch gaps, every intentional concavity untouched. Run + walk now zero enclosed holes all 8 dirs. This was the real cause of the NE "jacket bleeding into right arm" (instrumented: all garment claims on that arm were correctly sleeve-bound; the bleed was under-layers showing through holes).
- **N/S CRUNCH LAW v2 [LOCKED]:** S and N arms swing inward toward the midline, alternating contralateral with the legs, hands pivoted inward, per-side signs correct on both facings.
- **ELBOW MIRROR [LOCKED]:** run forearms bend travel-forward — W/SW/NW bend WEST at the elbow, exact mirror family of E/SE/NE. Walk already had it; run was missing the mirror factor.
- **Perks fork CLOSED:** BOHEMIA_ADDENDUM_PERKS_ABILITIES_7_1_26.md already exists in the project and is the consolidation doc. The "perks still undocumented" flag was stale.
- **E run [PENDING, Paolo's eyes]:** zero holes, zero detached chunks, one solid silhouette — whatever reads buggy on E is motion feel, needs Paolo pointing at it on the new build before touching motion.

---

## 7/3/26: THE DIAL IS WIRED. THE ROUND TRIP IS LIVE.
The pending item closes: combat now speaks to the rest of the engine in
both directions, through the bridge contract, live in Alpha 0.9.

**DIAL SIDE (bohemia_combat_v12, two additions, motion engine untouched):**
- Aim entry posts BOHEMIA_SHOT_BEGIN (weapon, package, target, chain) so
  the parent app opens the shot before the needle ever moves.
- The dial LISTENS for BOHEMIA_ENCOUNTER and obeys: the engine sets the
  difficulty package from sim state, the dial never decides its own
  difficulty again. (Fire already posted BOHEMIA_SHOT_RESULT from 7/2.)

**ENGINE SIDE (Alpha 0.9):**
- The alpha now inlines the engine's Inventory, Combat, and CombatBridge
  modules and runs a live CombatBridge instance.
- BEGIN opens beginShot (a fresh aim voids any dangling shot, the
  async-safety law in practice). RESULT resolves through the bridge into
  Combat.resolveShot: zone maps to tier, damage routes, kills detect.
- EVERY resolved shot lands in G.combatLog and the always-visible
  combatFeed line in the anim tab: outcome, target, pattern, package,
  greed multiplier, damage. Each entry carries the recorded:true ledger
  flag (gunfire is LOUD; off-ledger contexts flip it
  [PENDING, full sim state]).
- A KILLSHOT in the combat tab DROPS THE CHARACTER in the anim tab through
  the real headshot ragdoll, AUTO knock. Combat speaking to animation,
  the one-package principle on screen.
- combatSetEncounter(packageId) pushes difficulty into the dial iframe.

**PERMANENT GATE:** the smoke suite now runs the full round trip through
the shipped code every build: begin, killshot result, log entry, damage
routed, ragdoll triggered, greed carried, then a miss dealing zero.
Green alongside 112 clips x 8 dirs x 3 phases zero throws, goldens 80/80.

**HOOKS LEFT OPEN, honestly tagged:** ammo gate (Combat.resolveShot takes
an inventory; the alpha passes none yet, wire when a player inventory
instance lives in the app), off-ledger kill contexts, and enemy return
fire flowing upstream (the dial resolves it internally today).

---

## 7/3/26 ROUND TWO: THE ENCOUNTER LIFECYCLE. THE ENGINE OWNS THE FIGHT.
Paolo's notes executed: the console-feel feed line is DEAD (consequences
live in state, never UI spam), the killshot ragdoll is now ARMED (it plays
the fall live the moment the anim tab is opened, never found frozen), and
the integration went a full layer deeper:

**THE ENGINE SPAWNS THE FIGHT.** startEncounter({packageId, roster}) builds
the enemy roster from engine entity specs ({name, hp, arch}) and pushes it
into the dial. The dial rebuilds its board from the roster: names, HP, and
engine entity ids, while positions and beat stagger stay presentation
(the dial's job). The game decides WHO you fight and HOW HARD; the dial
only runs the shot.

**EVERYTHING FLOWS BACK.** Three new upstream reports from the dial:
- Every shot result now carries the engine entity id: a killshot marks the
  ENGINE'S entity dead (hp 0, dead flag, encounter kill count), not just a
  dial sprite.
- BOHEMIA_PLAYER_HIT on every return-fire, popped-hot, and
  waited-too-long hit: the engine tracks player HP through the fight.
- BOHEMIA_COMBAT_END on victory or down: kills, final HP, outcome settle
  on the encounter object. Faction standing + loot settle at that hook
  [PENDING, sim state in the alpha].

**PERMANENT GATE extended:** the smoke suite now runs the FULL lifecycle
through the shipped code every build: spawn a 2-enemy engine roster,
killshot enemy 0 by entity id, verify the engine entity dies and the
count ticks, take a player hit, end in victory, verify the settle. Green
alongside the shot roundtrip, 112 clips zero throws, goldens 80/80.

Combat is native. Next stop per Paolo: implementation.

---

## 7/3/26 ROUND THREE: PUNK IS IN THE DIAL. FIRST IMPLEMENTATION MILESTONE.
Paolo's call: the player character in the middle of the Dead Eye Dial,
deadeye animation when aiming, arms coded properly. Built and gated:

**THE SPRITE FACTORY (alpha side).** The alpha composes PUNK through the
full real pipeline (current outfit, tints, skin, every locked law): idle
frames for all 8 facings plus the DEADEYE clip sampled at 9 aim offsets
across its +-63deg sweep, inverted from the clip's own aim formula so each
frame IS a known aim angle. Every frame Scale2x'd to 112 per the law
(house packing convention: color+1, {data,W,H}). Ships into the combat
iframe as BOHEMIA_SPRITES the first time the combat tab opens, and
re-ships automatically whenever the look changes: change the outfit in
CHARACTER, walk into COMBAT, the fighter wears it.

**THE DIAL DRAWS THE PERSON (v12).** The pre-grid circle placeholder
yields: the character stands in the middle, FACING THE TARGET (facing
picked from the fire target's bearing across all 8), and during aim the
frame follows THE NEEDLE: dial angle plus bearing residual maps to the
nearest deadeye aim frame, so the body and both gun-unit arms lean with
the shot. The dial's weapon block still draws at the exact needle angle
(sub-bucket precision) and the ghost echoes keep their line language,
that IS the greed tell. Paolo's grid warning honored: the scene predates
the grid, so the sprite draws at Math.round positions, integer scale,
imageSmoothing off. No shimmer possible.

**PERMANENT GATE:** the smoke suite now runs the sprite factory every
build: 8 facings x (idle + 9 aim offsets), every frame populated, offsets
ascending, center frame at true zero. Green with the full lifecycle
roundtrip, 112 clips zero throws, goldens 80/80.

---

## 7/3/26 ROUND FOUR: THE ENEMIES ARE PEOPLE. MODULARITY CONFIRMED.
Paolo's question answered in the architecture itself: animations are DATA
(the POSE table), sprites ship as DATA (BOHEMIA_SPRITES frames), so
swapping an animation is swapping frames, nothing structural, and every
build runs the full gate wall (112 clips x 8 dirs, the bridge lifecycle,
both sprite factories) so a bad swap is caught before it ships. One
change, one gate, no crash. That is the modularity.

**ENEMIES ARE RANDOMIZED TINTS OF ME (Paolo's call, built):** the alpha
bakes 8 enemy looks, each the player character with randomized jacket,
shirt, pants, and shoe tints (durag coin flip), each facing one of the 8
directions. The dial assigns every enemy the look whose baked facing
points at the center, so every enemy on the field faces YOU.

**THEY DIE THROUGH THE REAL HEADSHOT.** Each look carries a 12-frame death
sequence, the actual ragdoll sim driven deterministically in manual mode
(1.8s: the hit, the fall, the frozen corpse, all the locked laws riding:
glue, hinges, anti-jackknife, spine parallel, no N/S). On a kill the field
plays the fall at the enemy's spot and the CORPSE STAYS, mid-battle, a
body on the ground where you dropped it.

**FIELD + AIM VIEW:** field circles replaced by the person (status ring
under them: red firing, green peeking, grey stunned; number and HP bar
kept). The aim view's block stand-in replaced by the target's actual look
at 112, and the file's own old comment came true: "real enemy sprite
drops in here later."

**PERMANENT GATES extended:** enemy factory checked every build: 8 looks,
12-frame deaths populated, tints PROVEN to vary, and the corpse PROVEN to
fall (bounding box collapses or spreads between first and last frame).

---

## 7/3/26 ROUND FIVE: SAME-SIZE HUMAN LAW + TAKE-COVER + AMMO WIRE
Paolo's playtest notes, all executed:

**SAME-SIZE HUMAN LAW (LOCKED):** every human renders from the same 112
art at the same scale, field view and aim view alike. The player was
inflating to 3x the target on desktop (scale-derived multiplier); now the
shooter is exactly as big as the person being shot, and the player stands
ON the field too, a person among people where the YOU circle was. Camera
zoom may scale the whole scene together; per-human sprite size never
varies. One drawHuman helper enforces it everywhere.

**COVERED ENEMIES CROUCH:** fresh clip built on Paolo's call, take-cover
(candidate batch #12, used live in combat regardless of verdict status):
deep crouch, hunched spine, arms tucked, two breathing phases on the
grid. Covered enemies crouch behind their cover; the moment they peek or
fire they STAND, facing you, which reads as the tell it is. Exposed
enemies always face the player directly (by construction, confirmed as
Paolo specified).

**AMMO WIRE (the combat addendum's open engine item):** the encounter now
carries a REAL engine inventory; every resolved shot spends through
Inventory.spendAmmo, the macro/micro law live (bullets are micro, only
resupplyFromEconomy touches macro). Generic 60 for now; per-weapon ammo
types, mag sizes, and dry-fire blocking land with Paolo's weapon tables
[PENDING]. Encounter exposes ammoLeft after every shot.

**GATES:** enemy factory gate now proves all frames 112, the crouch
measurably LOWER than the stand, corpses still fall, tints still vary,
and ammo provably ticks 60 to 59 on a resolved shot. take-cover proven at
true phase by direct eval (body drops 4.5px, legs compress, arms tuck).
114 clips x 8 x 3 zero throws, goldens 80/80.

---

## 7/3/26 ROUND SIX: DEAD NEVER STANDS + REACTIONS + THE PORTRAIT BUTTON
Paolo's playtest round two, all six executed:
1. STANDING DEAD KILLED AT THE ROOT: one function (enemyFrame) now owns
   what every enemy body is doing, and every view asks it. Dead ALWAYS
   resolves to death frames, with a fallback look if a bearing lookup
   ever misses, so a corpse can never render standing in any view. The
   aim view was the confirmed leak (chain view drew a dead target's
   idle); it now shows staggers, deaths, never a standing corpse.
2. HIT REACTIONS IN THE ZOOM: four stagger-hit frames baked per look
   (snap back, deep, recovering, recovered); vitals and hits mark the
   body and it staggers for 600ms in both the aim view and the field.
   Ragdoll still plays after the camera pulls back, as specified.
3. STATUS WASH: the rings are gone; a very light tint dominates the whole
   model instead (red firing 16%, green peeking 14%, grey stunned 20%),
   composited source-atop so it follows the silhouette exactly.
4. DOUBLE TAP: mechanically ONE bullet forever; aesthetically a second
   report+recoil sometimes rides it (clean kill 33%, vital 12%
   [PENDING Paolo tune]). No second damage anywhere by construction.
5. PORTRAIT IN THE FIRE BUTTON: the face lives in the button, text
   shadowed on top. The backdrop is the ENVIRONMENT HOOK, one function
   (portraitBackdrop) owns the answer: today it reads the faction floor,
   the only environment combat has; tile-under-feet, indoor/outdoor, and
   time-of-day plug into that same function when the grid lands.
6. Research filed: BOHEMIA_ADDENDUM_TURNBASED_COMBAT_RESEARCH_7_3_26.md,
   five lessons from the greats mapped to existing Bohemia systems, every
   adoption tagged pending, plus the two buildable-now items (next-turn
   telegraphs, zone map on the silhouette).
Gates: stagger frames proven baked per look, everything else still green,
114 clips x 8 x 3 zero throws, goldens 80/80.

---

## 7/3/26 ROUND SEVEN: PLAYTEST TWO, ALL SIX
1. PORTRAIT UNDER EVERYTHING: the face never leaves the fire button; POP
   green, hot red, amber, and FIRE now ride on top as translucent washes
   composited over the portrait. The environment backdrop hook is
   unchanged and confirmed the plan for final: one function answers, grid
   inputs plug in later.
2. RED MEANS THE GUN IS UP: firing enemies play a firing animation, half
   the looks pistol, half two-hand, two alternating hold frames, red wash
   on top.
3. CONTACT TIMING: nobody falls before the bullet lands. Death frames
   gate on the killshot camera's own travel fraction per style; until the
   arrival the target stays on their feet (firing pose if they were
   shooting). No-cinematic kills use a 120ms fuse.
4. DOUBLE TAP made visible: the second report now carries a screen flash
   and a bigger recoil kick alongside the sound.
5. CONSOLE KILLED: the narration readout never renders in combat again;
   the text still writes to G.lastRead for the engine log. Washes,
   postures, staggers, and the ragdoll carry the information.
6. WOUNDED READ, first stab [PENDING Paolo refinement]: enemies at or
   under 40% HP wear a deep crimson wash, distinct from firing's bright
   red flash.
Gates extended: firing frames proven baked per look. Everything green.

---

## 7/3/26 ROUND EIGHT: THE CONSOLE'S REAL ADDRESS + CORPSES FOREVER + WOUNDS + ZOOM
1. THE CONSOLE MESSAGE IS DEAD FOR REAL. It was never the dial's readout:
   a console.log lived in the ALPHA's bridge resolve wire and Paolo's
   shell displays the browser console. Deleted at the source. Zero
   console output in the combat path now.
2. PORTRAIT RESILIENCE: if the sprite pack or its portraits ever fail to
   land, the dial asks the parent (BOHEMIA_NEED_SPRITES) every 1.2s and
   repaints the face into the fire button the moment it arrives. The
   button can no longer be portraitless.
3. STANDING DEAD, THE FULL WALL: contact timing now applies to ALL three
   kill paths (killshot, vital-finish, hit-finish), a corrupt death clock
   self-clamps (a future timestamp can never hold a corpse upright), and
   CORPSE PERSISTENCE: encounter re-rolls harvest the dead into
   G.corpses, drawn frozen at their spot forever, capped 24. Nobody Paolo
   drops ever stands back up or vanishes, and re-rolled fresh enemies can
   no longer read as resurrections.
4. BULLET WOUNDS v1: every non-fatal hit leaves a randomized red mark
   riding the body (torso-plausible offsets, consistent per person, cap
   6), enemies AND the player. Rig-accurate wounds that deform with the
   bones need the frames shipped with source maps
   [PENDING plumbing, filed as the real version].
5. USER ZOOM plumbing: pinch on touch, wheel on desktop, setUserZoom(z)
   exported for PC/console buttons and future perks. The transform wraps
   the whole scene about center and taps inverse through it, so cover
   toggles and enemy taps stay exact at any zoom.

---

## 7/3/26 ROUND NINE: THE DEATH SHUFFLE + THREE BACKLOG KILLS
1. RANDOMIZED DEATH SHUFFLE (the law, see the animation addendum): three
   baked directional falls per look, rolled at all three kill sites,
   corpses remember their roll. Same-facing enemies can never die
   identically again.
2. BACKROOMS FIXED: the faction floor is AMBIENCE and now draws outside
   the user zoom; only the world zooms. Zooming out can never expose
   tiled void again.
3. THE SQUARE IS DEAD: the killshot impact block is deleted; the bullet
   lands on the PERSON (the standIn draws the target through enemyFrame
   at all times: alive, staggering, or falling through its rolled death,
   contact-timed). The blood splatter stays, revamp-styled placement over
   the real body.
4. PORTRAIT FALLBACK: if the face pack ever fails to ship, the fire
   button face is cropped live off the S idle sprite. The button can no
   longer be portraitless under any failure.
Payload note: the sprite message now carries 3 death variants per look
(~15MB one-time on desktop, fine; indexed-color compression is the iPhone
fix [PENDING plumbing]). Async chunked baking to kill the combat-tab
hitch also [PENDING plumbing].
STILL OPEN from Paolo's camera notes, next turn: bigger demo map, fluid
camera PAN (thumb drag) alongside the zoom, PLAYER hit animation when
shot, corpse bullet holes + blood pools, the 8-direction movement ring
around the fire button (visual first).

---

## 7/3/26 ROUND TEN: THE FACE BUG FOUND + THE CUT TURN'S FULL LIST
1. THE BUG THAT ATE THE FACE: paintFireButton painted the portrait, then
   the callers set style.background='transparent', and the CSS background
   SHORTHAND resets background-image. The face was being painted and
   erased in the same frame. Nobody touches style.background around the
   paint anymore; the function owns the button. Verified: zero transparent
   wipes left in the file.
2. PLAYER HIT ANIMATION: four stagger frames baked per facing for the
   player pack; getting shot staggers your body on the field AND in the
   aim view, on all three return-fire paths.
3. BIGGER FIELD + FLUID PAN: the field world is now twice the screen
   (rMax 0.85), and one-finger or mouse DRAG pans it, fluid, clamped, with
   drag-vs-tap discrimination so cover toggles still work. Pan and zoom
   compose in one transform; taps inverse through both.
4. CORPSE HOLES + BLOOD POOLS: every kill adds the fatal hole; corpses
   carry their wounds; a dark pool spreads under the body starting 0.7s
   after the fall, and persisted corpses keep full pools and holes
   forever.
5. THE MOVE RING: eight cardinal buttons circle the fire button, visual
   first, each tap flashes and sets G.moveIntent, the exact hook grid
   movement plugs into.
Gates extended: player stagger frames proven in the pack every build.

---

## 7/3/26 ROUND ELEVEN: N-FAMILY FREEZE KILLED + CAMERA HOME + BOARD RETIRED
1. THE SOUTH STANDING DEAD, SOLVED AT THE SOURCE: hsReset stored the
   Face-Law-remapped direction as HS.key, so N/NE/NW headshots re-reset
   the ragdoll every frame: twelve copies of frame zero, standing. Baked
   AND live. One line: HS.key is the requested facing, renderD carries
   the remap. GATE: all 8 facings now proven to fall on every variant,
   every build.
2. CAMERA HOME: one function brings the camera back centered on the
   player at default view, sized off the CURRENT field, at killshot end,
   AREA CLEAR, resets, and new encounters. No more exits tied to the old
   tiny-map numbers.
3. ENEMY CARDS RETIRED: the board UI is hidden in the demo; the field
   carries everything (red line = HP, red wash = firing, green = peeking,
   grey = stunned, wounds = wounds). Tap the body to toggle their cover.
   Data untouched underneath. The bottom half breathes now.
4. Gun-in-hand noted [PENDING Paolo's weapon art direction]; the ghost
   flash stays untouched per his call.
5. Filed: BOHEMIA_ADDENDUM_VERDICT_WORKFLOW_7_3_26.md (the thumbs-up
   production loop, LOCKED) and
   BOHEMIA_ADDENDUM_RHYTHM_GRID_JUICE_RESEARCH_7_3_26.md (rhythm + grid
   research, the standstill juice VERDICT MENU A-H, and the 4x/display
   scaling answer).

---

## 7/3/26 ROUND TWELVE: LINES HALVED + SCREEN-SPACE OVERLAYS
1. Threat lines at HALF opacity (red 0.25, amber 0.15, tucked 0.04): an
   indicator, never a dominator.
2. THE KILL-CAM "OLD TINY MAP" LOOK, found: the cinematic letterbox bars,
   the quiet wash, and the AREA CLEAR word were drawn INSIDE the camera
   transform, so they landed in world space mid-scene wherever the old
   framing used to put them. All overlay elements now pin to the SCREEN
   via identity transform (the DUEL style already did this; laststand and
   follow now match). Bars hug the top and bottom edges at any zoom, any
   canvas size, any camera ride.

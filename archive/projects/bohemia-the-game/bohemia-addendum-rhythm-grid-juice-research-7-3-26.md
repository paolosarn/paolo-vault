# BOHEMIA ADDENDUM: RHYTHM + GRID GAME RESEARCH, STANDSTILL JUICE, DISPLAY SCALING
7/3/26. Paolo's ask: big research on how rhythm games and grid games make
themselves addicting, what applies to Bohemia RIGHT NOW (pre-movement,
standing still in a gunfight), what goes to the GDD later. Plus the
display-scaling question. Everything buildable is listed as a VERDICT
MENU per the new workflow: thumbs up what you want, it gets built.

## PART 1: WHAT THE RHYTHM GREATS ACTUALLY DO
1. CRYPT OF THE NECRODANCER: the beat IS the turn clock. You do not
   watch the rhythm, you LIVE on it: acting on-beat is the only way to
   act, and the whole dungeon (monsters, shopkeeper singing, torches)
   bounces on the same grid. LESSON: one clock, everything obeys it,
   the player's body learns it. Bohemia already HAS this law (120 BPM)
   but the dial scene barely SHOWS it yet.
2. HI-FI RUSH: everything in the world animates on the beat even when
   the player ignores rhythm entirely; playing on-beat is rewarded, not
   required. LESSON: ambient beat-sync is free addictiveness with zero
   difficulty cost. Directly applicable to standing-still combat.
3. BPM: BULLETS PER MINUTE: shooting and reloading only land on the
   beat; the gun is the drum. LESSON: the FIRE action snapping to the
   grid makes every trigger pull feel musical. The dial already
   quantizes; the FEEDBACK (muzzle, casing, sound) can hit the grid
   harder.
4. PATAPON / RHYTHM HEAVEN: call and response, the game answers your
   input in rhythm. LESSON: enemy return fire arriving ON the offbeat
   after your shot turns a firefight into a conversation.

## PART 2: WHAT THE GRID/TURN GREATS DO (pre-movement relevance)
1. INTO THE BREACH: perfect information, the enemy telegraphs
   everything. Standing still is a CHOICE you can evaluate. Already
   researched, already half-adopted (posture tells, washes).
2. SLAY THE SPIRE: intent icons over every enemy head. The read is
   instant. Bohemia's posture system IS this but embodied; the missing
   piece is NEXT-turn intent, not just current state.
3. DARKEST DUNGEON: atmosphere as pressure: the torch, the stress bar,
   the narrator. Standing still FEELS dangerous. Bohemia's equivalents
   (heartbeat, vignette, the floor) are unbuilt.
4. XCOM: the overwatch trade: not moving is itself a tactical stance.
   When the grid lands, HOLDING position should grant something (aim
   steadiness, a tighter dial) so standing still is a decision, not a
   default. [GDD candidate, PENDING Paolo.]

## PART 3: THE VERDICT MENU, standstill juice buildable NOW
Each is presentation-only, no mechanics change, thumbs up to build:
- A. BEAT-BREATHING WORLD: every idle/cover body on the field bobs on
  the 120 grid (the clips already loop on beats; sync their phase to
  the global beat so the whole street breathes together).
- B. FLOOR PULSE: the faction floor grid glows subtly on each beat,
  harder on kill streaks. The ground is the metronome.
- C. MUZZLE + CASING ON THE GRID: your shot spawns a muzzle flash and
  an ejected casing that lands on the next beat tick.
- D. RETURN-FIRE CRACKS: when enemies shoot and miss, visible bullet
  cracks whip past your body (near-miss lines + tiny impact puffs
  behind you). Standing exposed LOOKS survived, not ignored.
- E. LOW-HP HEARTBEAT: under 40% HP the screen vignettes and thumps on
  the beat, syncing your danger to the music.
- F. HIT-STOP: 2-3 frames of total freeze at bullet contact on kills.
  The oldest juice trick in games and still the best.
- G. GREED DESATURATION: holding greed drains the scene toward grey so
  the gold ghost trail becomes the only warm thing alive.
- H. KILL ECHO: on a kill, the victim's silhouette flashes once in the
  faction accent color before the fall.

## PART 4: DISPLAY SCALING, the 4x question
Current pipeline: 56px art, Scale2x to 112, drawn 1:1. The law says
Scale2x/EPX only, and EPX composes: Scale2x applied twice = clean 4x
(224px humans) with zero new art. So the answer to "do we need a 4x
system" is: the pipeline already contains it, it is one more pass, flip
it on per display class. The real work is LAYOUT, not pixels:
- Phone upright (now): field above, controls below. Working.
- Phone horizontal / TV / PC: same world, wider field, controls migrate
  to corners; the fire button + move ring anchor bottom-right, board
  data stays dead, HUD stays minimal.
- Integer scale ONLY per the grid law: pick 2x or 4x per device from
  screen height (roughly: under ~900px tall = 2x, over = 4x), never
  fractional. Canvas stays pixel-perfect at any window size by letterbox
  or by showing MORE WORLD, never by stretching.
[PENDING Paolo: nothing here needs a call until we target the second
display class; filed so the answer is waiting.]

## PART 5: WHAT MOVES TO THE GDD
- The one-clock law made visible: the world breathes on the beat (Part
  3A/B are the demo of a GDD-level aesthetic commitment).
- Standing still as a stance (XCOM lesson) once the grid lands.
- Call-and-response fire rhythm as a combat identity piece.

## PART 6: BUILT 7/3/26, AWAITING VERDICTS
The full A-H batch is LIVE in the combat module, each individually
toggleable in SETTINGS > JUICE for side-by-side thumbs:
- A BREATHE: covered/firing bodies flip frames on the shared 120 clock,
  the whole field bobs in unison.
- B FLOOR PULSE: faction accent glows on each beat, scales up with
  killStreak.
- C MUZZLE+BRASS: muzzle flash on fire; the ejected casing's arc is TIMED
  so the brass hits the floor exactly on the next beat tick. Double-tap
  ejects twice.
- D NEAR MISSES: every return-fire shot that misses (all three resolution
  paths: waited, popped hot, return fire) whips a visible crack line past
  your body on the field with an impact puff behind you.
- E HEARTBEAT: under 40% HP the wound vignette stops free-running and
  THUMPS on the 120 grid, deeper. Above 40% the legacy pulse stays.
- F HIT-STOP: 3 frames of total sim freeze the instant the killshot bullet
  makes contact. The music clock keeps running so the beat never drifts.
- G GREED DESAT: while charging greed the whole scene drains toward grey
  (saturation composite); ghosts, pose, and muzzle heat draw after so the
  gold is the only warm thing alive.
- H KILL ECHO: at bullet contact the victim flashes once as a solid
  silhouette in the faction accent, fading over 160ms, before the fall.
Verdict protocol: thumbs per letter. Downs go to the graveyard with a
post-mortem per the verdict workflow law.

## PART 7: OPACITY LAW + VERDICT PIPE (Paolo 7/3/26)
- OPACITY LAW (LOCKED): the first juice ship strobed too hard. Every visual
  alpha in the A-H batch cut ~75%: muzzle 0.95->0.24, cracks 0.55->0.14,
  floor pulse 0.045->0.011, low-HP thump 0.22->0.055, greed desat 0.8->0.2,
  kill echo full->0.25. Standing rule going forward: all new juice ships at
  WHISPER level first and only turns up on Paolo's word. Never strobe.
- VERDICT PIPE BUILT: SETTINGS > JUICE now has, per letter: the on/off
  toggle (see it side by side), thumbs up, thumbs down, and an EXPORT
  VERDICTS button. Export rides the PROVEN rail: posts up to the alpha's
  hardened export modal (SHARE FILE primary, COPY, DOWNLOAD). Standalone
  file:// falls back to a synchronous in-gesture copy.
- WHY COPY WAS BROKEN (root cause, filed): iOS blocks clipboard AND blob
  downloads inside srcdoc iframes, often while claiming the copy succeeded.
  The RIG tab was cured 7/2 by posting exports UP to the top-level modal.
  The COMBAT module never got that wire and had NO export path at all,
  which is where the deadeye batch verdicts died unpasted. Both iframes now
  also carry allow=clipboard-write. LAW: every embedded tool exports by
  posting {bohemiaExport:{name,text}} up to the parent modal. No child
  iframe ever talks to the clipboard directly.
- ONE-PACKAGE PROPAGATION WIRE CLOSED: combat sprite staleness now keys on
  lookKey() = clothes + tints + skin + FACE SPEC, and a rig edit nulls the
  key directly (debounced 1.5s live rebake if the dial is open). Before
  this, rig/face edits updated the anim tab live but the combat module kept
  stale bodies until an outfit change or reload.

## PART 8: CLICK = SEE IT LAW (Paolo 7/3/26, LOCKED)
A verdict button is never a blind toggle. Tapping a juice letter ON hides
the settings panel, DEMOS that single effect live on the scene with a big
"[LETTER] [NAME] DEMO" label, then brings settings back automatically.
C/D/F/H spawn their own action (brass, cracks, a freeze mid-flight, echo
pulses on a live enemy); B boosts its pulse for the demo only (still under
the old pre-cut level); E forces the thump; G sweeps the desat in and out.
This law applies to EVERY future verdict batch: if Paolo can't see it the
second he clicks it, it isn't shipped.

## PART 9: VERDICT MENU 2, DEPTH + ADDICTION (proposed 7/3/26, NOTHING BUILT)
Paolo asked what would make combat deep and addicting. Grounded proposals,
letters continue from the juice batch. Thumbs to build:
- I. NEAR-MISS READOUT: after any non-kill, show exactly how close the
  release was to the kill line ("2.1 DEGREES OFF"). Grounding: slot machine
  research (the near-miss effect): near misses drive re-engagement almost
  as hard as wins, the brain treats almost-jackpot as evidence of skill.
  This IS Vegas psychology and the dial is already a one-armed bandit.
- J. STREAK LADDER HEARD, NOT SHOWN: kill streaks add music layers (extra
  hat line, then bass variation) instead of a combo counter. Grounding:
  variable reward plus audio escalation (the Necrodancer/Hi-Fi Rush lesson
  already filed); the world getting louder is the reward.
- K. NEXT-TURN INTENT: enemies telegraph their NEXT move, not just their
  current posture (the Slay the Spire lesson from Part 2). Standing still
  becomes a calculation you can win, which is the whole depth of Into the
  Breach.
- L. HOLD-STEADY STANCE: staying tucked N consecutive turns tightens your
  next dial slightly (aim steadied). The XCOM overwatch lesson from Part 2:
  not moving becomes a chosen stance with a payoff, not a default.
- M. CALL-AND-RESPONSE RETURN FIRE: enemy return fire lands ON the offbeat
  after your shot (the Patapon lesson from Part 1). A firefight becomes a
  conversation on the grid.
- N. PATTERN PERSONALITIES: each enemy archetype carries a signature subset
  of the 52 patterns, named on the read line. Players learn "Cartel guns
  feel like coil and rattle" and the knowledge transfers between fights.
  Grounding: mastery through enemy tells is the entire Necrodancer loop;
  transferable reads are what make depth feel earned.
- O. ON-BEAT RELOAD: reloading is a one-tap timing check on the grid; hit
  the beat for a fast reload, miss for slow (the BPM: Bullets Per Minute
  lesson from Part 1). One more musical micro-decision per fight.
- P. CASINO RECEIPT: end-of-encounter tally printed like a Vegas receipt:
  shots, hit rate, greed cashed vs greed wasted, closest near-miss, streak
  peak. Grounding: session summaries convert loss into "one more run"; the
  receipt is also pure setting.
All eight are [PENDING, Paolo's thumbs]. Whatever gets built ships with
click-to-demo and the whisper opacity law from day one.

## PART 10: BATCH 2 BUILT + NEW LAWS (Paolo 7/3/26)
PAOLO'S RULING ON VISUALS: Claude has standing freedom to add combat
visuals without per-item verdicts, under three conditions, all now law:
1. CODE GROUPS LAW: every visual event belongs to a NAMED GROUP with
   numbered VARIANTS (FXG registry: muzzle, casing, crack, echo, nearmiss,
   intent, receipt, floorpulse, heartbeat, desat, hitstop, breathe). When
   an event should randomize its look, new variants join its group and
   FXG.pick() rolls. Nothing ships outside a group.
2. CLICK = SEE IT stays: every toggle demos itself the moment it flips ON.
   Un-toggle + re-toggle = see it again, always.
3. Paolo kills by word: he tells Claude directly what to remove. THUMBS
   RETIRED for juice; the thumbs+export verdict machinery is reserved for
   features where a lot rides on the call (rig, animations, art
   directions). The parent-side export rail stays live for those.

BATCH 2 SHIPPED (I-N, P from Verdict Menu 2, all toggled + demoed):
- I NEAR-MISS READ: every non-kill prints degrees off the kill line under
  the dial ("2.1 DEGREES OFF THE KILL"), ~1s fade. Feeds the receipt.
- J STREAK LAYERS: 2+ streak adds offbeat hats, 4+ adds a soft bass octave
  answer. Heard, never a counter. Demo forces the full ladder.
- K INTENT: hollow red diamond over an enemy = gun comes up within 2
  beats; hollow green circle = peek coming. Computed from the REAL beat
  window math, the forecast is honest by construction.
- L HOLD-STEADY: each consecutive WAIT = +5% kill window next engagement,
  cap +15% (3 waits). Spends itself on the pop; broken by getting hit.
  Bands on the dial SHOW the widened window (truth-in-UI law holds).
- M CALL+RESPONSE: return-fire presentation (flash, sound, read line,
  crack lines) lands ON THE NEXT OFFBEAT. Damage math stays instant under
  the hood; only the world's ANSWER rides the grid.
- N PATTERN DNA: enemy name hashes (FNV-1a) to a stable 3-pattern
  signature inside the current difficulty pool; the dial rolls from the
  signature when aiming at them. Verified headless: deterministic,
  name-distinct, always in-pool including EASY.
- P CASINO RECEIPT: win or lose prints a paper receipt (shots, hit rate,
  kills, greed cashed vs wasted, closest miss, streak peak, "HOUSE PAYS
  OUT" / "THE HOUSE WINS one more run"). Tap to dismiss, resets per fight.
- O ON-BEAT RELOAD: NOT BUILT. Depends on the weapon tables / reload flow
  which are an open fork. [PENDING Paolo + weapon system.]

## PART 11: DIAL PATTERN EXPANSION (Paolo's thought 7/3/26, FILED, not built)
Original Dead Eye Dial ideation had ~70 pattern concepts; 52 are built.
Paolo's idea: the HARD shapes could live in EASY difficulties by retuning
speed until they FEEL easy. The solver already supports this exactly:
felt = SHAPE_HARDNESS[shape] * speed, and packagePool + patternSpeedFactor
converge any shape to any package's PKG_FELT target. So the work is: (a)
recover/re-ideate the ~18 unbuilt concepts, (b) rank their natural shape
hardness, (c) let the existing solver place them everywhere. Build 12 at a
time per the standing rule; each must pass Paolo's two hates (no
metronome sines, no center-camping rest). [PENDING Paolo's go.]

## PART 12: VERDICT MENU 3, DEPTH + STAKES (proposed 7/3/26, NOTHING BUILT)
Paolo is testing; these are the next recommendations, grounded. Letters
continue Q-Z. Split by who decides: MECHANICS need Paolo's word;
PRESENTATION Claude can build under the standing visuals freedom.

### MECHANICS TIER (Paolo's call, these change the game)
- Q. SIDE WAGER (the most Vegas thing on this list): before popping, call
  your shot: "clear it untouched", "all killshots", "no greed". Win the
  wager, bonus payout; lose, it cost you. Grounding: this is literal
  gambling psychology plus the Hades pact / DMC style-bet loop, and
  self-set challenges are one of the strongest known re-engagement hooks.
  The player writes their own difficulty and OWNS the result.
- R. MORALE + ROUT: enemies are people. When their squad loses bodies
  fast or their shooter dies mid-window, remaining enemies can break:
  panic-fire wildly, freeze in cover, or FLEE the field. Grounding: real
  combat psychology (most participants in real gunfights freeze or flee;
  extermination is the exception, rout is the rule in human conflict).
  Fights can END without killing everyone. Ties straight into the corpse
  logistics addendum and gives the game a nonlethal outcome without ever
  preaching one. Deepest item on this list.
- S. CHAIN ESCALATION: chain kills already exist; make each link a
  push-your-luck rung: every chained target shrinks the window a step but
  raises the payout. Grounding: arcade combo psychology, the same greed
  curve the dial already teaches, now spanning bodies.
- T. WOUND TREMOR: under 40% HP your OWN dial gains a subtle drunk
  overlay on the pattern (aim shakes because you are shot). Grounding:
  Darkest Dungeon's performance-under-stress; risk compounds instead of
  just ticking a bar. Needs careful tuning to stay fair. [Flag: touches
  the pattern engine; verbatim-stamp law applies.]
- U. CARRIED LOOT PREVIEW: enemies visibly wear what they drop (the hat,
  the gun) BEFORE you fight them. You see the reward walking around.
  Grounding: visible-jackpot anticipation; contact-timed drops already
  exist, this is the front half of that promise. Needs gun-in-hand art
  (open fork) for the weapon part; hats work today.
- V. DYNAMIC HEAT: quiet auto-tuning: flawless streaks warm the spawns,
  getting wrecked cools them. Grounding: RE4's hidden difficulty is the
  canonical flow-channel keeper. [Flag: may conflict with Paolo's
  deterministic-seeds philosophy; needs his ruling before anything.]

### PRESENTATION TIER (Claude can build under standing freedom)
- Y. HEAR THEM COMING: each enemy's fire window announces itself IN the
  music a half-bar early (their note enters the faction loop before their
  gun comes up). The one-clock law becomes playable BY EAR; mastery =
  hearing the fight. Grounding: Necrodancer's whole readability model.
  [Half-mechanic: it reveals timing info, so flagged here for awareness,
  but the info already exists on screen via K INTENT; this is the audio
  twin.]
- Z. THE WALK-OUT: on AREA CLEAR, one quiet bar: music drops to a single
  instrument, camera drifts home across the bodies and pools you made,
  THEN the receipt prints. Grounding: tension-release pacing, and the
  Hotline Miami walk-back, the moment the game makes you look at what you
  did without saying a word. This is the life-lesson-underneath rule in
  its purest combat form, and it makes the next fight hit harder.

All letters [PENDING Paolo's word except Y/Z which are buildable on go].
Whatever gets built: code groups, click-to-demo, whisper opacity, all
standing laws apply from day one.

## PART 13: PLAYTEST FIXES ROUND 1 (Paolo 7/3/26)
1. PINCH-ZOOM BOX BUG KILLED: every full-screen wash, dim, and letterbox
   (killshot camera styles, held breath, wound vignette, hit flash) was
   drawn inside the USER-ZOOM transform, so a pinched-out view rendered
   them as a floating translucent box with black bars hanging mid-scene.
   All screen overlays now live in one shared screenOverlays() layer in
   TRUE screen space at any zoom. Bonus: the wound vignette and hit flash
   now render in the cover/field view too (a wound follows you into cover).
2. DEMO LOUD LAW (LOCKED): the live effects whisper; the DEMOS shout.
   Every demo now runs boosted (echo 0.85 vs live 0.25, cracks 0.55 vs
   0.14, heartbeat 0.4 vs 0.055, A adds an unmissable unison hop, F draws
   a FROZEN frame border, J shows equalizer pips + warns if music is off,
   K forces sample pips on every enemy, L animates the window widening,
   N prints the target's actual signature) AND every demo label carries a
   one-line WHAT TO WATCH explainer (JUICE_WATCH table). Paolo's rule
   stands: if he can't tell what it does from the demo, the demo failed.
3. NEAR-MISS READ v2 (Paolo's direction): degrees are dead. The readout
   is now TIME: "14ms EARLY" / "8ms LATE", computed from the needle's
   real angular velocity at release (time from dead center at the speed
   it was moving). Tiny (7px-scale), light (0.38 alpha), floats just over
   the TARGET'S head, drifts up, gone in under a second. No sentences.
   Receipt CLOSEST MISS is in ms now too. [Paolo judges live; kills by
   word if it still reads wrong.]

## PART 14: INCOMING FIRE CAMERA (design proposal, Paolo asked, NOT BUILT)
Paolo's point: in Bohemia getting shot is a big fucking deal, and right
now enemy hits are a flash and a number while player kills get cinema.
His instinct: one shooter = zoom in on you taking it; three shooters =
the camera fits the frame to show ALL the shooters getting their shots
off and hitting you at once. That instinct is right and it mirrors the
existing killshot camera, so it reuses the whole camera rig.

PROPOSED SHAPE (mirror of the killshot cam, rides the offbeat law):
- Volley opens: camera FITS the bounding box of every shooter + you
  (his multi-shooter framing, exactly). One shooter = tight push-in
  two-shot instead.
- Each shooter's muzzle comes up and fires IN SEQUENCE on the grid
  (offbeat spacing per M law), tracers converge on you.
- Contact: hit-stop, your stagger plays, wound sprays, red punch,
  camera releases home. The whole thing is 1-2 bars, never longer.
- KILLING BLOW gets the extended version: the duel treatment mirrored,
  their portrait steady, yours bleeding.
GROUNDING: XCOM's enemy-turn camera makes incoming fire an EVENT; the
telegraph-payoff loop is Into the Breach's spine; and killcam fatigue is
real, XCOM players turn them off when every shot gets one. Which is the
open fork:
FORK [PENDING Paolo]: does EVERY damaging volley get the full camera, or
is the full sequence reserved for the moments that matter (multi-shooter
volleys, big single hits, the hit that drops you under 40%, the killing
blow) with a short punch version for chip damage? Claude's rec: reserve
it, so the big one never gets old.

## PART 15: INCOMING FIRE CAMERA BUILT (Paolo's ruling 7/3/26, LOCKED)
Paolo's call: feel EVERY hit, quick; reserve the cool stuff for the big
moments (2-3 shooters landing together). Never annoying, always real.
- TIER 1, ALWAYS ON, every damaging hit: 4-frame hit-stop + red screen
  punch + shake bump + your stagger plays. Under half a bar. feltHit().
- TIER 2, toggleable (INCOMING CAM in settings, ships ON), triggers when
  2+ shooters LAND simultaneously, or on any killing blow: the field
  camera eases out to FIT every shooter plus you (bounding-box fit,
  Paolo's framing), each shooter's muzzle comes up and fires IN SEQUENCE
  staggered on eighth-beats, tracers converge on your body, every contact
  fires a Tier-1 punch. 2.0s, ease-in / hold / ease-out, identity
  transform at both ends so the camera never jumps.
- LETHAL VOLLEY: extended to 2.6s; the tail floods dark and the DYING
  portrait rises center-screen. The casino receipt waits for the camera.
- The whole volley presentation still rides the OFFBEAT (M law): they
  answer your turn on the half-beat, then the camera plays.
- Popping into aim cuts the incoming cam instantly; your move owns the
  screen.
- Toggling INCOMING CAM on runs a live 3-shooter demo on the spot per the
  CLICK = SEE IT law.
Wired at all three volley sites (waited-exposed, popped-hot, return-fire)
which now track WHICH enemies landed, not just how many.


## PART 16: PLAYTEST ROUND 2 (Paolo 7/3/26)
VERDICTS + ANSWERS:
- L HOLD-STEADY: KEPT, Paolo likes it. Confirmed it already works exactly
  as he asked: WAIT itself grants the bonus, no dedicated button exists.
  He flagged it will matter for the positioning system.
- K INTENT: GRAVEYARDED. Post-mortem: redundant with the live posture
  washes (green peek / red firing); the current-state vs 2-beats-ahead
  distinction never read on screen. Lesson: forecast info must LOOK
  different from status info or it is noise. Source preserved below.
- I NEAR-MISS READ: dial view ONLY now. The field copy renders solely
  inside its own demo. Locked per Paolo.
- N PATTERN DNA explained to Paolo (it is gameplay, not internal: enemy
  types become learnable, the dial-feel knowledge transfers between
  fights). [PENDING his kill-or-keep after the explanation.]
- H KILL ECHO explained (the victim flashes once as a faction-color
  silhouette at bullet contact, then falls; pure kill punctuation).
  [PENDING his kill-or-keep.]
- M CALL+RESPONSE: not a bug, it fires; it is a TIMING shift (the answer
  waits max half a second for the offbeat) so there is nothing to SEE by
  design, especially with music off. Demo rebuilt as a metronome bar
  (YOU on the beat, THEM on the offbeat, live playhead). [PENDING kill
  if it still reads as nothing.]
- J STREAK LAYERS: Paolo sees the implication and likes it. This is a
  MUSIC ARCHITECTURE decision: all game music built as STEMS on the 120
  grid so gameplay can add and remove voices live. Ties into his album.
  [FORK PENDING PAOLO: lock stems-on-the-grid as the music law.]

BUILT THIS ROUND:
- PAOLO NOTES BOX in settings: 16px font so iOS never auto-zooms,
  freeform, rides the export verbatim under a PAOLO NOTES header.
- THUMBS RESTORED per letter + COPY EXPORT rebuilt three layers deep:
  (1) synchronous in-gesture copy, (2) async clipboard, (3) the proven
  rail up to the alpha's SHARE FILE / DOWNLOAD panel. Button reports
  exactly which paths landed.
- NEW BATCH (all grouped, demoed, whispered):
  Q WALK-OUT: on AREA CLEAR the music drops to one voice for a bar and a
    breath of dark passes over the bodies before the receipt prints.
  R COVER PROOF: when your cover eats a shot, the exact cell facing that
    shooter flares with sparks, on the offbeat. Cover is visible now.
  S IMPACT DUST: every miss that cracks past you kicks dust motes off
    the ground where it lands.
  T KILL CHIP: every kill arcs a casino chip from the body to your
    corner. The house pays out.

## GRAVEYARD: K INTENT (source preserved per the graveyard law)
```js
    /* JUICE.K NEXT-TURN INTENT: the windows are deterministic beat math, so
       the forecast is HONEST. Within the next 2 beats: hollow red diamond =
       their gun comes up, hollow green = they peek. The Spire lesson. */
    if(JUICE.K&&!e.dead&&e.stun<=0){ const cb=cycBeats(),fw=coverTuning().fire;
      let willFire=false,willPeek=false;
      if(G._demo&&G._demo.k==='K'){ if(e.i%2===0)willFire=true; else willPeek=true; }   /* demo: show both pips on everyone */
      for(let db=0.25;db<=2;db+=0.25){ const f2=((((beatNow()+db-(e.beatOffset||0))%cb)+cb)%cb)/cb;
        if(!willFire){ if(e.inCover?(f2>=FIRE_S&&f2<=FIRE_S+fw):((f2>=0.30&&f2<=0.30+fw)||(f2>=0.70&&f2<=0.70+fw)))willFire=true; }
        if(!willPeek&&e.inCover&&f2>=PEEK_S&&f2<=PEEK_S+PEEK_W)willPeek=true; }
      const iy=ey-58;
      if(willFire&&!firing(e)){ x.strokeStyle='rgba(232,60,40,0.55)';x.lineWidth=1.5;
        x.beginPath();x.moveTo(ex,iy-4);x.lineTo(ex+4,iy);x.lineTo(ex,iy+4);x.lineTo(ex-4,iy);x.closePath();x.stroke(); }
      else if(willPeek&&!peeking(e)){ x.strokeStyle='rgba(111,196,106,0.45)';x.lineWidth=1.5;
        x.beginPath();x.arc(ex,iy,3.5,0,7);x.stroke(); } }
```


## PART 17: FIRST FULL VERDICT SHEET EXECUTED (Paolo 7/3/26)
The thumbs+notes export pipe worked end to end; this part executes it.

LOCKED PERMANENT (thumbs up, canon): A BREATHE, B FLOOR PULSE, C
MUZZLE+BRASS, D NEAR MISSES, F HIT-STOP, G GREED DESAT, I NEAR-MISS READ,
J STREAK LAYERS, L HOLD-STEADY, M CALL+RESPONSE, P CASINO RECEIPT.

GRAVEYARDED:
- H KILL ECHO. Post-mortem: kill punctuation the player never parsed;
  it competed with the blood burst and contact-timed fall which already
  own that instant. Lesson: the kill moment is FULL; new kill effects
  must replace something, not stack.
- N PATTERN DNA v1 (signature sets). Post-mortem: per-name pattern
  subsets read as random to the player; the mastery loop was invisible.
  Paolo's replacement is better AND simpler.

REDESIGNS BUILT PER PAOLO'S NOTES:
- N ELITE DIAL (replaces pattern DNA): elite enemies pull their dial
  from ONE DIFFICULTY POOL UP (min(4, pkg+1)). The cartel boss just IS
  harder. Read line prints ELITE in red. One elite rolls per 3+ enemy
  fight in the demo [spawn odds and who-is-elite PENDING Paolo/engine].
- T GHOST CHIP (was casino chip): a ghostly GOLD experience mote in the
  exact greed-trail gold (ghostRGB(1)), glow + trailing afterimages +
  wobble, arcing into your corner. Spawns at BULLET CONTACT off the
  CINEMATIC body's true screen position (worldToScreen through killshot
  cam + user zoom), so the cinematic kill pays from the cinematic body.
  Paolo's note filed: the green meter is XP-bound; this mote is that
  currency in flight. [XP economy PENDING.]
- HEARTBEAT MERGED: Paolo called it, E was the wound vignette with a
  beat lock. It is ONE system now: the wound vignette free-runs above
  40% HP and locks to the 120 grid and thumps below 40%. No toggle.
- S+R MERGED per Paolo: a cover save now also chips DEBRIS DUST off the
  cover cell; loose impact dust brightened (0.22 -> 0.38, bigger motes).
- HIT-STOP ON GETTING HIT confirmed + hardened: feltHit was already
  freezing 4 frames; per Paolo ("the whole fucking world stops") it is
  now 7 frames on taking a hit vs 3 on dealing a kill. Asymmetry is the
  point: their bullet weighs more than yours.
- I NEAR-MISS READ opacity -14% exactly (0.38 -> 0.327).

LAWS FILED FROM PAOLO'S NOTES:
- PER-WEAPON MUZZLE LAW: every weapon owns its exit point. WEAPON_MUZZLE
  table shipped (per-weapon extension off the pose grip today); when
  gun-in-hand art lands, entries become per-sprite anchor pixels. Same
  table will drive the dial's hot-muzzle position. [Gun art PENDING.]
- FLOORPULSE FLEXIBILITY: knobs extracted (base, streakGain, curve);
  reads only the faction accent + the global 120 clock, nothing
  combat-specific. Usable by any floor in the game: city view,
  interiors, cutscenes. Combat is just its first customer.

NEW BUILDS (from the addendum backlog, per "add them now"):
- U HEAR THEM COMING: half a beat before any enemy's fire window opens,
  their personal note (faction scale, pitched per enemy) plays. The
  cover phase is playable BY EAR. The audio heir of the graveyarded K.
- V SIDE WAGER: WAGER button beside WAIT cycles NONE / UNTOUCHED / ALL
  KILLSHOTS / NO GREED. Locks at your first pop. Busts print why
  (took a hit, not a killshot, held the greed) and mark the button;
  wins pay a ghost-chip burst and the receipt logs WAGER: PAID/BUST.
  [Real payout economy PENDING Paolo; presentation + tracking shipped.]

STILL UNBUILT FROM THE MENUS (Paolo's word needed):
- R MORALE + ROUT (the deepest one; enemies break, flee, panic-fire)
- U-menu3 CARRIED LOOT PREVIEW (hats possible today, guns wait on art)
- T-menu3 WOUND TREMOR (touches the pattern engine, verbatim-stamp law)
- V-menu3 DYNAMIC HEAT (needs Paolo's determinism ruling)
- O ON-BEAT RELOAD (waits on weapon tables/reload flow)

## GRAVEYARD: H KILL ECHO (source preserved)
```js
/* H. KILL ECHO: one silhouette flash in the faction accent before the fall */
function fxEcho(c,frame,ex,ey,at){ if(!JUICE.H||!at)return;
  const dtm=performance.now()-at; if(dtm>160)return;
  _washX.clearRect(0,0,112,112);_washX.drawImage(frame,0,0);
  _washX.globalCompositeOperation='source-in';_washX.fillStyle=FAC().acc;
  _washX.fillRect(0,0,112,112);_washX.globalCompositeOperation='source-over';
  c.save();c.globalAlpha=(1-dtm/160)*((G._demo&&G._demo.k==='H')?0.85:0.25);c.imageSmoothingEnabled=false;
  c.drawImage(_wash,Math.round(ex-56),Math.round(ey-84));c.restore(); }
```

## GRAVEYARD: N PATTERN DNA v1 (source preserved)
```js
/* JUICE.N PATTERN DNA: each enemy NAME hashes to a stable 3-pattern
   signature inside the current difficulty pool. Cartel guns FEEL like
   cartel guns every fight; the read transfers. Necrodancer mastery lesson. */
function sigFor(name,pkg){ let h=2166136261>>>0; const s=String(name||'x');
  for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,16777619)>>>0;}
  let pool=null; try{pool=ENG.packagePool({pkgDiff:pkg});}catch(_e){}   /* packagePool reads .pkgDiff */
  const cand=(Array.isArray(pool)&&pool.length)?pool.slice():ENG.ALL_PATS.slice();
  const sig=[]; for(let i=0;i<3&&cand.length;i++){ h=Math.imul(h^(h>>>13),0x5bd1e995)>>>0; sig.push(cand.splice(h%cand.length,1)[0]); }
  return sig; }
```


## PART 18: PLAYTEST ROUND 3 (Paolo 7/3/26)
BUG KILLED: the low-health screen tremor kept shaking after death.
applyShake now goes dead still the moment G.over is true. The dead don't
tremble.

THE LAST SHOT LAW (LOCKED): the bullet that kills you is ABSOLUTE. On the
final lethal contact: 14 frames of total stop, the MUSIC CUTS DEAD, the
deepest red punch in the game (0.45 cap, reserved for this), then the
3.4s hold with the dark flood and the dying face. Applies with or
without the incoming camera (loseGame enforces it directly). Silence is
the weight.

VERDICTS EXECUTED:
- U HEAR THEM COMING: GRAVEYARDED by thumbs-down. Post-mortem: audio
  tells with no visual anchor read as stray music notes, not
  information; information audio needs a body on screen to point at.
  Source below.
- V SIDE WAGER: LOCKED CANON. Verdict UI removed; the wager button is a
  permanent citizen. New wager added per Paolo: GREED ONLY, the whole
  encounter locked to greed speed. Forced through the engine's own greed
  path with zero edits to the stamped motion engine (verbatim law
  holds); the 3x mult still only climbs while actually held.
- ALL previously shipped juice: CANON, NO QUESTION (Paolo's words). The
  panel no longer shows thumbs for locked work; it states the canon and
  keeps the NOTES box + export. New batches will register in
  PENDING_LETTERS for thumbs when they exist.

GETTING SHOT, ROUND 2 (Paolo's direction):
- TIER 1.5 built: even a SINGLE shooter landing a hit gets a quick 0.85s
  camera (zoom cap 1.28) that shows WHO shot you, muzzle + tracer +
  contact. Every hit now names its shooter.
- TIER 2 DRAMA: full volleys got the duel borrow: the shooters' FACES
  (head crops off their own sprites) ride the top of the frame, each one
  flashing red the instant their shot fires, over a deeper dim.

RECEIPT x WAGER x GHOST CHIPS (Paolo: we are gamifying experience): a
fire receipt PAYS. On a win, ghost chips flow from the receipt into your
circle: kills + hot accuracy (70%+) + a PAID wager (+5) + a razor
near-miss (<20ms), capped 12. [Real XP numbers PENDING Paolo; the green
circle bar as the XP vessel is his stated direction.]

DOUBLE TAP, TWO HITS: sometimes the double report MEANS two rounds
landed: second fatal hole on the corpse, a second bullet visibly
trailing 60ms behind in the killshot world with its own small burst, and
a second ghost chip for the second piece.

## DESIGN DIRECTIONS FILED (Paolo 7/3/26, canon-in-progress)
- SAVE PHILOSOPHY: Paolo hates savescumming and names its cause: games
  not designed around mechanics good enough to remove the urge. Bohemia
  must FEEL hardcore while normies can finish it: "damn this game was
  hardcore, but I was still able to do it." The save system design must
  serve this. [Save system architecture PENDING; ties to corpse
  persistence and the reload-restores-exactly rule already filed.]
- AMMO MAY NOT EXIST AS AMMO: per-bullet inventory reads as grind. Paolo's
  direction: ammo may draw from one of the three world currencies, which
  he states as MEDICINE, ELECTRICITY, RESOURCES [currencies as stated
  7/3/26, mark canon-in-progress]. Shooting would pull from that pool,
  kept simple in the big picture. The demo's per-encounter ammoLeft is
  demo plumbing only, not the economy. [FORK PENDING: which currency
  feeds the gun, and the drain rate model.]
- WAGER OFFER POINTS: wagers likely offered at STRUCTURED ENCOUNTER
  ENTRIES (the Cartel's apartment complex, a warehouse full of enemies),
  not on street violence, which stays free-form and dial-driven. Street
  shootings remain always possible; everything interoperates. [FORK
  PENDING Paolo's lock.]

## GRAVEYARD: U HEAR THEM COMING (source preserved)
```js
    /* U. HEAR THEM COMING: half a beat before an enemy's FIRE window opens,
       their note plays. Each enemy owns a pitch off the faction scale, so
       the cover phase becomes playable BY EAR (the one-clock law, audible). */
    if(JUICE.U&&AC){ const cb=cycBeats(),f=FAC();
      for(const e of G.e){ if(e.dead||e.stun>0)continue;
        const b=beatNow()-(e.beatOffset||0), cyc=Math.floor(b/cb), fr=((b%cb)+cb)%cb/cb;
        if(e._cueCyc===cyc)continue;
        const starts=e.inCover?[FIRE_S]:[0.30,0.70];
        for(const s of starts){ const dt3=((s-fr+1)%1)*cb;
          if(dt3>0&&dt3<=0.5){ e._cueCyc=cyc;
            try{tone(noteHz((f.root-55)+f.scale[e.i%f.scale.length]+24),0.09,0.045,'triangle');}catch(_e){}
            break; } } } }
```

## PART 19: VERDICT MENU 4, NEW JUICE (proposed 7/3/26, NOTHING BUILT)
Fresh ideas for the next round, grounded. We go through these together.
- W. LAST MAN BURNING: when one enemy remains, the music drops a layer
  and his threat line burns hotter. Poker heads-up tension; the fight
  narrows to a duel before the duel camera even fires.
- X. RICOCHET LUCK: rare visible ricochet on misses: the round skips off
  cover with a spark and a whine and dies somewhere else. Pure Vegas
  luck language; misses become stories.
- Y. THE FIELD REMEMBERS: bullet holes persist on cover cells for the
  whole fight, accumulating where the war actually happened. Sister law
  to corpse persistence, at bullet scale.
- Z. THE BREATH BEFORE: the first frame you pop from cover, 200ms of
  world slow before the dial opens. The inhale before the gunfight; the
  killshot's held-breath, mirrored to the front of the engagement.
- AA. WINNER'S SHINE: after a wager pays, your sprite carries a faint
  gold glint for the rest of the fight. The table knows who's hot.
- AB. HOT STREAK DIAL: at 3+ streak the dial's kill band itself glows
  ember at rest (not wider, just alive). Confidence made visible,
  costless.
- AC. FACTION FLOOR REACTS TO DEATH: a kill sends one dim pulse of the
  faction accent outward from the corpse across the floor grid. The
  ground registers the loss.
- AD. LOW-AMMO / LOW-RESOURCE FLICKER: when the feeding currency runs
  low (post ammo-economy), the muzzle heat flickers instead of burning
  steady. The gun tells you the city is running dry. [Waits on the
  ammo-currency fork.]

## PART 20: MENU 4 BUILT + DEATH RECEIPT KILLED (Paolo 7/3/26)
LESSON FILED: a proposed menu that is not CLICKABLE does not exist to
Paolo. From now on a menu is only "given" when every item is in the
panel with a toggle, a demo, and thumbs, same turn. Paper menus are dead.

BUG KILLED: the casino receipt printed on death. Dead men get no
receipt; the receipt is the house paying a WINNER. loseGame prints
nothing now. The last-shot devastation (music cut, 14-frame stop, flood,
dying face) is the whole death presentation.

MENU 4 LIVE IN THE PANEL (W, X, Y, Z, AA, AB, AC), each toggled,
demoed, thumbed, registered in PENDING_LETTERS for the export:
- W LAST MAN BURNING: one enemy left in a multi-fight: the hats drop
  out of the loop and his threat line burns with the beat.
- X RICOCHET LUCK: ~1 in 6 misses deflects visibly off with a spark at
  the bend and a dying second segment.
- Y THE FIELD REMEMBERS: cover saves leave permanent bullet holes on
  the cell for the whole fight (cap 40), cleared on a new fight.
- Z THE BREATH BEFORE: a 200ms contracting light-breath on the screen
  the frame you pop. Pure screen layer; the dial, the grid, and the
  music never slow. The one-clock law stays untouched.
- AA WINNERS SHINE: while your wager is down and still alive, a gold
  glint breathes on your sprite once a bar.
- AB HOT STREAK DIAL: at 3+ streak the kill band glows ember at rest,
  hotter color + glow, never wider.
- AC FLOOR REACTS: every kill sends one dim faction-accent ring
  expanding from the corpse.
- AD LOW-RESOURCE FLICKER: NOT BUILT, waits on the ammo-currency fork
  as designed.

## PART 21: PLAYTEST ROUND 4 (Paolo 7/3/26, playing on BOHEMIAN)
BUGS KILLED:
- Music stayed dead after dying: audio() early-returned without
  restarting the faction loop after the death-stop. It always tries
  startFactionLoop now (self-guarded), so NEW ENCOUNTER brings the music
  back.
- Screen still shaking into the next encounter: woundShake only decayed
  inside the engine tick, which runs ONLY during aim. A cover-phase hit
  froze the spike forever and it rode across fights. It now decays in
  the main loop outside aim, and every new fight starts STILL
  (woundShake, redPunch, inc, walkout all zeroed in setupCombat).

CUTSCENE LAW (LOCKED, Paolo's word): all combat cutscenes play out.
They are short by design; there is NO skipping. FIRE, POP, and WAIT are
dead while an incoming-fire sequence runs, and popping no longer cuts
the camera. Your trigger works when the volley is done.

HIGH-TIER FORGIVENESS (LOCKED): on top of the base +10% window, V.HARD
gets +5% and BOHEMIAN +10% extra release forgiveness. The dial gets
meaner, the release gets a hair kinder. Bands display the true window.

ANSWERS + TUNES:
- X RICOCHET: pure effect, zero damage anywhere. It only dresses shots
  that ALREADY missed, 1 in 6 of them.
- Y FIELD REMEMBERS: capped at 8 holes (was 40). A couple of marks, not
  a mural. Still clears per fight.
- AC FLOOR REACTS: Paolo called the faction-flex-on-death habit (H died
  for it too). The pulse is now a NEUTRAL dust-dark shock ring, the
  floor flinching, no colors. Lesson reinforced: death moments do not
  advertise factions.
- AB HOT STREAK DIAL v2: never read in play. Now at 3+ streak the kill
  band BREATHES on the beat: hotter color pumping with the grid,
  stronger glow, and a heat-lick ring rising off the band each downbeat.


## PART 22: MENU 4 VERDICTS + MENU 5 BUILT (Paolo 7/3/26 evening)
BUG KILLED: the export printed "W undefined" because several name-table
patches anchored on strings that had already been renamed and silently
no-op'd. JUICE_NAMES and JUICE_WATCH rebuilt as single authoritative
tables; the export also falls back to the letter so "undefined" can
never print again. Lesson: additive patches to a table are fragile,
rebuild the whole table.

MENU 4 VERDICTS EXECUTED:
- LOCKED CANON: X RICOCHET LUCK, Y FIELD REMEMBERS, Z BREATH BEFORE,
  AA WINNERS SHINE. Thumbs retired, out of the panel.
- AB HOT DIAL: thumbs up + UPGRADED PER PAOLO: PERMANENT. No streak
  requirement; the breathing ember kill band is what the dial IS now,
  for everyone.
- GRAVEYARDED: W LAST MAN BURNING (post-mortem: the heads-up tension
  read as nothing; a thinner music mix is a subtraction the ear does
  not credit, and one hotter line among the wash hierarchy did not
  separate). AC FLOOR REACTS (post-mortem: even neutralized, a ring on
  the floor at the death moment is still decoration on an instant that
  is already full; third confirmation of the kill-moment-is-full law).
  Sources preserved below.

KILL-GREEN RETICLE (Paolo's call, LOCKED behavior): when the crosshair
sits inside the kill band it burns the SAME green as the FIRE button
(#5fe07f family) with a soft glow. The crosshair's actual look remains
[PENDING, Paolo's call]; the behavior ships now.

MENU 5 LIVE IN THE PANEL (AE-AK, each toggled, demoed, thumbed):
- AE MUZZLE SMOKE: a thin wisp curls off the barrel after each shot.
- AF SHELL LITTER: landed brass stays on the ground all fight (cap 14),
  cleared per fight. Sister to Y at brass scale.
- AG RECOIL RING: a quick expanding shock ring off the muzzle point;
  the instrument itself kicks.
- AH CORPSE FLIES: ~10s after death, two pixel flies orbit the body.
  The desert being honest; the flies are WHY cleanup exists in the
  corpse logistics canon.
- AI GREED PULSE: holding greed, the fire button's beat pulse runs
  double time. The thumb feels the risk.
- AJ DESERT WIND: sparse dust motes drift one direction across the
  field, direction rolled per fight.
- AK HIT TICK: non-kill HITS confirm with a small white tick at the
  impact point. Misses get nothing.
All whisper opacity, all in FXG groups (smoke, litter, recoilring,
flies, wind, hittick), all CLICK = SEE IT.

## GRAVEYARD: W LAST MAN BURNING (source preserved)
```js
function lastMan(){ if(!JUICE.W)return null; const al=G.e?G.e.filter(e=>!e.dead):[];
  return (al.length===1&&G.numEnemies>1)?al[0]:null; }
    if((_lmE===e)||(G._demo&&G._demo.k==='W'&&!e.dead)){   /* W: heads-up, his line BURNS */
      const bp2=Math.pow(1-_bpmPhase,2);
      col='rgba(255,'+Math.round(120-bp2*60)+',40,'+(0.30+bp2*0.22)+')'; w=2.6; }
```

## GRAVEYARD: AC FLOOR REACTS (source preserved)
```js
    if(JUICE.AC)G._fx.push({type:'floorpulse',ea:tgt.ea,edist:tgt.edist,t:0,life:0.9});   /* AC: the ground registers the loss */
  for(const p of G._fx){ if(p.type!=='floorpulse'||p.t<0)continue;   /* AC render */
    /* Paolo 7/3/26: enough with the faction flex on death. A NEUTRAL ground
       ripple: dust-dark shock ring, the floor flinches, no colors. */
    const q4=p.t/p.life, rr4=rMin+Math.max(0,Math.min(1,(p.edist-PT_BLANK)/(MAX_RANGE-PT_BLANK)))*(rMax-rMin);
    const px4=cx+Math.cos(p.ea)*rr4, py4=cy+Math.sin(p.ea)*rr4;
    x.strokeStyle='rgba(30,25,20,'+(0.35*(1-q4))+')';x.lineWidth=3;
    x.beginPath();x.arc(px4,py4,8+q4*60,0,7);x.stroke();
    x.strokeStyle='rgba(168,148,116,'+(0.18*(1-q4))+')';x.lineWidth=1.2;
    x.beginPath();x.arc(px4,py4,12+q4*66,0,7);x.stroke(); }
```


## PART 23: MENU 5 VERDICTS + THE ONE WORLD LAW (Paolo 7/3/26 evening)
LOCKED CANON: AE MUZZLE SMOKE, AF SHELL LITTER, AG RECOIL RING, AH
CORPSE FLIES, AI GREED PULSE. Thumbs retired, panel back to canon note.

GRAVEYARDED:
- AJ DESERT WIND (thumbs down, and Paolo never even SAW it fire; the
  tiled-modulo drift math scattered motes too faint and too wrong to
  read). Post-mortem: ambient particles need an anchor the eye already
  tracks; free-floating field-wide dust at whisper opacity is invisible
  by construction. Source below.
- AK HIT TICK (thumbs down). Post-mortem: the hitmarker is FPS
  language, foreign to this game's read; wounds, stagger, and the
  near-miss read already confirm outcomes. Source below.

ONE WORLD LAW (NEW, LOCKED, Paolo's words): the dial view and the field
view are NOT two worlds. Anything persistent that combat leaves in the
world (brass, holes, corpses, and everything after them) lives in WORLD
coordinates and reads consistently in both views. Zooming in and out
never changes what is on the ground.

AF SHELL LITTER v2 (rebuilt under the law): brass is world state now.
- A landed casing converts to a PLAYER-ANCHORED offset, clamped 9-26px,
  so brass hugs the shooter instead of floating mid-field (Paolo's
  note).
- Enemy volleys drop brass at THE SHOOTER'S field position at their
  fire moment in the incoming sequence.
- The dial view renders your brass around your feet at dial scale (3x
  offsets); the field view renders all brass at field scale at the same
  world anchors. Same world, two magnifications.
- Cap 14, cleared per fight. litterAdd() is the single entry point.

AH CORPSE FLIES TUNING: flies subtly bigger (1.5 -> 2px). Arrival time
moved 10s -> 30s behind one knob, FLIES_AFTER_MS. Paolo debating 10s vs
30-60s while exploring a cleared building; 30s is the middle he floated,
one-word change. Filed grounding: Mojave blowflies really do arrive
within minutes, so any of these is generous. Harvested corpses from
earlier encounters always carry flies, they are old. The AH demo forces
flies on current corpses instantly so the effect is seeable on tap.

## GRAVEYARD: AJ DESERT WIND (source preserved)
```js
  /* AJ. DESERT WIND: sparse motes drifting one direction, per-fight */
  if(JUICE.AJ){ const wd=G.windDir||0, wt2=nowMs*0.001;
    for(let k=0;k<9;k++){ const ph2=((wt2*22+k*137)%520)/520;
      const wx=((k*211)%(cx*2))+Math.cos(wd)*ph2*520-260*Math.cos(wd);
      const wy=((k*331)%(cy*2))+Math.sin(wd)*ph2*520-260*Math.sin(wd)+Math.sin(wt2*2+k)*6;
      x.fillStyle='rgba(178,160,128,'+(0.08*Math.sin(ph2*Math.PI))+')';
      x.fillRect(((wx%(cx*2))+cx*2)%(cx*2),((wy%(cy*2))+cy*2)%(cy*2),2,1); } }
```

## GRAVEYARD: AK HIT TICK (source preserved)
```js
  /* AK. HIT TICK: your non-kill HITS confirm with a tiny white tick at the
     impact point. Restrained hitmarker; misses get nothing. */
  if(JUICE.AK&&(kind==='hit'||kind==='vital')){
    const [tk1,tk2]=G._tgt;G._fx.push({type:'tick',x:tk1,y:tk2-24,t:0,life:0.22}); }
  else if(p.type==='tick'){ const q=p.t/p.life;
    c.strokeStyle='rgba(255,255,255,'+(0.7*(1-q))+')';c.lineWidth=1.4*S;
    const l2=(2.5+q*2)*S;
    c.beginPath();c.moveTo(p.x-l2,p.y-l2);c.lineTo(p.x-l2*0.3,p.y-l2*0.3);
    c.moveTo(p.x+l2*0.3,p.y+l2*0.3);c.lineTo(p.x+l2,p.y+l2);
    c.moveTo(p.x+l2,p.y-l2);c.lineTo(p.x+l2*0.3,p.y-l2*0.3);
    c.moveTo(p.x-l2*0.3,p.y+l2*0.3);c.lineTo(p.x-l2,p.y+l2);c.stroke(); }
```

## PART 24: LABELS OFF + MUSIC BY KILLS + MENU 6 (Paolo 7/3/26 night)
- LABELS OFF: the 'YOU' over the player and the numbers over enemies no
  longer render (code kept, commented at the draw sites). The duel
  screen's YOU/THEM portrait labels stay, that is a different read.
- MUSIC LAYERS BY KILLS locked and implemented: _sk now reads kills this
  encounter (G.rc.kills), never the no-hit streak; G.over silences the
  layers so area-clear goes calm. A miss no longer resets the music
  (killStreak still resets for chain purposes, music ignores it).
- MENU 6 built clickable (AL-AR), registered in PENDING_LETTERS:
  AL NEEDLE TRAIL (fading arc of the needle's recent path, past only,
  forecast law holds), AM BRACE UNDER FIRE (2+ guns up swaps your idle
  to the brace pose), AN LANDING DUST (the killcam body kicks dust at
  ground contact, computed off the real fall-clip length, renders in
  both ks and field space), AO MUZZLE HEAT (shots within 2.5s stack heat
  0..3, flash walks amber to white), AP CHIP ABSORB (smoothstep chips
  accelerate home, the circle blips gold eating each one), AQ WAGER
  STAMP (locking a bet slams a table marker: 'UNTOUCHED — LIVE'),
  AR ELITE GLINT (the elite glints red on the downbeat in the field so
  you can spot him before aiming).
- MUSIC SYSTEM RESEARCH filed as its own addendum
  (BOHEMIA_ADDENDUM_MUSIC_SYSTEM_RESEARCH_7_3_26.md): vertical layering,
  NecroDancer/Hi-Fi Rush findings, the diagnosis of the old mp3 failure
  (iOS gesture policy + audio-element latency + file:// loading), and
  the full MUSIC MENU architecture for the next build. Gating fork
  pending Paolo: the 120 BPM authoring law.


## PART 25: PROSE VERDICTS + BIG BUILD ROUND (Paolo 7/3/26 night)
NEW WORKFLOW LAW (LOCKED): Paolo's opinions IN CHAT are verdicts. Praise
= locked. "Kill it" = graveyard. A QUESTION about a feature means he
wants it improved, never killed; do not ask questions about his
questions, just improve the execution. The thumbs panel remains for new
batches, but prose overrides everything.

MENU 6 VERDICTS (by prose):
- AM BRACE UNDER FIRE: DELETED per Paolo (never seen in action). Source
  in graveyard below. Superseded anyway by AUTO-FACE.
- AO MUZZLE HEAT: LOCKED. With it the BRASS CONSISTENCY LAW (new,
  locked): one muzzle flash + one casing per trigger pull across ALL
  systems, forever. A double tap is two pulls = two casings, correct.
  Audited: current spend per shot is 1 muzzle + 3 smoke wisps + 1 recoil
  ring + 1 casing. No stacking drift allowed as gun systems grow.
- AQ WAGER STAMP: LOCKED, recolored RED (#c8382a frame, #e8593a text)
  per Paolo. Tan is dead.
- AR ELITE GLINT: LOCKED. Elites also carry +25% HP now [tunable], and
  better combat strategy is filed as a future elite trait [PENDING
  design when enemy AI deepens].
- AL NEEDLE TRAIL, AN LANDING DUST, AP CHIP ABSORB: no prose objection;
  remain live awaiting word.

BUILT THIS ROUND:
- DIAL FADE (locked, my call on speed: QUICK): the trigger pull fades
  the whole dial out in 0.35s under the death animation; the killshot
  world draws at full alpha. The instrument leaves, the consequence owns
  the stage.
- AUTO-FACE (locked, Paolo's spec): in the field your body faces the
  180-degree side holding the most living enemies, vector-sum of
  bearings, all 8 facings used.
- KILL LAYERS v2: Paolo heard nothing at streak; v1's layers were
  whisper-gain garnish. Rebuilt LOUD: 2+ kills adds driving offbeat hats
  AND a lead PLUCK melody (a brand-new square voice, unmissable); 4+
  kills adds an octave-up saw bass doubling and 16th-note shaker drive.
  Layers grow with kills only; only AREA CLEAR calms them.
- MENU 7 live in the panel (AS-AV): AS BLOOD TRAIL (wounded enemies
  drip red at their spot, readable from cover, current-state info so the
  forecast law holds), AT LIFETIME LEDGER (session book surviving
  encounters: fights, kills, accuracy, best release, streak, wagers,
  deaths, a card off TONIGHT'S LEDGER button), AU LIVING PORTRAIT (the
  fire-button face: red wash under 70% HP, the dying portrait takes over
  under 40%), AV FIGHT GRADE (the win receipt grades the fight D to
  BOHEMIAN off accuracy, streak, wager, razor timing, greed).
- MUSIC LIBRARY v1 (Paolo's directive): every loop we have is in a
  MUSIC LIBRARY section in settings. Per faction: PLAY auditions LIVE
  (swaps the running loop, the grid never stops), thumbs, and EDIT opens
  the actual instrument: 16-step toggle rows for KICK/BASS/HAT (accents
  marked every 4), ROOT pitch slider, waveform select. Edits are live
  next step. COPY MUSIC EXPORT ships verdicts + every edited pattern as
  JSON down the proven rail; Claude bakes winners into the next build.
  The imported-stem layer (real songs, the album) is specced in the
  music research addendum and waits on the 120 BPM authoring lock.

## CANON-IN-PROGRESS FILED (Paolo 7/3/26)
- COVER CROUCH vs COVER STAND: two cover heights are coming. VAULT
  button: pop over crouch-height cover, costs a turn, only exists on
  crouch cover. [Full spec PENDING the grid movement build.]
- MELEE / CQC DESIGN NOTES (Paolo asked how a sprinting axe man or a
  dog changes grid combat; my answers, filed for the movement build):
  1. A closing threat converts DISTANCE into a CLOCK: every beat he
     closes N tiles, so the dial economy inverts; waiting stops being
     free, and the felt-speed of your next shot matters more than its
     reward. 2. Cover inverts: against guns cover is safety, against a
     runner it is a CORNER; hard cover blocks your escape vectors, so
     the same tile is good or fatal depending on the threat type.
     3. Vault becomes the escape verb: over the cover resets the gap by
     its height cost (a turn). 4. Dogs are low, fast, and unvaultable to
     block: they go AROUND cover, forcing repositioning instead of
     turtling; robotic dogs do not rout with morale. 5. At contact, the
     PARRY minigame fires (Paolo wants one); a failed parry from an axe
     is near-death without armor, this is canon: we are not Superman.
  [All PENDING the grid combat build; parry minigame design PENDING
  Paolo's direction.]

## GRAVEYARD: AM BRACE UNDER FIRE (source preserved)
```js
    /* AM. BRACE UNDER FIRE: two or more guns up on you and your idle swaps
       to the BRACE pose. The body knows before the numbers do. */
    let pst2=pst;
    if(JUICE.AM&&SPR.cv.S.brace&&!(G._pHitAt&&performance.now()-G._pHitAt<600)){
      const guns=G.e.filter(e2=>!e2.dead&&firing(e2)).length;
      if(guns>=2||(G._demo&&G._demo.k==='AM'))pst2=SPR.cv.S.brace; }

```

## PART 26: MUSIC BECOMES A PILLAR + FIXES (Paolo 7/3/26 late night)
LESSON FILED, PERMANENT: MUSIC IS A PILLAR. It gets a TOP-LEVEL MODE in
the alpha: CHARACTER / ANIMATION / RIG / COMBAT / MUSIC. Tucking the
music library into combat settings was wrong and cost a round; pillar
systems never live inside another system's drawer. The combat-settings
music section is deleted.

MENU 7 VERDICTS: AS BLOOD TRAIL, AT LIFETIME LEDGER, AU LIVING
PORTRAIT, AV FIGHT GRADE all LOCKED CANON by thumbs.

FIXES FROM PAOLO'S NOTES:
- DIAL FADE v2: v1 applied the fade from the center line down, so the
  big bands never faded and Paolo saw nothing during cinematic kills.
  The fade now owns the ENTIRE dial from the first band; trigger pull
  fades everything in 0.35s, killshot world stays full alpha.
- LIVING PORTRAIT v2: v1 never repainted when HP changed mid-phase
  because the button painter only ran on state changes. Now: feltHit()
  repaints the face the instant you bleed, updPlayer() repaints on tier
  crossings, and the tiers hit harder (red wash 0.26 at 40-70%, the
  DYING face plus a blood-dark frame under 40%).

THE MUSIC STUDIO (built, the fifth mode):
- Native panel, not an iframe. Own AudioContext, own lookahead
  scheduler on the same 120 grid math as combat.
- Every loop in the game listed (all 10 factions), accent-colored.
  PLAY auditions live; a white playhead runs across any open editor.
- KILL LAYER PREVIEW: CALM / 2 KILLS / 4 KILLS buttons play the exact
  combat layer recipes so Paolo can audition intensity states.
- EDIT per loop: 16-step KICK/BASS/HAT grids (bar accents marked), ROOT
  pitch slider, waveform select. Every edit is audible NEXT STEP.
- THE LIVE LINK: the studio pushes the full music state into the combat
  iframe on every edit and on every switch to the COMBAT tab
  (bohemiaMusic postMessage; combat applies patterns by faction name
  and switches the playing faction). What plays in the studio IS what
  combat plays. One package.
- PERSISTENCE: edits + thumbs survive reload via localStorage.
- EXPORT MUSIC (to Claude): full JSON of every loop, edits, and
  verdicts straight into the alpha's SHARE FILE panel; Claude bakes
  winners into the next build's defaults.
- NEXT FLOOR (specced, waiting): imported real songs/stems for the
  album per BOHEMIA_ADDENDUM_MUSIC_SYSTEM_RESEARCH_7_3_26.md, gated on
  Paolo locking the 120 BPM authoring law.

## PART 27: CRUNCH KILLED + THE 2-MINUTE LAW (Paolo 7/3/26)
MENU 7 confirmed locked by the export sheet (AS, AT, AU, AV all up).

CRUNCH BUG, DIAGNOSED AND KILLED: two stacked causes. (1) The studio's
kick fired at 0.4 gain while combat's was 0.28; on downbeats the summed
voices exceeded 1.0 into a 0.9 master with NO limiter and the output
HARD-CLIPPED. That distortion is the "crunch." (2) Neither engine had
any dynamics control at all. Fix: studio kick matched to combat
(0.28, 140->45Hz), master dropped to 0.8, and a DynamicsCompressor
limiter (threshold -14, ratio 6, fast attack) now sits on the master of
BOTH engines. Nothing hard-clips again, anywhere, ever. Lesson: a
master bus without a limiter is a crunch waiting for a loud day.

THE 2-MINUTE LAW (LOCKED, Paolo's words): no loop in the game repeats
inside two minutes. A 2-second cell on repeat makes the game annoying.
Implementation, BOTH engines identically:
- The 16-step pattern is a CELL; the SONG is a 64-bar arrangement
  (~2:08 at 120) derived from it, deterministic per faction.
- Arrangement: A A B A C B D B (8 sections x 8 bars). A = the core
  cell. B = lift: seeded melody enters, hats densify, bass jumps the
  octave on back halves. C = strip: hats out, kick and bass breathe.
  D = full: melody up the octave, everything driving.
- Root movement per section (scale-degree shifts 0,0,2,0,3,2,0,1): the
  song MOVES instead of sitting on one chord.
- A drum fill closes every section's last bar (hat 8ths + kick roll).
- The section melody is a seeded 16-note phrase off the faction scale,
  deterministic per faction: the same song every time; the form does
  the variety. Kill layers stack on top of all of it unchanged.
- The studio transport shows BAR n/64 and the live section letter.
- The step editor still edits the CELL; the whole song follows.

ANSWERS FILED:
- How many songs can Claude make: no hard limit. A song is ~200 bytes
  of pattern data plus synthesis recipes; the alpha could carry
  hundreds. The real bottleneck is Paolo's curation, by design: Claude
  mass-produces, Paolo cuts what does not fit a faction (his stated
  plan; the thumbs exist for exactly this).
- Export button: verified working. The MUSIC export writes into the
  alpha's own SHARE FILE panel (same proven modal: share sheet, copy,
  DOWNLOAD saves a real .json to Files).
- The old character-customizer song Paolo liked: searched the whole
  project, it is NOT in any file here (only current-era audio exists).
  If Paolo still has the old build HTML, upload it and Claude lifts the
  song straight into the MUSIC studio as a library entry.
- Next palette expansion queued: more instrument recipes (pads, FM
  bells, acid bass with filter sweep, claps, toms, arps) so factions
  stop sharing one sonic identity. [Voices are production; which songs
  fit which faction stays Paolo's call via thumbs.]

## PART 28: CRUNCH HUNT ROUND 2, THE REAL KILLS (Paolo 7/3/26)
The limiter alone did not cure it. Two deeper causes found and killed:

1. NOISE BUFFER TRUNCATION CLICKS (provable): every hat, shaker, and
   kill-hat used a tiny noise buffer (512/384/256 samples, ~5-10ms) under
   a 30-45ms gain envelope. The buffer ENDED mid-envelope at audible
   amplitude, a hard step to zero = a click, on EVERY hat. Dense hat
   patterns turned clicks into crackle: the crunch. Fix in BOTH engines:
   buffers now outlive their envelopes (40-55ms at true sample rate) AND
   carry a squared decay baked into the samples, so even a truncation
   lands at zero. LAW: any noise buffer must be longer than its envelope
   and end at silence.
2. TWO ENGINES AT ONCE: opening COMBAT then switching to MUSIC left the
   combat loop playing in the hidden iframe while the studio played its
   own, two unsynced drum machines flamming and phasing into mush.
   ONE ENGINE LAW (locked): the studio and combat never sound together.
   Opening the MUSIC tab posts bohemiaMusicMute:true (combat loop stops
   and stays stopped); leaving it unmutes. Combat's startFactionLoop
   respects the mute flag everywhere it is called.

## PART 29: ONE TRUTH FOR FACTION MUSIC (Paolo 7/3/26)
BUG: combat-REDS and studio-REDS played completely different songs. Two
compounding causes:
1. factionShuffle defaults TRUE, so combat rolled a RANDOM faction's
   music every encounter regardless of what Paolo picked as the fight.
2. Worse: the studio's live link pushed ITS selected faction (default
   CUSTOM, index 0) into combat on every tab switch, stomping combat's
   pick. Combat then played CUSTOM while the studio played REDS.

ONE TRUTH LAW (locked): a faction's song is THE SAME SONG everywhere.
- The studio only steers combat's faction when Paolo actually pressed
  PLAY on a loop this session (userPicked flag); pattern EDITS always
  flow regardless.
- Combat's faction picker (and the shuffle roll) reports every pick UP
  to the studio, which mirrors it. Pick REDS in combat, the studio's
  cursor IS REDS. Pick REDS in the studio, combat IS REDS with the
  picker UI updated and the song restarted at bar 0 so both sides sit
  on the same form.
- Shuffle remains available as an explicit choice; it just can no
  longer lie about what is playing.

## PART 30: PAOLO WAS RIGHT, THE STUDIO WAS A DIFFERENT INSTRUMENT (7/3/26)
Paolo called bullshit on combat-REDS vs studio-REDS sounding different
and he was right twice over. Full honest post-mortem:

1. THE OCTAVE BUG: combat's note map is noteHz(semi)=110*2^(semi/12).
   The studio's was typed FROM MEMORY as a MIDI formula and mapped the
   same note ~3 octaves wrong. Every bass and melody note in the studio
   was in the wrong register.
2. THE MISSING FACTIONS: combat's table has ELEVEN factions. The studio
   was hand-copied from a TRUNCATED read and had ten, misaligned from
   index 3 onward, and missing REMNANTS and CARTEL entirely. Picking
   anything past REDS in one place played a different faction's song in
   the other.

FIXES, STRUCTURAL, NOT PATCHES:
- ONE SOURCE: _build23.py now EXTRACTS the FACTIONS table from the
  combat file at build time and injects it into the studio verbatim
  (__MFACTIONS__ placeholder). The studio can never have a different
  table again because it does not own one.
- noteHz fixed to combat's exact mapping.
- PERMANENT GATE: _music_parity.js joins the gate suite. It parses the
  SHIPPED alpha and the combat file, diffs every faction field
  (name/root/scale/wave/kick/bass/hat), the note-map formula, and every
  synthesis constant (gains, envelope times, filter cutoffs,
  frequencies) between the two playSteps. ANY drift fails the build.
  It caught all 57 mismatches on first run; it now reads PASS: combat
  and studio are ONE instrument.

LESSON (third time this session, now a law): NEVER hand-copy tables or
formulas between files. Extract from the source at build time, and put
a gate on anything that exists in two places.

## PART 31: THE AUDITION LAW (Paolo 7/3/26, LOCKED)
A song is judged in its FIRST 20-30 SECONDS. If it has not connected to
a vibe by then, it dies. The audition is about the pixel-sound identity
and instrument pick, not the full form. Consequences, built:
- PLAY ALWAYS STARTS FROM THE TOP: every PLAY press in the studio
  restarts the song at bar 0, including switching loops mid-playback.
  Paolo always hears second zero.
- THE FORM FRONT-LOADS IDENTITY: sections shortened from 8 bars to 4
  (8 seconds each), sixteen sections across the same 64 bars / ~2:08.
  New arrangement A B B A C B D B A B C A D D B A: core groove 0:00,
  the melody lift lands at 0:08, the strip contrast by 0:32. Everything
  that defines the song happens inside Paolo's judgment window.
- Applied identically in combat and the studio; the parity gate now
  also diffs SONG_ARR and SONG_ROOT so the form itself can never drift.

## PART 32: SYNTH RACK v1 (Paolo 7/3/26: "I haven't heard a single synth")
Paolo asked if the pixel-bleep palette was the maximum. It was the FLOOR:
every faction shared one oscillator bass with a wave knob and one
triangle pluck. SYNTH RACK v1 ships in BOTH engines (identical synthV,
parity gate green):
- ACID: sawtooth through a resonant lowpass (Q 12) with a filter
  envelope sweeping 220 -> 2400 -> 180 Hz per note. The 303 move.
- SUB: sine an octave down plus a soft filtered square on top. Weight.
- PWM: two squares detuned +/-9 cents beating through a lowpass. Width.
- BELL: 2-operator FM, modulator at 2.76x sweeping its depth down.
  Metal and glass.
- PAD: three saws detuned +/-11 cents, 0.35s attack, dark lowpass,
  held a full bar. Air.
- ARP: chord tones cycling in 8ths, 16ths in the D section, voiced
  through the acid recipe at low gain.
Every faction owns an inst:{b,l} pair IN THE ONE FACTION TABLE (studio
inherits at build, cannot drift): CUSTOM osc+pluck (the original),
REDS acid+pluck, BLUES sub+bell, ANARCHISTS acid+arp, COLORFUL
pwm+bell, CHURCH sub+pad, NETWORK pwm+arp, TRADES acid+pluck,
CARAVANS sub+pad, VOLUNTEERS pwm+bell, REMNANTS acid+pad, CARTEL
acid+arp. Assignments are PRODUCTION, not canon: Paolo auditions under
the 20-30s law and kills; the rack survives every kill, only the
assignment changes. More voices queued on his word (e-piano FM, choir
formant, tape-noise drums, delay/reverb sends).


## PART 33: FIRST FULL MUSIC VERDICT SHEET + VIBE LOOPS (Paolo 7/3/26)
The music export pipe worked end to end; this part executes it. The real
table has FOURTEEN factions (MOB and HOMELESS surfaced in the export).

APPROVED (kept as-is): TRADES, CARTEL, VOLUNTEERS, CARAVANS, NETWORK,
COLORFUL. Paolo's VOLUNTEERS edit (root 51 -> 70, way up high) BAKED
into the one faction table as the new default: the durable-save
workflow, applied to music for the first time.

KILLED + REWRITTEN (v2 attempts, using the six approvals as the
signal; old rows preserved below per the graveyard law):
- REDS v2: phrygian bite at 57, driving five-kick, 8th hats, acid+arp.
- BLUES v2: low and moody at 45, walking bass, sub+bell.
- CHURCH v2: sparse hymnal at 53, near-empty drums, sub+pad, all air.
- ANARCHISTS v2: broken off-grid techno at 59, holes in the hats,
  pwm+arp.
- HOMELESS v2: hollow at 41, one kick per bar, a distant bell. Empty
  IS the identity.
- MOB v2: sleaze blues at 48, swung-feel kicks, acid+bell.
- REMNANTS v2: cold march at 45, square four-kick, pwm+pad.

VIBE LOOPS SHIPPED (Paolo's directive: my own productions, NOT faction
bound, the VIBE is the title so he can pull from feel alone): DUST
CRAWL (slow desert, sub+pad), NEON BLEED (synthwave drive, pwm+arp),
GLASS CHAPEL (crystal bells at 62), MIDNIGHT ODDS (tense acid at the
table), SALT FLATS (open horizon pads), CHROME PRAYER (machine hymn,
pwm+bell). Own section in the library under the factions, same PLAY /
thumbs / EDIT / export / persistence. They do not push a faction into
combat; assignment onto factions is [PENDING Paolo per loop].

## GRAVEYARD: the seven killed loop rows (v1 values preserved)
- REDS v1: `{n:'REDS',inst:{b:'acid',l:'pluck'},      base:'#1a0c0a',line:'#3a1410',acc:'#c0392b',motif:'stripe', root:55,scale:[0,4,7,11],wave:'sawtooth',kick:[0,4,8,12],bass:[0,3,8,11],hat:[2,6,10,14]},`
- BLUES v1: `{n:'BLUES',inst:{b:'sub',l:'bell'},     base:'#0b1018',line:'#13233a',acc:'#2e6fae',motif:'grid',   root:49,scale:[0,2,5,7,9],wave:'sine',  kick:[0,8],bass:[0,4,8,12],hat:[4,12]},`
- ANARCHISTS v1: `{n:'ANARCHISTS',inst:{b:'acid',l:'arp'},base:'#120814',line:'#2a0e2e',acc:'#c026a0',motif:'shard',  root:58,scale:[0,1,4,6,10],wave:'square',kick:[0,3,6,7,10,13],bass:[0,2,5,9,11,14],hat:[1,3,5,7,9,11,13,15]},`
- CHURCH v1: `{n:'CHURCH',inst:{b:'sub',l:'pad'},    base:'#15110a',line:'#2a2010',acc:'#d8a23a',motif:'aisle',  root:48,scale:[0,4,5,7,11],wave:'sine',  kick:[0,8],bass:[0,7,8,12],hat:[6,14]},`
- HOMELESS v1: `{n:'HOMELESS',  base:'#0e0d0b',line:'#1c1a16',acc:'#b8642a',motif:'cracked',root:43,scale:[0,2,3,7,10],wave:'sine',  kick:[0,10],bass:[0,7,12],hat:[6]}`
- MOB v1: `{n:'MOB',       base:'#120f08',line:'#252010',acc:'#caa83a',motif:'check',  root:50,scale:[0,3,5,8,10],wave:'triangle',kick:[0,8],bass:[0,5,8,10,15],hat:[3,7,11,15]},`
- REMNANTS v1: `{n:'REMNANTS',inst:{b:'acid',l:'pad'},  base:'#10120b',line:'#222814',acc:'#9aa23a',motif:'stencil',root:47,scale:[0,2,3,7,8],wave:'sawtooth',kick:[0,4,8,12],bass:[0,3,7,8,12],hat:[2,6,10,14]},`
- VOLUNTEERS v1: `{n:'VOLUNTEERS',inst:{b:'pwm',l:'bell'},base:'#0c130d',line:'#16291a',acc:'#5aae6a',motif:'cross',  root:51,scale:[0,2,4,5,7,9],wave:'sine',kick:[0,8],bass:[0,4,7,12],hat:[6,14]},`

## PART 34: MAXIMUM DIVERSITY PASS + VERDICT VERSIONING (Paolo 7/3/26)
Paolo: the v2s still shared a sound, especially the first four seconds,
and killed loops still wore their old thumbs-down in the UI. Both true.
Root cause of the sameness: every loop opened with THE SAME kick recipe
and THE SAME hat recipe, and no lead voice existed in section A, so the
first 8 seconds of every song were an identical drum machine plus one
bass note.

BUILT:
1. DRUM KITS: three kicks (BOOM long 808 drop, KNOCK mid triangle
   thump, PUNCH tight click-plus-body) and four hats (TIGHT metallic,
   SIZZLE open, SHAKER bandpassed soft, CLICK 12kHz tick). Every
   faction and vibe loop owns a kit:{k,h} pair in the one table.
2. SIX NEW VOICES in the rack (eleven total): EPIANO (mellow 2-op FM),
   ORGAN (three-harmonic additive), WOBBLE (LFO-swept filter bass),
   KARP (plucked-string via ringing bandpass noise), BRASS (saw with
   opening filter attack), GLIDE (portamento mono saw). All identical
   text in both engines; parity gate green.
3. BAR-ZERO IDENTITY: the lead voice states a thin seeded motif inside
   section A (step 0 plus a conditional answer at step 10; pads swell
   from the first bar). The first four seconds now carry the faction's
   actual instrument color, not a shared metronome.
4. SPREAD: no two factions share both kit and voice pair. BLUES
   sub+epiano knock/click, CHURCH sub+organ boom, NETWORK glide+arp,
   TRADES acid+brass knock/shaker, CARAVANS sub+karp, VOLUNTEERS
   pwm+epiano at root 70, REMNANTS brass-bass+pad, CARTEL wobble+bell,
   MOB karp-bass+bell (upright-and-vibes sleaze), ANARCHISTS
   wobble+arp, plus vibe loops re-kitted (SALT FLATS sub+organ,
   CHROME PRAYER glide+bell, MIDNIGHT ODDS acid+epiano).
5. VERDICT VERSIONING: a thumbs verdict belongs to the REVISION it
   judged. Rewritten loops carry rev:2 in the table; the UI shows an
   amber NEW V2 badge and unlit thumbs until Paolo judges the new
   version. Old numeric verdicts migrate as rev 1. Export reports the
   rev and only counts a verdict that matches it.


## PART 35: MOTION DIMENSIONS + SECOND VERDICT SHEET (Paolo 7/3/26)
VERDICTS EXECUTED. Approved and standing: TRADES, CARTEL, VOLUNTEERS,
NETWORK, COLORFUL, BLUES v2, HOMELESS v2, REMNANTS v2, and vibes DUST
CRAWL + MIDNIGHT ODDS. Killed: REDS v2, CHURCH v2, ANARCHISTS v2,
MOB v2 (second kills), CARAVANS v1, and vibes NEON BLEED, GLASS
CHAPEL, SALT FLATS, CHROME PRAYER.

DIAGNOSIS Paolo is hearing correctly: new voices were not enough
because every loop still shared ONE MOTION: straight 16ths, the same
melody rhythm, the same note lengths. Second-kill loops got new
DIMENSIONS, not new coats of paint:
- SWING (per loop, 0 to 0.55): odd 16ths delayed, downbeats untouched,
  120 BPM law intact. MOB now leans hard; ANARCHISTS lurches.
- HALF-TIME FEEL: note lengths double, hats thin. Weight without
  changing the grid.
- MELODY CHARACTER per loop: seed8 (default), drive16 (relentless),
  longs (whole notes), call (plays a bar, leaves a bar of silence).
- FIVE NEW VOICES (16 total): GROWL (FM sweep bass), MUSICBOX (tiny
  bright FM), STRINGS (detuned vibrato triangles, slow bow), WHISTLE
  (vibrato sine two octaves up), STAB (quartal three-note chord hit).

THE REBUILDS, each from a different angle:
- REDS v3: HALF-TIME WAR DRUMS at 43. Growl bass, chord stabs
  answering in call phrases, sizzle hats. Menace, not speed.
- CHURCH v3: MUSIC BOX HYMN at 60 over bowed strings, whole-note
  phrases, fragile and high. The opposite of its dead ancestors.
- ANARCHISTS v3: SWUNG PUNK at 61, swing 0.35, growl bass, relentless
  16th arps. Lurching, not broken.
- MOB v3: LOUNGE NOIR, swing 0.5, a WHISTLE lead over growl bass,
  call-and-silence phrasing. The mobster whistling down the alley.
- CARAVANS v2: DESERT STRINGS over sub, long bowed phrases, soft
  swing 0.15, shaker and boom.
VIBE ROSTER: DUST CRAWL and MIDNIGHT ODDS stand. Four new productions
replace the dead: COPPER DUNES (half-time growl and strings, heavy
desert), LAST CALL (swing 0.55, whistle over plucked karp, closing
time), SIGNAL FIRE (glide bass under quartal stabs, drive 16ths),
BONE ORCHARD (music box over sub in the dark, near-empty).
Revs bumped (REDS/CHURCH/ANARCHISTS/MOB rev 3, CARAVANS rev 2); every
rebuild wears the NEW badge with clean thumbs.

## GRAVEYARD: second-round kills (values preserved)
- REDS: `{n:'REDS',rev:2,kit:{k:'boom',h:'sizzle'},inst:{b:'acid',l:'arp'},      base:'#1a0c0a',line:'#3a1410',acc:'#c0392b',motif:'stripe', root:57,scale:[0,1,5,7,10],wave:'sawtooth',kick:[0,4,8,10,12],bass:[0,3,6,10,12,14],hat:[0,2,4,6,8,10,12,14]},`
- CHURCH: `{n:'CHURCH',rev:2,kit:{k:'boom',h:'tight'},inst:{b:'sub',l:'organ'},    base:'#15110a',line:'#2a2010',acc:'#d8a23a',motif:'aisle',  root:53,scale:[0,2,5,7,11],wave:'sine',  kick:[0,10],bass:[0,8],hat:[14]},`
- ANARCHISTS: `{n:'ANARCHISTS',rev:2,kit:{k:'punchk',h:'clickh'},inst:{b:'wobble',l:'arp'},base:'#120814',line:'#2a0e2e',acc:'#c026a0',motif:'shard',  root:59,scale:[0,1,3,6,7],wave:'square',kick:[0,3,7,8,11,14],bass:[1,4,6,9,12,15],hat:[1,2,5,9,13]},`
- MOB: `{n:'MOB',rev:2,kit:{k:'knock',h:'sizzle'},inst:{b:'karp',l:'bell'},       base:'#120f08',line:'#252010',acc:'#caa83a',motif:'check',  root:48,scale:[0,3,4,7,10],wave:'triangle',kick:[0,8,11],bass:[0,4,6,10,13],hat:[3,6,11,14]},`
- CARAVANS: `{n:'CARAVANS',kit:{k:'boom',h:'shakerh'},inst:{b:'sub',l:'karp'},  base:'#14110b',line:'#2a2316',acc:'#caa05a',motif:'dust',   root:50,scale:[0,2,5,7,10],wave:'triangle',kick:[0,8],bass:[0,5,8,12],hat:[4,12]},`
- KILLED VIBES (NEON BLEED, GLASS CHAPEL, SALT FLATS, CHROME PRAYER) full roster:
```js
const MLOOPS=[
 {n:'DUST CRAWL',kit:{k:'boom',h:'shakerh'},acc:'#9a8468',root:44,scale:[0,3,7,10],wave:'triangle',kick:[0],bass:[0,11],hat:[6,14],inst:{b:'sub',l:'pad'}},
 {n:'NEON BLEED',kit:{k:'punchk',h:'tight'},acc:'#c86a9a',root:55,scale:[0,2,4,7,9,11],wave:'sawtooth',kick:[0,4,8,12],bass:[0,4,8,10,12,14],hat:[0,2,4,6,8,10,12,14],inst:{b:'pwm',l:'arp'}},
 {n:'GLASS CHAPEL',kit:{k:'boom',h:'clickh'},acc:'#9ab8c8',root:62,scale:[0,4,7,11],wave:'sine',kick:[0,8],bass:[0,12],hat:[10],inst:{b:'sub',l:'bell'}},
 {n:'MIDNIGHT ODDS',kit:{k:'knock',h:'tight'},acc:'#b8563a',root:47,scale:[0,1,4,7,8],wave:'sawtooth',kick:[0,7,8],bass:[0,3,7,10,13],hat:[2,6,10,14],inst:{b:'acid',l:'epiano'}},
 {n:'SALT FLATS',kit:{k:'boom',h:'sizzle'},acc:'#c8bfa0',root:50,scale:[0,2,7,9],wave:'sine',kick:[0,8],bass:[0,9],hat:[4,12],inst:{b:'sub',l:'organ'}},
 {n:'CHROME PRAYER',kit:{k:'punchk',h:'clickh'},acc:'#7a9a8a',root:52,scale:[0,3,5,8,10],wave:'square',kick:[0,5,8,13],bass:[0,5,8,10],hat:[1,5,9,13],inst:{b:'glide',l:'bell'}}];
```


## PART 36: THIRD VERDICT SHEET + NO HAT-RUN FILLS LAW (Paolo 7/3/26)
VERDICTS: REDS v3, ANARCHISTS v3, MOB v3 all APPROVED (the motion
dimensions landed). Standing approved now: TRADES, REDS, ANARCHISTS,
HOMELESS, MOB, CARTEL, REMNANTS, VOLUNTEERS, NETWORK, BLUES, COLORFUL
+ vibes DUST CRAWL, MIDNIGHT ODDS, COPPER DUNES. Killed: CHURCH v3
(third kill), CARAVANS v2 (second kill), LAST CALL, SIGNAL FIRE,
BONE ORCHARD.

MOB NOTE EXECUTED (approved with a fix, rev stays 3): the high-pitched
tune at the very top was the bar-zero motif playing MOB's WHISTLE lead
two octaves up as a cold open. Fixed two ways: MOB's A motif is now a
low KARP pluck (am field, per-loop motif override), and a general rule:
WHISTLE NEVER OPENS A SONG, it defaults to karp in the A motif.

NO HAT-RUN FILLS LAW (LOCKED, permanent): the rapid tick-hat riser
between sections is DEAD in both engines. Fill bars play the normal
hat pattern. The kick roll on fill bars survives for now [flag it and
it dies too].

ON DOWNLOADING SOUNDS: external samples cannot ship inside the
single-file offline build; everything is synthesized. The palette
grows instead (22 voices now), and Paolo's REAL songs arrive through
the imported-stem layer once he locks the 120 BPM authoring law
[PENDING, Paolo's call].

SIX NEW VOICES (22 total): CHOIR (formant bandpass pair, slow swell),
FLUTE (breathy triangle with late vibrato and a breath-noise attack),
BANJO (bright high-Q pluck), TIMPANI (pitched war drum, works as a
bass), CHIP (chiptune square with an octave flick), ACCORDION (wide
detuned squares, bellows envelope).

REBUILDS:
- CHURCH v4 (third angle): GOSPEL CHOIR at 55, formant choir in whole
  notes over sub bass, soft swing 0.2, shaker backbeat. Human voices
  instead of instruments; nothing like its three dead ancestors.
- CARAVANS v3: TRAIL BANJO at 50, major-pentatonic twang over sub,
  trotting kick, swing 0.25. Optimism on the road.
VIBES: three new productions replace the dead: IRON CHOIR (timpani
war-hymn under formant voices, half-time), RATTLESNAKE (chiptune lead
striking over acid bass, swung danger), HIGH DESERT (breathy flute
over sub, wide open), plus TIN SALOON (accordion over plucked karp,
swing 0.45, honky-tonk in the ruins). Roster: DUST CRAWL, MIDNIGHT
ODDS, COPPER DUNES, IRON CHOIR, RATTLESNAKE, HIGH DESERT, TIN SALOON.

## GRAVEYARD: third-round kills (values preserved)
- CHURCH: `{n:'CHURCH',swing:0,mel:'longs',rev:3,kit:{k:'boom',h:'tight'},inst:{b:'strings',l:'musicbox'},    base:'#15110a',line:'#2a2010',acc:'#d8a23a',motif:'aisle',  root:60,scale:[0,2,4,7,11],wave:'sine',  kick:[0,10],bass:[0,8],hat:[14]},`
- CARAVANS: `{n:'CARAVANS',swing:0.15,mel:'longs',rev:2,kit:{k:'boom',h:'shakerh'},inst:{b:'sub',l:'strings'},  base:'#14110b',line:'#2a2316',acc:'#caa05a',motif:'dust',   root:48,scale:[0,2,3,7,10],wave:'triangle',kick:[0,8],bass:[0,5,10],hat:[4,12]},`
- KILLED VIBES (LAST CALL, SIGNAL FIRE, BONE ORCHARD) in prior roster:
```js
const MLOOPS=[
 {n:'DUST CRAWL',acc:'#9a8468',root:44,scale:[0,3,7,10],wave:'triangle',kick:[0],bass:[0,11],hat:[6,14],inst:{b:'sub',l:'pad'},kit:{k:'boom',h:'shakerh'}},
 {n:'MIDNIGHT ODDS',acc:'#b8563a',root:47,scale:[0,1,4,7,8],wave:'sawtooth',kick:[0,7,8],bass:[0,3,7,10,13],hat:[2,6,10,14],inst:{b:'acid',l:'epiano'},kit:{k:'knock',h:'tight'}},
 {n:'COPPER DUNES',acc:'#b07840',root:41,scale:[0,2,3,7,8],wave:'sawtooth',kick:[0,6,8],bass:[0,8],hat:[4,12],inst:{b:'growl',l:'strings'},kit:{k:'boom',h:'shakerh'},feel:'half',mel:'longs'},
 {n:'LAST CALL',acc:'#c8a05a',root:49,scale:[0,3,5,7,10],wave:'triangle',kick:[0,8,11],bass:[0,4,7,11],hat:[2,6,10,14],inst:{b:'karp',l:'whistle'},kit:{k:'knock',h:'shakerh'},mel:'call',swing:0.55},
 {n:'SIGNAL FIRE',acc:'#d05a48',root:56,scale:[0,2,3,7,9],wave:'square',kick:[0,4,8,12],bass:[0,4,8,12,14],hat:[0,2,4,6,8,10,12,14],inst:{b:'glide',l:'stab'},kit:{k:'punchk',h:'clickh'},mel:'drive16'},
 {n:'BONE ORCHARD',acc:'#8a9078',root:52,scale:[0,1,5,8,10],wave:'sine',kick:[0],bass:[0,9],hat:[7],inst:{b:'sub',l:'musicbox'},kit:{k:'boom',h:'clickh'},mel:'longs'}];
```


## PART 37: INSTRUMENT MEGA-EXPANSION + THE SECOND-SONG PLAN (Paolo 7/3/26)
VERDICTS: CARAVANS v3 (banjo) APPROVED. Vibes IRON CHOIR and
RATTLESNAKE approved. CHURCH v4 killed (fourth kill). HIGH DESERT and
TIN SALOON killed. Standing: 13 of 14 factions approved, 5 vibes
(DUST CRAWL, MIDNIGHT ODDS, COPPER DUNES, IRON CHOIR, RATTLESNAKE).

INSTRUMENTS FIRST (Paolo's sequencing order, executed): SIXTEEN new
voices + FOUR new drums this round. The rack now holds 38 voices:
acid, sub, pwm, bell, pad, epiano, organ, wobble, karp, brass, glide,
growl, musicbox, strings, whistle, stab, choir, flute, banjo, timpani,
chip, accordion, HARMONICA (reedy detuned pair with late vibrato),
CELLO (low bowed saw, mournful), TRUMPET (bandpassed saw with a pitch
scoop), SITAR (double-resonator pluck with a sympathetic drone at the
fifth), KALIMBA (soft thumb-piano FM), THEREMIN (gliding vibrato
sine, eerie), HARP (clean bright pluck), CLAV (funky high-passed
bite), VOX (single-formant "ah" stabs), DRONE (two-bar detuned low
atmosphere floor, works as a bass), STEELPAN (double-modulator FM
metal), BASSOON (woody low square), GLASSARM (glass harmonica, slow
ethereal swell), TAIKO (huge war drum with skin slap, works as a
bass), EBOW (infinite-sustain string with an opening filter), PIZZ
(low pizzicato pluck, works as a bass). Drums: THUD kick (tiny dead
knock), CLAP (triple-burst hand clap), RIDE (long metallic wash),
WOOD (woodblock tick). Every voice identical in both engines, parity
gate green.

CHURCH v5 (fifth angle, new palette): GLASS HARMONICA over a DRONE
floor at 57, one thud per bar, a woodblock at the half. Cold candlelit
glass. Nothing like organ/pad, musicbox/strings, or gospel choir.

VIBES: PALE RIDER (taiko war drum under mournful cello, half-time
doom western) and GHOST ARCADE (clav funk bass under steelpan hits,
claps, swung; dead casino machines still playing) replace the kills.
Roster of seven presented.

THE SECOND-SONG PLAN (filed, production starts next round): Paolo's
law: MUSIC VOLUME SCALES WITH FACTION PRESENCE; minimum TWO songs per
faction. Faction presence from the canon graph (avg of act1/act3
power):
- TIER 1 (4 songs each): MOB (12.5), NETWORK (12), REMNANTS (12),
  CARTEL (10.5)
- TIER 2 (3 songs each): REDS (9.5), CARAVANS (9), CHURCH (7),
  BLUES (6.5)
- TIER 3 (2 songs each): TRADES, ANARCHISTS, CUSTOM, VOLUNTEERS,
  HOMELESS, COLORFUL
Target: 40 songs total. [Tiering derived from canon power ranks;
Paolo can re-tier any faction.] Architecture for multiple songs per
faction (which song plays when in combat) lands with the production
round: [PENDING, one fork: random per encounter vs district-bound].

## GRAVEYARD: fourth-round kills
- CHURCH v4: `{n:'CHURCH',swing:0.2,mel:'longs',rev:4,kit:{k:'boom',h:'shakerh'},inst:{b:'sub',l:'choir'},    base:'#15110a',line:'#2a2010',acc:'#d8a23a',motif:'aisle',  root:55,scale:[0,3,5,8,10],wave:'sine',  kick:[0,8],bass:[0,7,8],hat:[4,12]},`
- KILLED VIBES (HIGH DESERT, TIN SALOON) in prior roster:
```js
const MLOOPS=[
 {n:'DUST CRAWL',acc:'#9a8468',root:44,scale:[0,3,7,10],wave:'triangle',kick:[0],bass:[0,11],hat:[6,14],inst:{b:'sub',l:'pad'},kit:{k:'boom',h:'shakerh'}},
 {n:'MIDNIGHT ODDS',acc:'#b8563a',root:47,scale:[0,1,4,7,8],wave:'sawtooth',kick:[0,7,8],bass:[0,3,7,10,13],hat:[2,6,10,14],inst:{b:'acid',l:'epiano'},kit:{k:'knock',h:'tight'}},
 {n:'COPPER DUNES',acc:'#b07840',root:41,scale:[0,2,3,7,8],wave:'sawtooth',kick:[0,6,8],bass:[0,8],hat:[4,12],inst:{b:'growl',l:'strings'},kit:{k:'boom',h:'shakerh'},feel:'half',mel:'longs'},
 {n:'IRON CHOIR',acc:'#8a7a9a',root:45,scale:[0,2,3,7,8],wave:'sawtooth',kick:[0,3,8,11],bass:[0,8],hat:[4,12],inst:{b:'timpani',l:'choir'},kit:{k:'boom',h:'tight'},feel:'half',mel:'longs'},
 {n:'RATTLESNAKE',acc:'#c8a03a',root:58,scale:[0,1,4,6,10],wave:'square',kick:[0,4,7,8,12],bass:[0,3,6,10,13],hat:[2,6,10,14],inst:{b:'acid',l:'chip'},kit:{k:'punchk',h:'clickh'},mel:'drive16',swing:0.3},
 {n:'HIGH DESERT',acc:'#b8a888',root:54,scale:[0,2,4,7,9],wave:'sine',kick:[0,8],bass:[0,9],hat:[4,12],inst:{b:'sub',l:'flute'},kit:{k:'boom',h:'shakerh'},mel:'longs',swing:0.1},
 {n:'TIN SALOON',acc:'#c88a4a',root:51,scale:[0,3,5,7,10],wave:'triangle',kick:[0,8,11],bass:[0,4,7,11],hat:[2,6,10,14],inst:{b:'karp',l:'accordion'},kit:{k:'knock',h:'shakerh'},mel:'call',swing:0.45}];
```

## PART 38: KILL-LAYER STYLES + HOLLOW MASS + CHURCH v6 (Paolo 7/3/26)
FOURTH VERDICT SHEET: everything approved except the church slot.
Standing: 13 factions + 7 vibes all green. PALE RIDER and GHOST ARCADE
approved on first audition.

HOLLOW MASS: CHURCH v5 (drone + glass harmonica) was killed AS THE
CHURCH SONG but Paolo kept the music itself ("it was giving evil
church"). It lives in the vibe library verbatim under the new name
HOLLOW MASS. First graduated kill: the song survived its faction.

CHURCH v6 (sixth angle): a real TUBULAR BELL opens the song (the A
motif), monk CHANT carries the melody in whole notes over sub bass,
boom kick, woodblock at the half. Root 48, aeolian, no swing. Human
and solemn where v5 was cold and wrong.

PAOLO'S BIG CONCERN EXECUTED, KILL-LAYER STYLES: the four-kill
progression was ONE recipe shared by every faction (same offbeat hats,
same square pluck, same octave saw bass). Now every faction
intensifies ITS OWN way via f.klay in the one table:
- drive: the original ladder (hats, chip pluck, octave acid) - CUSTOM,
  NETWORK, VOLUNTEERS
- stabs: offbeat chord hits at 2 kills, double-time kick at 4 -
  TRADES, CARTEL, MOB
- melody: the faction's OWN lead voice blooms across every section at
  2, doubles up the octave at 4 - BLUES, COLORFUL, CHURCH, CARAVANS,
  HOMELESS
- drums: taiko war percussion at 2, claps and ride wash at 4 - REDS,
  REMNANTS
- bassrise: the bass doubles its own pattern at 2, 16th acid arps at
  4 - ANARCHISTS
Auditioned via the studio's KILL LAYERS preview buttons as always.

EIGHT MORE VOICES (46 total): BAGPIPE (drone + chanter), MARIMBA
(wooden FM), TAPE (warped wow-and-flutter keys), SAXO (growling reed
with scoop), TUBULAR (a real church bell, six-step ring), FIDDLE
(folk vibrato saw), CHANT (low monk formant), WURLI (tremolo e-piano).

THREE NEW SONGS from the new palette (plus HOLLOW MASS = four new
library entries): WOW AND FLUTTER (warped tape keys over pizzicato,
a memory half-erased), JUKE JOINT (growling sax over upright pizz,
swing 0.5, ride cymbal, the bar that survived), SCRAP BALLET
(marimba over pizzicato with woodblocks, junkyard grace).


## PART 39: THE TONE AXIS + CARTEL DE-TINKERED + CHURCH v7 (Paolo 7/3/26)
FIFTH VERDICT SHEET: HOLLOW MASS approved (the graduated kill worked).
CHURCH v6 killed (sixth kill). WOW AND FLUTTER, JUKE JOINT, SCRAP
BALLET killed. Everything else standing: 13 factions + 8 vibes green.

CARTEL TINKER BELL, DIAGNOSED AND KILLED (ordered fix, approval
stands, rev unchanged): CARTEL's lead voice was the FM BELL, and the
song form pushes the lead UP AN OCTAVE in D sections; at high
intensity the most evil faction in the land sparkled like Tinker
Bell. CARTEL's lead is now VOX (dark human "ah" hits), its bass is
WOBBLE, and its kill style is DRUMS (taiko war percussion, claps,
ride). Menace at every intensity.

THE TONE AXIS (filed as music production law, derived from the canon
faction graph; Paolo confirms or re-ranks): music tone tracks moral
weight. Most evil to most friendly, by canon notes: CARTEL (organized
human predation, the raiders of the land, darkest sound) > MOB
(extortion and tribute) > REMNANTS (the law that survived, cold
force) > REDS (ruthless capital) > ANARCHISTS (chaos, not cruelty) >
CHURCH / TRADES / CARAVANS (neutral-to-warm) > BLUES / HOMELESS >
VOLUNTEERS / COLORFUL (warmest).
THE NETWORK EXCEPTION (canon: secret_hostile_to_truth): the Network
is the MOST evil in truth and must sound the FRIENDLIEST-CLEANEST in
music. Polished, synthetic, reassuring, nothing overtly dark. The lie
IS the sound. Nothing sinister may leak into Network tracks; the
wrongness stays subliminal at most.

PAOLO'S CONTEXT PRINCIPLE (filed): a voice that got thumbed down is
not inherently bad; it failed IN THAT COMBINATION. Voices stay in the
rack forever and keep recombining. Executed this round: vox, gong,
sitar, duduk (all from killed songs' palette space) return in new
company.

FIVE NEW VOICES (51 total): GONG (inharmonic crash, eight-step ring),
SLAP (slap bass with the thumb click), DUDUK (breathy mournful reed),
CELESTA (glassy lullaby keys), POWERCHORD (detuned fifth stack, rock
weight). THREE NEW DRUMS: RIM (rimshot), TAMB (tambourine jingle),
CONGA (pitched hand drum, works as a kick).

CHURCH v7 (seventh angle): GOSPEL. Tremolo WURLI keys lead in
call-and-response over sub bass, CLAP backbeat on the half, soft
swing 0.3, warm major scale at 51. The congregation, not the
building.

THREE NEW SONGS: DEVILS HAND (a GONG opens, growl bass under dark vox
in half-time, rimshots; the table where you lose everything), NIGHT
MARKET (sitar over sub with a duduk opening, congas and tambourine,
trade routes after dark), POWER GRID (slap-bass funk under
powerchords; the lights coming back on).

## GRAVEYARD: fifth-round kills
- CHURCH_v6: `{n:'CHURCH',am:'tubular',klay:'melody',swing:0,mel:'longs',rev:6,kit:{k:'boom',h:'wood'},inst:{b:'sub',l:'chant'},    base:'#15110a',line:'#2a2010',acc:'#d8a23a',motif:'aisle',  root:48,scale:[0,2,3,7,10],wave:'sine',  kick:[0,8],bass:[0,8,12],hat:[4,12]},`
- CARTEL_pre_fix: `{n:'CARTEL',klay:'stabs',kit:{k:'boom',h:'clickh'},inst:{b:'wobble',l:'bell'},    base:'#140807',line:'#2e0c0a',acc:'#a01818',motif:'hazard', root:46,scale:[0,1,4,6,8,11],wave:'sawtooth',kick:[0,4,7,8,12],bass:[0,1,6,8,11,13],hat:[2,6,10,14]},`
- KILLED VIBES (WOW AND FLUTTER, JUKE JOINT, SCRAP BALLET) in prior roster:
```js
const MLOOPS=[
 {n:'DUST CRAWL',acc:'#9a8468',root:44,scale:[0,3,7,10],wave:'triangle',kick:[0],bass:[0,11],hat:[6,14],inst:{b:'sub',l:'pad'},kit:{k:'boom',h:'shakerh'}},
 {n:'MIDNIGHT ODDS',acc:'#b8563a',root:47,scale:[0,1,4,7,8],wave:'sawtooth',kick:[0,7,8],bass:[0,3,7,10,13],hat:[2,6,10,14],inst:{b:'acid',l:'epiano'},kit:{k:'knock',h:'tight'}},
 {n:'COPPER DUNES',acc:'#b07840',root:41,scale:[0,2,3,7,8],wave:'sawtooth',kick:[0,6,8],bass:[0,8],hat:[4,12],inst:{b:'growl',l:'strings'},kit:{k:'boom',h:'shakerh'},feel:'half',mel:'longs'},
 {n:'IRON CHOIR',acc:'#8a7a9a',root:45,scale:[0,2,3,7,8],wave:'sawtooth',kick:[0,3,8,11],bass:[0,8],hat:[4,12],inst:{b:'timpani',l:'choir'},kit:{k:'boom',h:'tight'},feel:'half',mel:'longs'},
 {n:'RATTLESNAKE',acc:'#c8a03a',root:58,scale:[0,1,4,6,10],wave:'square',kick:[0,4,7,8,12],bass:[0,3,6,10,13],hat:[2,6,10,14],inst:{b:'acid',l:'chip'},kit:{k:'punchk',h:'clickh'},mel:'drive16',swing:0.3},
 {n:'PALE RIDER',acc:'#7a7068',root:43,scale:[0,1,5,7,8],wave:'sawtooth',kick:[0,8],bass:[0,8,11],hat:[4,12],inst:{b:'taiko',l:'cello'},kit:{k:'boom',h:'ride'},feel:'half',mel:'longs'},
 {n:'GHOST ARCADE',acc:'#6aa8a0',root:56,scale:[0,3,5,7,10],wave:'square',kick:[0,4,8,12],bass:[0,4,7,10,14],hat:[2,6,10,14],inst:{b:'clav',l:'steelpan'},kit:{k:'punchk',h:'clap'},mel:'seed8',swing:0.3},
 {n:'HOLLOW MASS',acc:'#6a5a7a',root:57,scale:[0,2,4,7,11],wave:'sine',kick:[0],bass:[0],hat:[8],inst:{b:'drone',l:'glassarm'},kit:{k:'thud',h:'wood'},mel:'longs',swing:0,klay:'melody'},
 {n:'WOW AND FLUTTER',acc:'#a08a9a',root:50,scale:[0,3,5,7,10],wave:'sine',kick:[0,8],bass:[0,7,12],hat:[4,12],inst:{b:'pizz',l:'tape'},kit:{k:'thud',h:'clickh'},mel:'seed8',swing:0.2,klay:'melody'},
 {n:'JUKE JOINT',acc:'#c87a3a',root:46,scale:[0,3,5,6,7,10],wave:'triangle',kick:[0,8,11],bass:[0,4,7,10],hat:[2,6,10,14],inst:{b:'pizz',l:'saxo'},kit:{k:'knock',h:'ride'},mel:'call',swing:0.5,klay:'stabs'},
 {n:'SCRAP BALLET',acc:'#8aa878',root:55,scale:[0,2,4,7,9],wave:'triangle',kick:[0,8],bass:[0,5,8,12],hat:[2,10],inst:{b:'pizz',l:'marimba'},kit:{k:'wood',h:'clickh'},mel:'seed8',swing:0.25,klay:'drums'}];
```


## PART 40: VOICES ROUND 6 + CHURCH v8 REVIVAL (Paolo 7/3/26)
SIXTH VERDICT SHEET: DEVILS HAND approved. NIGHT MARKET and POWER
GRID killed. CHURCH v7 killed (seventh kill). Standing: 13 factions +
9 vibes green (DUST CRAWL, MIDNIGHT ODDS, COPPER DUNES, IRON CHOIR,
RATTLESNAKE, PALE RIDER, GHOST ARCADE, HOLLOW MASS, DEVILS HAND).

SIX NEW VOICES (57 total): BOTTLE (blown-glass hollow tone with a
breath chiff), RINGMOD (golden-ratio ring modulation, inharmonic
metal), HURDY (hurdy-gurdy: buzzing drone under a vibrato melody
string), LAPSTEEL (sliding country steel, long bends), DIDGER
(didgeridoo drone with a wobbling formant, works as a bass), HARPSI
(harpsichord with the octave course, broken-baroque bite).

CHURCH v8 (eighth angle): REVIVAL TENT. Seven reverent angles died;
reverence itself was the suspect. v8 is FERVOR: four-on-the-floor
stomp, tambourine backbeat, walking PIZZ bass, tent FIDDLE in
call-and-response, swing 0.35, warm major at 50, kill layers bring
war drums. The tent shaking, not the pew sitting.

THREE NEW SONGS: CROOKED SPIRE (broken-baroque harpsichord over a
drone, the cathedral that leans), DEAD MANS SLIDE (lapsteel bends
over sub in half-time, the long walk out of town), RED ROCK
(didgeridoo bass under vox calls, congas driving, the desert older
than the crash).

## GRAVEYARD: sixth-round kills
- CHURCH_v7: `{n:'CHURCH',am:'wurli',klay:'melody',swing:0.3,mel:'call',rev:7,kit:{k:'knock',h:'clap'},inst:{b:'sub',l:'wurli'},    base:'#15110a',line:'#2a2010',acc:'#d8a23a',motif:'aisle',  root:51,scale:[0,2,4,5,7,9],wave:'sine',  kick:[0,8],bass:[0,4,8,12],hat:[4,12]},`
- KILLED VIBES (NIGHT MARKET, POWER GRID) in prior roster:
```js
const MLOOPS=[
 {n:'DUST CRAWL',acc:'#9a8468',root:44,scale:[0,3,7,10],wave:'triangle',kick:[0],bass:[0,11],hat:[6,14],inst:{b:'sub',l:'pad'},kit:{k:'boom',h:'shakerh'}},
 {n:'MIDNIGHT ODDS',acc:'#b8563a',root:47,scale:[0,1,4,7,8],wave:'sawtooth',kick:[0,7,8],bass:[0,3,7,10,13],hat:[2,6,10,14],inst:{b:'acid',l:'epiano'},kit:{k:'knock',h:'tight'}},
 {n:'COPPER DUNES',acc:'#b07840',root:41,scale:[0,2,3,7,8],wave:'sawtooth',kick:[0,6,8],bass:[0,8],hat:[4,12],inst:{b:'growl',l:'strings'},kit:{k:'boom',h:'shakerh'},feel:'half',mel:'longs'},
 {n:'IRON CHOIR',acc:'#8a7a9a',root:45,scale:[0,2,3,7,8],wave:'sawtooth',kick:[0,3,8,11],bass:[0,8],hat:[4,12],inst:{b:'timpani',l:'choir'},kit:{k:'boom',h:'tight'},feel:'half',mel:'longs'},
 {n:'RATTLESNAKE',acc:'#c8a03a',root:58,scale:[0,1,4,6,10],wave:'square',kick:[0,4,7,8,12],bass:[0,3,6,10,13],hat:[2,6,10,14],inst:{b:'acid',l:'chip'},kit:{k:'punchk',h:'clickh'},mel:'drive16',swing:0.3},
 {n:'PALE RIDER',acc:'#7a7068',root:43,scale:[0,1,5,7,8],wave:'sawtooth',kick:[0,8],bass:[0,8,11],hat:[4,12],inst:{b:'taiko',l:'cello'},kit:{k:'boom',h:'ride'},feel:'half',mel:'longs'},
 {n:'GHOST ARCADE',acc:'#6aa8a0',root:56,scale:[0,3,5,7,10],wave:'square',kick:[0,4,8,12],bass:[0,4,7,10,14],hat:[2,6,10,14],inst:{b:'clav',l:'steelpan'},kit:{k:'punchk',h:'clap'},mel:'seed8',swing:0.3},
 {n:'HOLLOW MASS',acc:'#6a5a7a',root:57,scale:[0,2,4,7,11],wave:'sine',kick:[0],bass:[0],hat:[8],inst:{b:'drone',l:'glassarm'},kit:{k:'thud',h:'wood'},mel:'longs',swing:0,klay:'melody'},
 {n:'DEVILS HAND',acc:'#8a3a30',root:42,scale:[0,1,4,6,8,11],wave:'sawtooth',kick:[0,7,8],bass:[0,6,8,13],hat:[4,12],inst:{b:'growl',l:'vox'},am:'gong',kit:{k:'boom',h:'rim'},feel:'half',mel:'call',klay:'drums'},
 {n:'NIGHT MARKET',acc:'#b88a4a',root:49,scale:[0,1,4,5,7,8],wave:'triangle',kick:[0,6,8,14],bass:[0,4,7,11],hat:[2,6,10,14],inst:{b:'sub',l:'sitar'},am:'duduk',kit:{k:'conga',h:'tamb'},mel:'seed8',swing:0.2,klay:'melody'},
 {n:'POWER GRID',acc:'#c8b83a',root:52,scale:[0,3,5,7,10],wave:'square',kick:[0,4,8,12],bass:[0,3,8,10,12],hat:[2,6,10,14],inst:{b:'slap',l:'powerchord'},kit:{k:'punchk',h:'tight'},mel:'seed8',klay:'stabs'}];
```


## PART 41: VOICES ROUND 7 + CHURCH v9 THE BROADCAST SERMON (Paolo 7/3/26)
SEVENTH VERDICT SHEET: DEAD MANS SLIDE approved. CROOKED SPIRE and
RED ROCK killed. CHURCH v8 killed (eighth kill). Standing: 13
factions + 10 vibes green.

TEN NEW VOICES (67 total): OUD (warm desert lute), OCARINA (round
clay whistle with a breath chiff), SHAMISEN (snapping twang),
MELODICA (thin reedy breath keys), ONDES (ondes martenot: a pure
singing voice that glides into every note, sermon-like), TOYPIANO
(slightly off-pitch tiny hammers), BASS808 (long boomy pitched 808
with glide, works as a bass), SAWLEAD (five-saw supersaw, trance
bright), FLUGEL (round soft brass), ZITHER (double-course bright
strings).

CHURCH v9 (ninth angle): THE BROADCAST SERMON. Eight angles died:
five reverent, one gospel, one revival, one evil (graduated). Canon
says the Church peaks in Act 1 as the best crisis organization:
apocalypse preachers. v9 is the RADIO: an ONDES voice preaching in
call-and-silence phrasing (speaks a bar, lets a bar hang) over a soft
808 floor, one thud per half, a woodblock. Eerie and hopeful at once,
the voice on the dial when everything else is static.

THREE NEW SONGS: PAWN SHOP GOLD (oud over pizzicato with tambourine,
dusty treasure under glass), STRATOSPHERE (supersaw lead over 808
drive, the tower still lit), LULLABY FOR NOBODY (off-pitch toy piano
over a drone, a nursery with no children).

## GRAVEYARD: seventh-round kills
- CHURCH_v8: `{n:'CHURCH',am:'fiddle',klay:'drums',swing:0.35,mel:'call',rev:8,kit:{k:'boom',h:'tamb'},inst:{b:'pizz',l:'fiddle'},    base:'#15110a',line:'#2a2010',acc:'#d8a23a',motif:'aisle',  root:50,scale:[0,2,4,5,7,9],wave:'triangle',  kick:[0,4,8,12],bass:[0,3,4,7,8,11,12,14],hat:[2,6,10,14]},`
- KILLED VIBES (CROOKED SPIRE, RED ROCK) in prior roster:
```js
const MLOOPS=[
 {n:'DUST CRAWL',acc:'#9a8468',root:44,scale:[0,3,7,10],wave:'triangle',kick:[0],bass:[0,11],hat:[6,14],inst:{b:'sub',l:'pad'},kit:{k:'boom',h:'shakerh'}},
 {n:'MIDNIGHT ODDS',acc:'#b8563a',root:47,scale:[0,1,4,7,8],wave:'sawtooth',kick:[0,7,8],bass:[0,3,7,10,13],hat:[2,6,10,14],inst:{b:'acid',l:'epiano'},kit:{k:'knock',h:'tight'}},
 {n:'COPPER DUNES',acc:'#b07840',root:41,scale:[0,2,3,7,8],wave:'sawtooth',kick:[0,6,8],bass:[0,8],hat:[4,12],inst:{b:'growl',l:'strings'},kit:{k:'boom',h:'shakerh'},feel:'half',mel:'longs'},
 {n:'IRON CHOIR',acc:'#8a7a9a',root:45,scale:[0,2,3,7,8],wave:'sawtooth',kick:[0,3,8,11],bass:[0,8],hat:[4,12],inst:{b:'timpani',l:'choir'},kit:{k:'boom',h:'tight'},feel:'half',mel:'longs'},
 {n:'RATTLESNAKE',acc:'#c8a03a',root:58,scale:[0,1,4,6,10],wave:'square',kick:[0,4,7,8,12],bass:[0,3,6,10,13],hat:[2,6,10,14],inst:{b:'acid',l:'chip'},kit:{k:'punchk',h:'clickh'},mel:'drive16',swing:0.3},
 {n:'PALE RIDER',acc:'#7a7068',root:43,scale:[0,1,5,7,8],wave:'sawtooth',kick:[0,8],bass:[0,8,11],hat:[4,12],inst:{b:'taiko',l:'cello'},kit:{k:'boom',h:'ride'},feel:'half',mel:'longs'},
 {n:'GHOST ARCADE',acc:'#6aa8a0',root:56,scale:[0,3,5,7,10],wave:'square',kick:[0,4,8,12],bass:[0,4,7,10,14],hat:[2,6,10,14],inst:{b:'clav',l:'steelpan'},kit:{k:'punchk',h:'clap'},mel:'seed8',swing:0.3},
 {n:'HOLLOW MASS',acc:'#6a5a7a',root:57,scale:[0,2,4,7,11],wave:'sine',kick:[0],bass:[0],hat:[8],inst:{b:'drone',l:'glassarm'},kit:{k:'thud',h:'wood'},mel:'longs',swing:0,klay:'melody'},
 {n:'DEVILS HAND',acc:'#8a3a30',root:42,scale:[0,1,4,6,8,11],wave:'sawtooth',kick:[0,7,8],bass:[0,6,8,13],hat:[4,12],inst:{b:'growl',l:'vox'},am:'gong',kit:{k:'boom',h:'rim'},feel:'half',mel:'call',klay:'drums'},
 {n:'CROOKED SPIRE',acc:'#7a6a8a',root:53,scale:[0,2,3,6,7,10],wave:'square',kick:[0,8],bass:[0,7,12],hat:[4,12],inst:{b:'drone',l:'harpsi'},kit:{k:'thud',h:'wood'},mel:'seed8',klay:'melody'},
 {n:'DEAD MANS SLIDE',acc:'#a89078',root:45,scale:[0,3,5,7,10],wave:'triangle',kick:[0,8],bass:[0,8,10],hat:[4,12],inst:{b:'sub',l:'lapsteel'},kit:{k:'knock',h:'shakerh'},feel:'half',mel:'longs',swing:0.2,klay:'melody'},
 {n:'RED ROCK',acc:'#b85a38',root:44,scale:[0,2,5,7,10],wave:'sawtooth',kick:[0,3,6,8,11,14],bass:[0,8],hat:[2,6,10,14],inst:{b:'didger',l:'vox'},kit:{k:'conga',h:'shakerh'},mel:'call',klay:'drums'}];
```


## PART 42: HYMN CHORDS + PIPE ORGAN + TECH-DEATH VOICES (Paolo 7/3/26)
EIGHTH VERDICT SHEET: LULLABY FOR NOBODY approved. PAWN SHOP GOLD and
STRATOSPHERE killed. CHURCH v9 killed (ninth kill).

PAOLO'S JAB, TAKEN: "everyone knows what church music sounds like."
He is right and the honest engineering answer to why nine versions
died: the engine COULD NOT PLAY CHURCH MUSIC. Two missing pieces:
1. The 'organ' voice was three thin sines (a weak Hammond), not a
   PIPE ORGAN. New voice PIPEORGAN: a real drawbar stack (sub octave +
   fundamental + three harmonics, chorus-detuned pairs), sustained.
2. Every melody in the game was a SINGLE-NOTE LINE. Church music is
   BLOCK CHORDS, four-part hymn texture. New melody character 'hymn':
   the lead plays full triads (root-third-fifth off the scale) in
   whole notes. A new texture the engine simply did not have.
CHURCH v10: pipe organ playing hymn chords over a soft sub, one thud,
a woodblock, warm major at 50, no swing. What everyone knows.

WORLD-TONE DIRECTIVE FILED (Paolo): the apocalypse was ECONOMIC,
CAUSED BY TECHNOLOGY. The music library leans into dead-tech grief
and machine ghosts where it fits. Executed immediately in the new
voices and songs.

EIGHT NEW VOICES (75 total): PIPEORGAN, DIALUP (modem chirp scream),
STATIC (pitched radio-noise swell), SERVO (robotic whine gliss),
COIN (slot-machine chime, double blip), VHS (deep warble pair over
tape hiss), MOTOR (13Hz-pulsed engine idle, works as a bass), GLITCH
(triple stuttered square bursts).

THREE NEW SONGS (tech-death themed): DIAL TONE REQUIEM (a static
swell opens, modem chirps preach over a drone; the last connection
that never reconnects), ONE ARMED BANDIT (slot-coin chimes over
pizzicato swing with rimshots; the machines ate the last dollars),
SERVER FARM (motor-idle bass under glitch stutters, driving 16ths;
the Amalgamation's home has a heartbeat).

## GRAVEYARD: eighth-round kills
- CHURCH_v9: `{n:'CHURCH',am:'ondes',klay:'melody',swing:0,mel:'call',rev:9,kit:{k:'thud',h:'wood'},inst:{b:'bass808',l:'ondes'},    base:'#15110a',line:'#2a2010',acc:'#d8a23a',motif:'aisle',  root:52,scale:[0,2,4,7,9],wave:'sine',  kick:[0,8],bass:[0,8],hat:[12]},`
- KILLED VIBES (PAWN SHOP GOLD, STRATOSPHERE) in prior roster:
```js
const MLOOPS=[
 {n:'DUST CRAWL',acc:'#9a8468',root:44,scale:[0,3,7,10],wave:'triangle',kick:[0],bass:[0,11],hat:[6,14],inst:{b:'sub',l:'pad'},kit:{k:'boom',h:'shakerh'}},
 {n:'MIDNIGHT ODDS',acc:'#b8563a',root:47,scale:[0,1,4,7,8],wave:'sawtooth',kick:[0,7,8],bass:[0,3,7,10,13],hat:[2,6,10,14],inst:{b:'acid',l:'epiano'},kit:{k:'knock',h:'tight'}},
 {n:'COPPER DUNES',acc:'#b07840',root:41,scale:[0,2,3,7,8],wave:'sawtooth',kick:[0,6,8],bass:[0,8],hat:[4,12],inst:{b:'growl',l:'strings'},kit:{k:'boom',h:'shakerh'},feel:'half',mel:'longs'},
 {n:'IRON CHOIR',acc:'#8a7a9a',root:45,scale:[0,2,3,7,8],wave:'sawtooth',kick:[0,3,8,11],bass:[0,8],hat:[4,12],inst:{b:'timpani',l:'choir'},kit:{k:'boom',h:'tight'},feel:'half',mel:'longs'},
 {n:'RATTLESNAKE',acc:'#c8a03a',root:58,scale:[0,1,4,6,10],wave:'square',kick:[0,4,7,8,12],bass:[0,3,6,10,13],hat:[2,6,10,14],inst:{b:'acid',l:'chip'},kit:{k:'punchk',h:'clickh'},mel:'drive16',swing:0.3},
 {n:'PALE RIDER',acc:'#7a7068',root:43,scale:[0,1,5,7,8],wave:'sawtooth',kick:[0,8],bass:[0,8,11],hat:[4,12],inst:{b:'taiko',l:'cello'},kit:{k:'boom',h:'ride'},feel:'half',mel:'longs'},
 {n:'GHOST ARCADE',acc:'#6aa8a0',root:56,scale:[0,3,5,7,10],wave:'square',kick:[0,4,8,12],bass:[0,4,7,10,14],hat:[2,6,10,14],inst:{b:'clav',l:'steelpan'},kit:{k:'punchk',h:'clap'},mel:'seed8',swing:0.3},
 {n:'HOLLOW MASS',acc:'#6a5a7a',root:57,scale:[0,2,4,7,11],wave:'sine',kick:[0],bass:[0],hat:[8],inst:{b:'drone',l:'glassarm'},kit:{k:'thud',h:'wood'},mel:'longs',swing:0,klay:'melody'},
 {n:'DEVILS HAND',acc:'#8a3a30',root:42,scale:[0,1,4,6,8,11],wave:'sawtooth',kick:[0,7,8],bass:[0,6,8,13],hat:[4,12],inst:{b:'growl',l:'vox'},am:'gong',kit:{k:'boom',h:'rim'},feel:'half',mel:'call',klay:'drums'},
 {n:'DEAD MANS SLIDE',acc:'#a89078',root:45,scale:[0,3,5,7,10],wave:'triangle',kick:[0,8],bass:[0,8,10],hat:[4,12],inst:{b:'sub',l:'lapsteel'},kit:{k:'knock',h:'shakerh'},feel:'half',mel:'longs',swing:0.2,klay:'melody'},
 {n:'PAWN SHOP GOLD',acc:'#c8a860',root:48,scale:[0,2,3,7,8],wave:'triangle',kick:[0,8,11],bass:[0,4,7,10],hat:[2,6,10,14],inst:{b:'pizz',l:'oud'},kit:{k:'knock',h:'tamb'},mel:'seed8',swing:0.3,klay:'melody'},
 {n:'STRATOSPHERE',acc:'#5a8ac8',root:54,scale:[0,2,4,7,9,11],wave:'sawtooth',kick:[0,4,8,12],bass:[0,4,6,8,12,14],hat:[2,6,10,14],inst:{b:'bass808',l:'sawlead'},kit:{k:'punchk',h:'tight'},mel:'drive16',klay:'drive'},
 {n:'LULLABY FOR NOBODY',acc:'#9a90a8',root:56,scale:[0,2,4,7,11],wave:'sine',kick:[0],bass:[0,12],hat:[8],inst:{b:'drone',l:'toypiano'},kit:{k:'thud',h:'wood'},mel:'longs',klay:'melody'}];
```


## PART 43: CHURCH CLOSING IN + TECH-DEATH VOICES ROUND 2 (Paolo 7/4/26)
NINTH VERDICT SHEET: SERVER FARM approved. ONE ARMED BANDIT and DIAL
TONE REQUIEM killed. CHURCH v10 killed BUT Paolo: "getting closer,
keep going." The pipe-organ-hymn direction is the right road.

CHURCH v11 (holding the road, adding what was missing): the organ
hymn chords STAY; the CONGREGATION arrives. Low CHOIR voices hum as
the bass under the pipe organ's block chords, a boom on the downbeats,
woodblock at the quarters, root dropped to 48 for gravitas. Organ
plus people, the full room.

EIGHT NEW VOICES (83 total, tech-death world per Paolo's directive):
PRINTER (dot-matrix burst run), GEIGER (five random hot ticks),
NEON (fluorescent buzz with an 11Hz flicker), PAYPHONE (dual-tone
telephone keys), ARCADE (rising power-up square), FURNACE (sub rumble
under roaring air, works as a bass), HAMMOND (true tonewheel trio
with the percussion click), SIREN (distant rise-fall wail).

THREE NEW SONGS: FLUORESCENT DAWN (neon buzz bass under tremolo
wurli, the empty office at sunrise), PAYPHONE PROPHET (a chant opens,
dual-tones preach in call-and-silence over sub; the man who calls
nobody), GEIGER GARDEN (geiger ticks open, kalimba blooms over sub
with shakers; life in the hot zone).

## GRAVEYARD: ninth-round kills
- CHURCH_v10: `{n:'CHURCH',am:'pipeorgan',klay:'melody',swing:0,mel:'hymn',rev:10,kit:{k:'thud',h:'wood'},inst:{b:'sub',l:'pipeorgan'},    base:'#15110a',line:'#2a2010',acc:'#d8a23a',motif:'aisle',  root:50,scale:[0,2,4,5,7,9],wave:'sine',  kick:[0],bass:[0,8],hat:[12]},`
- KILLED VIBES (ONE ARMED BANDIT, DIAL TONE REQUIEM) in prior roster:
```js
const MLOOPS=[
 {n:'DUST CRAWL',acc:'#9a8468',root:44,scale:[0,3,7,10],wave:'triangle',kick:[0],bass:[0,11],hat:[6,14],inst:{b:'sub',l:'pad'},kit:{k:'boom',h:'shakerh'}},
 {n:'MIDNIGHT ODDS',acc:'#b8563a',root:47,scale:[0,1,4,7,8],wave:'sawtooth',kick:[0,7,8],bass:[0,3,7,10,13],hat:[2,6,10,14],inst:{b:'acid',l:'epiano'},kit:{k:'knock',h:'tight'}},
 {n:'COPPER DUNES',acc:'#b07840',root:41,scale:[0,2,3,7,8],wave:'sawtooth',kick:[0,6,8],bass:[0,8],hat:[4,12],inst:{b:'growl',l:'strings'},kit:{k:'boom',h:'shakerh'},feel:'half',mel:'longs'},
 {n:'IRON CHOIR',acc:'#8a7a9a',root:45,scale:[0,2,3,7,8],wave:'sawtooth',kick:[0,3,8,11],bass:[0,8],hat:[4,12],inst:{b:'timpani',l:'choir'},kit:{k:'boom',h:'tight'},feel:'half',mel:'longs'},
 {n:'RATTLESNAKE',acc:'#c8a03a',root:58,scale:[0,1,4,6,10],wave:'square',kick:[0,4,7,8,12],bass:[0,3,6,10,13],hat:[2,6,10,14],inst:{b:'acid',l:'chip'},kit:{k:'punchk',h:'clickh'},mel:'drive16',swing:0.3},
 {n:'PALE RIDER',acc:'#7a7068',root:43,scale:[0,1,5,7,8],wave:'sawtooth',kick:[0,8],bass:[0,8,11],hat:[4,12],inst:{b:'taiko',l:'cello'},kit:{k:'boom',h:'ride'},feel:'half',mel:'longs'},
 {n:'GHOST ARCADE',acc:'#6aa8a0',root:56,scale:[0,3,5,7,10],wave:'square',kick:[0,4,8,12],bass:[0,4,7,10,14],hat:[2,6,10,14],inst:{b:'clav',l:'steelpan'},kit:{k:'punchk',h:'clap'},mel:'seed8',swing:0.3},
 {n:'HOLLOW MASS',acc:'#6a5a7a',root:57,scale:[0,2,4,7,11],wave:'sine',kick:[0],bass:[0],hat:[8],inst:{b:'drone',l:'glassarm'},kit:{k:'thud',h:'wood'},mel:'longs',swing:0,klay:'melody'},
 {n:'DEVILS HAND',acc:'#8a3a30',root:42,scale:[0,1,4,6,8,11],wave:'sawtooth',kick:[0,7,8],bass:[0,6,8,13],hat:[4,12],inst:{b:'growl',l:'vox'},am:'gong',kit:{k:'boom',h:'rim'},feel:'half',mel:'call',klay:'drums'},
 {n:'DEAD MANS SLIDE',acc:'#a89078',root:45,scale:[0,3,5,7,10],wave:'triangle',kick:[0,8],bass:[0,8,10],hat:[4,12],inst:{b:'sub',l:'lapsteel'},kit:{k:'knock',h:'shakerh'},feel:'half',mel:'longs',swing:0.2,klay:'melody'},
 {n:'LULLABY FOR NOBODY',acc:'#9a90a8',root:56,scale:[0,2,4,7,11],wave:'sine',kick:[0],bass:[0,12],hat:[8],inst:{b:'drone',l:'toypiano'},kit:{k:'thud',h:'wood'},mel:'longs',klay:'melody'},
 {n:'DIAL TONE REQUIEM',acc:'#7a8a98',root:50,scale:[0,2,3,7,10],wave:'sine',kick:[0],bass:[0,8],hat:[12],inst:{b:'drone',l:'dialup'},am:'static',kit:{k:'thud',h:'wood'},mel:'call',klay:'melody'},
 {n:'ONE ARMED BANDIT',acc:'#d0a83a',root:53,scale:[0,3,5,7,10],wave:'triangle',kick:[0,8,11],bass:[0,4,7,10],hat:[2,6,10,14],inst:{b:'pizz',l:'coin'},kit:{k:'knock',h:'rim'},mel:'seed8',swing:0.4,klay:'stabs'},
 {n:'SERVER FARM',acc:'#4a9a8a',root:47,scale:[0,1,3,7,8],wave:'square',kick:[0,4,8,12],bass:[0,4,8,10,12],hat:[2,6,10,14],inst:{b:'motor',l:'glitch'},kit:{k:'punchk',h:'clickh'},mel:'drive16',klay:'drive'}];
```


## PART 44: CHURCH v12 BACK ON THE CLOSER ROAD (Paolo 7/4/26)
TENTH VERDICT SHEET: FLUORESCENT DAWN approved. PAYPHONE PROPHET and
GEIGER GARDEN killed. CHURCH v11 killed (eleventh kill).

READ ON THE CHURCH HUNT: v10 (organ hymn solo) earned "getting
closer"; v11 added the choir congregation and a boom kick and DIED.
The congregation move muddied it. CHURCH v12 returns to the v10 road
and refines: pipe organ hymn chords STAY, sub bass now WALKS gently
under them ([0,4,8,12] quarter pulse), root raised to 55 (brighter),
a CARILLON tower bell opens the song instead of the organ stating its
own motif, one thud, one woodblock. The organ alone in a bright room
with the tower bell above it.

EIGHT NEW VOICES (91 total, church arsenal loaded on purpose for the
hunt, plus carnival and primal colors): HANDBELL (bright paired
octaves), REEDORGAN (wheezy pump harmonium), BOYCHOIR (pure high
formants), CARILLON (tower bells, brighter and shorter than tubular),
LOWBRASS (tuba, works as a bass), WINDCHIME (three staggered pings),
CALLIOPE (steam-organ squares with the air chiff), SHOFAR (ram horn,
the long primal scoop).

THREE NEW SONGS: CALLIOPE AT MIDNIGHT (broken steam organ over
pizzicato, the carnival that never closed), WINDCHIME WIDOW (chimes
over a drone, the porch after everyone left), RAMS HORN (shofar over
taiko in half-time, the oldest signal there is).

## GRAVEYARD: tenth-round kills
- CHURCH_v11: `{n:'CHURCH',am:'pipeorgan',klay:'melody',swing:0,mel:'hymn',rev:11,kit:{k:'boom',h:'wood'},inst:{b:'choir',l:'pipeorgan'},    base:'#15110a',line:'#2a2010',acc:'#d8a23a',motif:'aisle',  root:48,scale:[0,2,4,5,7,9],wave:'sine',  kick:[0,8],bass:[0,8],hat:[4,12]},`
- KILLED VIBES (PAYPHONE PROPHET, GEIGER GARDEN) in prior roster:
```js
const MLOOPS=[
 {n:'DUST CRAWL',acc:'#9a8468',root:44,scale:[0,3,7,10],wave:'triangle',kick:[0],bass:[0,11],hat:[6,14],inst:{b:'sub',l:'pad'},kit:{k:'boom',h:'shakerh'}},
 {n:'MIDNIGHT ODDS',acc:'#b8563a',root:47,scale:[0,1,4,7,8],wave:'sawtooth',kick:[0,7,8],bass:[0,3,7,10,13],hat:[2,6,10,14],inst:{b:'acid',l:'epiano'},kit:{k:'knock',h:'tight'}},
 {n:'COPPER DUNES',acc:'#b07840',root:41,scale:[0,2,3,7,8],wave:'sawtooth',kick:[0,6,8],bass:[0,8],hat:[4,12],inst:{b:'growl',l:'strings'},kit:{k:'boom',h:'shakerh'},feel:'half',mel:'longs'},
 {n:'IRON CHOIR',acc:'#8a7a9a',root:45,scale:[0,2,3,7,8],wave:'sawtooth',kick:[0,3,8,11],bass:[0,8],hat:[4,12],inst:{b:'timpani',l:'choir'},kit:{k:'boom',h:'tight'},feel:'half',mel:'longs'},
 {n:'RATTLESNAKE',acc:'#c8a03a',root:58,scale:[0,1,4,6,10],wave:'square',kick:[0,4,7,8,12],bass:[0,3,6,10,13],hat:[2,6,10,14],inst:{b:'acid',l:'chip'},kit:{k:'punchk',h:'clickh'},mel:'drive16',swing:0.3},
 {n:'PALE RIDER',acc:'#7a7068',root:43,scale:[0,1,5,7,8],wave:'sawtooth',kick:[0,8],bass:[0,8,11],hat:[4,12],inst:{b:'taiko',l:'cello'},kit:{k:'boom',h:'ride'},feel:'half',mel:'longs'},
 {n:'GHOST ARCADE',acc:'#6aa8a0',root:56,scale:[0,3,5,7,10],wave:'square',kick:[0,4,8,12],bass:[0,4,7,10,14],hat:[2,6,10,14],inst:{b:'clav',l:'steelpan'},kit:{k:'punchk',h:'clap'},mel:'seed8',swing:0.3},
 {n:'HOLLOW MASS',acc:'#6a5a7a',root:57,scale:[0,2,4,7,11],wave:'sine',kick:[0],bass:[0],hat:[8],inst:{b:'drone',l:'glassarm'},kit:{k:'thud',h:'wood'},mel:'longs',swing:0,klay:'melody'},
 {n:'DEVILS HAND',acc:'#8a3a30',root:42,scale:[0,1,4,6,8,11],wave:'sawtooth',kick:[0,7,8],bass:[0,6,8,13],hat:[4,12],inst:{b:'growl',l:'vox'},am:'gong',kit:{k:'boom',h:'rim'},feel:'half',mel:'call',klay:'drums'},
 {n:'DEAD MANS SLIDE',acc:'#a89078',root:45,scale:[0,3,5,7,10],wave:'triangle',kick:[0,8],bass:[0,8,10],hat:[4,12],inst:{b:'sub',l:'lapsteel'},kit:{k:'knock',h:'shakerh'},feel:'half',mel:'longs',swing:0.2,klay:'melody'},
 {n:'LULLABY FOR NOBODY',acc:'#9a90a8',root:56,scale:[0,2,4,7,11],wave:'sine',kick:[0],bass:[0,12],hat:[8],inst:{b:'drone',l:'toypiano'},kit:{k:'thud',h:'wood'},mel:'longs',klay:'melody'},
 {n:'SERVER FARM',acc:'#4a9a8a',root:47,scale:[0,1,3,7,8],wave:'square',kick:[0,4,8,12],bass:[0,4,8,10,12],hat:[2,6,10,14],inst:{b:'motor',l:'glitch'},kit:{k:'punchk',h:'clickh'},mel:'drive16',klay:'drive'},
 {n:'FLUORESCENT DAWN',acc:'#a8c8b8',root:52,scale:[0,2,4,7,11],wave:'sine',kick:[0,8],bass:[0,8,12],hat:[4,12],inst:{b:'neon',l:'wurli'},kit:{k:'thud',h:'clickh'},mel:'seed8',swing:0.15,klay:'melody'},
 {n:'PAYPHONE PROPHET',acc:'#8898a8',root:49,scale:[0,2,3,7,10],wave:'sine',kick:[0,8],bass:[0,8],hat:[12],inst:{b:'sub',l:'payphone'},am:'chant',kit:{k:'knock',h:'wood'},mel:'call',klay:'melody'},
 {n:'GEIGER GARDEN',acc:'#9ab860',root:55,scale:[0,2,4,7,9],wave:'triangle',kick:[0,8],bass:[0,5,10],hat:[2,6,10,14],inst:{b:'sub',l:'kalimba'},am:'geiger',kit:{k:'thud',h:'shakerh'},mel:'seed8',swing:0.2,klay:'melody'}];
```


## PART 45: THE HYMN CADENCE + CHURCH v13 (Paolo 7/4/26)
ELEVENTH VERDICT SHEET: CHURCH v12 killed (twelfth kill). CALLIOPE AT
MIDNIGHT, WINDCHIME WIDOW, RAMS HORN killed. Standing board unchanged
otherwise.

CHURCH HUNT READ: v10 (organ hymn solo) was "closer"; v11 (added
congregation) died; v12 (walking bass, brighter root) died. Both
deviations from v10's shape failed, so the shape stops being the
suspect and the HARMONY becomes it: the hymn chords were seeded
RANDOM triads wandering nowhere. Real hymns move I-IV-V-I; the
cadence IS the churchness every ear knows.
ENGINE UPGRADE (both engines, parity green): the 'hymn' melody
character now follows a real cadence, chord root walking I (bar 1),
IV (bar 2), V (bar 3), I (bar 4) within every section, voiced in
triads with proper octave wrapping. Tension and RESOLUTION instead of
wandering.
CHURCH v13: v10's exact closest shape (root 50, sparse sub, one thud,
one woodblock, pipe organ) + the cadence + a HANDBELL call to worship
as the opening motif. One change of substance, the disciplined probe.

SIX NEW VOICES (97 total): GOSPELORG (full-drawbar organ with fast
tremolo, the B3), VIBRAPHONE (tremolo metal bars, long and cool),
UPRIGHTPIANO (detuned honest piano with the hammer thump), CHORUS
(mixed adult choir, three formants), STRUM (a four-string guitar
chord strum, staggered plucks, a whole new texture), CRACKLE (fire
pops).

THREE NEW SONGS: SIX STRING SUNRISE (guitar strums over sub, the
guitar that survived the crash), BLUE VACANCY (vibraphone over a
drunk-swing ride, the motel sign still flickering), CAMPFIRE
CONFESSION (fire crackle opens, guitar strums over a drone, the
night circle where truth comes out).

## GRAVEYARD: eleventh-round kills
- CHURCH_v12: `{n:'CHURCH',am:'carillon',klay:'melody',swing:0,mel:'hymn',rev:12,kit:{k:'thud',h:'wood'},inst:{b:'sub',l:'pipeorgan'},    base:'#15110a',line:'#2a2010',acc:'#d8a23a',motif:'aisle',  root:55,scale:[0,2,4,5,7,9],wave:'sine',  kick:[0],bass:[0,4,8,12],hat:[12]},`
- KILLED VIBES (CALLIOPE AT MIDNIGHT, WINDCHIME WIDOW, RAMS HORN) in prior roster:
```js
const MLOOPS=[
 {n:'DUST CRAWL',acc:'#9a8468',root:44,scale:[0,3,7,10],wave:'triangle',kick:[0],bass:[0,11],hat:[6,14],inst:{b:'sub',l:'pad'},kit:{k:'boom',h:'shakerh'}},
 {n:'MIDNIGHT ODDS',acc:'#b8563a',root:47,scale:[0,1,4,7,8],wave:'sawtooth',kick:[0,7,8],bass:[0,3,7,10,13],hat:[2,6,10,14],inst:{b:'acid',l:'epiano'},kit:{k:'knock',h:'tight'}},
 {n:'COPPER DUNES',acc:'#b07840',root:41,scale:[0,2,3,7,8],wave:'sawtooth',kick:[0,6,8],bass:[0,8],hat:[4,12],inst:{b:'growl',l:'strings'},kit:{k:'boom',h:'shakerh'},feel:'half',mel:'longs'},
 {n:'IRON CHOIR',acc:'#8a7a9a',root:45,scale:[0,2,3,7,8],wave:'sawtooth',kick:[0,3,8,11],bass:[0,8],hat:[4,12],inst:{b:'timpani',l:'choir'},kit:{k:'boom',h:'tight'},feel:'half',mel:'longs'},
 {n:'RATTLESNAKE',acc:'#c8a03a',root:58,scale:[0,1,4,6,10],wave:'square',kick:[0,4,7,8,12],bass:[0,3,6,10,13],hat:[2,6,10,14],inst:{b:'acid',l:'chip'},kit:{k:'punchk',h:'clickh'},mel:'drive16',swing:0.3},
 {n:'PALE RIDER',acc:'#7a7068',root:43,scale:[0,1,5,7,8],wave:'sawtooth',kick:[0,8],bass:[0,8,11],hat:[4,12],inst:{b:'taiko',l:'cello'},kit:{k:'boom',h:'ride'},feel:'half',mel:'longs'},
 {n:'GHOST ARCADE',acc:'#6aa8a0',root:56,scale:[0,3,5,7,10],wave:'square',kick:[0,4,8,12],bass:[0,4,7,10,14],hat:[2,6,10,14],inst:{b:'clav',l:'steelpan'},kit:{k:'punchk',h:'clap'},mel:'seed8',swing:0.3},
 {n:'HOLLOW MASS',acc:'#6a5a7a',root:57,scale:[0,2,4,7,11],wave:'sine',kick:[0],bass:[0],hat:[8],inst:{b:'drone',l:'glassarm'},kit:{k:'thud',h:'wood'},mel:'longs',swing:0,klay:'melody'},
 {n:'DEVILS HAND',acc:'#8a3a30',root:42,scale:[0,1,4,6,8,11],wave:'sawtooth',kick:[0,7,8],bass:[0,6,8,13],hat:[4,12],inst:{b:'growl',l:'vox'},am:'gong',kit:{k:'boom',h:'rim'},feel:'half',mel:'call',klay:'drums'},
 {n:'DEAD MANS SLIDE',acc:'#a89078',root:45,scale:[0,3,5,7,10],wave:'triangle',kick:[0,8],bass:[0,8,10],hat:[4,12],inst:{b:'sub',l:'lapsteel'},kit:{k:'knock',h:'shakerh'},feel:'half',mel:'longs',swing:0.2,klay:'melody'},
 {n:'LULLABY FOR NOBODY',acc:'#9a90a8',root:56,scale:[0,2,4,7,11],wave:'sine',kick:[0],bass:[0,12],hat:[8],inst:{b:'drone',l:'toypiano'},kit:{k:'thud',h:'wood'},mel:'longs',klay:'melody'},
 {n:'SERVER FARM',acc:'#4a9a8a',root:47,scale:[0,1,3,7,8],wave:'square',kick:[0,4,8,12],bass:[0,4,8,10,12],hat:[2,6,10,14],inst:{b:'motor',l:'glitch'},kit:{k:'punchk',h:'clickh'},mel:'drive16',klay:'drive'},
 {n:'FLUORESCENT DAWN',acc:'#a8c8b8',root:52,scale:[0,2,4,7,11],wave:'sine',kick:[0,8],bass:[0,8,12],hat:[4,12],inst:{b:'neon',l:'wurli'},kit:{k:'thud',h:'clickh'},mel:'seed8',swing:0.15,klay:'melody'},
 {n:'CALLIOPE AT MIDNIGHT',acc:'#c86a8a',root:51,scale:[0,2,3,6,7,10],wave:'square',kick:[0,8,11],bass:[0,4,7,10],hat:[2,6,10,14],inst:{b:'pizz',l:'calliope'},kit:{k:'knock',h:'tamb'},mel:'seed8',swing:0.35,klay:'melody'},
 {n:'WINDCHIME WIDOW',acc:'#a8b0b8',root:54,scale:[0,2,4,7,11],wave:'sine',kick:[0],bass:[0,10],hat:[8],inst:{b:'drone',l:'windchime'},kit:{k:'thud',h:'wood'},mel:'longs',klay:'melody'},
 {n:'RAMS HORN',acc:'#a87848',root:44,scale:[0,2,3,7,8],wave:'sawtooth',kick:[0,3,8,11],bass:[0,8],hat:[4,12],inst:{b:'taiko',l:'shofar'},kit:{k:'boom',h:'ride'},feel:'half',mel:'longs',klay:'drums'}];
```

## PART 46: THE VOICE DOUBLING, 97 -> 194 (Paolo 7/4/26)
CHURCH v13 APPROVED. Thirteen versions; the hymn CADENCE (I-IV-V-I)
was the unlock. The full faction board is green for the first time:
all 14 factions have an approved primary song.

Paolo's order: double the rack, 97 -> 194 voices, before judging the
SECOND song per faction. Priority mix (his call): EVEN SPLIT across
dead-tech, acoustic-human, world, experimental. World-tone held
throughout: economic apocalypse caused by tech, people holding
civilization together, so machine ghosts and human hands share the
rack.

Built in SIX verified passes, each syntax-checked and parity-gated
before the next (no big-bang injection; the file never broke). Final
count verified 194 unique musical voices. New families added:
- DEAD-TECH: fax, crtwhine, pager, capacitor, modem2, bootbeep,
  databurst, powerdown, hddspin, dtmf, tvoff, dotmatrix, elevator,
  ticker, cashreg, stockcrash, vaultdoor, ratchet, springrev,
  bitcrush, glitch-kin. The crash has a sound.
- ACOUSTIC-HUMAN: rhodes, wurli-kin, uprightpiano, clarinet, piccolo,
  frenchhorn, viola, contrabass, oboe(obohorn), mandolin, dulcimer,
  washboard, spoons, fifer, concertina, jawharp, ceramicbell.
- WORLD: koto, guzheng, erhu, balafon, tabla, mbira, panflute, quena,
  udu, cuica, tres, nyckel, hangdrum, guiro, cabasa, templeblock,
  talkbox, sitar-kin, oud-kin, shofar-kin.
- EXPERIMENTAL/SYNTH: formantvox, vocoder, fmstab, pulsewidth,
  granular, waterphone, reverse, detune, hoover, reese, fatsaw,
  sinepad, glasspad, voxpad, warmpad, sweeppad, breathpad, dubstab,
  choralah, springrev, wineglass, plus a full lead/bass/pluck/pad
  utility spread (pluck2, saw2/3, fmpluck, squarelead, fmbass,
  subdrop, reese, pling, musicboxhi).
The rack is one shared synthV in both engines; parity gate proves
combat and studio stay ONE instrument at 194 voices.

READY: the SECOND-song-per-faction production round can now pull from
194 colors. Tiering by faction presence stands (Part 37): Tier 1 four
songs (MOB/NETWORK/REMNANTS/CARTEL), Tier 2 three (REDS/CARAVANS/
CHURCH/BLUES), Tier 3 two (rest). [Fork still open: multiple songs per
faction = random per encounter vs district-bound.]

## PART 47: SONG SLOTS, NOTHING WAS LOST (Paolo 7/4/26)
Paolo alarm: after the voice doubling he thought his approved faction
songs had vanished and that "rev" was making version-2s instead of a
SECOND SONG. Truth: nothing was ever deleted; every approved song and
its thumbs-up were still in the table and in localStorage. The failure
was UI: one row per faction, and the rev-versioning framing implied a
rewrite replaced the original. Fixed properly.

SONG SLOTS (built):
- Each faction row now shows SONG 1 and SONG 2 as separate sub-rows,
  each with its own PLAY / thumbs-up / thumbs-down / EDIT.
- SONG 1 is the approved canon song, pulled verbatim from the one
  faction table, untouched. It keeps its own verdict.
- SONG 2 starts EMPTY with a BUILD button; building it clones the
  faction as a starting point and opens the editor. Its pattern lives
  in a separate MUS.song2 store, NOT the canon table, so the parity
  gate stays green (combat and studio still ONE instrument).
- Verdicts are keyed per slot ("FACTION#1" / "FACTION#2"). Old
  bare-name verdicts auto-migrate to slot 1 on load, so every thumbs
  up Paolo already gave stays lit. The rev-versioning UI is retired.
- Vibe loops keep a single song row (no second song).

COMBAT ROTATION (Paolo's call: rotate, not random): when a faction has
a SONG 2, combat alternates SONG 1, SONG 2, SONG 1, SONG 2 across
encounters (per-faction counter). Studio audition of a specific slot
overrides the rotation while the MUSIC tab is driving. applySlot()
overlays the chosen song's pattern onto the live faction object and
restores slot 1 verbatim when rotating back; slot 1 is never mutated.

STATUS: 194 voices, all 14 factions have an approved SONG 1, SONG 2
slots open and empty, ready for Paolo to BUILD and judge the second
songs tier by tier (Part 37 tiering).

## PART 48: SONG 2 PRODUCTION RUN, ALL 14 FACTIONS (Paolo 7/4/26)
Every faction now has a BUILT second song, seeded as a baked default in
MUS.song2 (saved edits still win over defaults on load). Each SONG 2
deliberately CONTRASTS its SONG 1 so a faction has range, not two takes
on one idea. Tone axis + Network exception honored.

TIER 1 (most-encountered):
- MOB s2 COLD MUSCLE: straight half-time, upright piano over slap bass,
  no swing. A debt being collected (s1 was swung lounge whistle).
- NETWORK s2: even cleaner than s1, a bright reassuring mall-jingle,
  celesta over sinepad, major, nothing dark. The lie deepens.
- REMNANTS s2 MOBILIZATION: driving military brass, french horn over
  contrabass, moving out (s1 was a cold pad march).
- CARTEL s2 THE HUNT: predatory swung groove, reese under a talkbox
  sneer, unhurried and certain (s1 was dark-vox war drums).
TIER 2:
- REDS s2 COMPOUND INTEREST: relentless climbing 16th harpsi arps over
  fmbass, the money machine that never sleeps.
- CARAVANS s2 NIGHT ROADS: oud + erhu over sub, wary, cargo in the dark.
- CHURCH s2 REVIVAL FIRE: gospel B3 organ + claps, upbeat, hymn cadence
  kept.
- BLUES s2 OPEN SKY: rhodes over warmpad, hopeful major.
TIER 3:
- TRADES s2 THE FLOOR: clav funk over fmbass, hands that still build.
- ANARCHISTS s2 RIOT: powerchords over reese, driving, everything on
  fire.
- CUSTOM s2: marimba over sub, a blank identity finding itself.
- VOLUNTEERS s2 HANDS: kalimba over pizz, care as rhythm.
- HOMELESS s2 UNDERGROUND: dulcimer over drone, the King Hobo's tunnels.
- COLORFUL s2 PARADE: steelpan over pizz, the community that won't hide.

All slots now read BUILT (PLAY, not EMPTY). Combat rotates s1,s2,s1,s2
per encounter. Paolo judges each slot's thumbs; BUILD/EDIT still lets
him rework any of them. Parity gate green (song2 lives in its own store,
not the canon table).

## PART 49: CANON LOCK LAW + VOICES TO 209 (Paolo 7/4/26)
CANON LOCK LAW (locked): a thumbs-up MEANS canon, not a maybe. When
Paolo approves a song, that slot LOCKS: the thumbs-up/down buttons
disappear from the row and a green CANON stamp replaces them. It can
never be re-judged. No NEW badge, no re-voting on blessed work.
Implementation: V[key]===2 is canon (up-click sets it directly);
legacy 1s migrate to 2 on render; thumbs-down still available only
while a song is unjudged. Applies to every song slot and vibe loop.

VOICES: +15 (209 total). New: atmwhir, barcode, neonsign, datatape,
steampipe (dead-tech); dobro, autoharp, sackbut, crumhorn (acoustic/
early-music); rebab, bansuri, santoor, taishogoto, handpan (world);
glassorgan (experimental). Rack stays one shared synthV, parity green.

## PART 50: MASS CANON STAMP (Paolo 7/4/26)
Paolo's standing call: everything approved last round is CANON, no more
back-and-forth. Executed: all 14 factions' SONG 1 and SONG 2, plus all
16 vibe loops in the library, load pre-stamped CANON (V===2) via
CANON_DEFAULTS. Saved verdicts still override, so anything he later
reworks and re-judges wins. 44 slots locked canon on load.
The songs he disapproved in prior rounds were already graveyarded and
replaced; per his instruction the library only holds survivors now.
THREE NEW VIBES added on top (also canon-stamped), from the newest
voices: HANDPAN HOLLOW (handpan over sub, meditative), SILK ROAD GHOST
(santoor + bansuri, the trade routes' memory), BANKRUPT NEON (reese
under a buzzing neon-sign lead, the strip's dead glow).
Library now 19 vibes + 28 faction songs, all canon.

## PART 51: CANON IS RELEASABLE + REMNANTS s2 REBUILT (Paolo 7/4/26)
Paolo mis-tapped a like on REMNANTS song 2 and the CANON stamp trapped
it with no way out. Fixed: CANON LOCK is now RELEASABLE. The stamp
renders as "CANON X"; tapping it releases the song back to unjudged
(V=0) so a fat-finger is always recoverable. Canon is a choice, not a
cage. The law stands (thumbs-up = canon, thumbs hide), it's just undoable.
REMNANTS s2 was reset to unjudged and REBUILT from a new angle:
LOCKDOWN (was MOBILIZATION brass). Cold industrial dread: motor-idle
bass under a distant siren, half-time, root 41, no melody push. The
boot on the neck, not the march.

## PART 52: MUSIC EXPORT BLANK-FILE BUG KILLED (Paolo 7/4/26)
Paolo's verdict sheets kept arriving BLANK. Diagnosed three stacked
faults in the MUSIC export:
1. FILENAME: it exported as bohemia_music.JSON. iOS strips/blanks a
   .json file when the share sheet hands it to the chat app; the rig
   export always worked because it is .txt. Music export is now .txt.
2. DEAD VERDICT LOGIC: the export still computed each song's verdict
   from the retired rev-versioning path, so it never reflected the real
   per-slot thumbs (V['FACTION#1'] etc). Rewritten to read V[key]
   directly: 2=CANON, 1=UP, -1=DOWN, 0=unjudged.
3. NO FALLBACK: if the file died there was nothing to read. The export
   now leads with a PLAIN HUMAN-READABLE verdict list (every song + its
   state, then an explicit "THUMBS DOWN, REMAKE THESE" line), so a
   screenshot alone is a valid handoff. The machine JSON block follows
   for exact parsing.
iOS clipboard/blob-in-iframe truth still stands (Part on EXPORT ESCAPE):
SHARE FILE from the top-level page is the reliable path; .txt is the
reliable type.


## PART 53: SIX SONG-2 REMAKES FROM VERDICT SHEET (Paolo 7/4/26)
Export fix worked; the real thumbs-down list came through. SONG 2s
downvoted: REDS, BLUES, ANARCHISTS, CHURCH, NETWORK, REMNANTS. All six
remade from fresh angles, old versions graveyarded, new ones cleared to
UNJUDGED and stamped NEW (amber badge on the slot until judged).
- REDS s2 -> BLOOD MONEY: lowbrass over reese, gong open, half-time,
  predatory capital (was clav+fmbass ticker groove).
- BLUES s2 -> RIVER WIDE: harp over warmpad, gentle swing, water and
  green (was cello+breathpad dirge).
- ANARCHISTS s2 -> BLACK BLOC: hoover stabs over reese, driving 16ths,
  the riot wall (was jawharp+subdrop).
- CHURCH s2 -> SUNDAY MORNING: warm wurli gospel + tambourine, hymn
  cadence, alive (was glassarm+drone, too close to HOLLOW MASS).
- NETWORK s2 -> CUSTOMER CARE: sickly-sweet celesta jingle over
  glassorgan, major, hold-music friendly; the lie thicker (was
  vibraphone+sinepad, too plainly neutral).
- REMNANTS s2 -> IRON COLUMN: sackbut brass march over taiko,
  snare-tight, disciplined force (was frenchhorn+contrabass).

## GRAVEYARD: downvoted song-2 versions (values preserved)
- REDS s2: `REDS:{root:50,wave:'sawtooth',kick:[0,2,8,10],bass:[0,3,6,8,11],hat:[2,6,10,14],scale:[0,1,4,7,10],inst:{b:'fmbass',l:'clav'},am:'ticker',kit:{k:'punchk',h:'clickh'},mel:'drive16',swing:0,klay:'stabs'},kit:{k:'punchk',h:'clickh'},mel:'drive16',swing:0,klay:'bassrise'}`
- BLUES s2: `BLUES:{root:45,wave:'sine',kick:[0,8],bass:[0,7,10],hat:[8],scale:[0,2,3,7,9],inst:{b:'breathpad',l:'cello'},kit:{k:'thud',h:'wood'},mel:'longs',swing:0,feel:'half',klay:'melody'},kit:{k:'thud',h:'ride'},mel:'call',swing:0.2,klay:'melody'}`
- ANARCHISTS s2: `ANARCHISTS:{root:57,wave:'square',kick:[0,3,6,7,11,14],bass:[0,5,9,12],hat:[1,4,7,10,13],scale:[0,1,3,6,8],inst:{b:'subdrop',l:'jawharp'},am:'ratchet',kit:{k:'knock',h:'sizzle'},mel:'call',swing:0.35,klay:'drums'},kit:{k:'punchk',h:'sizzle'},mel:'drive16',swing:0,klay:'bassrise'}`
- CHURCH s2: `CHURCH:{root:55,wave:'sine',kick:[0],bass:[0,8],hat:[8],scale:[0,2,4,5,7,9],inst:{b:'drone',l:'glassarm'},am:'handbell',kit:{k:'thud',h:'wood'},mel:'hymn',swing:0,klay:'melody'},am:'handbell',kit:{k:'knock',h:'clap'},mel:'hymn',swing:0.3,klay:'melody'}`
- NETWORK s2: `NETWORK:{root:55,wave:'sine',kick:[0,8],bass:[0,4,7,11],hat:[2,6,10,14],scale:[0,2,4,7,9],inst:{b:'sinepad',l:'vibraphone'},kit:{k:'punchk',h:'tight'},mel:'seed8',swing:0.15,klay:'melody'},kit:{k:'punchk',h:'tight'},mel:'seed8',swing:0,klay:'melody'}`
- REMNANTS s2: `REMNANTS:{root:43,wave:'sawtooth',kick:[0,8],bass:[0,7,10],hat:[4,12],scale:[0,2,3,7,8],inst:{b:'contrabass',l:'frenchhorn'},am:'lowbrass',kit:{k:'boom',h:'tight'},mel:'longs',swing:0,feel:'half',klay:'drums'},kit:{k:'boom',h:'tight'},mel:'longs',swing:0,feel:'half',klay:'drums'}`


## PART 54: SONG-2 REMAKE ROUND 2 + VOICES TO 224 (Paolo 7/4/26)
Verdict: SUNDAY MORNING (CHURCH s2) SURVIVED, canon. Down again: REDS,
BLUES, ANARCHISTS, NETWORK, REMNANTS s2. All five remade fresh, old
versions graveyarded, new ones unjudged + NEW-badged.
- REDS s2 -> MARGIN CALL: distbass under gameboy arps, driving panic
  sell (was BLOOD MONEY lowbrass).
- BLUES s2 -> DEEP CURRENT: sarangi over synthchoir, mournful wide
  water (was RIVER WIDE harp).
- ANARCHISTS s2 -> MOLOTOV: distbass under a screaming pungi, swung
  chaos (was BLACK BLOC hoover).
- NETWORK s2 -> ON HOLD: dialtone drone under glassrod chimes,
  unbearably pleasant hold-muzak; the lie as the sound you can't
  escape (was CUSTOMER CARE celesta).
- REMNANTS s2 -> CURFEW: taepodong war drum under a lone harmonium,
  half-time dread, the wall at dusk (was IRON COLUMN sackbut).

VOICES +16 (224 total): dialtone, reelclick, crtdegauss, fluorescent,
gameboy, distbass (dead-tech); dobroslide, washtub, bones, harmonium
(acoustic); sarangi, pungi, taepodong (world); glassrod, synthchoir,
glassrod (experimental).

NEW VIBES for judging (unjudged): SLOT MACHINE HEART (reelclick +
gameboy, the casino's pulse), DEAD MALL (fluorescent hum over sinepad,
crtdegauss open, the empty retail tomb), SNAKE CHARMER (pungi over
sarangi, the con artist's melody), JUG BAND DUSK (washtub + bones,
porch music at the end of the world).

## GRAVEYARD: song-2 remake round 2 (values preserved)
- REDS s2: `REDS:{root:41,wave:'sawtooth',kick:[0,6,8],bass:[0,3,6,11],hat:[4,12],scale:[0,1,4,6,10],inst:{b:'reese',l:'lowbrass'},am:'gong',kit:{k:'boom',h:'clickh'},mel:'call',swing:0,feel:'half',klay:'stabs'}`
- BLUES s2: `BLUES:{root:50,wave:'sine',kick:[0,8],bass:[0,4,9],hat:[4,12],scale:[0,2,4,7,9],inst:{b:'warmpad',l:'harp'},kit:{k:'thud',h:'shakerh'},mel:'call',swing:0.25,klay:'melody'}`
- ANARCHISTS s2: `ANARCHISTS:{root:59,wave:'sawtooth',kick:[0,4,8,12],bass:[0,3,6,10,12],hat:[0,2,4,6,8,10,12,14],scale:[0,3,5,6,10],inst:{b:'reese',l:'hoover'},kit:{k:'punchk',h:'sizzle'},mel:'drive16',swing:0,klay:'bassrise'}`
- NETWORK s2: `NETWORK:{root:60,wave:'sine',kick:[0,8],bass:[0,4,7,12],hat:[2,6,10,14],scale:[0,2,4,7,9,11],inst:{b:'glassorgan',l:'celesta'},kit:{k:'punchk',h:'tight'},mel:'seed8',swing:0,klay:'melody'}`
- REMNANTS s2: `REMNANTS:{root:45,wave:'sawtooth',kick:[0,4,8,12],bass:[0,7,10],hat:[0,2,4,6,8,10,12,14],scale:[0,2,3,7,8],inst:{b:'taiko',l:'sackbut'},kit:{k:'boom',h:'tight'},mel:'call',swing:0,klay:'drums'}`


## PART 55: SONG-2 REMAKE ROUND 3 + NEW-BADGE FOR VIBES + VOICES TO 239 (Paolo 7/4/26)
NEW BADGE LAW extended: every remade song 2 AND every new vibe now wears
the amber NEW badge until judged (was song-2 only). NEW_VIBES list drives
the vibe badges; REMADE_S2 drives the song badges.

Down again: REDS, BLUES, ANARCHISTS, NETWORK, REMNANTS s2. Killed vibes:
SLOT MACHINE HEART, DEAD MALL, SNAKE CHARMER, JUG BAND DUSK. All
graveyarded, all remade/replaced, all NEW-badged.
- REDS s2 -> FORECLOSURE: subboom under cpuwhine + faxbeep stabs, machine
  repossession (was MARGIN CALL).
- BLUES s2 -> LAST GARDEN: dizi over bellpad, green through concrete (was
  DEEP CURRENT).
- ANARCHISTS s2 -> SCORCHED: screamlead over subboom, everything burns
  (was MOLOTOV).
- NETWORK s2 -> SMILE FILE: saccharine bellpad jingle over morphpad,
  major, friendly interface over the abyss (was ON HOLD).
- REMNANTS s2 -> RATION LINE: pumporgan dirge over subboom, half-time,
  the queue that never moves (was CURFEW).

VOICES +16 (239 total): faxbeep, tapehiss, cpuwhine, glitchstut,
subboom (dead-tech); banjoroll, fiddledrone, pumporgan (acoustic);
ngoni, kora, dizi (world); resonlead, morphpad, bellpad, screamlead
(experimental).

NEW VIBES for judging (NEW-badged): GUTTER GOLD (washtub + banjo roll,
scrappy treasure), PROPHET STATIC (tapehiss + cpuwhine drone, the
static that speaks), LAST TRAIN (fiddle drone over subboom, the way
out that leaves once), TENT REVIVAL FIRE (pumporgan hymn + claps, the
faith that still burns).

## GRAVEYARD: round 3 song-2 versions
- REDS s2: `REDS:{root:52,wave:'sawtooth',kick:[0,4,8,12],bass:[0,3,7,10,12],hat:[0,2,4,6,8,10,12,14],scale:[0,1,4,7,10],inst:{b:'distbass',l:'gameboy'},kit:{k:'punchk',h:'clickh'},mel:'drive16',swing:0,klay:'bassrise'}`
- BLUES s2: `BLUES:{root:47,wave:'sine',kick:[0,8],bass:[0,5,7],hat:[4,12],scale:[0,2,3,7,9],inst:{b:'synthchoir',l:'sarangi'},kit:{k:'thud',h:'shakerh'},mel:'longs',swing:0.1,klay:'melody'}`
- ANARCHISTS s2: `ANARCHISTS:{root:58,wave:'sawtooth',kick:[0,3,6,8,11,14],bass:[0,4,7,11],hat:[2,6,10,14],scale:[0,1,4,6,10],inst:{b:'distbass',l:'pungi'},kit:{k:'knock',h:'sizzle'},mel:'call',swing:0.35,klay:'bassrise'}`
- NETWORK s2: `NETWORK:{root:57,wave:'sine',kick:[0,8],bass:[0,4,7,12],hat:[2,6,10,14],scale:[0,2,4,7,9],inst:{b:'sinepad',l:'glassrod'},am:'dialtone',kit:{k:'thud',h:'tight'},mel:'seed8',swing:0,klay:'melody'}`
- REMNANTS s2: `REMNANTS:{root:43,wave:'sawtooth',kick:[0,8],bass:[0,7],hat:[4,12],scale:[0,1,3,7,8],inst:{b:'taepodong',l:'harmonium'},kit:{k:'boom',h:'tight'},mel:'longs',swing:0,feel:'half',klay:'drums'}`
- KILLED VIBES (SLOT MACHINE HEART, DEAD MALL, SNAKE CHARMER, JUG BAND DUSK) preserved in prior roster:
```js
const MLOOPS=[
 {n:'DUST CRAWL',acc:'#9a8468',root:44,scale:[0,3,7,10],wave:'triangle',kick:[0],bass:[0,11],hat:[6,14],inst:{b:'sub',l:'pad'},kit:{k:'boom',h:'shakerh'}},
 {n:'MIDNIGHT ODDS',acc:'#b8563a',root:47,scale:[0,1,4,7,8],wave:'sawtooth',kick:[0,7,8],bass:[0,3,7,10,13],hat:[2,6,10,14],inst:{b:'acid',l:'epiano'},kit:{k:'knock',h:'tight'}},
 {n:'COPPER DUNES',acc:'#b07840',root:41,scale:[0,2,3,7,8],wave:'sawtooth',kick:[0,6,8],bass:[0,8],hat:[4,12],inst:{b:'growl',l:'strings'},kit:{k:'boom',h:'shakerh'},feel:'half',mel:'longs'},
 {n:'IRON CHOIR',acc:'#8a7a9a',root:45,scale:[0,2,3,7,8],wave:'sawtooth',kick:[0,3,8,11],bass:[0,8],hat:[4,12],inst:{b:'timpani',l:'choir'},kit:{k:'boom',h:'tight'},feel:'half',mel:'longs'},
 {n:'RATTLESNAKE',acc:'#c8a03a',root:58,scale:[0,1,4,6,10],wave:'square',kick:[0,4,7,8,12],bass:[0,3,6,10,13],hat:[2,6,10,14],inst:{b:'acid',l:'chip'},kit:{k:'punchk',h:'clickh'},mel:'drive16',swing:0.3},
 {n:'PALE RIDER',acc:'#7a7068',root:43,scale:[0,1,5,7,8],wave:'sawtooth',kick:[0,8],bass:[0,8,11],hat:[4,12],inst:{b:'taiko',l:'cello'},kit:{k:'boom',h:'ride'},feel:'half',mel:'longs'},
 {n:'GHOST ARCADE',acc:'#6aa8a0',root:56,scale:[0,3,5,7,10],wave:'square',kick:[0,4,8,12],bass:[0,4,7,10,14],hat:[2,6,10,14],inst:{b:'clav',l:'steelpan'},kit:{k:'punchk',h:'clap'},mel:'seed8',swing:0.3},
 {n:'HOLLOW MASS',acc:'#6a5a7a',root:57,scale:[0,2,4,7,11],wave:'sine',kick:[0],bass:[0],hat:[8],inst:{b:'drone',l:'glassarm'},kit:{k:'thud',h:'wood'},mel:'longs',swing:0,klay:'melody'},
 {n:'DEVILS HAND',acc:'#8a3a30',root:42,scale:[0,1,4,6,8,11],wave:'sawtooth',kick:[0,7,8],bass:[0,6,8,13],hat:[4,12],inst:{b:'growl',l:'vox'},am:'gong',kit:{k:'boom',h:'rim'},feel:'half',mel:'call',klay:'drums'},
 {n:'DEAD MANS SLIDE',acc:'#a89078',root:45,scale:[0,3,5,7,10],wave:'triangle',kick:[0,8],bass:[0,8,10],hat:[4,12],inst:{b:'sub',l:'lapsteel'},kit:{k:'knock',h:'shakerh'},feel:'half',mel:'longs',swing:0.2,klay:'melody'},
 {n:'LULLABY FOR NOBODY',acc:'#9a90a8',root:56,scale:[0,2,4,7,11],wave:'sine',kick:[0],bass:[0,12],hat:[8],inst:{b:'drone',l:'toypiano'},kit:{k:'thud',h:'wood'},mel:'longs',klay:'melody'},
 {n:'SERVER FARM',acc:'#4a9a8a',root:47,scale:[0,1,3,7,8],wave:'square',kick:[0,4,8,12],bass:[0,4,8,10,12],hat:[2,6,10,14],inst:{b:'motor',l:'glitch'},kit:{k:'punchk',h:'clickh'},mel:'drive16',klay:'drive'},
 {n:'FLUORESCENT DAWN',acc:'#a8c8b8',root:52,scale:[0,2,4,7,11],wave:'sine',kick:[0,8],bass:[0,8,12],hat:[4,12],inst:{b:'neon',l:'wurli'},kit:{k:'thud',h:'clickh'},mel:'seed8',swing:0.15,klay:'melody'},
 {n:'SIX STRING SUNRISE',acc:'#c8a878',root:48,scale:[0,2,4,7,9],wave:'triangle',kick:[0,8],bass:[0,5,10],hat:[4,12],inst:{b:'sub',l:'strum'},kit:{k:'thud',h:'shakerh'},mel:'longs',swing:0.15,klay:'melody'},
 {n:'BLUE VACANCY',acc:'#6a88b8',root:46,scale:[0,3,5,7,10],wave:'sine',kick:[0,8,11],bass:[0,4,7,10],hat:[2,6,10,14],inst:{b:'sub',l:'vibraphone'},kit:{k:'knock',h:'ride'},mel:'call',swing:0.45,klay:'melody'},
 {n:'CAMPFIRE CONFESSION',acc:'#b87848',root:47,scale:[0,2,3,7,10],wave:'triangle',kick:[0],bass:[0,8],hat:[12],inst:{b:'drone',l:'strum'},am:'crackle',kit:{k:'thud',h:'wood'},mel:'longs',swing:0.1,klay:'melody'},
 {n:'HANDPAN HOLLOW',acc:'#8ab0a8',root:50,scale:[0,2,3,7,9],wave:'sine',kick:[0,8],bass:[0,7,12],hat:[4,12],inst:{b:'sub',l:'handpan'},kit:{k:'thud',h:'shakerh'},mel:'longs',swing:0.15,klay:'melody'},
 {n:'SILK ROAD GHOST',acc:'#c89a5a',root:47,scale:[0,1,4,5,7,8],wave:'triangle',kick:[0,6,8,14],bass:[0,4,7,11],hat:[2,6,10,14],inst:{b:'sub',l:'santoor'},am:'bansuri',kit:{k:'knock',h:'tamb'},mel:'seed8',swing:0.2,klay:'melody'},
 {n:'BANKRUPT NEON',acc:'#b84a6a',root:54,scale:[0,3,5,7,10],wave:'sawtooth',kick:[0,4,8,12],bass:[0,3,8,10,12],hat:[0,2,4,6,8,10,12,14],inst:{b:'reese',l:'neonsign'},kit:{k:'punchk',h:'clickh'},mel:'drive16',klay:'drive'},
 {n:'SLOT MACHINE HEART',acc:'#d0a83a',root:50,scale:[0,2,4,7,9],wave:'square',kick:[0,8],bass:[0,4,7,12],hat:[2,6,10,14],inst:{b:'sub',l:'reelclick'},am:'gameboy',kit:{k:'knock',h:'tamb'},mel:'seed8',swing:0.3,klay:'melody'},
 {n:'DEAD MALL',acc:'#8a9a9a',root:48,scale:[0,3,5,7,10],wave:'sine',kick:[0],bass:[0,10],hat:[8],inst:{b:'sinepad',l:'fluorescent'},am:'crtdegauss',kit:{k:'thud',h:'wood'},mel:'longs',klay:'melody'},
 {n:'SNAKE CHARMER',acc:'#c88a4a',root:53,scale:[0,1,4,5,8,11],wave:'sawtooth',kick:[0,6,8,14],bass:[0,4,8,11],hat:[2,6,10,14],inst:{b:'sub',l:'pungi'},am:'sarangi',kit:{k:'conga',h:'tamb'},mel:'call',swing:0.2,klay:'melody'},
 {n:'JUG BAND DUSK',acc:'#a87848',root:46,scale:[0,3,5,7,10],wave:'triangle',kick:[0,8,11],bass:[0,4,7,10],hat:[2,6,10,14],inst:{b:'washtub',l:'bones'},kit:{k:'knock',h:'shakerh'},mel:'call',swing:0.5,klay:'stabs'}];
```


## PART 56: REV-STAMP VERDICTS (stale votes clear on remake) + ROUND 4 (Paolo 7/4/26)
ROOT CAUSE FOUND: remade faction songs were sliding into the right slot,
but the NEW badge checked !V[key] while the player's OLD thumbs-down was
still in localStorage. So a fresh remake wore the stale down-vote and
showed no NEW badge. Paolo couldn't tell new from old.
FIX (SLOT_REV): every remade slot carries a rev number. A saved verdict
stores the rev it was cast at (Vrev). On load, any saved verdict whose
rev is behind the current SLOT_REV is STALE: cleared to unjudged, and the
NEW badge shows. A remade song can no longer wear an old vote. Rev bumps
each remake; this round's five s2 slots are rev 4.

Down: REDS, BLUES, ANARCHISTS, NETWORK, REMNANTS s2 (again) + vibe LAST
TRAIN. Songs remade (rev4), LAST TRAIN graveyarded.
- REDS s2 -> SHORT SELL: reese under distbass + ticker, betting on collapse.
- BLUES s2 -> TIDE POOL: handpan over warmpad, life in the shallows.
- ANARCHISTS s2 -> BRICK THROUGH GLASS: detune stabs over subboom, the
  window breaks.
- NETWORK s2 -> WELCOME BACK: vibraphone over glasspad, the interface that
  knows your name; lie in silk.
- REMNANTS s2 -> STANDING ORDER: lowbrass march over anvil, the order that
  never changes.
NEW VIBES: PARKING STRUCTURE (crtdegauss over fluorescent hum, the concrete
tomb), COYOTE HOUR (dizi + quena, the desert at the edge of town), PAWNED
WEDDING RING (music box, what got sold to eat).

## GRAVEYARD: round 4
- REDS s2: `REDS:{root:45,wave:'sawtooth',kick:[0,4,8,12],bass:[0,3,7,10],hat:[0,2,4,6,8,10,12,14],scale:[0,1,4,6,10],inst:{b:'subboom',l:'cpuwhine'},am:'faxbeep',kit:{k:'punchk',h:'clickh'},mel:'drive16',swing:0,klay:'bassrise'}`
- BLUES s2: `BLUES:{root:52,wave:'sine',kick:[0,8],bass:[0,4,9],hat:[6,14],scale:[0,2,4,7,9],inst:{b:'bellpad',l:'dizi'},kit:{k:'thud',h:'shakerh'},mel:'call',swing:0.2,klay:'melody'}`
- ANARCHISTS s2: `ANARCHISTS:{root:59,wave:'sawtooth',kick:[0,4,8,12],bass:[0,3,6,10,12],hat:[0,2,4,6,8,10,12,14],scale:[0,3,5,6,10],inst:{b:'subboom',l:'screamlead'},kit:{k:'punchk',h:'sizzle'},mel:'drive16',swing:0,klay:'bassrise'}`
- NETWORK s2: `NETWORK:{root:60,wave:'sine',kick:[0,8],bass:[0,4,7,12],hat:[2,6,10,14],scale:[0,2,4,7,9,11],inst:{b:'morphpad',l:'bellpad'},kit:{k:'punchk',h:'tight'},mel:'seed8',swing:0,klay:'melody'}`
- REMNANTS s2: `REMNANTS:{root:43,wave:'square',kick:[0,8],bass:[0,7],hat:[4,12],scale:[0,2,3,7,8],inst:{b:'subboom',l:'pumporgan'},kit:{k:'boom',h:'tight'},mel:'longs',swing:0,feel:'half',klay:'drums'}`
- KILLED VIBE (LAST TRAIN) preserved in prior roster (see part 55 roster).


## PART 57: THE REAL REMAKE BUG KILLED (stale song2 data) + ROUND 5 (Paolo 7/4/26)
THE ACTUAL BUG, finally: remade faction song2s weren't playing because
load() let the player's SAVED song2 (localStorage) override the fresh
BAKED remake. So a remade REDS s2 shipped in the build, but the phone
still had the old REDS song2 saved and played THAT. Paolo heard the same
song every time and was right to be furious. The badge fixes were all
symptom-chasing.
FIX (REMAKE WINS): saved song2 now carries s2rev. On load, if a slot's
SLOT_REV is ahead of the saved s2rev, the saved song2 is stale DATA and
is ignored; the baked remake plays. A player edit still persists (saved
at current rev) but the next remake supersedes it. SLOT_REV now 5.

Round 5 remakes (rev5, will actually play now):
- REDS s2 -> DEBT COLLECTOR: conveyor bass, shredder rhythm, zap stabs.
- BLUES s2 -> MOUNTAIN AIR: shakuhachi over deeppad, breathing again.
- ANARCHISTS s2 -> NO GODS: shredder lead over deeppad, air-raid accents.
- NETWORK s2 -> STORE HOURS: vendinghum under glassbell, the lights stay
  on for you; lie as comfort.
- REMNANTS s2 -> CHECKPOINT: hurdygurdy march over conveyor, papers please.

VOICES +15 (251 total): shredder, beeper, conveyor, vendinghum, zap,
airraid (dead-tech); hurdygurdy, lapsteel, jugblow (acoustic); sitar,
duduk, shakuhachi (world); glassbell, deeppad, saw3v (experimental).

NEW VIBES: FACTORY FLOOR (conveyor + shredder, the line still runs),
MONK IN THE RUINS (shakuhachi + glassbell, peace in the rubble), BORDER
RADIO (lapsteel + duduk, the last station), SNAKE OIL (sitar + hurdygurdy,
the pitch that sounds like salvation).

## GRAVEYARD: round 5
- REDS s2: `REDS:{root:43,wave:'sawtooth',kick:[0,4,7,8,12],bass:[0,3,6,10],hat:[2,6,10,14],scale:[0,1,4,6,10],inst:{b:'reese',l:'distbass'},am:'ticker',kit:{k:'boom',h:'clickh'},mel:'call',swing:0,feel:'half',klay:'stabs'}`
- BLUES s2: `BLUES:{root:50,wave:'sine',kick:[0,8],bass:[0,5,9],hat:[4,12],scale:[0,2,4,7,9],inst:{b:'warmpad',l:'handpan'},kit:{k:'thud',h:'shakerh'},mel:'longs',swing:0.2,klay:'melody'}`
- ANARCHISTS s2: `ANARCHISTS:{root:58,wave:'square',kick:[0,3,6,8,11,14],bass:[0,4,7,11],hat:[0,2,4,6,8,10,12,14],scale:[0,1,3,6,8],inst:{b:'subboom',l:'detune'},kit:{k:'punchk',h:'sizzle'},mel:'drive16',swing:0,klay:'bassrise'}`
- NETWORK s2: `NETWORK:{root:57,wave:'sine',kick:[0,8],bass:[0,4,7,12],hat:[2,6,10,14],scale:[0,2,4,7,9],inst:{b:'glasspad',l:'vibraphone'},kit:{k:'thud',h:'tight'},mel:'seed8',swing:0,klay:'melody'}`
- REMNANTS s2: `REMNANTS:{root:45,wave:'sawtooth',kick:[0,4,8,12],bass:[0,7,10],hat:[4,12],scale:[0,2,3,7,8],inst:{b:'contrabass',l:'lowbrass'},am:'anvil',kit:{k:'boom',h:'tight'},mel:'call',swing:0,feel:'half',klay:'drums'}`


## PART 58: VERSION-IN-SONG (definitive remake fix) + ROUND 6 (Paolo 7/4/26)
Screenshot proof: remade song2s still wore the old thumbs-down, no NEW
badge. Root cause of the recurring failure: the SLOT_REV rev-map was a
SEPARATE number I had to remember to bump, and a stray regex kept
resetting it to 0, so stale votes never cleared. Fragile by design.
DEFINITIVE FIX (SONG2_VER): the version now lives in ONE build map keyed
by faction; bumping it is the whole remake action. On load, if the
player's saved seen-version for a faction is behind SONG2_VER, BOTH the
stale verdict AND stale saved song2 data are dropped: verdict clears,
NEW shows, fresh baked song plays. Version and data can no longer
desync. SONG2_VER=6 for all five this round, which force-clears the
current downvotes on load.

Round 6 remakes (ver6):
- REDS -> LIQUIDATION: wobblebass under acidsquelch, everything must go.
- BLUES -> HIGH COUNTRY: musicsaw over choralpad, the sky after.
- ANARCHISTS -> UPRISING: acidsquelch over wobblebass + thunderdrum.
- NETWORK -> LOYALTY PROGRAM: fmbell2 over choralpad, thank you for your
  trust; lie as reward.
- REMNANTS -> MARTIAL LAW: transformer bass under breaker-stab march.

VOICES +15 (265 total): breaker, ledsign, transformer, pinball,
wobblebass (dead-tech); accordion, musicsaw, mouthharp (acoustic);
tambura, ektara, taiko2 (world); fmbell2, acidsquelch, choralpad,
thunderdrum (experimental).

NEW VIBES: POWER OUT (transformer + led sign, the grid dies), DUST BOWL
WALTZ (accordion + mouth harp, the old country dance), GANGES DAWN
(tambura + ektara, the river at first light), RAVE IN THE RUINS
(wobblebass acid, the party at the end of the world).

## GRAVEYARD: round 6
- REDS s2: `REDS:{root:44,wave:'sawtooth',kick:[0,4,8,12],bass:[0,3,7,10],hat:[2,6,10,14],scale:[0,1,4,6,10],inst:{b:'conveyor',l:'zap'},am:'beeper',kit:{k:'punchk',h:'clickh'},mel:'drive16',swing:0,klay:'stabs'}`
- BLUES s2: `BLUES:{root:50,wave:'sine',kick:[0,8],bass:[0,7],hat:[8],scale:[0,2,4,7,9],inst:{b:'deeppad',l:'shakuhachi'},kit:{k:'thud',h:'shakerh'},mel:'longs',swing:0,klay:'melody'}`
- ANARCHISTS s2: `ANARCHISTS:{root:57,wave:'sawtooth',kick:[0,4,8,12],bass:[0,3,6,10,12],hat:[0,2,4,6,8,10,12,14],scale:[0,3,5,6,10],inst:{b:'deeppad',l:'shredder'},am:'airraid',kit:{k:'punchk',h:'sizzle'},mel:'drive16',swing:0,klay:'bassrise'}`
- NETWORK s2: `NETWORK:{root:60,wave:'sine',kick:[0,8],bass:[0,4,7,12],hat:[2,6,10,14],scale:[0,2,4,7,9,11],inst:{b:'vendinghum',l:'glassbell'},kit:{k:'thud',h:'tight'},mel:'seed8',swing:0,klay:'melody'}`
- REMNANTS s2: `REMNANTS:{root:43,wave:'sawtooth',kick:[0,4,8,12],bass:[0,7,10],hat:[4,12],scale:[0,2,3,7,8],inst:{b:'conveyor',l:'hurdygurdy'},kit:{k:'boom',h:'tight'},mel:'call',swing:0,feel:'half',klay:'drums'}`


## PART 59: ROUND 7 (mm shortcut) + VOICES TO 279 (Paolo 7/4/26)
First run of the "mm" keyboard shortcut, clean. Song2 down: REDS, BLUES,
ANARCHISTS, NETWORK, REMNANTS (remade ver7). Vibes graveyarded for good:
COYOTE HOUR, PAWNED WEDDING RING, FACTORY FLOOR, MONK IN THE RUINS,
BORDER RADIO, SNAKE OIL, DUST BOWL WALTZ, GANGES DAWN.
Surviving vibes: POWER OUT, RAVE IN THE RUINS (+ all prior canon vibes).

Round 7 remakes (ver7):
- REDS -> COLLECTIONS: fretless under drivefail + dotclock, the calls that
  never stop.
- BLUES -> FIRST LIGHT: pennywhistle over solarhum, power back on clean.
- ANARCHISTS -> TEAR IT DOWN: crushlead over wobblebass, fxrise sweeps.
- NETWORK -> TERMS OF SERVICE: gamelan over ghostpad, agree to everything;
  lie as ritual.
- REMNANTS -> SIEGE: neontube lead over fretless, the compound holds.

VOICES +15 (279 total): solarhum, dotclock, drivefail, neontube (dead-
tech); fretless, harmonica, rubboard, pennywhistle (acoustic); gamelan,
ronroco, bawu (world); fxrise, glassdrop, ghostpad, crushlead (experimental).

NEW VIBES: SOLAR CHURCH (solarhum + gamelan hymn, faith rebuilt on the
grid), BAYOU FUNERAL (harmonica + rubboard, the second line), MOUNTAIN
PASS (bawu + pennywhistle, the way through), GHOST FREQUENCY (ghostpad +
drivefail, the station nobody broadcasts from).

## GRAVEYARD: round 7 song-2 versions
- REDS s2: `REDS:{root:43,wave:'sawtooth',kick:[0,4,8,12],bass:[0,3,7,10],hat:[0,2,4,6,8,10,12,14],scale:[0,1,4,6,10],inst:{b:'wobblebass',l:'acidsquelch'},kit:{k:'punchk',h:'clickh'},mel:'drive16',swing:0,klay:'bassrise'}`
- BLUES s2: `BLUES:{root:52,wave:'sine',kick:[0,8],bass:[0,7],hat:[8],scale:[0,2,4,7,9],inst:{b:'choralpad',l:'musicsaw'},kit:{k:'thud',h:'shakerh'},mel:'longs',swing:0,klay:'melody'}`
- ANARCHISTS s2: `ANARCHISTS:{root:57,wave:'sawtooth',kick:[0,4,8,12],bass:[0,3,6,10,12],hat:[0,2,4,6,8,10,12,14],scale:[0,3,5,6,10],inst:{b:'wobblebass',l:'acidsquelch'},am:'thunderdrum',kit:{k:'punchk',h:'sizzle'},mel:'drive16',swing:0,klay:'bassrise'}`
- NETWORK s2: `NETWORK:{root:60,wave:'sine',kick:[0,8],bass:[0,4,7,12],hat:[2,6,10,14],scale:[0,2,4,7,9,11],inst:{b:'choralpad',l:'fmbell2'},kit:{k:'thud',h:'tight'},mel:'seed8',swing:0,klay:'melody'}`
- REMNANTS s2: `REMNANTS:{root:43,wave:'sawtooth',kick:[0,4,8,12],bass:[0,7],hat:[4,12],scale:[0,1,3,7,8],inst:{b:'transformer',l:'breaker'},am:'thunderdrum',kit:{k:'boom',h:'tight'},mel:'call',swing:0,feel:'half',klay:'drums'}`
- 8 KILLED VIBES preserved in prior roster (see part 58 roster block).


## PART 60: ROUND 8 (mm) + VOICES TO 294 (Paolo 7/4/26)
Song2 down: REDS, BLUES, ANARCHISTS, NETWORK, REMNANTS (remade ver8).
Vibes graveyarded for good: MOUNTAIN PASS, GHOST FREQUENCY.

Round 8 remakes (ver8):
- REDS -> RED INK: megabass under detunestab, freezerhum bed, the ledger
  bleeds.
- BLUES -> WATER RIGHTS: dan bau over vaporpad, worth fighting clean for.
- ANARCHISTS -> STREET FIRE: zurna over megabass, handclap crowd.
- NETWORK -> FREE TRIAL: hollowlead over sidechainpad, the first hit's
  always free; lie as gift.
- REMNANTS -> THE WALL: cornet call over megabass, scanline buzz.

VOICES +15 (294 total): cellring, scanline, reboot, freezerhum, megabass
(dead-tech); cornet, handclap2, bouzouki (acoustic/world); zurna,
kalimba2, dan_bau (world); vaporpad, sidechainpad, detunestab, hollowlead
(experimental).

NEW VIBES: MIDNIGHT DINER (cornet + cell ring, the all-night booth),
ATHENS BURNING (bouzouki + zurna, the square on fire), FROZEN AISLE
(freezerhum + scanline, the store that still hums), SAIGON RAIN (dan bau
+ kalimba, the monsoon memory).

## GRAVEYARD: round 8
- REDS s2: `REDS:{root:43,wave:'sawtooth',kick:[0,8],bass:[0,3,7,10],hat:[2,6,10,14],scale:[0,1,4,6,10],inst:{b:'fretless',l:'drivefail'},am:'dotclock',kit:{k:'boom',h:'clickh'},mel:'call',swing:0,feel:'half',klay:'stabs'}`
- BLUES s2: `BLUES:{root:52,wave:'sine',kick:[0,8],bass:[0,4,9],hat:[6,14],scale:[0,2,4,7,9],inst:{b:'solarhum',l:'pennywhistle'},kit:{k:'thud',h:'shakerh'},mel:'call',swing:0.15,klay:'melody'}`
- ANARCHISTS s2: `ANARCHISTS:{root:59,wave:'square',kick:[0,4,8,12],bass:[0,3,6,10,12],hat:[0,2,4,6,8,10,12,14],scale:[0,3,5,6,10],inst:{b:'wobblebass',l:'crushlead'},am:'fxrise',kit:{k:'punchk',h:'sizzle'},mel:'drive16',swing:0,klay:'bassrise'}`
- NETWORK s2: `NETWORK:{root:57,wave:'sine',kick:[0,8],bass:[0,4,7,12],hat:[2,6,10,14],scale:[0,2,4,7,9],inst:{b:'ghostpad',l:'gamelan'},kit:{k:'thud',h:'tight'},mel:'seed8',swing:0,klay:'melody'}`
- REMNANTS s2: `REMNANTS:{root:43,wave:'sawtooth',kick:[0,4,8,12],bass:[0,7,10],hat:[4,12],scale:[0,2,3,7,8],inst:{b:'fretless',l:'neontube'},am:'harmonica',kit:{k:'boom',h:'tight'},mel:'call',swing:0,feel:'half',klay:'drums'}`
- KILLED VIBES (MOUNTAIN PASS, GHOST FREQUENCY) preserved in prior roster.


## PART 61: ROUND 9 (mm) + HOMELESS s2 FIRST REMAKE + VOICES TO 309 (Paolo 7/4/26)
NETWORK s2 (FREE TRIAL) SURVIVED, canon. Song2 down: REDS, BLUES,
ANARCHISTS, REMNANTS, and HOMELESS (first time). HOMELESS joined
SONG2_VER. Vibes graveyarded for good: MIDNIGHT DINER, ATHENS BURNING,
SAIGON RAIN.

Round 9 remakes (ver9):
- REDS -> INTEREST RATE: crtbuzz over drone2, meterclick, the slow bleed
  of owing.
- BLUES -> CLEAN WATER: concertflute over airpad, the reward for the fight.
- ANARCHISTS -> GENERAL STRIKE: gutstring over megabass, sanxian bite.
- REMNANTS -> LAST STAND: ney war-cry over drone2, the final defense.
- HOMELESS -> TUNNEL KING: steeldrum over drone2, the court beneath the
  city, the King Hobo's warped regalia (was dulcimer dirge).

VOICES +15 (309 total): meterclick, sodahiss, crtbuzz (dead-tech);
tinwhistle, bottleneck, concertflute, gutstring (acoustic); sanxian, ney,
steeldrum (world); wineglass2, drone2, detunepluck, airpad, glasskeys
(experimental).

NEW VIBES: UNDERPASS CHOIR (glasskeys hymn over drone, the hidden
cathedral), DELTA BLUES (bottleneck slide + gutstring, the crossroads),
ISTANBUL NIGHT (ney + sanxian, the bazaar after dark), CARNIVAL CRUISE
(steeldrum + tin whistle, the boat that never docks).

## GRAVEYARD: round 9
- REDS s2: `REDS:{root:43,wave:'sawtooth',kick:[0,4,8,12],bass:[0,3,7,10],hat:[2,6,10,14],scale:[0,1,4,6,10],inst:{b:'megabass',l:'detunestab'},am:'freezerhum',kit:{k:'punchk',h:'clickh'},mel:'drive16',swing:0,klay:'stabs'}`
- BLUES s2: `BLUES:{root:50,wave:'sine',kick:[0,8],bass:[0,5,9],hat:[4,12],scale:[0,2,4,7,9],inst:{b:'vaporpad',l:'dan_bau'},kit:{k:'thud',h:'shakerh'},mel:'longs',swing:0.1,klay:'melody'}`
- ANARCHISTS s2: `ANARCHISTS:{root:58,wave:'sawtooth',kick:[0,3,6,8,11,14],bass:[0,4,7,11],hat:[0,2,4,6,8,10,12,14],scale:[0,1,4,6,10],inst:{b:'megabass',l:'zurna'},am:'handclap2',kit:{k:'punchk',h:'sizzle'},mel:'call',swing:0.3,klay:'bassrise'}`
- REMNANTS s2: `REMNANTS:{root:43,wave:'sawtooth',kick:[0,4,8,12],bass:[0,7,10],hat:[4,12],scale:[0,2,3,7,8],inst:{b:'megabass',l:'cornet'},am:'scanline',kit:{k:'boom',h:'tight'},mel:'call',swing:0,feel:'half',klay:'drums'}`
- HOMELESS s2: `HOMELESS:{root:43,wave:'sine',kick:[0],bass:[0,10],hat:[8],scale:[0,3,5,7,10],inst:{b:'drone',l:'dulcimer'},kit:{k:'thud',h:'wood'},mel:'longs',swing:0,klay:'melody'}`
- KILLED VIBES (MIDNIGHT DINER, ATHENS BURNING, SAIGON RAIN) preserved in prior roster.


## PART 62: FACTION SOUND DIRECTIONS, LOCKED CANON (Paolo 7/4/26)
Paolo is pausing active music judging (can always return). Before pausing
he locked the GENRE/INSPIRATION target for every faction's sound. These
are CREATIVE DIRECTION, his call, now canon. All future faction music
(song1, song2, kill layers, ambient) must serve these. Claude produces
toward them, never overrides them.

FACTION SOUND BIBLE (locked):
- REDS -> capitalistic country-core. Patriotic, anthemic, flag-waving
  country with a hard capitalist edge. Think stadium-country meets a
  stock-ticker. Proud, loud, for-profit.
- BLUES -> radio pop. Clean, hooky, mainstream contemporary pop. The
  environmentalist idealists as a polished radio single.
- ANARCHISTS -> ska-punk. Upstroke offbeat guitar + punk aggression +
  horns. Fast, brass-stab, mosh energy.
- COLORFUL -> slightly-off camp / drag-race / gay-club. Ballroom, high
  energy, glittery, knowingly a little off-kilter and fabulous.
- CHURCH -> church choir music. Full SATB choir, hymnal, sacred. The
  cadence work already done (I-IV-V-I) stays; push real choir voices.
- NETWORK -> apocalyptic tech-bro. Polished startup-launch synth over
  something quietly wrong. The keynote before the world ends. Clean lie.
- TRADES -> country + Mexican. Norteno/Tejano meets American country.
  Accordion, bajo sexto, working-hands music, border-blend.
- CARAVANS -> Fallout New Vegas / older country. Dusty mid-century
  American country and western, radio-western, wasteland-Americana.
- VOLUNTEERS -> jazz-core. Jazz harmony and swing with a driving core.
  Upright bass, brushed kit, horns, warm and human.
- REMNANTS -> militaristic parade, imposing. Marching band, snare rolls,
  brass fanfare, martial and heavy. The boot and the banner.
- CARTEL -> evil Team Rocket (Pokemon) vibes. Cartoonish-menacing,
  slinking villain theme, comedic-sinister, that prowling minor-key
  strut. Evil but with a wink.
- MOB -> casino-friendly. Rat-pack lounge, swing, warm brass, the floor
  of a working casino. Smooth, inviting, money in the air.
- HOMELESS -> instruments made from kitchen utensils. Junkyard/spoons/
  washboard/pots-and-pans percussion, found-object music, resourceful
  and human. The court that builds sound from trash.

VOICE PRODUCTION MANDATE: build voices that specifically serve these
targets so each faction can be scored true to genre. (This round's voice
batches below are aimed at these directions.)


## PART 63: GENRE-VOICE PRODUCTION + ROUND 10 toward the BIBLE (Paolo 7/4/26)
With the Faction Sound Bible locked (Part 62), 30 new voices built THIS
round specifically to serve those genres (338 total). Also ran the "mm"
verdict: REDS/BLUES/ANARCHISTS s2 remade (now aimed at their locked
genre), UNDERPASS CHOIR/ISTANBUL NIGHT/CARNIVAL CRUISE graveyarded.

GENRE VOICES (batch 15+16):
- country/REDS/TRADES/CARAVANS: pedalsteel, twanggtr, fiddle, bajosexto,
  mariachitrumpet.
- pop/BLUES: popsynth, popbell, discohat, discostring.
- ska-punk/ANARCHISTS: skabrass, skaskank.
- choir/CHURCH: choirsop, choirbass (SATB fill).
- tech-bro/NETWORK: techbro, launchpad.
- jazz/VOLUNTEERS: jazzride, uprightjazz, jazzsax, brushkit, loungevibes.
- casino/MOB: ratpackbrass, casinobell.
- villain/CARTEL: villainbrass, pizzsneak, vibraslapv.
- kitchen/HOMELESS: potlid, spoonclack, panbang, jugbass, glassjar,
  glassjar.

ROUND 10 remakes (toward bible):
- REDS -> capitalistic country-core: twang guitar + pedal steel, anthemic.
- BLUES -> radio pop: popsynth + popbell, clean hooky major.
- ANARCHISTS -> ska-punk: skank upstroke + ska brass stabs, offbeat.

NEW VIBES (genre auditions): HONKY TONK HEAVEN (pedalsteel + fiddle,
country), LAST CALL LOUNGE (jazzsax + lounge vibes, the MOB/VOLUNTEERS
lane), TEAM ROCKET STRUT (villainbrass + sneak pizz, CARTEL's evil wink),
POTS AND PANS PARADE (potlid + jug bass + spoons, HOMELESS kitchen-kit).

## GRAVEYARD: round 10
- REDS s2: `REDS:{root:43,wave:'sawtooth',kick:[0,8],bass:[0,3,7,10],hat:[2,6,10,14],scale:[0,1,4,6,10],inst:{b:'drone2',l:'crtbuzz'},am:'meterclick',kit:{k:'boom',h:'clickh'},mel:'call',swing:0,feel:'half',klay:'stabs'}`
- BLUES s2: `BLUES:{root:52,wave:'sine',kick:[0,8],bass:[0,4,9],hat:[6,14],scale:[0,2,4,7,9],inst:{b:'airpad',l:'concertflute'},kit:{k:'thud',h:'shakerh'},mel:'call',swing:0.15,klay:'melody'}`
- ANARCHISTS s2: `ANARCHISTS:{root:57,wave:'sawtooth',kick:[0,4,8,12],bass:[0,3,6,10,12],hat:[0,2,4,6,8,10,12,14],scale:[0,3,5,6,10],inst:{b:'megabass',l:'gutstring'},am:'sanxian',kit:{k:'punchk',h:'sizzle'},mel:'drive16',swing:0,klay:'bassrise'}`
- KILLED VIBES (UNDERPASS CHOIR, ISTANBUL NIGHT, CARNIVAL CRUISE) preserved in prior roster.


## PART 64: ROUND 11 toward BIBLE + VOICES TO 353 (Paolo 7/4/26)
BLUES s2 (radio pop) SURVIVED. REDS + ANARCHISTS s2 remade toward their
locked genres from fresh angles. Genre vibes all down, graveyarded:
HONKY TONK HEAVEN, LAST CALL LOUNGE, TEAM ROCKET STRUT, POTS AND PANS
PARADE.

Round 11 remakes (bible-aimed):
- REDS -> stadium capitalist country: banjo5 roll + dobrowail lead over
  rockabass, anthemic swagger.
- ANARCHISTS -> ska-punk: punkchord drive + trumpetstab horns over
  rockabass, offbeat mosh horns.

VOICES +15 (353 total): banjo5, honkytonk, dobrowail, rockabass, surfgtr
(country/rockabilly); punkchord, trombone, trumpetstab (ska-punk horns);
hammondperc, clavfunk, wahguitar (funk); congaroll, timbale (latin);
vegasorgan, slotwin (casino).

NEW VIBES: STADIUM ANTHEM (dobrowail + banjo, REDS country lane), PIT
HORNS (trumpetstab + punkchord, ANARCHISTS ska lane), FUNK THE SYSTEM
(clavfunk + wah, COLORFUL/funk lane), HIGH ROLLER (vegasorgan + slotwin,
MOB casino lane).

## GRAVEYARD: round 11
- REDS s2: `REDS:{root:45,wave:'triangle',kick:[0,4,8,12],bass:[0,7,10,12],hat:[2,6,10,14],scale:[0,2,4,7,9],inst:{b:'uprightjazz',l:'twanggtr'},am:'pedalsteel',kit:{k:'boom',h:'tight'},mel:'call',swing:0.1,klay:'stabs'}`
- ANARCHISTS s2: `ANARCHISTS:{root:54,wave:'square',kick:[0,4,8,12],bass:[0,4,7,10,12],hat:[2,6,10,14],scale:[0,2,4,5,7,9],inst:{b:'uprightjazz',l:'skaskank'},am:'skabrass',kit:{k:'punchk',h:'tight'},mel:'drive16',swing:0.15,klay:'stabs'}`
- KILLED VIBES (HONKY TONK HEAVEN, LAST CALL LOUNGE, TEAM ROCKET STRUT, POTS AND PANS PARADE) preserved in prior roster.


## PART 65: ROUND 12 toward BIBLE + VOICES TO 368 (Paolo 7/4/26)
REDS + ANARCHISTS s2 remade again toward genre. Genre vibes down,
graveyarded: STADIUM ANTHEM, PIT HORNS, FUNK THE SYSTEM, HIGH ROLLER.

Round 12 remakes:
- REDS -> outlaw country capitalism: telecaster twang + steel guitar over
  outlaw bass, Nashville-with-a-briefcase.
- ANARCHISTS -> full ska-punk: crunch power chords + fat brass + gang
  vocals over doghouse bass, ska hat offbeat.

VOICES +15 (368 total): telecaster, outlawbass, harmonicawail,
countrypiano, steelguitar (country); gangvocal, offbeatorgan, dubskank,
fatbrass, crunchpower, skahat (ska-punk); rimshotr, washboard2 (roots);
mutetrumpet, doghouse (jazz/rockabilly).

NEW VIBES: OUTLAW COUNTRY (telecaster + harmonica, REDS lane), TWO TONE
RIOT (offbeat organ + fat brass, ANARCHISTS ska lane), JUG BAND STOMP
(harmonica + washboard, roots), SPEAKEASY SWING (mute trumpet + country
piano, MOB/VOLUNTEERS lane).

## GRAVEYARD: round 12
- REDS s2: `REDS:{root:45,wave:'triangle',kick:[0,4,8,12],bass:[0,7,10,12],hat:[2,6,10,14],scale:[0,2,4,7,9],inst:{b:'rockabass',l:'banjo5'},am:'dobrowail',kit:{k:'boom',h:'tight'},mel:'call',swing:0.1,klay:'stabs'}`
- ANARCHISTS s2: `ANARCHISTS:{root:54,wave:'sawtooth',kick:[0,4,8,12],bass:[0,4,7,10,12],hat:[2,6,10,14],scale:[0,2,4,5,7,9],inst:{b:'rockabass',l:'punkchord'},am:'trumpetstab',kit:{k:'punchk',h:'tight'},mel:'drive16',swing:0.12,klay:'stabs'}`
- KILLED VIBES (STADIUM ANTHEM, PIT HORNS, FUNK THE SYSTEM, HIGH ROLLER) preserved in prior roster.


## PART 66: DUAL-RANKING + VIBE CATEGORIES + VOLUME LAW (Paolo 7/4/26)
Two systems Paolo wants ground-laid now, to build on continuously later.

### 1. DUAL-RANKING SYSTEM (individual tier + vibe category pools)
Every song (faction song1/song2 AND vibe loops) gets TWO independent
pieces of metadata Paolo controls:
(a) INDIVIDUAL RANK: an ordered best-to-worst tier list. Each song gets a
    position/tier (S/A/B/C or a raw ordering). This is the "which songs
    are strongest" list.
(b) VIBE CATEGORY: one or more category tags per song. The game POOLS
    from a category based on the moment's vibe, then can weight the pool
    pick by individual rank (best songs surface more often). So a song
    lives in a category bucket AND carries a quality rank inside it.
Result: at runtime the game says "I need a TENSION-vibe track" -> pulls
the TENSION pool -> picks weighted toward higher individual rank. Songs
are reusable across categories (a song can be tagged multiple vibes).

PRELIMINARY VIBE CATEGORIES (Claude's starter set, Paolo refines/renames,
[PENDING Paolo's call] on final list): 
- TENSION (pre-fight, stalking, the Amalgamation near)
- COMBAT (active fight)
- TRIUMPH (win, clear, level up)
- DESOLATION (empty world, travel, loss)
- HEARTBEAT (city-builder base, calm management)
- REVELATION (story beat, truth surfacing)
- MENACE (faction-hostile ambient, villain presence)
- FESTIVAL (Colorful/Mob/celebration, up-tempo social)
These are starters only. Paolo owns the final taxonomy and every
assignment.

### CODE PLUMBING (built this turn, ready to fill):
Two new fields flow through the ONE song object and the studio store:
- `tier`: string ('S'|'A'|'B'|'C'|'') , Paolo sets per song. Default ''.
- `cats`: array of category tags, e.g. ['TENSION','MENACE']. Default [].
Stored per song key in MUS (tiers/cats maps), persisted to localStorage,
exported in the verdict sheet. A runtime helper MUS.pool(category) returns
songs in that category sorted by tier so combat/scene code can pull a
weighted pick. The studio UI hooks are [PENDING Paolo's call] on exact
layout, but the DATA + pool function exist now so nothing blocks later.

### 2. MASTER VOLUME-BALANCE LAW (flagged, not yet executed)
Paolo: some songs are volumized too hot, ears bleeding, not because they
sound bad but because per-song LEVELS are uneven AND the whole music bed
must sit correctly against the GAME's SFX bus later. LOCKED as a required
late pass: RE-VOLUMIZE every song's PARTS (kick/bass/lead/hat/pad per-voice
gains) to a consistent reference level, then balance the music master
against the SFX master so they work together. Until that pass, loud songs
are a KNOWN mixing issue, NOT a composition verdict. Do not confuse a
volume problem with a bad song. [PENDING execution, late-stage audio mix.]


## PART 67: ROUND 13 + VOICES TO 383 (Paolo 7/4/26)
REDS + ANARCHISTS s2 remade toward genre. Vibes graveyarded: OUTLAW
COUNTRY, TWO TONE RIOT, JUG BAND STOMP. (SPEAKEASY SWING survived.)

Round 13 remakes:
- REDS -> bright anthemic country capitalism: sixstring strums +
  hankwilliams lead over upright slap, saloon piano fills, proud major.
- ANARCHISTS -> horn-driven ska-punk: horn section + shout chorus over
  upright slap, dropkick energy, ska guitar offbeat.

VOICES +15 (383 total): resonator, sixstring, hankwilliams, pickscrape,
fiddlereel, saloonpiano, banjopluck (country); hornsection, skaguitar,
dropkick, shoutchorus (ska-punk); uprightslap, accordionpush (roots);
trainbeat, sousaphone (parade/roots).

NEW VIBES: NASHVILLE GOLD (sixstring + hank, REDS), SKANK CITY (ska
guitar + horns, ANARCHISTS), PARADE GROUND (sousaphone + horns, REMNANTS
parade lane), BORDERTOWN (accordion + fiddle, TRADES country-mexican lane).

## GRAVEYARD: round 13
- REDS s2: `REDS:{root:45,wave:'square',kick:[0,4,8,12],bass:[0,7,10],hat:[2,6,10,14],scale:[0,2,4,7,9],inst:{b:'outlawbass',l:'telecaster'},am:'steelguitar',kit:{k:'boom',h:'tight'},mel:'call',swing:0.12,klay:'stabs'}`
- ANARCHISTS s2: `ANARCHISTS:{root:54,wave:'sawtooth',kick:[0,4,8,12],bass:[0,4,7,10,12],hat:[2,6,10,14],scale:[0,2,4,5,7,9],inst:{b:'doghouse',l:'crunchpower'},am:'fatbrass',kit:{k:'punchk',h:'skahat'},mel:'drive16',swing:0.14,klay:'stabs'}`
- KILLED VIBES (OUTLAW COUNTRY, TWO TONE RIOT, JUG BAND STOMP) preserved in prior roster.

---
title: BOHEMIA — Combat: Dead Eye Dial, Resolution, Facing & Death Laws
bubble: bohemia
tags: [bohemia, combat, dead-eye-dial, laws, facing, death-shuffle, pacifist]
sources: [archive/projects/bohemia-the-game/bohemia-gdd-v3.md, archive/projects/bohemia-the-game/bohemia-gdd-v4.md, archive/projects/bohemia-the-game/bohemia-gdd-v5.md, archive/projects/bohemia-the-game/bohemia-addendum-combat-resolution-7-1-26.md, archive/projects/bohemia-the-game/bohemia-addendum-pacifist-path-law-7-10-26.md, archive/chats/2026-07-03_faction-sound-bible-factory-law-combat-facing-rules-locked-7.md, archive/chats/2026-07-02_death-shuffle-n-freeze-fix-sprites-in-combat-7-3-26.md]
updated: 2026-12-05
---
# BOHEMIA — Combat: Dead Eye Dial, Resolution, Facing & Death Laws
> Turn-based, cover-based, on the 120 BPM beat; your arm IS the aiming needle; nothing hurts you before the dial, and power is loud and safe.

## Lineage
- Reference: **Rogue Fable 4** (fast/slow oscillation, skill over stats, near-constant motion). North star (7/1): "Steal RF4, beat it with guns + 120 BPM."
- v2 had an "oscillating arrow" in a 180° arc; GDD v3 replaced it with the Dead Eye Dial.
- Combat is a popup overlay on the persistent world grid, no screen transition. "hardcore-lethal but always fair; casual enough to play one-handed on the bus."

## The Dead Eye Dial (GDD v3)
- The dial is the character's ARM holding the weapon in 3/4 iso, pivoting at the shoulder: a needle sweeping a pattern; fire when it lines up on center of mass. Right-handed; pistol/SMG one arm, shotgun/rifle two arms. Static wedge with kill/vital/hit zones; reticle; faint ghost fan.
- **Two Absolute Rules:** (1) "The game never punishes the player for taking their time" (fair-shot slowdown near center); (2) "Difficulty comes from pattern shape and speed — never cheap tricks" (no per-frame jitter; wounded = shake, never speed).
- **52 patterns**, natural tiers 1–4. No metronome sine sweeps; center never a resting home. Deleted forever: **orbit**, **pulse2**. **avalanche** flagged (0% center measured 7/3).
- **Five packages:** EASY (hand-picked 9: snap, pingpong, heartbeat, snapcenter, crawl, cascade, comet, tick, sway; 19% slower), NORMAL (1–2), HARD (1–3), VERY HARD (2–4), **BOHEMIAN** (3–4, "named for the game. The ceiling"). ARC_MULT 1.11 (zones 11% larger globally).
- 7/3 sim (300 trials/pattern/package): EASY 78% → BOHEMIAN 33% hit; flagged EASY-shape betrayal (stagger/hook/hitch), never-hard trio (feint/lurch/piston), easier-held trio (crawl/static/flutter2). Re-tiers [PENDING Paolo].
- Built mechanics: greed meter (hold fire = 2x speed for XP multiplier, no death penalty), follow-up reward, execution window, wound tremor + red heartbeat vignette.
- Killshot moment: clean or cinematic with 5 cameras — SHARP, HAMMER, CINE-FOLLOW, ORBIT, X-RAY; layers HELD BREATH, CHAIN, LAST STAND ("AREA CLEAR").

## Combat Resolution Model (LOCKED CANON 7/4, Paolo)
- **NO DAMAGE BEFORE THE DIAL, ever.** Popping breaks cover but never costs HP.
- **MISS:** turn ends, return fire lands (the only thing that damages you).
- **HIT:** damage, clean turn end, no return fire.
- **VITAL:** damage + 2-turn stun (no stun-lock: can't refresh until the target gets a full turn back), chain continues.
- **KILL:** KILL_DMG=100 through armor — NOT an instakill flag; bosses/robots can survive; the kill arc ALWAYS buys the clean turn. "Power is loud and safe."
- Killshot chain = ONE action ("8 perfect kills = 1 turn").
- Bad pop-out into exposed guns resolves the enemy shot FIRST, then the dial opens.

## Cover-Stance Facing Math (LOCKED 7/4)
- Facing = weighted threat vote, not a head count: range weight **1/(0.15 + distT)** (point-blank ~6.7x); melee/charger up to 4x as it closes; **EXPOSURE is the gate** (if anyone has a clean line, only exposed enemies vote; fully covered = face the fullest 180° window). 8-way snap; locks at turn start (the "spin bug is dead"). Demo spawns roll five layouts: oneside, twoside_opp, twoside_adj, cluster_flank, ring.

## Death & body laws (7/2–7/3)
- **RANDOMIZED DEATH SHUFFLE LAW (Paolo 7/3):** "A death is NEVER tied to the facing. Two southwest-facing shooters must not die the same way." Each look bakes THREE falls (one east-side knock, one west-side, one wild from NE/E/SE/SW/W/NW); the dial rolls at kill time. N and S were never options.
- N-family freeze fix: N/NE/NW enemies never fell because `hsReset` stored the remapped direction.
- **SAME-SIZE HUMAN LAW:** every human renders from the same 112 art at the same scale; the shooter is exactly as big as the target.
- Bullet wounds, blood pools, corpse holes; corpses persist on the DECAL layer (corpse-delta permadeath). "guys go down wounded and crawl instead of just dying" (7/24).
- Enemy sprite factory: 8 randomized-tint looks with idle, cover, stagger, firing, death frames.
- Ragdoll/gun laws in [[bohemia-rig-and-animation-laws]].

## Pacifist Path Law (LOCKED 7/10)
- "A full pacifist playthrough must be possible from start to finish ... BUT pacifist does NOT mean safe."
- Requires: a run-away button; a dodge/evade mini-game (the peaceful counterpart to the dial); non-lethal routes for every major confrontation. Mercy is harder (Undertale), multi-solution (Deus Ex).

## Open / research
- Multi-enemy dial: rotating wedge / per-target tab / positional cone [PENDING].
- Turn-shell adoptions (telegraphs, overwatch cones, range bands, decal-surface kills quieter on the ledger, silhouette zones) [PENDING].
- Juice menu A–H (beat-breathing world, floor pulse, muzzle+casing, return-fire cracks, low-HP heartbeat, hit-stop, greed desaturation, kill echo). Paolo thumbs-upped "A BREATHE." Paolo on shell litter: "these aren't two separate worlds. They have to be the same world."
- Perks/abilities catalogued not built: invincible run to cover, move 2 + shoot, auto-killshot (mana), see next move; vital stun 3 turns. One mana bar = time dilation.
- Health: one combined Valheim-style health/stamina bar; wounds take days.

## Related
- [[bohemia-rig-and-animation-laws]]
- [[bohemia-time-and-persistence-laws]]
- [[bohemia-endgame-and-endings]]
- [[bohemia-music-laws]]

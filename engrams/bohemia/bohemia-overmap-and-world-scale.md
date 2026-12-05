---
title: BOHEMIA — Overmap, Vegas Geography & World Scale Laws
bubble: bohemia
tags: [bohemia, overmap, procgen, vegas, world-scale, laws]
sources: [archive/projects/bohemia-the-game/bohemia-gdd-v5.md, archive/projects/bohemia-the-game/bohemia-overmap.md, archive/projects/bohemia-the-game/bohemia-addendum-vegas-geography-7-4-26.md, archive/projects/bohemia-the-game/bohemia-addendum-valley-scale-law-7-6-26.md, archive/chats/2026-07-04_overmap-complete-logistics-3-currencies-locked-7-6-26.md]
updated: 2026-12-05
---
# BOHEMIA — Overmap, Vegas Geography & World Scale Laws
> A procedural but real Las Vegas on a 96x96 grid, every cell a neighborhood, frame-locked COMPLETE on 7/6/26 after a long verdict marathon: 86 tests, 200 seeds.

## Status
- Paolo **frame-locked** the building set 7/6: "complete for procedural generation and storyline purposes. No more building hunts." New buildings enter only if Paolo names them or a storyline demands them.

## The scale laws
- **Grid cell = the atom** (LOCKED 7/3): of position, ownership, change. Three layers per cell: GROUND, STRUCTURE (city-builder writes), DECAL (blood, scorch, corpses; consequence system writes; corpses are recorded:true). Persistent changes key `layer:x,y`.
- **Two clocks, one map:** grid position waits for the player; animation/ragdolls/dial run on the 120 BPM clock.
- **Valley Scale Law (LOCKED 7/6, revokes the 24m Slot Scale Law of 7/5):** 96x96 overmap = the whole valley; 1 cell = one neighborhood = 128x128 fine cells = 96m x 96m at 0.75m per fine cell ≈ one Pelican Town (16,384 tiles vs Stardew's 13,200). Valley ≈ 5.7 miles across, a 1:4 compression of the real 22.9-mile valley ("GTA's exact proven ratio"). Constants: TILE_FINE=128, TILE_M=96, CELL_M=0.75.
- History: 512 (true scale) was locked first, then research (Zomboid, CDDA, GTA, Stardew) + Paolo's **DENSE OVER VAST** law moved it to 128: "the world must be filled with content, never a cheap way to traverse an empty world."
- **Abstraction Law (LOCKED 7/6):** the overmap draws the CLASS of a neighborhood; the fine layer holds the REALITY. One house glyph = a housing neighborhood; a commercial cell = a parking lot with stores.
- **Continuous Walk Law (LOCKED + shipped 7/6):** one unbroken 12288x12288 fine world; walk end to end without surfacing. DROP IN is a camera change, not a load. Chunks 16x16, LRU 520, deterministic per seed. STREET RING LAW: built neighborhoods bounded by a 3-wide street band; adjacent rings = a shared 6-wide street.
- Gait: walk = 1 cell per footfall, 0.5s at 120 BPM, ~1.5 m/s; run = 2 cells per move.

## Skeleton (LOCKED)
- E+W borders = mountain rim (axis rollable per seed; solar + dam flip with it). 215 BELTWAY = snapped rectangle ring, 2 wide. I-15 = THE CENTRAL SPINE: square L, straight leg parallel to the Strip ~5 cells over, one 90° bend. US-95 through the SPAGHETTI BOWL (4x4 knot north of downtown). Three exit highways (NE, SW, S). 2–4 one-wide mountain passes.
- THE STRIP: absolutely stagnant, always N–S, 2 wide, fixed length, downtown at its north head, 2-deep resort buffer. The town MIRRORS around the I-15 per seed.
- Paolo's frustration that produced it: "I'm a little disappointed you keep fucking up the 15 and you're not incorporating it into the actual freeway system."

## Generation laws (all LOCKED, suite-tested)
- **ABSOLUTE 90-DEGREE LAW:** nothing runs diagonal, ever.
- FREEWAY WIDTH LAW (≤2 cells), FREEWAY CONNECTIVITY LAW (BFS from spine, no floating segments), PARALLEL SIDE-STREET LAW (frontage is hybrid real estate), COLLECTOR LAW (max building blob 24), GRADE SEPARATION (over/under by seed hash, sound-wall ticks), PASS PARALLEL LAW, PARKS/COMMERCIAL TOUCH STREET, COMPLEX LAW, NELLIS quadrant/corner laws.
- GENERIC CLEAR-SPOT NUDGER: one placement mechanism for everything (Factory Law applied); 200/200 seeds complete.
- QUALITY MAP 0..1 per tile, grounded in real Vegas (east side rough, Summerlin/Henderson good).

## The building set (census highlights)
- Water: Intake 3, treatment, aqueduct, 3 reservoirs, pump, reclaim plant, detention basins. Power: solar field (N band), 3 substations, battery farm, Hoover Dam cluster (Lake Las Vegas → Boulder City → dam → Lake Mead).
- Food: FARM district on every dead golf course (crop strips follow fairway ghosts); one course still alive held by the Karen community; real-grass parks = food ("FOOD OVER BMX" — the BMX render was approved work superseded by food math); THE GRANARY (dead grocery DC = seed stock + cold rooms = medicine vault).
- Fuel: CalNev (rail north) + UNEV (Apex) depots. Materials: Sloan quarry, Blue Diamond gypsum, warehouses, Apex landfill.
- Civic ruins: 3 fire stations, 2 police substations, CCDC jail, courthouse 2x1 with the County EOC (the mayor arc's physical seat).
- Memory: THE LIBRARY (analog, the counter-fortress) vs THE DATA FORTRESS. Voice: downtown radio station + rim antenna farm. Force: THE ARSENAL. Fabrication: Network robotics factory.
- Icons: monorail, Brightline, Boring Loop, Sphere, High Roller, Fremont canopy (exactly 2 cells), Welcome sign, the Strat (first arts-district block past the gridline), Luxor + night beam, Red Rock (a third of the west rim), Springs Preserve, UNLV 4x3 + CSN, Allegiant, speedway, convention center, chapels, exactly 5 locals casinos, trailer parks, Chinatown, swap meet, drive-in, cemetery, desert prison, Mt Charleston estates.

## The Underground (7 systems, UNDER toggle)
STORM tunnels (Homeless; real Vegas 600+ miles), SEWERS (all to the reclaim plant), BORING LOOP, AQUEDUCT, FIBER BACKBONE, THE DEEP TUNNEL (fortress → reclaim plant, the Amalgamation's body), DEAD FUEL PIPES.

## The KEY
- A layer tool: tap a row to isolate (rest dimmed 15%); coverage test guarantees every row matches a cell on every seed. Seeds future zoning/utility overlays. Later (7/24) Paolo describes it as "search 'show me every police station'."

## Pending
- Per-district fine templates; 4-way vs 8-way; run costs; fuel depot final name; tunnel walking; Luxor/resort looks; foothill dev; strip mirror confirm.

## Related
- [[bohemia-survival-economy]]
- [[bohemia-city-builder-and-succession]]
- [[graphics-pipeline]]
- [[bohemia-lore-world]]

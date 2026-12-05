---
title: BOHEMIA — City-Builder Model, Tier Ascent, Mayor Arc & Succession
bubble: bohemia
tags: [bohemia, city-builder, succession, mayor, tiers, signature-mechanic]
sources: [archive/projects/bohemia-the-game/bohemia-gdd-v4.md, archive/projects/bohemia-the-game/bohemia-addendum-citybuilder-model-7-1-26.md, archive/projects/bohemia-the-game/bohemia-addendum-building-tier-ascent-7-8-26.md, archive/projects/bohemia-the-game/bohemia-addendum-succession-and-bunkerguy-7-1-26.md, archive/projects/bohemia-the-game/bohemia-addendum-ios-storage-patent-research-7-2-26.md]
updated: 2026-12-05
---
# BOHEMIA — City-Builder Model, Tier Ascent, Mayor Arc & Succession
> You zone, society builds; act sets the ceiling, economy decides the skyline; and when you kill anyone, the city fights over the hole for decades.

## City-builder model (LOCKED shape, 7/1) — Pocket City 2 base
- **Zone, don't hand-place:** "not necessarily yourself, kinda like Fallout 4 but the society does it." You plan; the population is the labor.
- Everything needs road + power + water; daily upkeep; overbuild and you bankrupt.
- Three cities = three generations, each an upgrade tier on the last one's bones. Buildings gated by act.
- Shipping/logistics spine: train stations anchor main-quest progression; Act 1 barely moves goods, Act 3 runs rail.
- Every building type can anchor a quest. Everything can genuinely be rubble; the apocalypse texture is the default.
- Gut-punch fork [PENDING]: instant on payment (Pocket City) vs constructed over time by society (logistics sim).

## Building Tier Ascent (LOCKED 7/8)
- `current_tier = min(act_ceiling, economy_paid_tier)`. Act ceilings 1/2/3. One byte per building.
- Inside an act, spending lifts condition/quality; the next-tier sprite is act-locked.
- "Two Act-3 cities never look alike" — roguelite replay value "expressed in the skyline itself."
- Three texture states per asset (v2 §20): Apocalypse → Recovering → Slightly Modern Futuristic; blended borders; Cartel-siding degrades districts.

## The Mayor Arc (LOCKED shape)
- Rungs: TERRITORY (build where loved) → POPULAR MANDATE (~49% of factions FWU, Paolo's number) → MAYOR (governing).
- **Pseudo-mayor (LOCKED):** not elected, no office; "mayor" is what people call the family at the center of gravity. You inherit a FAMILY'S standing, not an office.
- Paolo: "city mode is the mode where you'll be able to see the territory that fucks with you."

## The Succession System — the SIGNATURE MECHANIC (LOCKED 7/1)
- Kill or remove anyone; nobody is plot-armored. The world runs a POWER STRUGGLE for the vacancy over real time (turns, even decades), resolved on LOD forward-compute.
- Why it's Bohemia's: Warner Bros' Nemesis patent runs through 2036 and is a fast-combat toy; Bohemia has TIME for consequence to compound — a whole society reorganizing, driven by economics and roles, not grudges.
- Architecture: roles not NPC pointers (Bethesda alias); vacancy = contested event with a winner; the fold makes it echo 100 years.
- Anti-soft-lock: fallback path + graceful closed-state; "the kill-everything endpoint" (the world runs out of people to send) is the same system.
- Paolo was interested in **self-patenting** it (provisional + real patent attorney; 7/2 research on the Nemesis patent public record).

## Related
- [[bohemia-survival-economy]]
- [[bohemia-dynasty-and-acts]]
- [[bohemia-overmap-and-world-scale]]
- [[graphics-pipeline]]

---
title: File Size, Storage Caps and the Fixes
bubble: workflows
tags: [workflows, storage, file-size, limits, github, chunking]
sources: [archive/chats/2026-07-07_tile-pipeline-hd-repo-master-loop-wired-7-8-26.md, archive/chats/2026-07-16_graphics-chat-file-size-issue.md, archive/chats/2026-07-16_graphics-chat-restart.md, archive/chats/2026-07-17_bohemia-github-launch-strategy.md, archive/routines/]
updated: 2026-12-05
---
# File Size, Storage Caps and the Fixes
> Every era of Bohemia ran into a size wall: chat context, Project storage, upload limits, GitHub's 25 MB door, then the published site's 900 MB cap.

## The walls, in order
1. **Chat context**: graphics chat exploded (7/14-7/16). Fix: handoffs, then Claude Code. See [[chat-handoff-protocol]].
2. **Claude Project storage**: tile repo hit the cap on 7/7 -> separate "Bohemia Graphics" project + one-alpha law. By 7/16 the project was at **91%**; culprit the 1,854 KB VERDICTS MASTER. Fix: 98 files consolidated into 5 bundles (LAWS MASTER 176 KB, VERDICTS MASTER 1,854 KB, ENGINE MASTER 92 KB, purity gate, manifest = 2.07 MB); verdicts move to session-only, only laws + engine (~250 KB) stay.
3. **Per-upload limits**: the 172 MB HD tile repo split into four ~45 MB parts, re-uploaded each tile session. Paolo: "I think it's too fat to be hosted in the project, which is why we have to host it in the sessions dumbass."
4. **The alpha itself**: single HTML file with all 8,674 tiles as 28px copies: 31 MB, still loads on iPhone.
5. **GitHub web upload 25 MB per file**: `bohemia_chunk.py` ("carry any file through a 25MB door"). Batch commits failed; one file at a time worked. Paolo refused a rechunk to 25 files: the original 17 worked.
6. **Published site cap 900 MB** (Nov 2026): "THE SITE IS AT 894 OF 900 MEGABYTES: every picture lands as light as it can"; PLUMBER lanes trim; "make room in your own files, never someone else's".
7. **iPhone memory budget**: crashes after two fights (12/1); rule 507 gate on memory climb.
8. **Weekly token budget**: lanes stop when "the budget reads warning or rejected"; "Token efficient".

## Paolo's questions that drove the fixes
- "do you think the safest option is just to download everything and shit"
- "Does it take a lot of credits to update the zip every time or what?"
- "What if the HTML is too big will it be able to open up on my phone, am I able to put 100 200+ megabytes..."
- "before i upload what are project files i should delete because they no longer matter"

## Principles
- Heavy art lives outside the always-loaded context; carry light copies, keep masters as re-cut source.
- Manifest + md5 everything that moves.
- Never rechunk or rebuild when the existing way works.

## Related
- [[bohemia/tile-pipeline]]
- [[bohemia/github-and-repo]]
- [[chat-handoff-protocol]]
- [[tools-stack]]

---
title: Chat Handoffs, Restarts and Naming
bubble: workflows
tags: [workflows, handoff, chats, naming, context, recovery]
sources: [archive/chats/2026-07-06_code-review-and-handoff-process.md, archive/chats/2026-07-16_graphics-chat-restart.md, archive/chats/2026-07-16_graphics-chat-file-size-issue.md, archive/chats/2026-07-10_questbook-index-7-10-26.md, archive/chats/2026-07-17_bohemia-github-launch-strategy.md, archive/claude-memory.md]
updated: 2026-12-05
---
# Chat Handoffs, Restarts and Naming
> Before git, every Bohemia chat ended by writing a handoff and a carry zip, and the next chat started by pasting them back in. When a chat got too fat, it exploded, and Paolo paid for it in hours.

## Chat naming convention
- Topic + date in the title, often the date the chat was *handed to*: "Bohemia GD 6-26-26", "BGD 7-1-26 (2)", "Bohemian Blueprint 7-9-26", "questbook index 7-16-26", "Bohemia graphics 7-10-26".
- When a session locked big things, the title says so: "Depth law, rig law LOCKED, alpha 0.2 merge app 7-2-26", "Faction sound bible, factory law, combat facing rules LOCKED", "Overmap complete, logistics, 3 currencies LOCKED 7-6-26", "Tile pipeline, HD repo, master loop wired 7-8-26".
- First message often names the chat: "bohemia the game chat 7.10.26", "BOHEMIA GITHUB LAUNCH", "bohemia graphics chat".

## The handoff file (chat era)
- `BOHEMIA_HANDOFF_<date>.md` / "=== BOHEMIA HANDOFF 7/6/26 ===" with WHERE WE ARE, what is locked, what is next, open forks.
- Paired with a carry zip (`bohemia_carry_7_6_26.zip`) and the current alpha (`BOHEMIA_ALPHA_0_9.html`) uploaded as the first messages of the next chat.
- Canon split into `BOHEMIA_GDD_v#.md` rebuilds and `BOHEMIA_ADDENDUM_[TOPIC]_[date].md` offshoots; re-drop relevant addenda every session.
- Project knowledge (read-only `/mnt/project/`) held the core; outputs at `/mnt/user-data/outputs/`.

## The fuel gauge was killed (7/2/26)
Claude must never estimate or mention context fullness, never suggest wrapping into a new chat, no coloured status lines. Wrap / save / handoff only when Paolo says so.

## When a chat explodes (7/16 graphics)
- The 7/10-7/14 graphics chat hit the context ceiling. "Download all" did nothing ("when i press download all in the last chat nothing happened wtf is up with that").
- Paolo exported the dead chat as a **PDF**, uploaded it plus 113 files (`Claude_graphics_chat_7_16_26.zip`, 42 MB) plus the four HD repo parts. "IVE SPENT THE LAST THREE HOURS TRYING TO RECOVER."
- The new Claude kept answering "bohemia graphics chat isn't a command I can act on" and asking questions; Paolo: "IM NOT RUNNING A PROMPT I NEED YOU TO ORGANIZE THE CHAT THAT EXPLODED", "CAN WE JUST CONTINUE WHERE WE LEFT OFF", "BRO CAN YOU FORGET EVERYTHING RN. PLEASE".
- Recovery steps that worked: md5 manifest of everything uploaded, node-check every JS, run the test suite (83/0), list what is missing by name, reconcile the dead chat's last claims against disk, then patch from the last blessed build.
- This is the moment Paolo asked "Why does it have to be a zip? Why can't it just be a large file that automatically gets updated every time every turn?" and decided to move to Claude Code + GitHub. See [[bohemia/github-and-repo]].

## The three-chat relay (7/16-7/17)
Graphics chat makes master parts; questbook chat merges; a launch chat verifies (never rebuilds) and walks Paolo through laptop steps. Relay prompts were written for each.

## Loss-prevention laws (learned the hard way)
- Grep transcripts (`/mnt/transcripts/`) before any loss claim; Paolo's word about where something happened outranks a compaction summary.
- A deferred fix never happens; fix on discovery.
- Audit by number, not filename.
- Never trust a carried note over `ls`.
- Wrap zips glob the directory, then subtract; diff zip against disk every time.
- ZIP INCIDENT "third bite" at launch: manifest 534, zip 480.

## Claude Code era (July-Dec 2026)
- `00_START_HERE_NEXT_SESSION.md` at root, rewritten every session; `CLAUDE.md` read first.
- One `handoffs/<LANE>.md` per lane. At 700k tokens of context a lane writes its handoff and ends with **HANDOFF READY** (or says so on line one), and the coordinator reopens a fresh session.
- Never archive a running session with unpushed work.

## Related
- [[routines-system]]
- [[file-size-and-storage]]
- [[how-paolo-likes-claude-to-work]]
- [[bohemia/questbook]]
- [[blueprint/_index]]

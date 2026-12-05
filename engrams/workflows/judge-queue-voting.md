---
title: The Judge Queue (VOTE tab and verdict workflow)
bubble: workflows
tags: [workflows, voting, judging, ui, playbook, artifacts]
sources: [archive/artifacts/428bd7ab-ae18-4856-9c7b-e55c3378c18c/latest.html, archive/chats/2026-07-07_tile-pipeline-hd-repo-master-loop-wired-7-8-26.md, archive/routines/]
updated: 2026-12-05
---
# The Judge Queue
> One person judges everything on a phone; a fleet of AI sessions makes things. "The Judge Queue" artifact is Paolo's distilled playbook of how that loop finally worked.

## Where it came from
- July 2026: per-feature judge pages (tile judging GOOD / NOT IT / BAD CUT, music verdicts, terrain pickers). Eight separate judge pages became a maze.
- Paolo: "one central tab where everything that is new goes, where I vote on it." This became the **VOTE tab**; every lane ships with a **VOTE card** (rule 181: new music goes to VOTE first).
- Written up (fall 2026) as a private artifact "The Judge Queue: a playbook for building a personal assistant's UI around one human decider", no product names, no people, so it could be handed to another code bot (including free chat bots).

## The core idea
The human is not a user, the human is the **decider**. Every screen: show something unjudged; take one tap (up, down, comment) and make it leave; get the verdict back to the bot as a file.

## Voting rules
- One queue, one place, mixed kinds, newest first, same three controls.
- A vote consumes the item. Paolo: "after I vote on something it needs to stop presenting itself like I didn't just vote on it." Two memories: localStorage instantly, the registry permanently.
- A redo is a new id that quotes the kill: "REDONE. You killed this on [date] because: [their exact words]."
- Notes are rulings: a comment is the verdict, never ask for a confirming thumb.
- Unjudged goes stale, stale is dead; the bot never nags; the queue is never a debt.
- Two kinds: aesthetic (look, sound, line) and philosophical (a rule, a default the bot took).

## Registry
One JSON file (`items` + `verdicts`), bots append only, never edit another bot's object, humans never edit by hand. Items carry id, kind, lane, sha, made, title, why, show (image/audio), redoOf, said.

## Process rules that made the fleet work
One word starts a round; every sentence becomes a job; claim before you work; newest date wins; a rule without a machine check is not enforced; record exact words the same turn; re-read shared files right before writing; ship every round (a gate goes red if a bot's last cooked item is older than its last commit); reports lead with the thing.

## Related
- [[vamily-rules]]
- [[routines-system]]
- [[how-paolo-likes-claude-to-work]]
- [[art-style]]
- [[tile-pipeline]]

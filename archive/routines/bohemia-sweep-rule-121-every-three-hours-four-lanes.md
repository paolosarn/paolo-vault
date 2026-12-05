# Bohemia sweep (rule 121: every three hours, four lanes)

```json
{
 "routine_id": "trig_01YHN76SbxHruPKhZTsuWXNb",
 "agent_id": null,
 "name": "Bohemia sweep (rule 121: every three hours, four lanes)",
 "prompt_withheld": false,
 "enabled": false,
 "schedule": {
  "cron": "29 */3 * * *",
  "run_once_at": null
 },
 "created_at": "2026-10-17T21:47:46.752661Z",
 "updated_at": "2026-10-26T18:48:05.918021Z",
 "ended_at": null
}
```

## Prompt

Coordinator check-in (every three hours). Keep it short. Read git log on main since the last check-in. RULE 49b FIRST: `git fetch origin grok`; if the grok branch has pages in reference/library/grok/ that main lacks (git diff --no-renames --name-only --diff-filter=A origin/main origin/grok -- reference/library/grok), bring ONLY those added files onto main, stamp line 2 PASSED or FAILED FILTER, add them to GROK_INDEX.md, and put a NOTE on each running lane's board naming the passed pages that answer its rows (the model: records/BOHEMIA_GROK_THE_10_25_ANSWERS_BROUGHT_IN_AND_FILTERED_10_25_26.md). RULE 179 (done means he can see it): records/BOHEMIA_EVERYTHING_HE_ASKED_10_24_26.md counts a line DONE only when EYES has marked it SEEN in the live game; read EYES' marks, never the commits; every new thing he asks goes on the list as a new line the turn he says it. RULE 160: reopen the lane of every line not SEEN (one session per lane; check list_sessions first; never archive a running chat with unpushed work: check its status and branch first; a chat blocked on a permission prompt is archived and reopened at once). RULE 188: TUNING's stupid-move watch runs every round (many AUTO fights, every wrong move counted by class, rows on COMBAT's board, counts going down) and EYES watches five AUTO fights by eye; if TUNING or EYES is closed, open it on that. Rule 150: EYES plays every round, including ten fights in a row (173(e)), and re-checks the BUILT lines. Rule 181: new music goes to the VOTE tab first. Rule 154: no row waits on his vote. Rule 178: talk about everything as better now, never fixed for good. Keep three OPEN rows on every running lane. Archive a lane's chat once its round has ended and its work is on main. Never answer 'No response requested': every check-in ends with a status line, WHAT I NEED FROM YOU, the two-sentence bottom line and the two links.

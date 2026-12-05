# COMBAT FOUR: rule 480

```json
{
 "routine_id": "trig_01KRmzysMxkfrwcEvitCyGmJ",
 "agent_id": null,
 "name": "COMBAT FOUR: rule 480",
 "prompt_withheld": false,
 "enabled": false,
 "schedule": {
  "cron": null,
  "run_once_at": "2026-11-26T01:08:00Z"
 },
 "created_at": "2026-11-26T01:03:58.748409Z",
 "updated_at": "2026-11-26T01:08:55.147772Z",
 "ended_at": "2026-11-26T01:08:55.134018Z"
}
```

## Prompt

VAMILY. Rule 480 (Paolo 11/26, read it in VAMILY.md): a full sweep, improve what is already in the game before adding anything, frames never choppy. Rule 461(c) amended: never call a tool that waits for a tap. If your context is past 700k, write your handoff, push it, and end with HANDOFF READY.
YOUR ROUND: (1) FIRST the bug he feels, ask row 722 (PLUMBER 8): after the new game's wipe clears bohemia.rounds.v1, a won fight's LEAVE does not bring him back to the map (spoils, fight and the phone's fight mode stay up); bisected to de40825aa. Fix it at the root and keep it in THE WHOLE LOOP PLAYS. (2) Finish rule 478 on every gun: an empty gun cannot fire (the pocket gun too), guns refill from company stock after a fight, the card shows the rounds. (3) Rule 480(c) on your screens: every board from its first frame to LEAVE, auto combat, no hitch at the start or the end, on a slowed phone (390x844, CPU slowed 4x).

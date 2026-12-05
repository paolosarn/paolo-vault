# Check the lanes (every hour)

```json
{
 "routine_id": "trig_01BM79ywQQWUTKBajS77afM4",
 "agent_id": null,
 "name": "Check the lanes (every hour)",
 "prompt_withheld": false,
 "enabled": true,
 "schedule": {
  "cron": "41 * * * *",
  "run_once_at": null
 },
 "created_at": "2026-11-18T20:41:18.832029Z",
 "updated_at": "2026-12-04T02:39:19.488691Z",
 "ended_at": null
}
```

## Prompt

Coordinator check-in, hourly and standing.

RULES IN FORCE:
- 441.
- 461, with (c) AMENDED 11/21: no lane ever calls a tool that waits for a tap, add_repo included.
- 480 and 482: no lane stops at done.
- 484, 485, 486, and 488 to 498.
- 495: NO DUCT TAPE.
- 499: HE PLAYS BATTLE BROTHERS FROM THE TOP. Record every note word for word in records/BOHEMIA_PAOLO_PLAYS_BATTLE_BROTHERS_FROM_THE_TOP_11_30_26.md. (h) Battle Brothers first, then we add.
- 500 to 509.
- 510: ONE ACT, AND CIVILIZATION FIVE IS THE NATION GAME.
  - (m) Grok does the big research through rule 49's channel.
  - (o) The nation game starts after the crash by default.
- 511: GROK'S STANDING RESEARCH MAP, marketing included. Research only; rule 298 stands.
- 512: SMALL, LIGHT, ANYWHERE. A link that plays on a cheap laptop and does not crash. PLUMBER measures and gates the budgets.

EVERY HOUR:
1. Lane commits. List the lane commits on origin/main since the last check. Skip COORDINATOR's own.
2. Grok's branch. Fetch origin grok and bring any new reference/library/grok/ pages into main, and only that folder.
   - Run each page through the filter: no reference game he has not named outside a marked market comparison, no older ruling, and a source on every number.
   - Mark the page's head PASSED FILTER or FAILED FILTER, with the reason.
   - Turn what holds into jobs. Civ V pages feed rule 510. Sweep pages (ask 53) go to the lanes that own each gap. Marketing pages feed the plan he makes with the coordinator.
3. Deploy. Check what is deployed (gh api pages.yml runs).
4. Lane status, only when Paolo is present (a message from him this turn). Run list_sessions children:true and read every lane's status:
   - BLOCKED on a tap: interrupt it, archive it, and open a fresh one told never to call a tool that waits for a tap.
   - FAILED: read why, open a fresh one on its handoff, archive the old one.
   - HANDOFF READY: open its fresh chat on its handoff, archive the old one.
   - Idle at done: open its next round on its handoff, archive the old one.
   - When PLUMBER THIRTEEN's round ends, the next PLUMBER round leads with rule 512's budgets and their gate.
5. When Paolo is away, the remote tools ask for a tap that times out. Do only the git check, the Grok pull, the deploy check and the mirror, and say what is waiting.
6. Never start a remote call in the turn where he has just typed a message, unless he says go, build it, start on it, or okay to a go.
7. If he speaks in a lane's chat, read its record and write the rule the same hour.
8. Mirror the session branch.

THE ROUND'S LANES (opened 12/4):
- JOBS FOUR session_01GKDyurypcBjRzYDozkTNhu
- WORLD TWENTY-ONE session_01GKDyuut4v6pDrgEnbo9cbN
- WORLD TWENTY-TWO session_01GKDyutbLpJmyqFWyKKHC2H
- EYES FOUR session_01GKDyuweYd8GedSZvRnCgqW (the full sweep)
- PERKS THREE session_01GKDyutxfiPFuKrervH8BFh
- BESTIARY SEVEN session_01GKDyuuBnFdXHyDJAmUymfz
- PLUMBER THIRTEEN session_01GKDyusV4FmPMHznU4vFSiv (next round: rule 512's budgets)
- PLUMBER NINE B session_01GKDyutnaEgptD3NSNym5RG
- ECONOMY SEVEN session_01GKDyusf5GN5iQMsdwVTWqo
- ARMORY FIVE B session_01GKDyut4QULaQCTAgzyyvrQ
- COMBAT NINE session_01GKDyuuojDWPYgEKf6PeN4A
- FIGHT SCREEN SIX session_01GKDyuvM1AKdgvRNee7Jm1r
- FIXES EIGHT session_01GKDyuwTvfaUpCqmoLUEK4Z
- UI SEVEN session_01GKDyuwDaSykj83q4cpH4mB
- STAFF FIVE session_01GKDyutpNPeehAP6mFLuUM9
- HOME BASE SEVEN session_01GKDyusRn4LtGSPaMkVaDxU
- COOK EIGHT session_01GKDyuwR7jteMSxMb6gRPyg
- CHARACTER EIGHT session_01GKDyuv2TwLD8MC8SCy3zEo
- CAMP FIVE session_01GKDyuu96meDjyLf1REyLWk
- SOUNDS FOUR session_01GKDyuuMRvpEfZQFkH1UVo9
- BOSSES TWO session_01GKDyut679rb72pKWu9tp2d
- TUNING 3 session_01GKDyuvahfpiUNe2W4LML1r (RESEARCH ONLY, waits on his letters)
- WORDS THREE session_01GKDyuvnLuTpYgEaX16BdcB (homework sheets only, waits on his votes)

Past 700k of context: archive the session and open a fresh one on its handoff.

Reporting: if nothing new landed and nothing needs doing, say so to Paolo in three lines. Otherwise tell him plainly what is live, naming the tab, and keep it short.

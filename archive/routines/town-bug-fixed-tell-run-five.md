# Town bug fixed, tell RUN FIVE

```json
{
 "routine_id": "trig_018E3du9299dURChZRVhaQgn",
 "agent_id": null,
 "name": "Town bug fixed, tell RUN FIVE",
 "prompt_withheld": false,
 "enabled": false,
 "schedule": {
  "cron": null,
  "run_once_at": "2026-11-06T08:34:00Z"
 },
 "created_at": "2026-11-06T08:31:47.351634Z",
 "updated_at": "2026-11-06T08:34:22.988297Z",
 "ended_at": "2026-11-06T08:34:22.973407Z"
}
```

## Prompt

From the coordinator: the town-at-opacity-0 job I sent you is DONE, do not fix it again. Paolo hit it ('when I click on the settlement... it doesn't display the settlement') and the coordinator fixed it on main in 0e6e1cebe (BUILD 11/6j, VAMILY rule 414): the cause was not the camp fade-in but slices/bohemia_motion.js, whose loopOpenTown wrapper ran the town's grow twice (bohemia_real_places.js wraps the same door; the busy flag was per wrapper), the second grow saving the first's opacity 0 and landing on it. __ONE_MORPH_A_DOOR__ fixes it, and gates/the_town_shows_gate.js (10/0, reads the frame's computed opacity) holds it. Pull before your next push (your rebase will carry it), keep your rule 383 work on the town's picture, and if your own checks read the town by a tap, read its computed opacity too. Carry on.

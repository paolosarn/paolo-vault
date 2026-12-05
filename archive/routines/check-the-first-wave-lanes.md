# Check the first-wave lanes

```json
{
 "routine_id": "trig_01WPiSrwc3TEebw7pgSWJwqP",
 "agent_id": null,
 "name": "Check the first-wave lanes",
 "prompt_withheld": false,
 "enabled": false,
 "schedule": {
  "cron": null,
  "run_once_at": "2026-11-06T00:19:00Z"
 },
 "created_at": "2026-11-05T23:18:52.887562Z",
 "updated_at": "2026-11-06T00:19:20.150738Z",
 "ended_at": "2026-11-06T00:19:20.125944Z"
}
```

## Prompt

Coordinator check-in (rule 409 first wave): read COMBAT 8 (session_01GKDyut5j6JJSnLheRLXSa5), PLUMBER 4 (session_01GKDyuv7Evi2NBKwZqkUnwU) and WORLD 9 (session_01GKDyuvy5aE6BpLQXBx5kts) with get_session and their latest commits on origin/main. Unblock or steer any that are stuck; archive any that finished and verified; when one finishes, open the second wave in order (UI: 402 no scrolling, 397 weapon card, 383 town drawn whole; then CAMP with COMBAT MAPS 406; DIRECTION 408(e); DYNASTY lore 387/388/391; WORLD again for 409(c)), two or three lanes at a time. Re-arm this check-in about an hour out while lanes are running.

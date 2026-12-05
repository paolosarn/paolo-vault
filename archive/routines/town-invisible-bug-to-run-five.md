# Town invisible bug to RUN FIVE

```json
{
 "routine_id": "trig_01Rp98HgMz3peD51UjmiQqs6",
 "agent_id": null,
 "name": "Town invisible bug to RUN FIVE",
 "prompt_withheld": false,
 "enabled": false,
 "schedule": {
  "cron": null,
  "run_once_at": "2026-11-06T05:32:00Z"
 },
 "created_at": "2026-11-06T05:25:55.294919Z",
 "updated_at": "2026-11-06T05:32:19.208355Z",
 "ended_at": "2026-11-06T05:32:19.186381Z"
}
```

## Prompt

From the coordinator: one more job for this round, after your current step, because the settlement screen is yours and your rule 383 checks need the town visible. UI 8 measured on main (its commit ce14b1896, 11/6g): after loopOpenTown (the map's own door) the town's frame keeps opacity 0. The cause it names: the camp fade-in of THE MOMENTS BETWEEN (btwCampIn in slices/BOHEMIA_CITY_WORLD.html sets the shared frame's opacity to 0 and pointer events off, and a campIn moment that is cut or never finishes leaves it there); the phone turns to the town's face (LEAVE) over the map; taps still reach the invisible town (its frame keeps pointer events), so a checker that taps a town and reads its sheet passes while the player sees the map. UI 8 measured it the same with its own files blanked. FIRST find whether a player in a real browser meets it (make camp on the map, then walk into a town; also the boot path into the first town), not only the demo driver. If real: fix it at the root (a town's door always brings its frame to full opacity and ends any campIn moment cleanly, rule 405: one moment, one screen), and add a gate leg that reads the town frame's real computed opacity after its door, never a tap. CAMP THREE starts now on rule 406 (the camp moves onto the fight board) and may retire the camp fade-in: read its handoff block (handoffs/CAMP_THREE.md) before you change btwCampIn, and keep your fix to the town's door. Report it in your block and your final report.

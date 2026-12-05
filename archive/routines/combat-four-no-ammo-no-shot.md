# COMBAT FOUR: no ammo, no shot

```json
{
 "routine_id": "trig_019dHSb6aLp6XUrfsjUeBJcu",
 "agent_id": null,
 "name": "COMBAT FOUR: no ammo, no shot",
 "prompt_withheld": false,
 "enabled": false,
 "schedule": {
  "cron": null,
  "run_once_at": "2026-11-22T19:52:00Z"
 },
 "created_at": "2026-11-22T19:50:16.588528Z",
 "updated_at": "2026-11-22T19:52:12.353964Z",
 "ended_at": "2026-11-22T19:52:12.337513Z"
}
```

## Prompt

VAMILY. You are COMBAT FOUR. A bug he felt comes before the next inside: rule 478, his words: 'sometimes in auto combat one of my guys has a pistol in his pocket inventory and he's still shooting even though there's no ammo... did you not make sure that when the ammo says zero you can't even shoot anymore?'. The coordinator measured: the fight spends no ammo at all (engine/bohemia_stash.js says 'a fight's own ammo cost is COMBAT's'). Build it the Battle Brothers way: (a) every gun carries its own rounds (pick the counts from the Battle Brothers library and the real guns, realism first), each shot spends one, AT ZERO IT CANNOT FIRE by hand or on AUTO, and AUTO switches the man to his other weapon or fists; (b) only the weapon in his hands fires: a gun in his pocket or bag does nothing until swapped in, at Battle Brothers' swap cost; (c) after the fight his guns refill from the company's ammo stock (the stash's 'ammo'; ask ECONOMY THREE's handoff for its price), and an empty stock leaves them as they were. Tell FIGHT SCREEN 3 in your handoff so the rounds show on the man's card. Prove with AUTO fights on a phone (rule 441): no shot ever leaves a gun at zero, no pocket gun fires, the refill happens; ship, a VOTE card. Rule 461(c) amended: never call a tool that waits for a tap.

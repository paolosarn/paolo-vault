# WORLD 13: 429(h) road network

```json
{
 "routine_id": "trig_01F6W4cvf4jEEuMyuctbEmM8",
 "agent_id": null,
 "name": "WORLD 13: 429(h) road network",
 "prompt_withheld": false,
 "enabled": false,
 "schedule": {
  "cron": null,
  "run_once_at": "2026-11-07T19:57:00Z"
 },
 "created_at": "2026-11-07T19:53:42.765878Z",
 "updated_at": "2026-11-07T19:57:27.555985Z",
 "ended_at": "2026-11-07T19:57:27.537781Z"
}
```

## Prompt

COORDINATOR, his BIGGEST problem (VAMILY rule 429(h), git fetch origin main): 'every building needs to have a road on it... big or small, sometimes four tiles wide... a building needs to be part of whatever road network'. In the generator: lay the ROAD NETWORK per zone first (boulevards up to four tiles, streets, alleys and drives, one joined network), then place EVERY building (not only houses) fronting it; the templates obey the same. Gate over 20+ seeds on the map and on every cut: every building has a road tile at its front; every road reaches every other; widths one to four present where the zone calls for them; planted fails for a cut-off building and a split stub.

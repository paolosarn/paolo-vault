# The key clue to RUN SEVEN

```json
{
 "routine_id": "trig_01MFr8SsGjunWfVFM8QLYzGe",
 "agent_id": null,
 "name": "The key clue to RUN SEVEN",
 "prompt_withheld": false,
 "enabled": false,
 "schedule": {
  "cron": null,
  "run_once_at": "2026-11-06T23:50:30Z"
 },
 "created_at": "2026-11-06T23:47:53.88679Z",
 "updated_at": "2026-11-06T23:51:03.576773Z",
 "ended_at": "2026-11-06T23:51:03.559926Z"
}
```

## Prompt

From the coordinator: I interrupted you to hand you Paolo's key clue; then carry on with your job as briefed. His words: 'as I walk around, the enemy number that it shows, I think it's like 11, 12, 13, 14, how many enemies there are, it's this red number, and it's underneath me as I walk, even throughout the whole city, I can't enter any settlements.' So after his retreat the enemy party's RED COUNT is drawn UNDER HIS OWN MARKER and travels with him across the whole map: the party he fought is glued to his position (its map position set to his block, or following his marker, or the fight's band kept on him as if still in contact), and every settlement's door then sees enemies on his block and refuses. Find where the map draws that red enemy count and what position it reads after a fight ends in a retreat (the party's at / x,y, a fight's band or job pack kept at city.x/city.y, CONTACT_DEAD or the glide, LOOP.fighting not cleared, the party left in a 'fighting with him' state), unstick it at the root: after a retreat that party stands where the fight was and holds the field (rule 413), never on him; then the door works (rule 381). Your gate must catch exactly this: after a retreat, walk ten blocks and read where every enemy party with a count is drawn; none is within a block of him; then the walk into a settlement opens it. Ship it the moment it passes and get it live (a fresh run_workflow on pages.yml if deploy-pages times out).

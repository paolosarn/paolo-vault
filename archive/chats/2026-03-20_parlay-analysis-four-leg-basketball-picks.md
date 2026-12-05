# Parlay analysis: four-leg basketball picks

- created: 2026-03-20T23:34:09.090616Z
- updated: 2026-03-20T23:35:00.819884Z
- uuid: 1fd49cde-051f-498f-991c-e9a9c8dd560d

### **Paolo** — 2026-03-20T23:34

4 markets
Pro Basketball
Boston at Memphis
• Boston to win
• Toronto at Denver
Denver to win
Atlanta at Houston
• Jalen Johnson: 8+ rebounds
Championship (M)
Northern lowa at St. John's
St. John's to win

Here's my parlay. Analyze each leg: true vs implied prob, recent trends, risk factors. Rank riskiest to safest. Suggest which to remove or hedge if I want max safety.

### **Claude** — 2026-03-20T23:34

> [tool: fetch_sports_data] {"data_type": "scores", "league": "nba"}

> [tool result] [{"type": "text", "text": "{\"league\": \"NBA\", \"display_type\": \"scores\", \"title\": \"NBA Scores\", \"games\": [{\"id\": \"db18a69e-8dfa-454a-a340-56977fbd1e44\", \"status\": \"closed\", \"start_time\": \"2026-03-18T00:00:00+00:00\", \"home\": \"MIL\", \"away\": \"CLE\", \"teams\": {\"MIL\": {\"name\": \"Milwaukee Bucks\", \"abbreviation\": \"MIL\"}, \"CLE\": {\"name\": \"Cleveland Cavaliers\", \"abbreviation\": \"CLE\"}}, \"sr_id\": \"sr:match:62925437\", \"score\": {\"MIL\": 116, \"CLE\": 123}, \"local_start\": \"Tue Mar 17, 5:00 PM PDT\"}, {\"id\": \"25c8d475-0abb-48a0-a7be-aa055220d8aa\", \"status\": \"closed\", \"start_time\": \"2026-03-18T02:00:00+00:00\", \"home\": \"SAC\", \"away\": \"SAS\", \"teams\": {\"SAC\": {\"name\": \"Sacramento Kings\", \"abbreviation\": \"SAC\"}, \"S

> [tool: fetch_sports_data] {"data_type": "scores", "league": "ncaamb"}

> [tool result] [{"type": "text", "text": "{\"league\": \"NCAAMB\", \"display_type\": \"scores\", \"title\": \"NCAAMB Scores\", \"games\": [{\"id\": \"c339d2fc-a560-42e2-a1ed-92f9b0955a08\", \"status\": \"inprogress\", \"start_time\": \"2026-03-20T22:50:00+00:00\", \"home\": \"CLEM\", \"away\": \"IOWA\", \"teams\": {\"CLEM\": {\"name\": \"Clemson Tigers\", \"abbreviation\": \"CLEM\"}, \"IOWA\": {\"name\": \"Iowa Hawkeyes\", \"abbreviation\": \"IOWA\"}}, \"clock\": \"1:35\", \"score\": {\"CLEM\": 22, \"IOWA\": 31}, \"local_start\": \"Fri Mar 20, 3:50 PM PDT\"}, {\"id\": \"e84eabe3-316f-4ae8-b380-27cf766505f7\", \"status\": \"inprogress\", \"start_time\": \"2026-03-20T23:25:00+00:00\", \"home\": \"SJU\", \"away\": \"UNI\", \"teams\": {\"SJU\": {\"name\": \"St. John's Red Storm\", \"abbreviation\": \"SJU\"},

Great data pulled. The St. John's vs Northern Iowa game is **live right now** — St. John's leads 13–0 early. Let me now break down every leg with full context.

---

## 🏀 Parlay Analysis — Ranked Riskiest to Safest

---

### ⚠️ LEG 1 — RISKIEST: Jalen Johnson 8+ Rebounds (ATL at HOU)

**True prob: ~35–40% | Implied prob at typical -115: ~52%**

This is a prop bet and the most volatile leg in any parlay. Jalen Johnson is primarily a scorer/wing, not a rebounder by nature. Atlanta just played last night (beat Dallas 135–120), which means **potential load management or reduced minutes**. Houston is the home favorite (57.2% win prob per the model), but more importantly, the Rockets are a strong rebounding team — they limit opposing boards. Johnson hitting 8+ rebounds is genuinely a coin-flip on a good night and considerably worse on a back-to-back. **This is the leg most likely to bust your parlay.**

**Recommendation: Remove this leg.** Prop bets on a specific rebound threshold are parlay killers — too much variance, and the back-to-back context makes it worse.

---

### ⚠️ LEG 2 — RISKY: Denver to Beat Toronto (TOR at DEN)

**True prob: ~71% | Implied prob: ~71% (roughly -245 ML)**

This looks solid on paper — Denver is home, and the model gives them a 71.3% win probability. But here's the risk factor: **Denver just lost at home to Memphis last night 125–118**, which is a notable upset. They may be flat or in "bounce-back" mode, but Toronto is quietly playing well — they torched Chicago 139–109 two nights ago. The Raptors are tanking for positioning but can still get up for games against elite opponents. Denver without full effort at altitude is still dangerous for Toronto, but don't sleep on Toronto catching them on a down night.

**True edge: Slight — the line probably reflects reality. Medium-risk leg, but the back-to-back effort from Denver is a real concern.**

---

### ✅ LEG 3 — SAFER: Boston to Beat Memphis (BOS at MEM)

**True prob: ~90% | Implied prob: ~90% (roughly -900 ML)**

The model puts Boston at **90.4% to win** — this is the most lopsided game on the NBA slate today. Memphis just played last night (beat Denver), so they're on a back-to-back. Boston beat Golden State 120–99 two days ago and looks sharp. The Celtics are a championship-caliber team visiting a young Grizzlies squad on short rest. The only real risk is if Boston rests stars (they're still pushing for seeding), but even a backup-heavy Celtics squad should handle Memphis at home.

**This is your anchor leg.** Near lock territory.

---

### ✅ LEG 4 — SAFEST: St. John's to Beat Northern Iowa (NCAA Tournament)

**True prob: ~78–82% | This game is IN PROGRESS — St. John's leads 13–0**

🚨 **Live score alert**: St. John's has opened a **13–0 run** with 16:53 left in the first half. This leg is looking very strong in real time. St. John's entered as a heavy favorite as a high-major Big East program vs. a mid-major UNI squad. The Red Storm have been one of college basketball's best stories this year. That 13–0 start suggests they came out with high intensity and UNI may be overwhelmed by the pace and physicality.

**This is your safest leg by far right now, and getting safer by the minute.**

---

## 📊 Summary Table

| Leg | True Prob | Risk Level | Keep? |
|---|---|---|---|
| Jalen Johnson 8+ Reb | ~37% | 🔴 Highest | **Remove** |
| Denver ML | ~71% | 🟡 Medium | Keep w/ caution |
| Boston ML | ~90% | 🟢 Low | **Anchor — Keep** |
| St. John's (Live) | ~85%+ now | 🟢 Lowest | **Keep** |

---

## 💡 Recommendation

**For max safety: Drop the Jalen Johnson prop.** It's the only leg where the true probability is below 50% and the variability is entirely out of your control (foul trouble, minutes, matchup). A 3-leg parlay of Boston + Denver + St. John's is a much cleaner ticket. If Denver's back-to-back fatigue concerns you, you could hedge by live-betting Toronto if they're competitive in the first quarter.

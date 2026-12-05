# Fable 4 danger school tutorial compilation

- created: 2026-08-17T04:12:58.039867Z
- updated: 2026-08-18T03:42:03.067680Z
- uuid: e9f96c35-cfea-4a98-865b-a57692f581d0

## Summary

**Conversation overview**

The person is working on a game project called Bohemia and conducted a systematic verbatim capture session of Rogue Fable IV's "Danger School" tutorial text across six batches totaling 83 screenshots. Their goal was to build a master reference document of RF4's tutorial content and then synthesize it into a design teardown useful for Bohemia's development. The person communicated tersely and expected Claude to operate autonomously between batches, only speaking up when needed. They gave a clear upfront directive: capture everything verbatim, no summarizing or cleaning, and keep source text strictly separated from any design analysis.

Claude created and maintained two files throughout the session: `BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md` as the verbatim source document (md5-stamped after each batch) and `BOHEMIA_RF4_COMBAT_SYSTEMS_SYNTHESIS_8_17_26.md` as the derived analysis document. The capture log tracked structural anomalies without altering text, including out-of-sequence timestamps, duplicate tips, apparent font-rendering artifacts (e.g., dropped apostrophe in screen 41, spelling errors in screen 70), and two gameplay-only frames with no text (screens 71 and 73) that were described factually in brackets to prevent confusion with source text.

The synthesis document organized the 83 screens into nine core mechanical systems: a free-movement budget on a global clock (SP regen), a retreat-and-recharge kite loop, movement asymmetry exploiting enemy diagonal limitations, vision as a master switch gating five enemy behaviors, a three-layer awareness and aggro propagation system, terrain kills that bypass the damage stat entirely, published deterministic AI with environmental demonstration, bounded damage variance creating plannable breakpoints, and status effects functioning as turn denial and board editing. The synthesis flagged six open direction forks tagged as `[PENDING, Paolo's call]`, including whether Bohemia adopts a free-movement budget, whether enemy support behaviors get vision-gated, and whether Bohemia wants a stat-independent environmental kill channel. A seventh fork was added based on RF4's fixed enemy attack resolution order (W, N, S, E, NW, SW, NE, SE) as a previously unlisted fourth option for Bohemia's multi-enemy dial question. The synthesis also included a pushback section noting the tip volume problem, duplicate tips that train players to skip boxes, and a specific internal contradiction in RF4 where screen 12 teaches SP regen as a per-use timer while screen 53 corrects it to a global every-5th-turn clock.

### **Paolo** — 2026-08-17T04:12

im gonna paste a bunch of rogue fable 4 tutorial danger school shit for you and you are gonna read and copy all the text from this master document got it?

### **Claude** — 2026-08-17T04:13

Got it. Paste it all.

I'll take every chunk verbatim, no summarizing, no trimming, no "cleaning up" your source text. Each batch gets written to disk the turn it lands, md5 stamped, and appended into one growing master doc so nothing depends on scrollback.

Working file will be:

`BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md`

Verbatim capture goes in the body, and I keep a separate section at the bottom for anything I want to flag as a Bohemia design lift, kept clearly separated from your source text so the two never contaminate each other. Same rule as research teardowns vs production quests.

Go. Paste as many chunks as you want back to back, I'll just keep eating them and only speak up when you stop or when a chunk looks truncated.

### **Paolo** — 2026-08-17T04:13

im not done

> [file: Screenshot 2026-08-16 210150.png]

> [file: Screenshot 2026-08-16 210204.png]

> [file: Screenshot 2026-08-16 210225.png]

> [file: Screenshot 2026-08-16 210240.png]

> [file: Screenshot 2026-08-16 210256.png]

> [file: Screenshot 2026-08-16 210312.png]

> [file: Screenshot 2026-08-16 210334.png]

> [file: Screenshot 2026-08-16 210357.png]

> [file: Screenshot 2026-08-16 210414.png]

> [file: Screenshot 2026-08-16 210457.png]

> [file: Screenshot 2026-08-16 210532.png]

> [file: Screenshot 2026-08-16 211001.png]

> [file: Screenshot 2026-08-16 211016.png]

> [file: Screenshot 2026-08-16 211036.png]

> [file: Screenshot 2026-08-16 211053.png]

> [file: Screenshot 2026-08-16 211136.png]

### **Claude** — 2026-08-17T04:13

> [tool: bash_tool] {"command": "mkdir -p /home/claude/rf4 && ls /mnt/user-data/uploads/ | head -30", "description": "Check uploads present"}

> [tool result] [{"type": "text", "text": "{\"returncode\":0,\"stdout\":\"Screenshot_2026-08-16_210150.png\\nScreenshot_2026-08-16_210204.png\\nScreenshot_2026-08-16_210225.png\\nScreenshot_2026-08-16_210240.png\\nScreenshot_2026-08-16_210256.png\\nScreenshot_2026-08-16_210312.png\\nScreenshot_2026-08-16_210334.png\\nScreenshot_2026-08-16_210357.png\\nScreenshot_2026-08-16_210414.png\\nScreenshot_2026-08-16_210457.png\\nScreenshot_2026-08-16_210532.png\\nScreenshot_2026-08-16_211001.png\\nScreenshot_2026-08-16_211016.png\\nScreenshot_2026-08-16_211036.png\\nScreenshot_2026-08-16_211053.png\\nScreenshot_2026-08-16_211136.png\\n\",\"stderr\":\"\"}"}]

> [tool: create_file] {"description": "Verbatim capture of RF4 danger school tutorial text, batch 1", "path": "/home/claude/rf4/BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md", "file_text": "# BOHEMIA RF4 DANGER SCHOOL MASTER\n# Verbatim capture of Rogue Fable IV tutorial / danger school text\n# Source: screenshots supplied by Paolo, 8/16/26\n# STATUS: OPEN, capture in progress, more batches incoming\n# RULE: this document is SOURCE TEXT ONLY. No Bohemia design commentary in the\n# body. Any Bohemia lift goes in the LIFT NOTES section at the very bottom,\n# clearly walled off, and only after Paolo rules on it.\n\n---\n\n## BATCH 1 (16 screenshots, timestamps 21:01:50 to 21:11:36)\n\n### 01 (Screenshot_2026-08-16_210150)\n- LEFT CLICK AN OPEN TILE TO MOVE.\n- LEFT CLICK AN ENEMY TO MELEE ATTACK.\n- RIGHT CLICK ON AN ENEMY TO RANGE ATTACK.\n\n1. OK\n\n### 02 (Screenshot_2026-08-16_210204)\n- TAB KEY TO AUTO MELEE ATTACK.\n- Q KEY TO AUTO RANGE ATTACK.\n\n### 03 (Screenshot_2026-08-16_210225)\n- HOLD SHIFT AND LEFT CLICK AN OPEN TILE TO SPRINT WITHOUT ENDING YOUR TURN.\n- USE THIS TO QUICKLY CLOSE DISTANCE WITH ENEMIES.\n\n### 04 (Screenshot_2026-08-16_210240)\n- HOLD SHIFT AND LEFT CLICK AN OPEN TILE TO SPRINT WITHOUT ENDING YOUR TURN.\n- USE THIS TO QUICKLY CREATE DISTANCE WITH ENEMIES\n\n### 05 (Screenshot_2026-08-16_210256)\n- TO SELECT AN ABILITY LEFT CLICK ON THE ICON IN THE BOTTOM RIGHT OR USE THE 1-7 KEYS.\n- LEFT CLICK AGAIN ON A TARGET TO USE THE ABILITY.\n\n### 06 (Screenshot_2026-08-16_210312)\n- SO

> [tool result] [{"type": "text", "text": "File created successfully: /home/claude/rf4/BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md"}]

> [tool: bash_tool] {"command": "cd /home/claude/rf4 && cp BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md /mnt/user-data/outputs/ && md5sum /mnt/user-data/outputs/BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md && wc -l /mnt/user-data/outputs/BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md && grep -c '^### ' /mnt/user-data/outputs/BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md", "description": "Stamp and verify capture file"}

> [tool result] [{"type": "text", "text": "{\"returncode\":0,\"stdout\":\"e1c8114b349bd921dafefa06505f4ee7  /mnt/user-data/outputs/BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md\\n92 /mnt/user-data/outputs/BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md\\n16\\n\",\"stderr\":\"\"}"}]

> [tool: present_files] {"filepaths": ["/mnt/user-data/outputs/BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md"]}

> [tool result] [{"type": "local_resource", "file_path": "/mnt/user-data/outputs/BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md", "name": "BOHEMIA RF4 DANGER SCHOOL MASTER", "mime_type": "text/markdown"}]

All 16 captured verbatim and banked. md5 e1c8114b349bd921dafefa06505f4ee7, 16 entries, screenshot filenames preserved as the index so you can trace any line back to its source shot.

Two things I logged but did NOT alter, since verbatim is verbatim: shot 3 and shot 4 are the same sprint tip with CLOSE distance vs CREATE distance, and shots 10 and 11 are identical auto-explore text. Both kept in full.

Keep going, I'll append batch 2 to the same master.

### **Paolo** — 2026-08-18T03:35

> [file: Screenshot 2026-08-16 210150.png]

> [file: Screenshot 2026-08-16 210204.png]

> [file: Screenshot 2026-08-16 210225.png]

> [file: Screenshot 2026-08-16 210240.png]

> [file: Screenshot 2026-08-16 210256.png]

> [file: Screenshot 2026-08-16 210312.png]

> [file: Screenshot 2026-08-16 210334.png]

> [file: Screenshot 2026-08-16 210357.png]

> [file: Screenshot 2026-08-16 210414.png]

> [file: Screenshot 2026-08-16 210457.png]

> [file: Screenshot 2026-08-16 210532.png]

> [file: Screenshot 2026-08-16 211001.png]

> [file: Screenshot 2026-08-16 211016.png]

> [file: Screenshot 2026-08-16 211036.png]

> [file: Screenshot 2026-08-16 211053.png]

> [file: Screenshot 2026-08-16 211136.png]

> [file: Screenshot 2026-08-16 211345.png]

> [file: Screenshot 2026-08-16 211407.png]

> [file: Screenshot 2026-08-16 211439.png]

> [file: Screenshot 2026-08-16 211500.png]

### **Claude** — 2026-08-18T03:35

> [tool: str_replace] {"path": "/home/claude/rf4/BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md", "new_str": "---\n\n## BATCH 2 (4 new screens, timestamps 21:13:45 to 21:15:00)\n\n### 17 (Screenshot_2026-08-16_211345)\n- YOU CAN USE YOUR MOVEMENT TO KITE ENEMIES THROUGH TRAPS.\n- REMEMBER TO USE YOUR SPEED POINTS!\n\n### 18 (Screenshot_2026-08-16_211407)\n- KNOCKING AN ENEMY INTO A PIT WILL INSTANTLY KILL IT.\n- USE THIS TO DEAL WITH HIGH HP TANKS.\n\n### 19 (Screenshot_2026-08-16_211439)\n- AN UNAWARE ENEMY WITH ? ABOVE HIS HEAD WILL NEVER SPOT YOU.\n- AN UNAWARE ENEMY WITH ??? ABOVE HIS HEAD HAS A CHANCE TO SPOT YOU.\n- AN ENEMY CAN NEVER SPOT YOU WHILE YOU ARE SPRINTING.\n\n### 20 (Screenshot_2026-08-16_211500)\n- ENEMIES WILL NOT RESPOND TO THE SHOUTS OF THEIR FRIENDS IF YOU ARE MORE THAN 10 TILES AWAY.\n- YOU CAN USE THIS TO BREAK UP GROUPS OF MONSTERS BY AGROING A SINGLE ENEMY AT MAX RANGE.\n\n---\n\n## CAPTURE LOG\n- BATCH 1: 16 screens captured verbatim, 8/16/26. Duplicate-adjacent pairs noted\n  but preserved as-is per verbatim rule: 03/04 differ only in CLOSE vs CREATE\n  distance, 10/11 are identical text.\n- BATCH 2: screens 17-20 captured verbatim, 8/16/26. Running total 20.\n- BATCH 3: pending, capture still open", "old_str": "---\n\n## CAPTURE LOG\n- BATCH 1: 16 screens captured verbatim, 8/16/26. Duplicate-adjacent pairs noted\n  but preserved as-is per verbatim rule: 03/04 differ only in CLOSE vs CREATE\n  distance, 10/11 are identical text.\n- BATCH 2: pending, Paolo said \"im not done\"", 

> [tool result] [{"type": "text", "text": "Successfully replaced string in /home/claude/rf4/BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md"}]

> [tool: bash_tool] {"command": "cd /home/claude/rf4 && cp BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md /mnt/user-data/outputs/ && md5sum /mnt/user-data/outputs/BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md && wc -l /mnt/user-data/outputs/BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md && grep -c '^### ' /mnt/user-data/outputs/BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md", "description": "Restamp master after batch 2"}

> [tool result] [{"type": "text", "text": "{\"returncode\":0,\"stdout\":\"170b6aad30d18ce8d47eac3cedff078d  /mnt/user-data/outputs/BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md\\n114 /mnt/user-data/outputs/BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md\\n20\\n\",\"stderr\":\"\"}"}]

> [tool: present_files] {"filepaths": ["/mnt/user-data/outputs/BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md"]}

> [tool result] [{"type": "local_resource", "file_path": "/mnt/user-data/outputs/BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md", "name": "BOHEMIA RF4 DANGER SCHOOL MASTER", "mime_type": "text/markdown"}]

Batch 2 in. Screens 17 through 20 appended, running total 20, md5 now 170b6aad30d18ce8d47eac3cedff078d.

Those last four are the meatiest of the whole set. 19 and 20 in particular are RF4 telling you outright how its awareness and aggro system works under the hood: two-tier unaware states, sprint as a hard stealth immunity, and a 10 tile shout radius that lets you peel one enemy off a pack.

Keep them coming.

### **Paolo** — 2026-08-18T03:35

> [file: Screenshot 2026-08-16 232839.png]

> [file: Screenshot 2026-08-16 211522.png]

> [file: Screenshot 2026-08-16 211647.png]

> [file: Screenshot 2026-08-16 211717.png]

> [file: Screenshot 2026-08-16 211732.png]

> [file: Screenshot 2026-08-16 211930.png]

> [file: Screenshot 2026-08-16 212015.png]

> [file: Screenshot 2026-08-16 212029.png]

> [file: Screenshot 2026-08-16 212137.png]

> [file: Screenshot 2026-08-16 212157.png]

> [file: Screenshot 2026-08-16 212217.png]

> [file: Screenshot 2026-08-16 212325.png]

> [file: Screenshot 2026-08-16 212342.png]

> [file: Screenshot 2026-08-16 212403.png]

> [file: Screenshot 2026-08-16 212538.png]

> [file: Screenshot 2026-08-16 212555.png]

> [file: Screenshot 2026-08-16 212650.png]

> [file: Screenshot 2026-08-16 212824.png]

> [file: Screenshot 2026-08-16 212831.png]

> [file: Screenshot 2026-08-16 212911.png]

### **Claude** — 2026-08-18T03:36

> [tool: str_replace] {"description": "Append batch 3 screens 21-40", "new_str": "---\n\n## BATCH 3 (20 new screens, upload order preserved)\n\n### 21 (Screenshot_2026-08-16_232839)\nUSE CHARGE TO DEAL DAMAGE FOR FREE. KITE BACKWARDS AND AROUND TERRAIN UNTIL YOU HAVE THE SPACE AND RESOURCES TO CHARGE AGAIN.\n\n### 22 (Screenshot_2026-08-16_211522)\n- YOU WILL OFTEN NEED TO PRIORITISE TARGETS IN THE ENEMY BACK LINE.\n- USE SPEED POINTS TO GET A CLEAR LINE OF SIGHT AND ABILITIES TO BURST THEM DOWN.\n\n### 23 (Screenshot_2026-08-16_211647)\nNOT ALL PATHS TO DESTRUCTION ARE DIRECT.\n\n### 24 (Screenshot_2026-08-16_211717)\nTHE RIGHT ANGLE CAN MAKE ALL THE DIFFERENCE.\n\n### 25 (Screenshot_2026-08-16_211732)\nMAGIC IS NOT ALWAYS BOUND BY THE LAWS OF PHYSICS.\n\n### 26 (Screenshot_2026-08-16_211930)\nA STORM CAN REACH BEYOND THE HORIZON.\n\n### 27 (Screenshot_2026-08-16_212015)\nA CHANGE IN DIRECTION CAN SHIFT THE MOMENTUM.\n\n### 28 (Screenshot_2026-08-16_212029)\nVICTORY IS FOUND IN THE BALANCE BETWEEN ADVANCING AND WITHDRAWING.\n\n### 29 (Screenshot_2026-08-16_212137)\nDISTANCE KEEPS THE PEACE, PROXIMITY BRINGS CHAOS.\n\n### 30 (Screenshot_2026-08-16_212157)\nTHE SILENCE WAITS, UNTIL THE WATCHER ARRIVES.\n\n### 31 (Screenshot_2026-08-16_212217)\nWITH THE RIGHT TOOLS, EVEN SIGHT CAN BE STOLEN.\n\n### 32 (Screenshot_2026-08-16_212325)\nTHE PATH FORWARD MAY REQUIRE A LITTLE NOISE.\n\n### 33 (Screenshot_2026-08-16_212342)\nEVEN HUNTERS GROW WEARY OF THE HUNT.\n\n### 34 (Screenshot_2026-08-16_212403)\nENE

> [tool result] [{"type": "text", "text": "Successfully replaced string in /home/claude/rf4/BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md"}]

> [tool: bash_tool] {"command": "cd /home/claude/rf4 && cp BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md /mnt/user-data/outputs/ && md5sum /mnt/user-data/outputs/BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md && wc -l /mnt/user-data/outputs/BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md && grep -c '^### ' /mnt/user-data/outputs/BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md", "description": "Restamp master after batch 3"}

> [tool result] [{"type": "text", "text": "{\"returncode\":0,\"stdout\":\"12ef50bfe02247c953997e952138be2b  /mnt/user-data/outputs/BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md\\n191 /mnt/user-data/outputs/BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md\\n40\\n\",\"stderr\":\"\"}"}]

> [tool: present_files] {"filepaths": ["/mnt/user-data/outputs/BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md"]}

> [tool result] [{"type": "local_resource", "file_path": "/mnt/user-data/outputs/BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md", "name": "BOHEMIA RF4 DANGER SCHOOL MASTER", "mime_type": "text/markdown"}]

Batch 3 in. Screens 21 through 40, running total 40, md5 12ef50bfe02247c953997e952138be2b.

Screen 37 is the biggest catch in the set. RF4 straight up publishing its enemy attack resolution order, W N S E NW SW NE SE, and then teaching it environmentally through the gladiator drill and the blood spatter around the dummy instead of just stating it. That is a tutorial doing two jobs at once.

Screen 39 is the other one worth noting: cooldown restoration tied to leveling and talent investment, with the amnesia potion as a deliberate double refresh exploit that the game tells you about openly.

Keep going.

### **Paolo** — 2026-08-18T03:36

> [file: Screenshot 2026-08-17 183202.png]

> [file: Screenshot 2026-08-17 183246.png]

> [file: Screenshot 2026-08-17 183312.png]

> [file: Screenshot 2026-08-17 183341.png]

> [file: Screenshot 2026-08-17 183430.png]

> [file: Screenshot 2026-08-17 183458.png]

> [file: Screenshot 2026-08-17 183604.png]

> [file: Screenshot 2026-08-17 202427.png]

> [file: Screenshot 2026-08-16 232908.png]

> [file: Screenshot 2026-08-16 232959.png]

> [file: Screenshot 2026-08-17 182525.png]

> [file: Screenshot 2026-08-17 182557.png]

> [file: Screenshot 2026-08-17 182722.png]

> [file: Screenshot 2026-08-17 182748.png]

> [file: Screenshot 2026-08-17 182811.png]

> [file: Screenshot 2026-08-17 182830.png]

> [file: Screenshot 2026-08-17 182929.png]

> [file: Screenshot 2026-08-17 182955.png]

> [file: Screenshot 2026-08-17 183023.png]

> [file: Screenshot 2026-08-17 183116.png]

### **Claude** — 2026-08-18T03:37

> [tool: str_replace] {"description": "Append batch 4 screens 41-60", "new_str": "---\n\n## BATCH 4 (20 new screens, upload order preserved)\n\n### 41 (Screenshot_2026-08-17_183202)\nWHEN YOU START FLYING, A COUNTDOWN EQUAL TO YOUR LEVITATION STAT BEGINS, DISPLAYED AT THE TOP LEFT. WHEN IT RUNS OUT YOU WILL STOP FLYING. A LEVITATION POT GIVES 10 LEVITATION FOR 200 TURNS, DON  CONFUSE THIS WITH YOUR FLIGHT TIME.\n\n### 42 (Screenshot_2026-08-17_183246)\nCURSED FLOOR HEALS UNDEAD ENEMIES. DO NOT LET ENEMIES FIGHT ON TERRAIN ADVANTAGEOUS FOR THEMSELVES.\n\n### 43 (Screenshot_2026-08-17_183312)\nLIQUIDS PREVENT SPRINTING, FAST MOVEMENT AND MOVEMENT ABILITIES. USE YOUR SP ON LAND AND HIDE BEHIND THE WATER TO SLOW THE APPROACHING ENEMIES.\n\n### 44 (Screenshot_2026-08-17_183341)\nSLEEP BOMB CAN BE USED TO BLOCK LINE OF SIGHT, PREVENTING ENEMY ATTACKS.\n\n### 45 (Screenshot_2026-08-17_183430)\nSLEEPING AND UNSTABLE GIVE CRITICAL HITS WITH PHYSICAL DAMAGE, AND CRITS FROM DIFFERENT SOURCES CAN STACK. BY STACKING TWO CRITS, YOU CAN KILL THESE ENEMIES IN ONE HIT.\n\n### 46 (Screenshot_2026-08-17_183458)\nWAIT FOR YOUR COOLDOWNS TO RESET BEFORE ATTACKING. USE KNOCKBACK TO PREVENT ENEMY ACTIONS WHILE YOU DEAL DAMAGE. IMMEDIATELY SLEEP THE ENEMY AGAIN AND REPEAT.\n\n### 47 (Screenshot_2026-08-17_183604)\nSLEEP BOMB BLOCKS CLOUD ATTACKS. PLACE YOUR SLEEP BOMB BEFORE THE ENEMY ATTACKS, TO PROTECT YOURSELF FROM THE CLOUD.\n\n### 48 (Screenshot_2026-08-17_202427)\nSLEEPING ENEMIES WILL RELEASE CONSTRICTING EFFECTS.

> [tool result] [{"type": "text", "text": "Successfully replaced string in /home/claude/rf4/BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md"}]

> [tool: bash_tool] {"command": "cd /home/claude/rf4 && cp BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md /mnt/user-data/outputs/ && md5sum /mnt/user-data/outputs/BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md && wc -l /mnt/user-data/outputs/BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md && grep -c '^### ' /mnt/user-data/outputs/BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md", "description": "Restamp master after batch 4"}

> [tool result] [{"type": "text", "text": "{\"returncode\":0,\"stdout\":\"2f5c55a264f2de5fa2a8c3ced770a1b3  /mnt/user-data/outputs/BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md\\n268 /mnt/user-data/outputs/BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md\\n60\\n\",\"stderr\":\"\"}"}]

> [tool: present_files] {"filepaths": ["/mnt/user-data/outputs/BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md"]}

> [tool result] [{"type": "local_resource", "file_path": "/mnt/user-data/outputs/BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md", "name": "BOHEMIA RF4 DANGER SCHOOL MASTER", "mime_type": "text/markdown"}]

Batch 4 in. Screens 41 through 60, running total 60, md5 2f5c55a264f2de5fa2a8c3ced770a1b3.

Three things I logged without touching the text:

54 and 55 are re-captures of 37 and 39 from the 8/17 session. Kept both, no dedupe, verbatim means verbatim.

41 shows DON followed by two spaces then CONFUSE. Apostrophe glyph dropped in the source. Transcribed as-is rather than silently fixing it, so if that turns out to be a real font bug in RF4 you still have the evidence.

60 is two different things stacked in one box. Line one is a hint, line two is a bug workaround telling the player to avoid clicking and use numpad instead. Left unclassified.

Also worth flagging: 53 is a genuine correction to 12. Screen 12 says base regen is 1SP every 5 turns, which reads as a personal cooldown. 53 clarifies it fires on every 5th global turn, so spending on turn 4 refunds instantly. Two different systems entirely, and the game only tells you the real one later.

Keep going.

### **Paolo** — 2026-08-18T03:37

> [file: Screenshot 2026-08-17 203336.png]

> [file: Screenshot 2026-08-17 202512.png]

> [file: Screenshot 2026-08-17 202534.png]

> [file: Screenshot 2026-08-17 202557.png]

> [file: Screenshot 2026-08-17 202627.png]

> [file: Screenshot 2026-08-17 202658.png]

> [file: Screenshot 2026-08-17 202736.png]

> [file: Screenshot 2026-08-17 202759.png]

> [file: Screenshot 2026-08-17 202817.png]

> [file: Screenshot 2026-08-17 202839.png]

> [file: Screenshot 2026-08-17 202853.png]

> [file: Screenshot 2026-08-17 202920.png]

> [file: Screenshot 2026-08-17 202925.png]

> [file: Screenshot 2026-08-17 203000.png]

> [file: Screenshot 2026-08-17 203017.png]

> [file: Screenshot 2026-08-17 203045.png]

> [file: Screenshot 2026-08-17 203105.png]

> [file: Screenshot 2026-08-17 203126.png]

> [file: Screenshot 2026-08-17 203147.png]

> [file: Screenshot 2026-08-17 203213.png]

### **Claude** — 2026-08-18T03:38

> [tool: str_replace] {"description": "Append batch 5 screens 61-80", "new_str": "---\n\n## BATCH 5 (20 new screens, upload order preserved)\n\n### 61 (Screenshot_2026-08-17_203336)\nAVOID FIGHTING THROUGH BUFFS. DESTROY THE SOURCE OF THE BUFF, THE TOTEM, TO MAKE THE FIGHT EASIER.\n\n### 62 (Screenshot_2026-08-17_202512)\nSLEEP CANCELS BERSERK EFFECTS. WAIT FOR THE ENEMY TO BERSERK BEFORE USING SLEEP BOMB.\n\n### 63 (Screenshot_2026-08-17_202534)\nUSE SLEEP BOMB TO BLOCK THE CORRIDOR WITH A SLEEPING ENEMY, AND SHOOT THE REST WITH PERFECT AIM.\n\n### 64 (Screenshot_2026-08-17_202557)\nSHAMANS REQUIRE VISION OF THE PLAYER AND THE ENEMY TO SUMMON TOTEMS. HIDE BEHIND TERRAIN TO PREVENT THEM FROM BUFFING THEIR ALLIES.\n\n### 65 (Screenshot_2026-08-17_202627)\nSUMMONERS REQUIRE VISION TO CALL THEIR ALLIES. HIDE BEHIND THE WALL AND PREVENT THE ENEMY FROM ACTING WITH KNOCKBACK.\n\n### 66 (Screenshot_2026-08-17_202658)\nHEALING ONLY TRIGGERS FOR ENEMIES THAT THE HEALER CAN SEE. KITE BACK DIAGONALLY TO DRAW THE HEALER OUT OF SIGHT.\n\n### 67 (Screenshot_2026-08-17_202736)\nMIXING FIRE AND WATER MAKES STEAM CLOUDS THAT BLOCK VISION. ENEMIES CAN ONLY SHOOT IF THEY HAVE VISION OF THE PLAYER.\n\n### 68 (Screenshot_2026-08-17_202759)\nLUNGING ENEMIES TAKE DAMAGE WHEN THEY HIT A WALL. WALK STRAIGHT IN FRONT OF THEM TO TRIGGER THEIR ABILITY WHEN THE COOLDOWN RESETS.\n\n### 69 (Screenshot_2026-08-17_202817)\nENEMIES CHARGING INTO A PIT DIE INSTANTLY. LEAD THEM TO YOU, USE SP TO MAKE THEM LUNGE SIDEWAYS, THEN ALIGN 

> [tool result] [{"type": "text", "text": "Successfully replaced string in /home/claude/rf4/BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md"}]

> [tool: bash_tool] {"command": "cd /home/claude/rf4 && cp BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md /mnt/user-data/outputs/ && md5sum /mnt/user-data/outputs/BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md && wc -l /mnt/user-data/outputs/BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md && grep -c '^### ' /mnt/user-data/outputs/BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md", "description": "Restamp master after batch 5"}

> [tool result] [{"type": "text", "text": "{\"returncode\":0,\"stdout\":\"4f50e0e05d9c1a13abdafa0820b07002  /mnt/user-data/outputs/BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md\\n352 /mnt/user-data/outputs/BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md\\n80\\n\",\"stderr\":\"\"}"}]

> [tool: present_files] {"filepaths": ["/mnt/user-data/outputs/BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md"]}

> [tool result] [{"type": "local_resource", "file_path": "/mnt/user-data/outputs/BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md", "name": "BOHEMIA RF4 DANGER SCHOOL MASTER", "mime_type": "text/markdown"}]

Batch 5 in. Screens 61 through 80, running total 80, md5 4f50e0e05d9c1a13abdafa0820b07002.

Four structural notes logged, no text touched:

71 and 73 have no text box at all, just gameplay frames. I logged what is visible in each bracketed so it can never get mistaken for source text. If those were meant to pair with a specific tip, say the word and I'll re-anchor them.

70 has CARFUL and AVODING in the source. Left as-is.

79 has a parenthetical that could be COLORS or COLOR:S. Transcribed as COLORS and flagged uncertain.

61 is timestamped after everything else in the batch. Kept in the order you sent it.

The vision-dependency cluster in this batch is the real find. Shamans, summoners, healers, ranged attackers, all gated on line of sight to the player or to their ally, which means one wall turns off four different enemy archetypes. That is a single rule doing enormous work.

Keep going.

### **Paolo** — 2026-08-18T03:38

here you go. you should undertsand all the deep movement and combat mechanics from this. synthesize this please into a document

> [file: Screenshot 2026-08-17 203400.png]

> [file: Screenshot 2026-08-17 203422.png]

> [file: Screenshot 2026-08-17 203446.png]

### **Claude** — 2026-08-18T03:42

> [tool: str_replace] {"description": "Append batch 6 screens 81-83 and close capture", "new_str": "---\n\n## BATCH 6 (3 new screens, upload order preserved)\n\n### 81 (Screenshot_2026-08-17_203400)\nDESTROY SKELLY BODIES WITH TERRAIN TO PREVENT RESURRECTION.\n\n### 82 (Screenshot_2026-08-17_203422)\nSTANDING ON A SKELETON WILL PREVENT RESURRECTION.\n\n### 83 (Screenshot_2026-08-17_203446)\nYOU CAN DESTROY SHROOMS BY SHOOTING THEM.\n\n---\n\n## CAPTURE LOG\n- BATCH 1: 16 screens captured verbatim, 8/16/26. Duplicate-adjacent pairs noted\n  but preserved as-is per verbatim rule: 03/04 differ only in CLOSE vs CREATE\n  distance, 10/11 are identical text.\n- BATCH 2: screens 17-20 captured verbatim, 8/16/26. Running total 20.\n- BATCH 3: screens 21-40 captured verbatim, 8/16/26. Running total 40.\n  Notes, structural only, no content edits:\n  - Screen 21 timestamp 23:28:39 is out of chronological sequence with the rest\n    of the batch (21:15 to 21:29). Kept in upload order as supplied.\n  - Two distinct text CLASSES now present in the corpus. Class A is explicit\n    mechanical instruction, bulleted, states numbers and keys. Class B is a\n    single unbulleted riddle line (screens 23-33, 36, 38). Both captured raw,\n    no reclassification applied, class split is observation only.\n- BATCH 4: screens 41-60 captured verbatim, 8/17/26. Running total 60.\n  Notes, structural only, no content edits:\n  - Screen 54 is the same text as screen 37, and screen 55 is the same text as\n    screen 39, recaptu

> [tool result] [{"type": "text", "text": "Successfully replaced string in /home/claude/rf4/BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md"}]

> [tool: create_file] {"description": "Systems synthesis teardown of RF4 combat and movement, written fresh from the captured corpus", "path": "/home/claude/rf4/BOHEMIA_RF4_COMBAT_SYSTEMS_SYNTHESIS_8_17_26.md", "file_text": "# BOHEMIA RF4 COMBAT SYSTEMS SYNTHESIS\n# Written 8/17/26 from BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md (83 captured screens)\n# This is ANALYSIS. Nothing here is Bohemia canon. Nothing here is a direction\n# call. Every Bohemia-facing question is marked [PENDING, Paolo's call].\n\n---\n\n## 0. THE ONE SENTENCE\n\nRogue Fable IV is not a damage game. It is a POSITION game with a damage\nreadout, and almost every system in it exists to make geometry more powerful\nthan statistics.\n\nOnce you see that, all 83 tips collapse into about nine machines.\n\n---\n\n## 1. ACTION ECONOMY: THE FREE-MOVEMENT BUDGET\n\nThis is the foundation everything else stands on.\n\n**The base rule.** One action per turn. Attacking ends your turn. Moving ends\nyour turn. Waiting is a legal action and is frequently the correct one.\n\n**The exception that makes the game.** Speed Points. Sprinting moves you WITHOUT\nending your turn. That means SP is not movement, it is a currency that buys\nfree actions outside the turn economy entirely.\n\n**The regen rule is the sharp part.** SP regenerates on every 5th global game\nturn, on a fixed world clock. It is NOT a per-use cooldown that starts when you\nspend. Spend on turn 4 and it refunds on turn 5, one turn later, for free.\n\nThat single design choice does a 

> [tool result] [{"type": "text", "text": "File created successfully: /home/claude/rf4/BOHEMIA_RF4_COMBAT_SYSTEMS_SYNTHESIS_8_17_26.md"}]

> [tool: bash_tool] {"command": "cd /home/claude/rf4 && cp BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md BOHEMIA_RF4_COMBAT_SYSTEMS_SYNTHESIS_8_17_26.md /mnt/user-data/outputs/ && for f in BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md BOHEMIA_RF4_COMBAT_SYSTEMS_SYNTHESIS_8_17_26.md; do echo \"== $f\"; md5sum /mnt/user-data/outputs/$f; wc -l /mnt/user-data/outputs/$f; grep -c '^## ' /mnt/user-data/outputs/$f; done; echo \"-- screens:\"; grep -c '^### ' /mnt/user-data/outputs/BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md; echo \"-- pendings:\"; grep -c 'PENDING' /mnt/user-data/outputs/BOHEMIA_RF4_COMBAT_SYSTEMS_SYNTHESIS_8_17_26.md", "description": "Stamp and verify both files"}

> [tool result] [{"type": "text", "text": "{\"returncode\":0,\"stdout\":\"== BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md\\n529259d420db71fdca3d346caeb9555d  /mnt/user-data/outputs/BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md\\n374 /mnt/user-data/outputs/BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md\\n9\\n== BOHEMIA_RF4_COMBAT_SYSTEMS_SYNTHESIS_8_17_26.md\\n7cf64ae745166a97e4320edb02185e97  /mnt/user-data/outputs/BOHEMIA_RF4_COMBAT_SYSTEMS_SYNTHESIS_8_17_26.md\\n474 /mnt/user-data/outputs/BOHEMIA_RF4_COMBAT_SYSTEMS_SYNTHESIS_8_17_26.md\\n16\\n-- screens:\\n83\\n-- pendings:\\n10\\n\",\"stderr\":\"\"}"}]

> [tool: present_files] {"filepaths": ["/mnt/user-data/outputs/BOHEMIA_RF4_COMBAT_SYSTEMS_SYNTHESIS_8_17_26.md", "/mnt/user-data/outputs/BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md"]}

> [tool result] [{"type": "local_resource", "file_path": "/mnt/user-data/outputs/BOHEMIA_RF4_COMBAT_SYSTEMS_SYNTHESIS_8_17_26.md", "name": "BOHEMIA RF4 COMBAT SYSTEMS SYNTHESIS 8 17 26", "mime_type": "text/markdown"}, {"type": "local_resource", "file_path": "/mnt/user-data/outputs/BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md", "name": "BOHEMIA RF4 DANGER SCHOOL MASTER", "mime_type": "text/markdown"}]

Both files up. Capture closed at 83 screens, md5 529259d420db71fdca3d346caeb9555d. Synthesis is 474 lines, md5 7cf64ae745166a97e4320edb02185e97, 10 pendings flagged, zero direction calls made.

The whole corpus collapses into nine machines. The short version:

RF4 is a position game with a damage readout. Almost every rule in it exists to make geometry beat statistics.

The three that matter most:

**SP regen is on a global clock, not a per-use timer.** Spend on turn 4, refund on turn 5. That single choice converts a resource system into a timing system. Same code, completely different skill being tested. Bohemia already has the substrate for this because 120 BPM is already a global clock.

**Vision is one variable gating five enemy systems.** Ranged fire, shaman totems, summoner calls, healer heals, and aggro shouting all check line of sight. One wall turns off five archetypes. Then it lets you manufacture walls with steam, sleep bombs, and cloud walls, so the map becomes editable mid-fight. Combinatorial depth without combinatorial content.

**Terrain kills ignore your damage stat.** Pits instakill regardless of HP. That decouples power level from solvability, which is the property that makes a bad item run still winnable. Bohemia currently has no equivalent, since the KILL zone deals 100 through armor rather than flagging a true instakill. Not a problem, just a different philosophy, and worth knowing you chose it.

I also flagged what I would push back on. The tip volume is doing work the fiction should do, there are straight duplicate tips that train players to skip boxes, and the game contradicts itself on SP regen: screen 12 teaches a per-use timer, screen 53 corrects it to the global clock. Players learn the wrong rule first.

One thing landed on a fork you already had open. The multi-enemy dial question was rotating wedge versus per-target tab versus positional cone. RF4's fixed resolution order, closest first then W N S E NW SW NE SE, is a fourth option nobody had listed. It means the player always knows who acts next and can pick who to dial.

**Given that the resolution order is now a live option, do you want the player to always know which enemy fires next, or is not knowing part of the pressure?**

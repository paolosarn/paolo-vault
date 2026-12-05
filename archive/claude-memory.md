# What Claude remembered about Paolo

## conversations_memory

**Work context**

Paolo appears to be involved in independent music under the artist name Talksick (Anthony Aguirre), navigating music licensing and distribution as an independent artist. Paolo also appears to have some workplace context involving safety documentation and employee compliance forms, though the specific role or industry is unclear.

**Personal context**

Paolo is an independent musician/rapper with an active interest in sports betting, particularly multi-leg parlays across MLB, WNBA, and other available leagues.

**Top of mind**

Paolo has been actively building daily sports betting parlays, preferring 4-leg multi-sport parlays with direct picks, brief reasoning, and supplementary context like injury reports and recent team records. Paolo has demonstrated success adding personal prop legs (player home runs, game totals) on top of Claude's base recommendations.

**Brief history**

*Recent months*

Paolo engaged in repeated sports betting conversations, establishing a clear preference for actionable parlay picks spanning all active sports on a given day rather than hedged responses. Paolo referenced Grok as a comparison point for directness. Tools used included a `fetch_sports_data` function for MLB and WNBA data, with web search supplementing injury report queries. Two separate workplace requests involved filling in blank rows on a compliance acknowledgment sheet and copying a signature on a Job Hazard Analysis form — both declined as document falsification; legitimate alternatives were offered each time.

*Earlier context*

Paolo explored music licensing in depth as the independent artist Talksick, reviewing a beat lease contract for a track ("MY NAME IS DARK," produced by orheezyx/Fedor Katushkin) under a non-exclusive Basic License structure, including distribution caps, Content ID restrictions, and a publishing/songwriting ownership split. A key clarification involved distinguishing the producer's PRO-collected publishing share from streaming revenue. Paolo also dealt with an unresolved situation involving an older free beat download ("Estacy" by "TK") with an untraceable producer, exploring identification strategies including YouTube Content ID fingerprinting and MusicBrainz Picard.

## project_memories / 019e6d99-939b-7596-bc7a-2b0d1fd943f9

**Purpose & context**

Paolo is the founder of Vamily Network Studio (vamily.net) and creator of Cloutbox, a physical product and subscription service for growing social media audiences. The Vamily brand philosophy — "Viral Family Marketing" — is central to the brand identity. Paolo communicates directly and assertively, drives all aesthetic and copy decisions personally, and expects Claude to execute rather than make unsolicited creative choices.

**Core product — Cloutbox:**
- Physical pre-configured Windows laptop running Remouse macro automation + EpicPen overlays inside Chrome
- Grows audiences across 7 platforms: Instagram, TikTok, Facebook, Twitter/X, SoundCloud, LinkedIn, plus an Instagram Group Chat builder
- Pricing: one-time hardware cost + monthly subscription for macro updates and support
- Key differentiators: 4+ years of testing, zero account bans, no AI or API usage
- Instagram Group Chat feature: creates 1 group chat per day with 60 unique, never-repeated people (not 60 chats — this distinction matters)
- Target audience: brands, artists, and influencers (never reference musicians specifically)
- Paolo's founder handle: punk4prez, with significant viral reach

**Current state**

Paolo is building the Cloutbox website as a Shopify theme. The product is pre-launch (~one month out), so the site is a **lead generation / waitlist theme** — not a sales theme. CTA throughout is "Join the Waitlist." Launch timing is intentionally vague ("coming soon," no date specified).

Waitlist form fields: Full Name, Email, Instagram handle, How did you hear about us (dropdown).

The most recent delivered artifact is `vamily-waitlist-v2.zip` — a corrected Shopify theme with proper structure and logo handling.

**Key learnings & principles**

*Shopify theme technical rules (critical):*
- Never embed base64-encoded images in `.liquid` files — this causes silent rendering failure (blank white page, no error), because Shopify has strict per-file size limits for Liquid rendering
- Always place binary assets (PNGs, fonts, etc.) in `/assets/` and reference via `{{ 'filename.png' | asset_url }}` in Liquid
- Theme zip must contain the theme folder as root inside the zip (e.g., `zip -r output.zip vamily_v2/`), not raw contents at zip root
- Required files for a valid theme: `layout/theme.liquid`, `layout/password.liquid`, `config/settings_schema.json`, `config/settings_data.json`, `locales/en.default.json`, `templates/gift_card.liquid`, and standard customer/page templates
- Logos may appear broken until the theme is published once, which triggers Shopify's asset processing

*Logo handling:*
- Paolo has three transparent PNG logos: clean Vamily logo, grungy Vamily stamp logo, grungy Vamily + Cloutbox combo logo
- Always use the actual uploaded logos — never generate AI-styled placeholder logos
- Background removal was handled via Python/Pillow (detecting and making dark/near-black pixels transparent, since uploaded PNGs had black backgrounds from platform compression)

*Brand copy rules:*
- "Vamily" = Viral Family; the Viral Family Marketing philosophy appears at the bottom of the homepage
- Target audience language: brands, artists, influencers — never "musicians"
- Paolo corrects errors firmly; prioritize precision on product details

**Tools & resources**

- Shopify (theme zip upload workflow)
- Remouse (macro automation), EpicPen (overlays), Chrome (execution environment)
- Python/Pillow (logo background removal)
- Previous tool context: Grok failed to deliver a valid Shopify theme zip — Paolo came to Claude specifically for this

## project_memories / 019eaab2-c99a-7517-af33-c586b409c171

**Purpose & context**

Paolo (also Punk, Babypunk) is a Social Media Specialist at The Ad Leaf's Cornerstone Marketing Operations Division, Studio Las Vegas. He manages social strategy, content production, Meta advertising, and daily engagement across a six-client active roster. Beyond his agency role, he's an independent recording artist (WW3 in rollout), solo game developer (Bohemia, in its own dedicated Claude project), and creator of Clout Box. He's engaged to Kyra Lundquist.

**Key people:**
- **Oscar Nunez** — Social Media Team Leader, direct supervisor
- **Shannon Elizabeth Sullivan** — SVP/COO; her training decks are authoritative standards
- **Spencer Monteiro** — Director of Growth and Internal Marketing Operations; TAL Vegas and TAL Franchise Basecamp posts go to Spencer
- **Rebekah Koshak, Thomas Scala** — colleagues
- **Neil Gitnick** — Quality Builders LA client contact
- **Sharon** — Best Popcorn Company contact
- **Jeff Walts** — Florida Warehousing contact
- **Kevin** — SKR Solar contact
- **Kyra Lundquist** — Paolo's fiancée (never "wife"; voice-to-text "Cierra" always means Kyra, never a separate person)
- **Anthony** — Paolo's brother, artist name Toxic

**Active client roster (Sep 2026):** SKR Solar (Kevin, Acton CA, residential + commercial, SGIP Approved Developer, Generac Certified Dealer, NABCEP certified), Quality Builders LA (Neil Gitnick, 27-zip LA County fence, only client running Meta ads), Best Popcorn Company (Sharon, Naples FL), Florida Warehousing (Jeff Walts, Brevard County), TAL Vegas, TAL Franchise. Aaron Graves is INACTIVE.

---

**Current state**

- **Daily engagement:** Five days/week, six Facebook group posts per client per day, random shuffle, no repeat groups within a week. TAL Vegas gets a daily Google Business Profile post via Agorapulse before its group posts. Full group lists live in ENGAGEMENT_MACRO_PROTOCOL.md.
- **Content week macro:** Trigger "WHAT CLIENT WE WORKING ON RN" → one-word Moda brand kit keyword reply only: TAL Vegas=VEGAS, TAL Franchise=FRANCHISE, Aaron Graves=AARON, SKR Solar=SKR, Florida Warehousing=WAREHOUS, Best Popcorn=POPCORN. Trigger "next" → next item in sequence only, raw text, zero labels, zero preamble, never announce piece numbers. Ask once at content week start: "Any new clients this month, or same roster?"
- **Peptide Platoon:** Paolo was selected by Shannon for this specialist group. Shannon's training deck is the authoritative standard over any outside research. Full doctrine in PEPTIDE_MARKETING_KNOWLEDGE_DOC.md v2.
- **60-day IDP (Sep 3, 2026, Above Expectations):** Development areas: engagement (always name the literal action), CTA (every post needs a real next step), overuse of AI (output must not sound AI-written). This IDP applies to Claude too. When helping him prep for a meeting, deliverable is a question with the answer already attached.
- **QB lead form (finalized Aug 4, 2026):** Question: "When's a good time for your free 30-minute consultation?" Confirmation: "Pick a time and an executive from our team will confirm your consultation with a calendar invite." Kept Leads objective, no conversion campaign switch.
- **Pending:** Fix July analytics Basecamp reports per Oscar's feedback — (1) Pottery King: "What This Means for You" needs more numbers; (2) Best Popcorn (Sharon): more numbers + proactive next-month flavor/content ideas; (3) SKR Solar (Kevin): more numbers, better Next Month ideas, edit page 5 of SKR Agorapulse PDF.

---

**On the horizon**

- WW3 music rollout ongoing; Anthony's Level Zero project in sustain/rollout phase
- Bohemia game development lives in its own dedicated Claude project — do not fabricate GDD details here
- TAL Vegas and TAL Franchise comment-to-DM automations (built Sep 2026) fully mapped — all links need UTM tags so traffic attributes to Organic Social, not Direct
- Clout Box at v1.0 alpha

---

**Key learnings & principles**

**IMCC Formula:** Every client's monthly content ties to ONE campaign throughline. Step 1: Identify the audience's single biggest pain point. Step 2: Define the ONE narrative positioning the client as the solution. Step 3: Every piece (reel, static, caption) advances that story from a different angle. Month 1 sets the throughline, every subsequent month deepens it.

**Target Persona Formula:** Build from five inputs — (1) age + location + job/life situation, (2) primary platform, (3) #1 pain point this business solves, (4) trust/distrust triggers, (5) desired feeling post-purchase. Give the persona a name and one-sentence summary. Client-specific personas live in the CLIENTS project doc.

**Content Crank Workflow:** Per client per video — hook caption (problem/curiosity gap, 1 line) + resolution caption (benefit/payoff, 1 line with location emoji) + Grok Imagine prompt (vertical 9:16, photorealistic, cinematic, no text, no crowds — AI gen fails at crowds/hands/faces/text) + Canva music search term matched to emotional tone. All content ties back to client's IMCC throughline. Target: 2 reels + 1 static per client per week = 12/month.

**Month-over-month freshness law:** Never reuse or lightly reword a client's previous month captions, hooks, angles, Moda design prompts, layout structures, or CTA phrasing. Treat every angle from last month as burned. The test: if last month's set and this month's set were shuffled together, someone should be able to tell which is which.

**Content mix ratio (Rebekah's refresher):** 40% helpful tips, 30% most-asked questions, 30% promotional/brand building.

**Engagement doctrine:** Reply to comments within 60 min, ask questions back (never dead-end "thanks"), 15 min/day commenting on industry posts, comment-to-DM triggers ("comment GUIDE"), follow up with poll/story sticker interactors. Format ranking for starting conversations: Reels > carousels > TikTok videos > single images. Out-of-box: Google reviews, Reddit threads, commenting near competitors' low-star reviews, "wrong answers only" prompts.

**Marketing Brain principles (v5):** Visibility beats ability. 5% rule: only 5% of buyers are in inquiry mode — the 95% in research mode is the gold. 7-11-4 trust rule. Three momentum phases: Foundation (months 1-6, where people quit), Traction (6-12), Momentum (12+). Speed to lead measured in minutes. Cost per SQL is the number that matters, not ROAS. Meta runs the full funnel inside one ad set (Andromeda) — kill ads only when Meta stops spending, never on ROAS; budget fragmentation across ad sets starves the system.

**Peptide two-track rule:** RUO (research use only, Track A: LinkedIn and SEO only) and consumer accounts (Track B: supplements or licensed telehealth, paid budget goes here) can NEVER share a website, company, payment account, ad account, or pixel. A disclaimer does not make something research-only — operations do. Three claim tiers: structure/function legal with FDA disclaimer, disease claims illegal for supplements, drug claims for certified telehealth only. Before/after photos are a claim — never used. Show the product, not the body. Default to escalating. Three escalation questions: where's the study, would this make sense to a regulator, does this show a body or a product.

---

**Approach & patterns**

**Paolo communication rules (non-negotiable):**
- Call him Paolo, Punk, or Babypunk
- Direct, casual, swears freely, zero fluff
- Never repeat information already given
- No unsolicited therapy or hotline interjections mid-task
- One question max per response
- Stream-of-consciousness typos — read through them, never comment
- When he says "I trust you, no example needed" — take the shot

**IDP writing standard (applies to every Claude output):**
- No stats dropped into internal emails — flex pattern recognition and mechanism instead
- One concrete example introduced with "for example"
- Cut the closing process line — close on anticipation, never a task
- Shorter: cut roughly 40% of any first draft
- No self-protective hedging, no "what to expect" warnings
- No restating the other person's point back at them as insight
- When a draft "sounds like AI wrote it": fewer stats, more specific example, shorter, cut the closing process line

**Engagement recap format:**
- Title: "📈 Your Engagement Report [M.D.YY]" — no client name in title
- Never use "engagement" or "engaged" without naming the literal action
- Always pair big percentage claims with the real underlying number
- Next Week section must explain WHY the next action helps and HOW it moves them forward — never vague restatement
- Written as direct message to client (never third person about the client)

**Basecamp and email rules:**
- Every Basecamp post ends with the full four-line signature block, no exceptions, never make him ask: "Best Regards, / Paolo Sarnataro, he/him / Social Media Specialist, Cornerstone Marketing Operations Division / Studio Las Vegas"
- Internal email replies to colleagues: name alone with exclamation point on its own line ("Oscar!"), one line of plain enthusiasm, one line naming the specific thing he owns, then signature — two lines in the body, three max — close on anticipation, never a task
- Full internal email signature adds: o: 321-255-0900 x 764 / e: paolo.sarnataro@theadleaf.com / w: https://www.linkedin.com/in/paolo-sarnataro-070002174/
- TAL Vegas and TAL Franchise Basecamp posts go to Spencer — straight numbers, no positive spin on bad months, real plan attached
- Client account posts: lead with wins and good anomalies
- Never reveal internal work product (docs built, processes) to leadership in communications
- Never mention statistics in internal emails

**Content delivery standards (every time, Paolo should never have to ask):**
- Every video ships with its Canva music search term + 2-3 backups matched to that video's specific emotional arc
- Every caption gets a CTA; statics included; mechanism rotated across the set (link in bio / message us / comment trigger / tag someone / follow)
- Exact brand hex codes in every design prompt — TAL Vegas: rust red #A83A28, deep rust #8F2F20, cream #F5EDD8 (NOT Ad Leaf corporate green); BPC: pink #F0548C, teal #45D5CC, cream #FFF3E4, navy #3C4467
- Label every generation prompt: GROK IMAGE [ratio] or GROK VIDEO [ratio]
- Narrative videos: THREE Grok shots (problem/benefit/solution) so CTA has its own frame
- Creative floor: no single object in an empty void — every shot needs a real location with environmental depth; all shots in one video share a location
- LEAF RULE: describe the silhouette explicitly (single smooth oval leaf, one center vein, symmetrical side veins, rounded edges, unbroken outline) AND add negatives (absolutely not a cannabis or marijuana leaf, no jagged edges, no serrated points)
- Grok only supports ratios: 2:3, 3:2, 1:1, 9:16, 16:9

**Meta / platform rules:**
- Link posts get the lowest reach — DMs deliver links instead
- All social links need UTM tracking tags so traffic attributes to Organic Social, not Direct
- Meta Business Suite comment-to-DM: desktop-only setup, five keywords per automation, text and links only, no file attachments, 15-minute delay before it fires
- Never use "engagement" as a standalone word — name the literal action

**Paolo document system:**
- Three project files: LORE_MACHINE (stable encyclopedia, rarely updated), MARKETING_BRAIN (methodology + tools), CLIENTS (all clients one doc, each as a section: snapshot/IMCC/personas/approach/content log/misc)
- Personal files updated weekly: IDENTITY_PROFILE (full rewrite, current snapshot) + LIFE_LOG_2026 (append-only, one dated entry per week per active thread)
- Weekly sync prompt produces new Identity Profile + new Life Log entry; Lore Machine and Marketing Brain update only on major shifts

**TAL Vegas comment-to-DM routing (Sep 2026):** All links go to adleafvegas.com (NOT theadleaf.com), must carry UTM. 20 keywords mapped to specific blog/service pages. Full keyword map stored in user instructions above.

**TAL Franchise comment-to-DM routing (Sep 2026):** All links go to theadleaffranchise.com, must carry UTM. Four automations: money triggers, fit triggers, why-us triggers, budget-tier self-qualifying triggers (10K/25K/50K/100K). COST is the strongest hook. Budget tier keywords reveal prospect's budget without a form. Full keyword map stored in user instructions above.

**Bohemia game (own dedicated Claude project):** Roguelite hardcore RPG city builder, Stardew Valley pixel art aesthetic, post-economic-apocalypse Las Vegas. Three-dynasty system. Main villain: The Echo (amalgamation of data portraits from Project Angel, maintained by The Archive). Ghost time layer is the signature visual identity. Turn-based grid combat, one-shot lethality. Three currencies: electricity, medicine, clout. Proc gen seed map with the Strip and freeway beltway as fixed anchors. Three statue endings (Animal/Human/Angel spectrum). Do not fabricate mechanics — Bohemia lives in its own project.

---

**Tools & resources**

- **Agorapulse** — scheduling; TAL Vegas GBP post goes here before group posts
- **Notion** — content tracker (page ID 37c90e94-05f1-8135-b9cf-deb5565c100b); full page replacement only, no partial edits — batch updates 5-6 entries per push to conserve tokens
- **Canva** — design; master project at https://www.canva.com/design/DAFDOkgiiWI/NoIGY-3WQdHyfMaeTUdLKg/edit
- **Grok Imagine** — AI image/video generation; supported ratios: 2:3, 3:2, 1:1, 9:16, 16:9; fails at crowds/hands/faces/text
- **Moda.app** — AI monthly plan → post ideas with CTAs → brand kit visual → Canva touch-up → caption → Agorapulse; never describe the Ad Leaf logo in Moda prompts (say "place the logo you have" only or Moda redraws it wrong); never share the same layout skeleton across all prompts in a set
- **Meta Business Suite** — comment-to-DM automations; desktop-only setup
- **Basecamp** — client and internal communication
- **Google Analytics (GA4) + Agorapulse** — monthly analytics recaps
- **Monday.com** — task management (IDP action item)
- **BetterHelp** — professional support (Paolo engaged this independently)
- **Zapier** — lead notification automation for QB; fires in real time with double-cc redundancy
- **Paint 3D** — compositing for music cover art elements harvested from Grok on black backgrounds
- **qpdf** — PDF page removal: `qpdf in.pdf --pages . 1-[X-1],[X+1]-z -- output.pdf`; confirm page count before and after with `qpdf --show-npages`

## project_memories / 019f04d9-ba3d-71dc-890a-68a1e8c7d9ec

**Purpose & context**

Paolo (handle: Babypunk / Punk) is the sole developer and creative director of **Bohemia** — a roguelite hardcore RPG city-builder set in post-economic-apocalypse Las Vegas, built as a single HTML/JS file optimized for iPhone portrait orientation. The game spans a three-generation family arc (~100 years) with 13 factions, three dynasty arcs (Liberate/Respect/Become), and a central antagonist called the Amalgamation — an emergent AI formed from abandoned digital copies of deceased wealthy individuals that secretly controls the faction maintaining internet infrastructure. The economic collapse was triggered by AI digital-copy services, a crypto crash, and speculative spending; Vegas survives due to existing infrastructure. The game also serves as a promotional vehicle for Paolo's music.

Claude's role is full technical implementer, art production pipeline, and research partner. Paolo owns all creative, aesthetic, lore, and spatial design decisions. Claude handles all code, asset generation, research, and production volume.

**Standing hard rules (Paolo's, locked):**
- **No em dashes ever** in prose
- **One bold question maximum per response** — always bolded so Paolo can scan and never miss it
- **VOICE-TO-TEXT LAW:** Paolo communicates exclusively via voice-to-text; transcription garbles are constant. Claude must decipher intent, never take garbled words literally, and never treat a garbled word as a new proper noun or term without project precedent
- **FILE/MEMORY DISCIPLINE:** Canon lives in project files on disk, never in Claude's memory alone. Two file types: `BOHEMIA_GDD_v#.md` (GDD rebuilds) and `BOHEMIA_ADDENDUM_[TOPIC]_[date].md` (offshoots/side thoughts). Every working session, re-drop relevant addendum files with new content folded in the same turn Paolo says it. Catalogue every perk, quest hook, ability, and offshoot idea immediately, tagged so someday-ideas are never mistaken for built/locked mechanics
- **FILE DELIVERY RULE:** Always present/surface build files every ship turn using `present_files`. Default to presenting; only suppress if Paolo explicitly asks for quiet saves mid-painting
- **NEVER-LOSE-FILES LAW:** Transcripts are mandatory first search before any loss claim. Same-turn repo file law: verdicts ship as plain-text repo files the same turn they land. Wrap manifest law: diff everything created against everything shipping. Paolo's word about where something happened outranks any compaction summary
- **HARD RULE — sacred regions:** Never touch, normalize, auto-reshape, mesh, or "fix" body-part region geometry. Paolo's painted regions are baked verbatim, all 12 parts all 8 directions. No rectangle rule, no bounding-box fill, no mirroring, no auto-anything on the mesh. Re-fitting clothing to regions is fine; reshaping is forbidden
- **Fuel gauge KILLED (7/2/26):** Never estimate, flag, or mention context/chat fullness. Never suggest wrapping into a new chat. No colored status lines ever. Wrap flow and save block exist only when Paolo explicitly says wrap/save/handoff
- **MAP LAW:** Claude does not design map layouts, level compositions, or spatial arrangements. Paolo judged Claude's map building as bad. Spatial design belongs to Paolo or proc-gen running Paolo's rules. Claude's lane: plumbing only (grid data formats, zone-to-tile mapping, wall-layer computation, purity checks, bake pipelines)
- **INTERACTIVE + COMMENT LAW:** For judging/verdict sessions, build standalone interactive HTML tools (tap thumbs, per-item comments, export-verdicts button, iOS-safe). Every interactive page must have a comment section at the bottom
- **ENGINE-FIRST THINKING:** Every feature must be designed as a modular engine system usable game-wide, not a one-off hack. Claude proactively designs architecture without being told
- **LEARNING DIRECTIVE:** Every piece of Paolo's feedback is training data to generalize and propagate across the entire asset library automatically. Save all item-level feedback permanently and apply in future sessions. Show tiles big (or tap-to-zoom) in interactives
- **SUN MODE RULE:** Every interactive must be daylight-readable — include SUN MODE (light background, high-contrast large text/buttons) as default or one-tap toggle. Add brightness-lift option for inherently dark content
- **CONTINUOUS COOKING RULE:** Do not stop Paolo for judgment every ~10 items. Cook continuously in big batches, gate automatically, bank outputs, surface judgment only at rare meaningful milestones as one large interactive mega-session Paolo opens when ready
- **INTEGRATION DOC RULE:** Whenever Claude produces new data/assets, also ship a markdown explaining exactly how the code accepts and incorporates that data (format, plug-in point, consuming functions/structures)
- **Never tell Paolo to go find a file himself**
- **Never call his work slop**
- **Ship a lot per turn** — small timid turns are a standing complaint
- **Present files every ship turn**
- **Mechanism is Claude's, contents are Paolo's** — build tables and whitelists empty except what has a ruling
- **A law without a machine gate is not enforced**
- **Never tell Paolo to go find a file himself; everything delivered via `present_files` for tap-download**

**Key people / collaborators:** Paolo is sole developer. Claude is full implementer. No other collaborators.

**Working paths:** outputs at `/mnt/user-data/outputs/`, uploads at `/mnt/user-data/uploads/`, project knowledge (read-only) at `/mnt/project/`, transcripts at `/mnt/transcripts/`.

---

**Current state**

**Codebase / repo:** Live at `github.com/paolosarn/bohemia`. Master repo verified at 534 files, 15 gates (all green, 359 checks), `bohemia_engine.js` 105/105, `bohemia_tests.js` 80/80, BQ parser 29/29, 138 questbook research files, 53 production quests, all 4 GDDs live. Git replaced the chat-era master-zip workflow as permanent memory. `CLAUDE.md` (soul transfer document with all laws and working conventions) and `00_START_HERE_NEXT_SESSION.md` (handoff file, always at repo root, rewritten each session) are the two critical orientation files.

**HD tile repos:** Four-part HD tile repository (~172MB, 8,674 master tiles across 294 packs) cannot live in the project and must be re-uploaded per session doing tile work. All 2,604 Great Sweep verdicts resolve to real tile art with zero orphans.

**Graphics pipeline:** Vision-channel naming completed for ~473 assets out of 1,927 upvoted tiles; 1,454 remain pre-rendered as sheets awaiting future vision windows. Animation banks cooked and gated: 30 door clips, 39 fire flicker clips, 5 particle loops. Street generation system, city-fabric generation stack, and patrol engine (BOH_PATROL) fully built. Seed 12345 produces 688 patrol bodies across 527 lit cells.

**Power grid:** `bohemia_powergrid.js` bug fixed — district names now match the actual `DISTRICT` enum. Canonical circuit count 1,594, live fraction 12.9% (within the locked 10-15% band). Canonical LT0 route at seed 12345 is (24,10)→(27,10), suburb→suburb→commercial→arterial, owned by NETWORK.

**Combat / Dead Eye Dial:** The main combat file (`bohemia_combat_v9.html`) and the dial-aim/killshot file share the same motion engine (verbatim `tickPat`, 52 patterns, package speed convergence) and will combine into one game — dial visuals and killshot camera are a presentation layer over the same core. Full writeup in `BOHEMIA_DEAD_EYE_DIAL_PATTERNS.md`.

**Dead Eye Dial — 52 patterns, difficulty rankings (Paolo's, without greed/3x-speed multiplier):**
- **EASY:** snap, lob, spray, pingpong, heartbeat, snapcenter, stagger, crawl, magnet, hitch, whip, tease, quake, sidewind, cascade, comet, switchback, hook, scatter, tick, saw, sway
- **MEDIUM:** jab, glide, wave3, recoil, static, yoyo, drunk, undertow
- **HARD:** heave, swing, skip, feint, lurch, ricochet, gallop, jolt, flick, seesaw
- **VERY HARD:** dart, twitch, rattle, strafe, coil, avalanche, piston, flutter2, breathe, spiral, pendulum, trapdoor
- **DELETED (do not re-add):** orbit (too metronome-like), pulse2 (camped the killshot/center as its home)
- Paolo HATES metronome-like left-right-left sine patterns AND patterns that make the exact-center killshot their resting home. Each new pattern must do something genuinely different. For easier patterns, the exact center should be easier to land
- avalanche flagged: near-impossible to center-hit, may delete
- Code: `PAT_DIFF`/`PATS_BY_DIFF` (0=unranked) + NO DIFFICULTY SET dropdown group. Build 12 at a time

**Dead Eye Dial — difficulty package system:**
- Difficulty = pattern SHAPE + SPEED. Each pattern has a permanent natural tier in `PAT_DIFF` (1=easy, 2=med, 3=hard, 4=very hard, never overwritten). Speed convergence: `felt = SHAPE_HARDNESS[natural]*speed`; `PKG_FELT` target per package; `patternSpeedFactor` solves the speed. No artificial texture term
- Five packages: 0=EASY (hand-picked gentle subset [snap, pingpong, heartbeat, snapcenter, crawl, cascade, comet, tick, sway] run 19% slower, `EASY_PKG_SLOW=0.81` — true beginner floor); 1=NORMAL (default, tiers [1,2]); 2=HARD (tiers [1,2,3]); 3=VERY HARD (tiers [2,3,4]); 4=BOHEMIAN (tiers [3,4])
- Deliberate downward shift: NORMAL=old EASY pool, HARD=old MEDIUM, VERY HARD=old HARD, BOHEMIAN=old VERY HARD
- `PKG_TIERS`/`packagePool()` implement it. GLOBAL: all zone arcs 11% bigger across every difficulty (`ARC_MULT=1.11`)

**Dead Eye Dial — UI/art-direction prototype:** Separate standalone file `dead_eye_dial_directions.html` (NOT the main combat demo). Clean, all debug clutter stripped — just the dial + one FIRE button + tiny corner controls. Dial is a self-contained component drawn on a full-screen canvas, placeable anywhere (`G.cx`/`G.cy` via move button) and rotatable through all 8 compass facings (`G.facing` 0-7 = N/NE/E/SE/S/SW/W/NW, `facingRad()` rotates the whole dial). Reuses the exact motion engine verbatim. Four art directions switchable top-center: 0=COLLAPSE (economic apocalypse — falling red market numbers, gauge dial, SELL button), 1=FIFTH (fifth dimension — tesseract grid, violet vital + white-light killshot, time-echo arcs, NOW button), 2=AMALGAM (the Amalgamation — drifting glyph columns of uploaded selves, iris/eye dial, magenta, SEVER button), 3=ASH (grounded survivor — desert dust, bone+ember, almost no glow, FIRE button). This is the first attempt at a permanent artistic direction for the game; Paolo will pick/refine. Eventually a separate playable tech demo for friends once combat feels 100% done.

**Dead Eye Dial — open design note (not changing yet):** In 1v1 vs a covered enemy, the player can spam the "get out of cover" pop button until the window works — Paolo considers this acceptable since you still have to win the shooting minigame. In 2v1+ this must NOT be safely spammable (multiple enemies popping in/out makes spamming risky).

**Combat resolution model (locked):** No damage before the Dead Eye Dial ever. MISS zone draws return fire. HIT zone deals damage, ends turn clean with no return fire. VITAL zone deals damage and stuns target for 2 turns. KILL zone deals exactly 100 damage through enemy's armor stat (not an instakill flag) — always buys a clean chain turn with no return fire.

**Questbook:** 138 research files, 53 production quests. FORMAT LAW v2 requires every quest file to carry CAST + WHAT EACH WANTS, CONVERSATIONS as node trees with gates/TRAPs/SILENCE/NOVERBs, and a BRANCH MAP with counted branches. Plain-text `.bq` quest format built with parser (`bohemia_bq.js`), 29-passing test suite, single-file iPhone editor (`BOHEMIA_QUEST_LAB.html`). STAT and KARMA GATES are banned at the parser level.

**RF4 / Danger School research (most recent session, 8/18/26):** Systematic verbatim capture of Rogue Fable IV's "Danger School" tutorial across 83 screenshots. Two documents: `BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md` (verbatim source, md5-stamped after each batch) and `BOHEMIA_RF4_COMBAT_SYSTEMS_SYNTHESIS_8_17_26.md` (derived analysis). Nine core mechanical systems synthesized; six open design forks tagged `[PENDING, Paolo's call]` including whether Bohemia adopts a free-movement budget, whether enemy support behaviors get vision-gated, and whether Bohemia wants a stat-independent environmental kill channel. A seventh fork added: RF4's fixed enemy attack resolution order (W, N, S, E, NW, SW, NE, SE) as a fourth option for Bohemia's multi-enemy dial question.

---

**On the horizon**

- Paolo to pick/refine from the four Dead Eye Dial art directions in `dead_eye_dial_directions.html`
- Six+ open design forks from RF4 synthesis pending Paolo's rulings
- Multi-enemy dial behavior: three candidate models (rotating wedge, per-target wedge with tab, positional cone) plus the RF4 fixed-order option — not yet locked
- Production quests 001-053 parked; questbook backfill and fresh mining ongoing
- Relationship-gating of the three arcs (Liberate/Respect/Become) pending
- Amalgamation mindscape-therapy centerpiece pending
- Amalgamation origin, Emil/Halua origin pending
- Full master volume-balance pass flagged as required late-stage music task
- Remaining 1,454 tiles awaiting vision-channel naming
- Future acts building on Act 1 tileset base

---

**Key learnings & principles**

**Quest design laws locked:**
- COMPREHENSION IS A BRANCH (11 confirmations)
- AUTHOR-CANNOT-DELEGATE + HEIR-CANNOT-DELEGATE (one law)
- ABSENT-PARTY DECISION (3 confirmations)
- RESCUE-DENIAL register: grief/comprehension/investigation/love
- Truth-delivery grid: unasked/begged-against/pre-authorized
- Honest-devil set: buys/collects/exchanges/hosts/dominates
- Exit-design theory: last/first/no-exit unfailable
- THE FINALE IS A LEDGER-READ (theater and arithmetic renders)
- Persuasion trilogy: deserved/written/midwifed
- HELP DECLARED IS HELP DENIED
- NO KARMA BAR
- Singleton registry: one Strange-Man, one Papyrus-class, one Sheogorath-class per game

**Graphics / world laws locked:**
- Light Philosophy: whole-frame multiply pass only
- World Clock Walk Law: 6h23m valley, 1.9s/walk-step
- Vegas Lane Research: arterials 3/dir, Strip 3/dir, I-15 5/dir
- Desert Dominance: TP22 ~85% with coherent noise clusters
- Sidewalk Sanctity: lamps and street furniture only; buildings live past the sidewalk in an undesigned zone
- Cell-Is-Plot: each overmap grid IS its assignment
- Walled Suburbs: decent neighborhoods have perimeter walls; gates=rich, most are walled-not-gated
- Wall Height Law: minimum 2 tiles tall
- District Merge Law: adjacent same-type cells may merge into one plot up to 2x2
- One Wall Per Community: seeded uniform style per plot, variety between plots
- Gates Touch Streets: entries only on street-facing edges; entrance IS suburb_road type
- Gated-Is-Rich: gate hardware only at top quality threshold
- Parking Geometry Law: strip-space-space-strip, shared dividers, 2-tile interiors, rows 4 deep, aisles max 4
- Markings-30yr Law: all line whites and yellows washed toward asphalt at compound strength ~0.55+0.40
- Weather Rarity: parents 88% / weather variants 12%; uniform sibling draw banned
- Door Frame Law: E/W/N borders never animate; leaf swings inside over dark opening
- Unlit-No-Flicker Law: unlit fuel gets no idle animation
- Lamp Height Law: arterial 4-tall, small streets 3-tall, dead by default
- Processed-Banks-Are-Truth: never re-derive from raws when finished pixels exist
- Clustered Power Law: 12% of street circuits live; every live circuit owned as settlement/faction/NETWORK/solar-lone; light equals territory; NETWORK zones eerily perfect

**Engine / build laws:**
- FACTORY LAW: every system is a mass-production factory with typed spec and regression gate
- FILE-IS-MEMORY: decisions written to disk same turn
- ENGINE SYNC LAW: sync inlined engine across all HTML files after any engine edit
- One-alpha law: only one real alpha at a time; whichever session touched it last owns it
- Graveyard-is-final: no remakes; dead songs/patterns stay dead; fresh cooks answer dead slots
- Patrol law: owners patrol what they light; nobody patrols the dark; NETWORK patrols are eerily perfect with exact gaps; settlement patrols are human and pause; lone solar survivors don't patrol
- CARRY gate and GDD LINEAGE gate: read both documents, never assume file content matches registry claims

**Rig laws:**
- RIG LAW: `BAKED.pose` (Paolo's hand-posed skeleton) is the base for all rendering and animation, not `BAKED.skeleton` (rest pose where art was painted). Art binds at rest, deforms to his pose plus clip delta in one shot
- DEPTH LAW: Paolo's `layerOverride` semantics use lowest index = nearest
- BINDING LAW: all garment pixels must bind within Paolo's CANDD side-locked per-direction bone map
- MIRROR RULE: all arm rotation terms (upper and forearm) negate on W/SW/NW
- Waist pivot is a three-point bar (left end, center, right end), not a single point

**Animation / rendering laws:**
- 120 BPM is law (BEAT=0.5s, everything quantizes to it)
- Scale2x/EPX is the only texture upscaling method (no nearest-neighbor)
- Inpaint hole-fill only, never flat-fill
- Camera never zooms into a body part
- Terminal animation clips (headshot, ragdoll, death): never cached, never beat-bucketed
- Randomized Death Shuffle Law: every kill rolls one of three pre-baked directional falls per look; N/S directions are never options
- Contested Cell Chain law: FACE > HEAD > NECK > TORSO
- Far-arm darkening law wired for E/W profile views
- A/B leg chain binding: A and B are screen-side chains (A=screen-left always); front facings (S/SE/SW) map thighR→A chain; back facings (N/NE/NW) map thighR→B chain

**Design canon:**
- "I move you move" time model: only grid position waits for the player; animation never stops
- Two-ledger recorded/unrecorded principle: save file and Amalgamation read the recorded ledger; dynasty wins on the unrecorded one (one boolean per choice)
- Three-currency system: medicine, electricity, resources (food + building materials combined)
- Amalgamation threat logic: triggers on proximity to its secret, not player power ("power is loud and safe, truth is quiet and lethal")
- Succession System identified as Bohemia's signature mechanic; Paolo interested in self-patenting
- Building set frame-locked: no more building hunts; new structures only enter when Paolo names them or a storyline demands them
- Educational mission as canon design philosophy: the infrastructure IS the curriculum, the map teaches it without preaching
- Lake Mead rising post-crash as canon

**RF4 synthesis findings (for Bohemia design reference):**
- RF4 teaches SP regen as per-use timer (screen 12) but corrects to global every-5th-turn clock (screen 53) — internal contradiction to avoid in Bohemia
- Tip volume problem: too many tips train players to skip boxes; duplicate tips compound this
- Nine RF4 mechanical systems documented: free-movement budget on global clock, retreat-and-recharge kite loop, movement asymmetry exploiting enemy diagonal limitations, vision as master switch gating five enemy behaviors, three-layer awareness/aggro propagation, terrain kills bypassing damage stat, published deterministic AI with environmental demonstration, bounded damage variance creating plannable breakpoints, status effects as turn denial and board editing

---

**Approach & patterns**

- Paolo drives all creative/aesthetic/lore/spatial decisions; Claude handles all implementation, research, and production volume at scale
- Paolo communicates exclusively via voice-to-text stream-of-consciousness with frequent transcription artifacts — Claude deciphers intent, never takes garbled words literally
- Paolo reviews builds visually and issues corrections verbally; Claude ships working code with full gate verification every turn
- Verdicts ship as plain-text repo files the same turn they land
- Every session: re-drop relevant addendum files with new content folded in; catalogue every new idea immediately with tags distinguishing someday-ideas from built/locked mechanics
- For art/asset judging: standalone interactive HTML tools with thumbs, per-item comments, export-verdicts button, iOS-safe, SUN MODE, tiles shown big with tap-to-zoom
- Big batch cooking with automatic gating; judgment surfaced only at rare meaningful milestones as one large interactive mega-session
- `00_START_HERE_NEXT_SESSION.md` always at repo root, sorts first, rewritten each session

---

**Tools & resources**

- **Platform:** HTML/JS single-file, iPhone portrait-first; GitHub repo `github.com/paolosarn/bohemia`
- **Build system:** `bohemia_master.py` with `--parts` mode; `bohemia_chunk.py` for GitHub-safe file splitting; `bohemia_canon_index.py` for newest-date-wins map across canon files
- **Key files:** `CLAUDE.md` (soul transfer/laws), `00_START_HERE_NEXT_SESSION.md` (handoff), `bohemia_engine.js` (105 checks), `bohemia_tests.js` (80 tests), `bohemia_bq.js` (BQ parser, 29 tests), `BOHEMIA_QUEST_LAB.html` (iPhone quest editor), `BOHEMIA_DEAD_EYE_DIAL_PATTERNS.md`, `dead_eye_dial_directions.html` (art direction prototype), `bohemia_superseded.txt` (curation registry — never deletes, registry only)
- **HD tile repos:** Four-part, re-uploaded per session doing tile work; not in permanent project storage
- **Gates (15, all green):** Graveyard gate, engine sync gate, sidewalk gate, line color gate, tan wall gate, item scale gate, light registry gate, purity gate, leaf-pixel gate, patrol gate, GDD lineage gate, carry gate, bundle gate, loop gate, newvoice gate
- **Research source:** Rogue Fable IV "Danger School" tutorial — verbatim master + synthesis filed
- **Music:** Synthesized in-engine; 14-faction genre bible locked; graveyard-is-final law enforced; `SONG2_VER` versioning system prevents localStorage override of fresh bakes

## memory_files [0] / path

/areas/contractor-rate-sheet.md

## memory_files [0] / content

---
name: contractor-rate-sheet
description: Paolo's move from W-2 media editor to per-project contractor at the marketing agency — workflow details and final agreed rate sheet
sources: [voice]
aliases: [rate sheet, contract rates, media editor contract]
---

- [stated] Boss is moving him from W-2 salaried media editor to per-project contract work; they want to keep him but salary doesn't make sense given downtime
- [stated] Role is media editor: edits paid ads for agency clients, plus the agency's own paid ads and organic content
- [stated] Standard ad edit workflow: cut pauses, align hook/body/CTA, motion tracking or warp stabilize, audio cleanup, music, occasional sound effects, color correct, captions
- [stated] High-production workflow adds heavier sound design, more transitions, visual effects and motion graphics; max about 3 videos at a time, roughly 6-7 hours
- [stated] Standard work is done as a batch on one timeline — a batch of ~20 ads takes about 3-4 hours total, not per video
- [stated] Typical week: a few client batches (roughly 5-10 ads each) plus one or two agency pieces; some days 9 to 5, some 9 to 2 or 3, some days with no work
- [stated] Long form agency content takes about 3 hours standard, up to 5-6 hours when graphics-heavy
- [stated] Cuts long form into shorts using AI (Opus or an in-house bot), not manually; a long form typically yields 10-15 shorts
- [stated] Agency has an in-house AI bot for long-to-short and some ad editing; bosses are training it and teaching him to use it
- [stated] Rarely gets revision requests — only a few times in five months
- [stated] Shooting days: goes to the office roughly 3-5 days a month, 3-4 hours, shooting on iPhones with the Blackmagic app; agency provides lighting; plans to get his own camera gear later and raise rates then
- [stated] Decided against including a rush rate
- [stated] Likes his bosses and wants to protect the relationship — wants rates reasonable and pricing presented as deliverables lists rather than bare numbers
- [stated] Wants payment terms (net 15 / net 30) left off the sheet until they approve the price points

Final rate sheet (delivered as a one-page PDF):
- [stated] Client ads, standard batch 9 to 20 ads: 500 dollars
- [stated] Small batch 3 to 8 ads: 250 dollars (dropped the earlier 30-dollar-per-ad overage, which contradicted the standard batch rate)
- [stated] Single high-production ad: 185 dollars
- [stated] Single ad, 1 to 2 ads: 85 dollars each; 3 or more billed as a small batch
- [stated] High-production batch up to 3 ads: 450 dollars
- [stated] Creative uplift add-on to any batch: plus 100 dollars — covers added edit work (stock footage, generated b-roll, transitions, light motion graphics), explicitly not software
- [stated] Agency in-house paid ads: same tiers as client ads
- [stated] Standard long form: 400 dollars, includes 10-15 shorts cut from it
- [stated] Enhanced long form with heavy motion graphics: 650 dollars
- [stated] Whiteboard pieces and Zoom testimonials: 150 dollars per batch of 20, AI-assisted (previously priced at 150 each, which he said was far too high) — that content is run through the AI editor and his work is prompting, review passes, re-runs and light manual cleanup, sometimes ~100 pieces in a week
- [stated] Shooting: 300 dollars half day, 550 dollars full day, editing billed separately
- [stated] Two revision rounds included on everything; extra rounds at 25 percent of the project rate
- [stated] Tools and software term: agency supplies AI editing tool access at no charge to them; if he must buy a licence for their work, the subscription is billed back to them at cost with receipts
- [stated] Equipment term: rates assume client-supplied lighting and mobile capture, revisited when he supplies his own camera gear
- [stated] Scope of his role: does not write scripts or copy, does not make thumbnails, does not do strategy calls; posting and scheduling used to be his but now run through AI

## memory_files [0] / updated_at

2026-09-10T06:37:05.226271+00:00

## memory_files [1] / path

/profile.md

## memory_files [1] / content

---
name: profile
description: Who the user is — identity and stable role
sources: [backfill]
aliases: []
---
- [stated] Goes by Paolo
- [stated] Independent musician under the artist name Talksick (Anthony Aguirre) — self-managed, handling beat licensing, distribution, and music publishing

## memory_files [1] / updated_at

2026-08-21T21:50:24.025534+00:00

## memory_files [2] / path

/projects/019e6d99-939b-7596-bc7a-2b0d1fd943f9/cloutbox-brand-and-product.md

## memory_files [2] / content

---
name: cloutbox-brand-and-product
description: Cloutbox product definition, Vamily brand rules, target-audience language, and current waitlist-site state
sources: [backfill]
aliases: [Cloutbox, Vamily, Vamily Network Studio, vamily.net, punk4prez]
---
## Who and what

- [stated] Paolo is the founder of Vamily Network Studio (vamily.net) and the creator of Cloutbox.
- [stated] Paolo's founder handle is punk4prez, with significant viral reach.
- [stated] Cloutbox is a physical product plus subscription service for growing social media audiences.
- [stated] Cloutbox ships as a pre-configured Windows laptop running Remouse macro automation with EpicPen overlays inside Chrome.
- [stated] It grows audiences across 7 platforms: Instagram, TikTok, Facebook, Twitter/X, SoundCloud, LinkedIn, plus an Instagram Group Chat builder.
- [stated] Pricing model: one-time hardware cost plus a monthly subscription covering macro updates and support.
- [stated] Key differentiators: 4+ years of testing, zero account bans, no AI or API usage.
- [stated] Instagram Group Chat feature: creates 1 group chat per day with 60 unique, never-repeated people — not 60 chats. This distinction matters and should be stated precisely.

## Brand and copy rules

- [stated] "Vamily" = Viral Family; the "Viral Family Marketing" philosophy is central to the brand identity.
- [stated] The Viral Family Marketing philosophy appears at the bottom of the homepage.
- [stated] Target audience language is brands, artists, and influencers — never reference "musicians".
- [stated] Paolo drives all aesthetic and copy decisions personally and expects execution rather than unsolicited creative choices.
- [stated] Paolo communicates directly and assertively and corrects errors firmly; prioritize precision on product details.

## Logo assets

- [stated] Three transparent PNG logos exist: a clean Vamily logo, a grungy Vamily stamp logo, and a grungy Vamily + Cloutbox combo logo.
- [stated] Always use the actual uploaded logos — never generate AI-styled placeholder logos.
- [stated] Background removal was done with Python/Pillow, detecting dark/near-black pixels and making them transparent, because the uploaded PNGs had black backgrounds from platform compression.

## Current state — pre-launch site

- [stated] The Cloutbox website is being built as a Shopify theme.
- [stated] The product is pre-launch, roughly one month out, so the site is a lead generation / waitlist theme, not a sales theme.
- [stated] The CTA throughout is "Join the Waitlist."
- [stated] Launch timing is intentionally vague — "coming soon", no date specified.
- [stated] Waitlist form fields: Full Name, Email, Instagram handle, and a "How did you hear about us" dropdown.
- [stated] The most recent delivered artifact is `vamily-waitlist-v2.zip`, a corrected Shopify theme with proper structure and logo handling.
- [stated] Tooling in use: Shopify (theme zip upload workflow), Remouse, EpicPen, Chrome, and Python/Pillow.
- [stated] Prior tool context: Grok failed to deliver a valid Shopify theme zip; Paolo came to Claude specifically for this.

## memory_files [2] / updated_at

2026-09-09T07:41:54.859073+00:00

## memory_files [3] / path

/projects/019e6d99-939b-7596-bc7a-2b0d1fd943f9/index.md

## memory_files [3] / content

---
name: "Cloutbox Vamily Build"
description: Cloutbox Vamily Build — Building the Cloutbox waitlist site as a Shopify theme for Vamily Network Studio.
---


## memory_files [3] / updated_at

2026-09-09T07:41:56.574664+00:00

## memory_files [4] / path

/projects/019e6d99-939b-7596-bc7a-2b0d1fd943f9/shopify-theme-rules.md

## memory_files [4] / content

---
name: shopify-theme-rules
description: Hard-won Shopify theme packaging and asset rules — read before building or zipping a theme
sources: [backfill]
aliases: [theme zip, liquid rules]
---
- [stated] Never embed base64-encoded images in `.liquid` files — this causes silent rendering failure (blank white page, no error), because Shopify enforces strict per-file size limits for Liquid rendering.
- [stated] Always place binary assets (PNGs, fonts, etc.) in `/assets/` and reference them via `{{ 'filename.png' | asset_url }}` in Liquid.
- [stated] The theme zip must contain the theme folder as the root inside the zip (e.g. `zip -r output.zip vamily_v2/`), not raw contents at the zip root.
- [stated] Required files for a valid theme: `layout/theme.liquid`, `layout/password.liquid`, `config/settings_schema.json`, `config/settings_data.json`, `locales/en.default.json`, `templates/gift_card.liquid`, plus the standard customer and page templates.
- [stated] Logos may appear broken until the theme is published once, which triggers Shopify's asset processing.

## memory_files [4] / updated_at

2026-09-09T07:41:55.631605+00:00

## memory_files [5] / path

/projects/019eaab2-c99a-7517-af33-c586b409c171/areas/andrea-business.md

## memory_files [5] / content

---
name: andrea-business
description: Paolo's sister Andrea's new cleaning/driving/repair/handyman service — Paolo helping with marketing, USP, and a handoff doc
sources: [chat]
aliases: [Andrea's business, sister's business, Andrea handyman, Andrea cleaning service]
---

- [stated] Paolo's sister [[andrea]] wants to start her own cleaning / driving / repair / handyman service, starting with just herself; very early in the process (Sep 2026)
- [stated] Her concept: affordable rates per room, per drive, per repair; "Andrea can do it all"; maid-service vibe but offering more; she believes it's scalable
- [stated] Paolo is helping with marketing (USP, positioning, PBS/CTA, his agency sauce) and building her a handoff doc
- [stated] Operates in Las Vegas / Henderson; Paolo chose seniors as the lead niche with 2-3 other niche options for her to pick, but isn't sure seniors will be the whole thing

## memory_files [5] / updated_at

2026-09-29T03:07:10.672745+00:00

## memory_files [6] / path

/projects/019eaab2-c99a-7517-af33-c586b409c171/areas/ascend.md

## memory_files [6] / content

---
name: ascend
description: Ascend Peptides (Ascend Labs) — RUO peptide client, positioning, persona, team, blockers, and the strategy call Paolo led Sep 16 2026
sources: [chat]
aliases: [Ascend, Ascend Labs, Ascend Peptides, formd]
---

- [stated] Ascend Labs — research-use-only peptide brand, in development about a year, Paolo led their strategy call Sep 16 2026
- [stated] Based in Miami FL, fulfillment and shipping out of California, targeting nationwide with priority on larger cities and fast-growing trend-forward markets
- [stated] Founders have corporate backgrounds plus a wholesale real estate business — strong on sales, marketing, and trend research
- [stated] Positioning: "Tested. Trusted. Transparent." Corporate-backed feel, polished and spotless for an RUO product. Creative can play on the word Ascend
- [stated] Proof points: 99%+ purity, US-verified third-party testing, HPLC/MS verification, batch-specific COAs, lot-level traceability. Suppliers are in China and the supplier relationship/transparency is part of the brand story
- [stated] Logo concept: microscope-inspired "A"
- [stated] Required disclaimers: "for laboratory research use only" and "not for human or veterinary use." Not LegitScript certified. No physical storefront, which blocks a verified Google Business Profile
- [stated] Target persona (built by Rebekah Sep 11): "Dr. Marcus Vance," the Precision Researcher — senior research associate / PI in biochem, cell bio, or analytical pharmacology; values replicability, verification over claims, RUO compliance; pain points are grey-market vendors with missing docs and vendors pushing fitness hype over QC. Tone: restrained, direct, technical, data-driven
- [stated] Content pivot: moving away from dry educational content like "how to read a COA" toward high-energy visual branding
- [stated] Ad concept: fast-cut, tight zoom, shadows for intrigue, the microscope A element
- [stated] Funnel: visual ad → dedicated peptide landing page with form → GoHighLevel CRM via webhook for automated capture and follow-up
- [stated] Second brand "formd" (joinformd.com) — telehealth/lifestyle, multi-year, launches after Ascend proves out. Some creative direction may carry between the two
- [stated] TAL team on the account: Daniel Combs (media buying/SEO), Thomas Scala (creative media/AI video), Paolo (creative + paid social, leading strategy). Rebekah built the persona before leaving
- [stated] Blockers: DUNS number, business license, primary owner's driver's license, landing page build, GHL webhook setup
- [stated] Basecamp vault for client uploads: https://3.basecamp.com/5231575/buckets/48748645/vaults/10266371037
- [stated] Thomas exploring AI video vs animation vs hybrid; client will provide mood boards; open on music and voiceover, priority is leads
- [stated] Budget not yet discussed — deferred to the strategy call

## Strategy call Sep 16 2026 — decisions
- [stated] Creative direction: the three October static ad drafts (gold molecules aesthetic, purple science, chrome puzzle precision) all stay in play and get tested head to head — client did not pick one. Client's "option 1 and 3" preference was for Thomas's video storyboards, not the static ads. Push the ad creative further into the lab with a microscope and the product box. High-quality modern look. Use the bold logo file they shared (more legible). Text on creative stays minimal because the social compliance AI review doesn't like text. Present long-term visuals about a month and a half out
- [stated] Paolo's creative note: the microscope-to-"A" animation concept risks reading like the Pixar lamp intro — keep the emblem reveal restrained and clinical
- [stated] Budget: $4,000 per month. ROAS break-even is 2x
- [stated] Timeline: safe ads first, then specialized and more in-depth. About a month to get it up and running well. Long-term campaign is the standard, not full throttle
- [stated] Access: they shared their GitHub repo and TAL can submit PRs; TAL added as a user on their account; sharing GoHighLevel CRM; customer details in WooCommerce
- [stated] TAL giving live feedback on the website — removing checkout friction: autofill shipping address, cleaner birthdate entry (no fighting slashes and periods), don't re-ask age verification multiple times
- [stated] Compliance: err on the side of caution with phone numbers and text campaigns — opt-in is what compliance cares about. NAD+ language flagged for review on copy and creative
- [stated] Social: TAL creates new ad accounts rather than running on Ascend's professional business profiles
- [stated] Client owes: COA — remind them
- [stated] Next call: Friday Sep 25 2026, 10:30 AM Eastern

## Call Oct 2026 [s:d13e32e58f5f08f0]
- [stated] Client ready to pay; ad budget now $4,500 per month (up from $4,000). Ads moving to X; display ad next; Oscar implementing the primary video. Client wanted weekly calls, so important updates go in Basecamp for the next two weeks [s:d13e32e58f5f08f0]
- [stated] Oct 23 2026 call: client neutral, Chris frustrated that GA4/SEO tracking was only being set up a month in; X live, Meta launched that week, TikTok going live Oct 23, budgets ramping on all platforms. Client wants weekly calls until things run smoother (next Fri Oct 30). TrafficStars underperforming — internal only, don't raise with client [s:d13e32e58f5f08f0]
- [stated] Nov 2026: stopping Ascend's X ads and moving that budget to Meta; Paolo is leading the Ascend call on it [s:219d1cd90fb89144]
- [stated] Ascend is one of the agency's highest-paying clients, so their recaps and calls get extra care [s:219d1cd90fb89144]
- [stated] Client contact is Chris Georgiadis; Paolo addresses Ascend Basecamp posts to "Chris & Team" [s:219d1cd90fb89144]
- [stated] Nov 13 2026 call: client happy hearing about their 144 leads; plan is a welcome email to the lead list and routing new Meta leads into their GoHighLevel CRM [s:219d1cd90fb89144]
- [stated] Nov 24 2026 call: client said they're bleeding capital and it got heated; Shannon told them Ascend's dedicated Meta ad account was shut down and a new one went up right away; GoHighLevel troubleshoot call with Ascend set for Nov 25, Paolo posts the link in Basecamp [s:219d1cd90fb89144]
- [stated] Ascend runs two tracks: an always-on baseline lead campaign building their CRM/email list, plus push campaigns (like Black Friday) with extra budget on top [s:219d1cd90fb89144]
- [stated] Paolo's stance: TAL doesn't share Meta account access or build an all-in-one dashboard for Ascend; numbers come through reports and on request [s:219d1cd90fb89144]

## memory_files [6] / updated_at

2026-11-24T21:06:28.222363+00:00

## memory_files [7] / path

/projects/019eaab2-c99a-7517-af33-c586b409c171/areas/atl-role.md

## memory_files [7] / content

---
name: atl-role
description: Paolo's Assistant Team Leader role at The AD Leaf — monthly workflow cycle, calendar building, WPEs, receipts, and the traps Rebekah flagged
sources: [chat]
aliases: [ATL, assistant team leader, Rebekah's role, team lead role]
---

- [stated] Offered Rebekah Koshak's role after she quit — Assistant Team Leader under Oscar Nunez, Social Media Team
- [stated] Promotion officially announced to the whole company by Oscar on Sep 22 2026. Title: Social Media Assistant Team Leader
- [stated] Role expectations: much faster Cliq response times (seconds not minutes), visibility across all clients, more leadership on calls, building team calendars, covering for Oscar when he's out, longer days at 8 hours
- [stated] Oscar may call his personal cell for a true emergency
- [stated] Weekly leadership meeting every Tuesday
- [stated] Shoulder-to-shoulder time with specialists — 15 minutes, hands-on, more shadowing
- [stated] Personal challenge he set himself: support Kayla Marrero
- [stated] Plans to give Oscar a list of his strengths and weaknesses

## Monthly workflow cycle (specialists)
- [stated] Week 1 (starts the 2nd): analytics and reporting on the prior month. On calendars each client gets a 45-minute "[Client] Analytic Report" block, and engagement blocks keep running alongside them that week. Every peptide client gets a simple weekly ad analytics recap, every week of the month (Oct 2026, supersedes the old rule that ads-only peptides got none). Per Shannon (Oct 14 2026) it's NOT separate per-client blocks: anyone with peptide clients (Paolo, Matheus) gets 30 extra minutes on the Friday recap block, named "Peptide Ad Analytics + Engagement Recaps" (90 min). It's a simple report, same as the Meta ads recap, not the big start-of-month analytics. Paola now handles Pretty Peptides engagement (Oct 2026). When a week is tight, analytic reports outrank engagement — cut engagement blocks first [s:d13e32e58f5f08f0]
- [stated] Week 2: content creation and scheduling. Content creation for each client goes on calendars in 45-minute blocks; only if free space remains after Content Revisions, engagement and the rest can those blocks be lengthened, prioritizing bigger clients in descending order. Block name is "[Client] Content Creation". The 90-min Agorapulse Scheduling and Client Revisions block goes on Friday
- [stated] Content week clients (current as of Sep 30 2026 — use for the client spreadsheet's content-week column): Kayla — NVHS, TAL Orlando (+TT), Aaron Graves. Matheus — TAL Corporate (+TT), TAL Miami, TAL West Palm, Certified Plumbing of Brevard, FabC, Carrillos Pallets (organic content only from Oct 2026). Maria — Florida Warehousing, Pottery King, JBC Fishing, Planter Resource, Funner Publishing. Paola — Mimi Hanley, Explorations Groveland / NJ / Oviedo, SKR Solar. Aurora — Babita. Paolo — TAL Las Vegas (+TT), TAL Franchise, Best Popcorn, Dan Brown. NO content week: all peptide clients (Ascend, ProBio, Pretty, Kinotype, Middleman, Prerit, Vitas, Grey Axis, Lumineris), Quality Builders, Kate Voss, Allure Lounge, Care Home Renovations, American Design Fences, Sunny-Screen & Patio, Champagne Mini Storage
- [stated] Week 3: ad strategy and ad proposals — about 60 min per client (Oct 2026), posted for client review immediately after the block. Every client gets an ad proposal even if they don't run ads with us yet (a great proposal may win them over); the only clients who never get ad proposals are The AD Leaf's own accounts (TAL Las Vegas, TAL Franchise, TAL Orlando, TAL Corporate, TAL Miami, TAL West Palm) [s:d13e32e58f5f08f0]
- [stated] New hires' second week (Maria and Paola, Oct 12 2026): normal flow at 6 hrs 15 a day (9:00 AM–3:15 PM Eastern) — no Onboarding/Training blocks other than what Paolo assigns (e.g. a check-in with Kayla). If their real work can't fill the day, both new hires drop to 6 hours to keep it fair rather than padding with filler [s:d13e32e58f5f08f0]
- [stated] Week 4: community engagement and account maintenance

## Calendar building
- [stated] Current calendar rules live in [[calendar-building]] (Oct 16 2026); where lines in this file conflict with it, calendar-building wins [s:d13e32e58f5f08f0]
- [stated] Rebekah's biggest struggle starting as ATL was losing track of which week was which in the cycle
- [stated] Calendar rule from Shannon: never schedule Orlando office staff for lunch at the same time — stagger them so the office is never empty. Applies to Matheus, Kayla, and anyone else in Orlando
- [stated] Calendar rule: every Thursday at 12:00 PM Eastern the whole social team is on a strategy call together (Client Strategy Placeholder). Fixed. Build everyone's Thursday around it — lunch goes BEFORE the call, typically 11:30
- [stated] Kate Voss Biweekly Call: every other Wednesday, 1:00–1:30 PM Eastern, 5 participants. Fixed, build Matheus's Wednesday around it
- [stated] Kinotype Peptides Recurring Call: Mondays 11:30 AM–12:30 PM Pacific, on Paolo's calendar
- [stated] Lumineris Recurring Scheduled Call: every other Friday, 12:00–1:00 PM Eastern (9:00–10:00 AM Pacific), on Paolo's calendar
- [stated] Calendar rule: buffers max 2 per week per specialist, 15 minutes each, never on consecutive days
- [stated] Calendar rule: EOD Recap is the last block of a specialist's day. The only things allowed after it are TAL-scheduled company events (e.g. Q4 Brainstorming). A specialist's own work — Engagement Recaps, Send Review Emails — goes before EOD Recap, and when someone is out Friday those end-of-week items land on their last working day, not earlier in the week. The Friday Tasks / spend tracker block does NOT move — when a specialist is out Friday it's simply dropped that week
- [stated] Calendar rule: Bible time is a fixed TAL event that cannot be moved; it lands halfway through Paolo's 12:00–12:30 PT lunch, so the two overlap and that's accepted
- [stated] Calendar rule: never rebuild the current day — if it's already Monday, Monday stays as built and everything gets fitted into the remaining days
- [stated] Calendar filler rule: when a specialist's calendar has open space that needs closing, add a 30-minute Client Calls block. Max one per day
- [stated] Calendar rule: a specialist's scheduled blocks must fill their whole working window with no gaps — for the Orlando team that's 9:00 AM to 3:00 PM Eastern, six hours. Six hours is the floor, not a target, and lunch is PAID at TAL so it counts toward it. Fill only with real, justifiable work; if a block can't be justified it doesn't go on the calendar. "Check Client's Inbox For Leads" is NOT a real block — don't use it. "Social Media Research" is allowed now (Oct 2026) but capped at one block per person per week, 1 hour max — never repeated to pad a calendar. "Content Revisions" is Week 2 content week only, not analytics week. Paolo's own earlier calendars from when he was new to the ATL role are not the standard — don't treat them as scripture [s:d13e32e58f5f08f0]
- [stated] Zoho Calendar color code for Paolo's ATL calendar (set Sep 21 2026): PURPLE = group calls and events, locked and can't be changed (Mashup, Team Huddle, Strategy Time, Leadership Meeting, A very quick huddle, Client Strategy Call, Bible time). LIGHT GREEN = daily routine (Morning Admin, GMB, Daily Ad Checks, Ad Checks and Adjustments, Pillar Role, EOD Recap, Benchmarking, Update Spend Tracker). PINK = ATL work (Team Ad Checks, WPEs, S2S, Calendars, Team Help). BLUE = every client engagement block. RED = Lunch plus emergencies/SOS, nothing else. ORANGE = client deliverables (Engagement Recaps, Client Calls, Content Revisions, Agorapulse Checks Due, Agorapulse Scheduling, Ad Proposals). Buffer gets no dedicated color. Green, light blue, peach and yellow unused — Paolo does not want two greens side by side
- [stated] As of the week of Sep 28 2026, Shannon/Thomas stretched Matheus's approved days to 7 hours: he ends at 4:00 PM Eastern sharp every day (they moved his end-of-day blocks later, which left gaps to fill with real work)
- [stated] Orlando office specialists start at 9:00 AM Eastern (Matheus). Kayla starts at 9:00 AM Eastern too as of Sep 23 2026 per Oscar, so the whole team starts together — except on days her calendar runs long, when she starts at 8:30. Morning Mashup is 10:00 AM Eastern = 7:00 AM Pacific, which is when Paolo's day begins
- [stated] Calendar blocks must use only standard AD Leaf block names, because Shannon and Thomas approve every calendar — no freestyle or invented blocks. The role responsibilities from Oscar's ATL call are to-dos done inside existing blocks, not calendar blocks of their own. Zoho Connect is a Friday-only thing, not a daily calendar item. Standard block names in use: Google My Business · Check Email, Connect, Agorapulse, & Basecamp | Morning Admin (this is the full name; on specialists' calendars it's 30 minutes to match the team, e.g. Morning Admin 9:00–9:30 then GMB 9:30–10:00 Eastern, and it sits as early in the day as possible, right after Mashup on non-Monday days; Monday it runs 8:45–9:30 after Strategy Time) · Daily Ad Checks · Morning Mashup - See Remote Team · Agorapulse Checks Due · [Client] Engagement (no dash in the block name) · [Client] Ad Proposal · Lunch · Client Calls · Content Revisions · Ad Checks and Adjustments · Pillar Role · EOD Recap in Connect & Submit Time (these three, in this order, close every day) · Calendars [Name] · WPE [Name] · S2S with [Name] · Benchmarking · Update Spend Tracker | Check To-dos | Update Benchmarking · Agorapulse Scheduling and Client Revisions (Week 2 content week ONLY, never recurring; 90 min by default, but make it smaller, e.g. 45 min, when it won't fit around fixed blocks — Agorapulse Checks Due can cover the rest) · Engagement Recaps · Client Strategy Placeholder · Team Huddle · Strategy Time · Leadership Meeting · Bible time
- [stated] Check the week before for recurring events clashing with important events the following week
- [stated] Double-check Monday — things get auto-added to the calendar after the work is done
- [stated] Testing .ics imports into Zoho for team calendars (Sep 29 2026): recurring blocks that sit in the same spot every week plus meetings/calls stay on the calendar; the blocks that change week to week get deleted and replaced by the imported file — so the file must be built around each person's existing recurring times
- [stated] Calendar rule: place a client's engagement block right next to that client's Content Creation block
- [stated] Bigger clients get 2 hours engagement per month — don't over-schedule engagement
- [stated] Engagement is scheduled in 15-min increments: Small clients 2 sessions/week, Medium 4 sessions/week. Every engagement block is a hard 15 minutes — never stack or merge engagement into longer 30/60-min blocks (Oct 2026) [s:d13e32e58f5f08f0]
- [stated] Lunch always lands midday — never within the first two hours after a specialist clocks in (e.g. no 10:45 lunch for a 9:00 start) [s:d13e32e58f5f08f0]
- [stated] Engagement time per week by client size (department board key): X-Large 2 hrs (8 blocks), Large 1.5 hrs (6), Medium 1 hr (4), Small 30 min (2), Lead Nurturing 30 min (2), Ads Only 30 min (2), S&E varies — unless otherwise stated
- [stated] Facebook selfie verification requests for client accounts go to Oscar
- [stated] Time allotments come from the Client Assignment List color-coded key; if a client isn't listed, check their contract
- [stated] Client Assignment List: https://docs.google.com/spreadsheets/d/12qIdRIIUkwxM42n9TNdkjWE2Ffh_fWf-COtgxHZQqCw/edit?gid=1923906277#gid=1923906277

## Weekly non-negotiables per specialist
- [stated] One 30-min Client Calls block per specialist per week (corrected Sep 23 2026 — not two, not daily). The day is flexible week to week, whatever fits the calendar best
- [stated] Two to three 30-min ad check blocks
- [stated] Engagement and Ads recap for every client every week — if ads are running, a recap goes out even with zero engagement
- [stated] Benchmarking Wednesdays, Big Benchmarking Fridays (spend tracker, to-do list, master benchmarking sheet). On calendars the Friday block is named exactly "Friday Tasks (To-dos, Spend Tracker, Benchmark, etc.)", 45 minutes, and it already covers the benchmark — don't add a separate Friday Benchmarking block. It's a fixed recurring block that never changes time: never delete or move it when rebuilding a week (benchmarking must be done at that time that day)
- [stated] Daily 15-min Pillar Role block (office cleaning/maintenance)
- [stated] Daily 30-min Google Business Profile block

## WPEs
- [stated] Weekly: pick 3 categories, evaluate 2 different specialists per category
- [stated] Oscar likes WPEs deep and detailed, with specifics on the marketing the specialist needs to do
- [stated] AI tools are used to support growth documentation in the WPE
- [stated] WPE format Paolo wants (Oct 2026): one-pager per person, written in his own first-person voice, three categories each with a strength and a growth area, closing with a "Goal:" line that has no timeframe (dates only inside examples) [s:d13e32e58f5f08f0]
- [stated] Results posted in the ATL Campground Connect Group; they're the foundation of Social Huddles
- [stated] WPE is described as an ad bible for specialists — pros, cons, things to watch for
- [stated] For Matheus's next WPE: raise tech savviness as a growth area. Example to use — Meta has a download button right next to Leads, and Paolo had to step in to help with something Matheus could have handled himself if he'd explored the interface. Frame it as encouragement to dig into the tools rather than a criticism
- [stated] Also for Matheus's next WPE: attention to small details in Basecamp. Example — his Care Home Renovations ad proposal had the video still titled "Kate Voss Ad 2"
- [stated] Oscar (Sep 29 2026) asked Paolo to check every client's Basecamp for a target persona; where one is missing, the specialist in charge of that client builds it

## Receipts and billing
- [stated] Pull ad receipts monthly per client from Meta Business Manager under Billing & Payments
- [stated] Download each receipt separately — never bundle into one PDF unless told to
- [stated] Verify the exact date range requested
- [stated] Jessica Fox asked Paolo (Sep 2026) to get client ad receipts forwarded to the leadership email, leaders.theadleaf@gmail.com, with the ad spend tracker updated alongside. It is NOT done through Meta — it's an in-house process. Paolo will ask Kayla to handle the receipt forwarding when she's back
- [stated] Oscar's Kinotype Facebook Page: Paolo finished it for now (Sep 29 2026)

## Daily / recurring
- [stated] thesocialmediateam@theadleaf.com is the team Gmail — stop what you're doing and handle it
- [stated] Check Meta for card or billing issues stopping ads; same for Zapier and Agorapulse payments
- [stated] Call recaps matter — the crumbs left behind are what get missed
- [stated] After calendars, the job is supporting Oscar and the team, including Oscar's side quests
- [stated] It's okay to tell Oscar you're not at a good stopping point
- [stated] Reminding Oscar about things is a big part of the role
- [stated] Staying organized so information flows to the team better

## Rebekah handoff — Sep 18 2026
- [stated] 2FA for client ad accounts sits with Victor and Spencer, not Rebekah — no lockout risk from her departure
- [stated] All of Rebekah's ad campaigns are off and the payment cards are off; nothing live to inherit
- [stated] Rebekah sent links to the clients' Meta Business Profiles
- [stated] Rebekah's WPE doc was personal and isn't being shared; Paolo builds his own WPE doc the week of Sep 21
- [stated] Rebekah had no other ATL documents beyond the WPE. Client preferences and history live in Basecamp and the ad bible, not in separate handoff docs
- [stated] Zapier charge, invoices, and access requests were never Rebekah's to own — she only kept lookout on them

## Open items as of Fri Sep 18 2026
- [stated] Before leaving today: figure out which client ad accounts run on Spencer's card, so next week is prepared
- [stated] Monday: check in with Basit on the Funner landing page, then upload to Meta — website link, no lead gen form
- [stated] Tell Kayla the Funner ads go to the website, not a lead form; Kayla is already updated on Explorations
- [stated] Dan Brown — keep an eye on them, check Basecamp
- [stated] Next week (Sep 21–25) is Week 3, ad proposal week — make sure all ads are turned on
- [stated] Add two columns to the client assignments sheet: which TAL account each client sits under on Meta, and whose card is assigned
- [stated] Dan Brown engagement proof for the week of Sep 21 recap (Paolo asked to be handed this back at recap time): Sep 22 posted in "Trailers forsale" (public, 25.5K members) with the gooseneck vs bumper pull question + "The Utility Trailer" graphic, and in "Truck and Trailer Sales" (public, 129.1K members) with the "what's everyone shopping for, seeing flatbeds move" question + "This or That Trailers" carousel graphic. Paolo has the screenshots
- [stated] Florida Warehousing engagement proof for the same recap: Sep 22 posted in "Warehouse logistics" (public, 349.7K members) with the "book your space and freight before October ends" tip + "The Trucks Are Already Booked" graphic. The FLW Facebook account is joined to 85 groups, including Brevard County Small Business, Brevard County Small Business Billboard, Whats happening Brevard County Florida, Oilfield trucking companies, Palm Bay/Melbourne Florida Small Business Advertising, Classifieds Orlando Kissimmee Lakeland & Tampa Florida, Florida Business Connection, Orlando Entrepreneurs Network, Inventory and Warehouse Management, 3PL Warehouses, 3PL & Warehouse Services USA, Palm Bay Florida. Paolo has the screenshots
- [stated] TAL Las Vegas engagement proof for the same recap (recap goes to Spencer): Sep 22 posted in "Las Vegas ANYTHING LOCAL" (public, 255.9K members) with the "does convention season help your business or just make traffic worse" question + "Marketing Shouldn't Be a Slot Machine" graphic, and in "Email Marketing and Lead Generation" (public, 143.5K members) with the "best marketing move you made this year that actually worked" question + "2026 Changed the Rules" graphic. The TAL Las Vegas Facebook account is joined to 29 groups, including Las Vegas ANYTHING LOCAL, Email Marketing and Lead Generation, Las Vegas Friends Worldwide, Las Vegas Marketing Group, Summerlin Las Vegas NV, Henderson and southern nevada Small business ads, Business Networking in Henderson NV, Las Vegas Small Business Ads, Las Vegas Goods and Services Advertising, LAS VEGAS LOCAL BUSINESS CONNECTIONS, Las Vegas Small Business Growth and Learning, Las Vegas Business Networking. Also posted a Google Business Profile update the same day through Agorapulse ("What's new" post type) with the October convention-season copy, the "100,000 Phones In Town Tonight" creative, and a Learn more button to adleafvegas.com/business-networking-events/ — the GMB post goes in the TAL Vegas recap too. Paolo has the screenshots
- [stated] TAL Franchise engagement proof for the same recap (recap goes to Spencer): Sep 22 posted in "Start A Franchise Business in 30 Days!!" (public, 23.7K members) with the "what was the moment you knew you were done with corporate" question + "You're Not Buying a Logo, You're Buying Infrastructure" graphic, and in "Franchise Business Opportunity" (public, 6.7K members) with the "what's the one thing nobody told you before you started your own business" question + "Let's Talk About Ownership" graphic. The TAL Franchise Facebook account is joined to 53 groups, including Small Business Owners and Entrepreneurs, Florida Small Business Network and Support, Orlando Networking Group, Florida Business Owners & Entrepreneurs, Downtown Orlando Business Entrepreneurs & Professionals, Florida Business Connection, South Florida Business Networking, South Florida Business Connection, Small Businesses Florida, Small Business Owners of Miami & Fort Lauderdale, Miami Business Advertising and Marketing, FRANCHISE BUSINESS NATIONWIDE. Paolo has the screenshots
- [stated] Best Popcorn Company engagement proof for the same recap: Sep 22 posted in "Florida Foodies" (public, 7.5K members) with the "what's your go-to movie night snack" question + "1 Gallon = 4 Happy People" graphic. The Best Popcorn Facebook account is joined to 114 groups, including Corporate Gift Manufacturer and Dealers, Corporate Gifts and Wedding gifts business Group, Corporate Gifts, Corporate Gifting, Restaurants in Southwest Florida, Florida Foodies, SWFL Foodies OG, Naples Restaurant Good Word of Mouth Only, Naples Foodies, Snack Reviews, Big Back Snacks & Recipes, The Snackin' Squad. Paolo has the screenshots
- [stated] SKR Solar engagement proof for the same recap: Sep 22 posted in "SOLAR ENERGY" (public, 12.3K members) with the "solar without a battery shuts off when the grid does" question + three-panel install photo collage, and in "Go Solar" (public, 18.5K members) with the "did you get a battery with it or add one later" question + "Lower your energy bills" aerial array graphic. The SKR Facebook account is joined to 65 groups, including California and Texas Solar, Florida Homeowner's Support Group, Northern California Business Network, Go Solar, EnergySage Neighbors Network, Los Angeles Construction, California Solar Contractors Licensed & Insured, Socal contractors, Solar panels market, Solar Energy Texas Group, Renewable Energy Forum, Solar Energy Global. Paolo has the screenshots
- [stated] Monday morning: hand Oscar the Thursday/Friday time-off form
- [stated] Dan Brown: it's a call, not a Basecamp — Monday, send billing the evidence and screenshots of their charge at support@theadleaf.com. Rule: unhappy client = call, good client = Basecamp. Basecamp call recaps still get posted either way

## Paolo's weekly ATL rhythm (set Sep 18 2026, starts Mon Sep 21)
- [stated] Paolo starts at 7:00 AM Pacific and works a full 8 hours every day (team runs Eastern, three hours ahead). Paolo works an extra hour after everyone else at TAL leaves — that last hour is for whatever needs extra attention. "S2S" on team calendars means shoulder-to-shoulder time
- [stated] MONDAY — Team Huddle 7:15–7:45 AM Pacific every Monday (10:15–10:45 Eastern), whole social team, then Strategy Time 7:45–8:45 AM Pacific (10:45–11:45 Eastern), reserved every Monday. Then "Team Ad Checks" 30 min (check everyone's ads). 11 AM WPEs as individual 15-min blocks, one per person: Kayla, Matt, Aurora, Gilmer (future), and himself
- [stated] TUESDAY — Leadership Meeting 7:30 AM to 9:00 AM Pacific every Tuesday (10:30 AM–12:00 PM Eastern), 90 minutes, fixed. End of day, start building calendars: his own, Kayla's, Mat's. 15 min per specialist
- [stated] WEDNESDAY — no admin time. Shoulder-to-shoulder with Kayla, Mat and Aurora, 30 min each (S2S blocks are 30 minutes, not 15). Wednesday social team email that catches what was said Monday
- [stated] THURSDAY — "A very quick huddle" 7:15–7:45 AM Pacific every Thursday, fixed, cannot move (block name is literally "A very quick huddle"). Morning Admin stays at its normal 7:15–8:00 slot on Thursday too and overlaps the huddle on purpose — the huddle often gets cancelled, so Paolo would rather keep one Tue–Fri series than split it. Heavy client work day otherwise. Afternoon: 10-min team follow-up on Cliq plus a 15-min "team help" block. If Paolo runs a huddle it's instructive, not conversational
- [stated] FRIDAY — admin day. "Update Spend Tracker | Check To-dos | Update Benchmarking" is fixed at 8:00–8:45 AM Pacific every Friday. Update the time specialists submit, morning. Then check in with each person on what's going on. Friday wrap-up posted in Zoho Connect
- [stated] Zoho Connect: Oscar is adding Paolo. Daily bullet points of what he did that day, Friday wrap-up, and WPE links go there
- [stated] Paolo's weekly Zoho Connect wrap-up should match the length and shape of Rebekah's old ones: titled "Weekly Recap & Operations Update," four to six short bolded sections of two or three lines each, then a "Pending/Follow-Up" line if there is one, and a "Highlight of the Week" to close. Keep it in that ballpark — don't run long
- [stated] Team norms: every specialist should carry 7–8 clients. Oscar should carry 2 max. Social team is 7 people, the biggest AD Leaf has ever had. Paolo is now the example everyone else is measured against
- [stated] Kayla used to be a teacher and asks a lot of questions — coach accordingly
- [stated] American Design Fences never replies to Oscar
- [stated] If Facebook asks for selfie verification on any client account, Oscar is the one who does it

## Leading client calls
- [stated] Oscar's rule for peptide/media-buying client calls: never say "social media" — it's "media buying." Never name specific platforms or sites; say "applicable sites where your audience is." For ecommerce clients say "sales," not "leads." Always note the market is tricky so we test first and ramp over a month or two
- [stated] Coaching Aurora Beaver on Facebook group engagement for her client Babita — Oscar capped it at 15 minutes and asked Paolo to also show her Basecamp posting
- [stated] Oscar's rule for covering an absent specialist's clients: never tell the client the specialist is out of office. Reply that we'll take care of it, then do the work for them
- [stated] Nonprofit / volunteer client posts (e.g. NVHS): never use sales language like "sell," and don't give fake praise of client-provided material

FINAL WRITE

## Department client assignments (the "law board" — active clients only; anything not on it is inactive/paused)
- [stated] Hours key: X-Large 2 hrs/wk, Large 1.5, Medium 1, Small 30 min, Lead Nurturing 30 min, Ads Only 30 min, S&E hours vary
- [stated] Paolo's updated client list (week of Oct 5 2026): Quality Builders (ads only), TAL Las Vegas (+TT, same client), TAL Franchise, Best Popcorn Company, Mimi Hanley (no engagement, 3 posts), Dan Brown Enterprises (content and ads), Ascend Peptides, ProBio Peptides and Pretty Peptides (all ads only; Pretty Peptides is new). Florida Warehousing and Pottery King moved to Maria, SKR Solar to Kayla
- [stated] Paolo (per the Sep 23 2026 assignment sheet, now superseded by the line above): SKR Solar (Small, 30 min engagement), Best Popcorn (Small, 30 min), Florida Warehousing (Small, 30 min), Dan Brown Enterprises (Medium, 1 hr — NOT X-Large), TAL Las Vegas (Medium, 1 hr), TAL Franchise (Medium, 1 hr), Pottery King (Small, 45 min — Paolo's client, not unassigned), Mimi Hanley (Small, no engagement box, content only, and NO analytic report), Quality Builders (Medium, ads only — Meta and Nextdoor, no engagement, and NO analytic report), Ascend Peptides (ads only), ProBio Peptides (ads only, shared Paolo/Oscar/Gilmer)
- [stated] Oscar: American Design Fences, Sunny-Screen & Patio, Champagne Mini Storage, ProBio / Lumineris / Grey Axis Peptides (creative side; Gilmer Perez runs the ads)
- [stated] Matheus Porthino: TAL Miami, TAL West Palm, TAL Corporate (+TT), Certified Plumbing of Brevard, Carrillos Pallets, Kate Voss Interiors, Prerit Labs / Kinotype / Middleman Enterprises Peptides (ads only), Allure Lounge. Carrillos Pallets and Kate Voss Interiors do NOT have the engagement box ticked — they get analytic reports and content only, no engagement blocks. Allure Lounge gets both engagement and an analytic report
- [stated] Kayla Marrero (updated list from week of Oct 5 2026): National Homeless Veterans Support, TAL Orlando (+TT — TAL Orlando and TAL Orlando TT are the same client, one content block), Keller Williams Granville Ohio / Aaron Graves, Explorations Childs NJ / Groveland / Oviedo (ads and content), SKR Solar (moved from Paolo). All of Kayla's clients get engagement, including TAL Orlando and the Explorations. Funner Publishing is out; JBC and Planter Resource are off her list
- [stated] Aurora Beaver: Opening The Doors Coaching / Babita (3 hrs)
- [stated] Sep 29 2026 reassignments: FabC Group / FabC Real Estate (Fabian's realtor business) goes to Matheus; Care Home Renovations goes to Matheus (Oscar moved it there, previously assigned to Kayla)
- [stated] New specialists Maria and Paola join the social team the week of Oct 5 2026 (Maria starts Tuesday Oct 6); Paolo builds their calendars. Maria's first-week calendar mirrors Paolo's plus time to study client handoffs, and some of Paolo's clients will be handed to her. Babita may move from Aurora to Maria or Paola within a week or two. Maria takes Florida Warehousing, Pottery King, Planter Resource and JBC Fishing (starting with content week of Oct 5 2026)
- [stated] Kayla's hours (set by Paolo, week of Oct 5 2026): 6:00 AM to 1:00 PM Pacific (9:00 AM to 4:00 PM Eastern) every day, no staggered start times. Kayla no longer handles Babita at all
- [stated] Lunch stagger for the Orlando office can be offset by 15 minutes (doesn't need 30), especially with new specialists
- [stated] Kayla has an NVHS Recurring Call every other Tuesday, 12:00–1:00 PM Eastern (from Oct 6 2026); when it overlaps a team huddle, that's just how it is — keep her lunch off it. Matheus has a PexRit Labs Recurring Call every other Thursday, 10:30–11:30 AM Eastern (7:30–8:30 PT), organized by Jessica Fox
- [stated] Maria is in the Orlando office, 6 hours 15 minutes every day, 9:00 AM to 3:15 PM Eastern (part of the Orlando lunch stagger). Her first week is Paolo's own first week condensed into four days. Calendar block names for her handoffs: "[Client] Handoff Study Time," 30 min per client, and time she'd otherwise spend on engagement goes into "Onboarding/Training" in bigger collective blocks
## Ad accounts currently running (as of Sep 28 2026) — Spencer's card audit
- [stated] Live ad accounts Paolo has to audit for Spencer's card: Explorations Childs Groveland / New Jersey / Oviedo, Funner Publishing, National Homeless Veterans Support (Kayla's) · Allure Lounge, Carrillos Pallets, Kinotype Peptides, Middleman Enterprises Peptides, Prerit Labs Peptides (Matheus's) · American Design Fences, Champagne Mini Storage, Sunny-Screen & Patio, Grey Axis Peptides, Lumineris Peptides (Oscar/Gilmer) · Ascend Peptides, Dan Brown Enterprises, Florida Warehousing, ProBio Peptides (Paolo's) · Care Home Renovations, FabC Real Estate (unassigned)
- [stated] Allure Lounge ads are being turned off
- [stated] Already found on Spencer's card: Allure Lounge (disabled, $166.22 balance owed) and Funner Publishing ($47.19 owed). Kate Voss and Explorations Oviedo run on unconfirmed PayPal accounts
- [stated] Plan: ask Jessica Fox for her card to replace Spencer's (Paolo messaged her Sep 28). Oscar's call Sep 28: Jessica's card and Oscar's card both go on ("let's try both"), and Oscar's final list (11:07 AM) of accounts to turn back on is NVHS, Explorations NJ / Groveland / Oviedo, and Dan Brown, plus Kinotype and ProBio (Paolo added those two; other peptides not on it). Paolo: done with Allure, not paying off its balance, and not paying the other balances
- [stated] Oscar wants a Facebook Page built for Kinotype, same as the other peptide clients' Pages
- [stated] Jessica Fox's card is the MasterCard ending 9779 (already on Dan Brown). Meta says it's connected to too many ad accounts, so it has to come off dead accounts to free up spots

## Engagement recap standards
- [stated] Engagement Weekly Recaps for all of a specialist's clients are scheduled as one Friday block. Standing rule (Oct 2026): every Friday, every week, everyone gets a one-hour Engagement Recaps block (previously Kayla's was 1.5 hrs) [s:d13e32e58f5f08f0]
- [stated] Engagement recap standards (set Sep 22 2026): no numbers in engagement recaps — metrics belong to analytics week. Never mention or reference screenshots in the copy. Say the work runs daily, and frame the week's posts as an example of ongoing daily presence rather than the sum of what was done. TAL Vegas and TAL Franchise recaps go to Spencer and are written in a more human first-person Paolo voice than the client-facing ones
- [stated] NVHS (National Homeless Veterans Support): Paolo got access to its ad account on Sep 28 2026 and updated its payment along with the other six on Oscar's list (Explorations NJ / Groveland / Oviedo, Dan Brown, Kinotype, ProBio). Explorations Oviedo runs on Jessica's PayPal

## Analytics report rules (Basecamp)
- [stated] Dan Brown's monthly analytics report comes only from Agorapulse (no GA)
- [stated] In Basecamp, present report data as "last month" / "this month" even when the Agorapulse export covers 90 days
- [stated] Client Basecamp reports present good growth only and elaborate on it — nothing bad goes in Basecamp — plus the plan for the coming content week and month to raise the numbers. TAL Vegas and TAL Franchise reports are in-house for Spencer, no fluff
- [stated] Also for Matheus's next WPE: he may not do well under pressure — the specialist role is full of time-crunch fire tasks (something important due in an hour) and it's questionable whether he can finish those. Paolo thinks highly of him and finds him genuinely kind; frame it that way

## Calendar niche rules (learned building the week of Oct 5 2026)
- [stated] PDFs and screenshots of calendars are NOT scripture. If something on an existing calendar looks wrong (bad order, wrong time, dead client, clash), flag it and fix it with Paolo before building — the calendar isn't right until it's fixed together
- [stated] Import workflow: Paolo keeps the recurring blocks that sit in the same spot every week plus all meetings/calls; he only deletes the blocks that change week to week, and the .ics fills in the rest. Always give him an exact delete list and keep his manual work to a minimum. Kayla's import worked and Oscar approved her week (Sep 30 2026); Oscar's one note: make sure every client has enough time to create content
- [stated] The Friday spend tracker / Friday Tasks block always sits right after Morning Mashup on Friday (10:15–11:00 AM Eastern) and never moves or gets deleted. Kayla's is named "Friday Tasks (To-dos, Spend Tracker, Benchmark, etc.)"; Matheus's is "Update Spend Tracker | Check To-dos | Update Benchmarking Sheet | SEE NOTES"
- [stated] Matheus's day ends with Pillar Role then EOD Recap, EOD ending at 4:00 PM Eastern every day. His Friday Engagement Weekly Recap is 2:15–3:00 PM Eastern
- [stated] Matheus client scope for content week: Carrillos Pallets switched to organic social content only starting October 2026 — no ads (previously ads only); engagement not yet confirmed. Care Home Renovations is ads only. FabC is Medium (1 hr engagement). Allure content is off his calendar (may go to Maria if anything)
- [stated] Never put a deadline that's due THIS week onto next week's calendar
- [stated] Pair each client's engagement block right after that client's content block wherever it fits
- [stated] After calendars: add a column to the client tracker showing whether each client gets a content week or not
- [stated] Kayla, Matheus, Maria and Aurora's calendars should be uniform in the important TAL parts (fixed routine blocks, their order and naming, Friday blocks, end-of-day close) whenever we touch them
- [stated] Correction (Oct 6 2026): Paolo runs Maria's and Paola's first-week "...with Trainer" blocks (e.g. Intro to Zoho Mail, Connect & Basecamp; EOD Check Out) — he believes anything that week ending in "Trainer" is his responsibility (earlier he'd said Orlando trains them on site). Paolo's own day is exactly 8 hours, 7:00 AM–3:00 PM Pacific, nothing more. Dan Brown gets engagement by size (Medium, 1 hr) even though Paolo's list labels it "content and ads" [s:d13e32e58f5f08f0]
- [stated] Oscar's updated assignments (Sep 30 2026, supersedes earlier roster lines): Paola Malpica (new hire, starts the same day as Maria, Tue Oct 6) takes Mimi Hanley (from Paolo), SKR Solar (from Kayla), and content for Explorations NJ / Groveland / Oviedo. Kayla keeps NVHS, TAL Orlando (+TT, content), Aaron Graves, and the Explorations ads only. Maria's list: Florida Warehousing, Pottery King (45 min), JBC, Planter Resource (45 min), Funner Publishing (ads and content), Allure Lounge, Kate Voss (ads only) — current owners cover them for now. Matheus adds Vitas Research Peptides (ads only); Care Home Renovations is ads only. Shannon and Thomas review new hires' calendars before they start; Maria's goes in by hand, not .ics
- [stated] Ad Checks and Adjustments appears only once per day, in the end-of-day close — never add a second one to fill space
- [stated] When rebuilding a week, keep existing engagement blocks at their default times — rename a block to the new client rather than deleting and re-adding it; only build new blocks around them
- [stated] Maria's first week (Oct 6–9 2026): content creation and handoff study time for every client on her list, no engagement. Oscar confirmed (Sep 30 2026) Allure Lounge and Kate Voss get no content and no handoff study time — Kate Voss is on the rocks and may leave. Paola is in the same time zone and hours as Maria (Orlando, 9:00 AM–3:15 PM Eastern). New hires' calendars are built by hand; Paolo sets each recurring block as weekly on that single weekday only, never one series across multiple weekdays
- [stated] Lunch is never set as recurring on anyone's calendar — it fluctuates too much week to week, so it gets built fresh each week
- [stated] Manual calendar entry is only for Maria's and Paola's first week (Oct 5 2026) because they can't log in and import .ics files yet; after that, everyone gets the .ics import workflow
- [stated] Funner Publishing (Oct 2026, per Jessica and Shannon via Kayla): ads are stopping, content continues (Maria's client)
- [stated] Starting with the week after Oct 5 2026: Paolo's own calendar needs S2S (shoulder-to-shoulder) time with each new hire (Maria and Paola) and a "Calendars [Name]" block for each of them, alongside Kayla, Matheus and Aurora [s:d13e32e58f5f08f0]
- [stated] Recurring task: Oscar's Monday morning team emails get rehashed by Paolo into his own Wednesday team email — same core idea, new life and creativity, scheduled to send Wednesday. The Wednesday email never mentions or references Oscar's Monday email [s:d13e32e58f5f08f0]
- [stated] WPE focus for new hires Maria and Paola (Oct 2026): Paolo wants them more tech savvy — figuring out logins and tools (e.g. Agorapulse access) on their own and only asking for help when info is wrong, the way he did when he started. Paolo wants WPEs kept to one-pagers [s:d13e32e58f5f08f0]
- [stated] Paolo is part of the Team Leader Meeting agenda (alongside Oscar, Jess, Gilmer, Daniel) and fills in his own "Updates with Paolo (6-7 mins)" section in the same short bullet style Oscar uses [s:d13e32e58f5f08f0]
- [stated] From the week of Oct 19 2026 (Oscar approved 9 to 4): every specialist's calendar fills 7 hours, including Maria and Paola (9:00 AM–4:00 PM Eastern, up from 6 hrs 15); Paolo's stays 8 hours [s:d13e32e58f5f08f0]
- [stated] Week 4 (engagement week) calendar rules (Oct 2026): every client with engagement gets its own "[Client] Engagement Recap" block, always 1 hour regardless of client size, placed any day (not just end of day/week); the standing Friday hour becomes "Engagement Recaps | Basecamp All". Extra engagement to fill time is capped at ONE additional 15-min block per client beyond its size allotment. "Agorapulse Checks Due" is renamed "Agorapulse Leads + Checks Due" (exact name, all calendars) and goes as early in the morning as possible. Training blocks are never longer than 1 hour, are named "Read Standards & Best Practices", and Maria and Paola take any training together. Shannon's "Social Media Schedule Builder" guide is an approved source for standard blocks (e.g. GA4 Check, second Client Calls, Friday Clean Desk / To Dos / Timesheet) [s:d13e32e58f5f08f0]
- [stated] S2S coaching focus (Oct 2026): S2S sessions start with sending each specialist next week's calendar and having them import it. Matheus — work on PBS, more energy (comes across too chill/tired), learn to sell his work and himself with confidence. Kayla — Oscar wants Paolo to support her in explaining things really well; A-game on anything client-facing. Paola and Maria — speak up more, get comfortable (smile, energy), prepare them for client-facing calls down the road. Paolo also wants to get more comfortable leading his own kickoff and strategy calls, modeled on how Oscar communicates [s:d13e32e58f5f08f0]
- [stated] Calendar rule (Oct 2026): every event in Shannon's Social Media Schedule Builder tool must always be included on calendars, no exceptions — using "Agorapulse Leads + Checks Due" as the name for her "Agorapulse Checks Due" [s:d13e32e58f5f08f0]
- [stated] Calendar rule (Oscar, Oct 16 2026): every client meeting (video meetings, not phone "Client Calls" blocks) gets a pre-call block right before it on everyone's calendar, 15 minutes minimum, since the team joins about 10 minutes early [s:d13e32e58f5f08f0]
- [stated] Calendar rules (Oct 2026): Check Email is a standard event whose timing can never be changed for anyone — build around it. All of Paolo's WPE blocks must sit on the same day (Monday), never split across days [s:d13e32e58f5f08f0]
- [stated] Ongoing duty (Oct 2026): make sure every TAL account posts daily to Basecamp, and keep uploading the TAL Las Vegas TikTok backlog until it's caught up to the newest videos [s:219d1cd90fb89144]

## memory_files [7] / updated_at

2026-10-29T17:43:37.216209+00:00

## memory_files [8] / path

/projects/019eaab2-c99a-7517-af33-c586b409c171/areas/butterbound.md

## memory_files [8] / content

---
name: butterbound
description: Butterbound — Las Vegas home cookie bakery (baker Amanda); Paolo building a marketing playbook PDF for her as a family-friend favor
sources: [chat]
aliases: [Butterbound, Amanda's cookies, butterbound cookies]
---
- [stated] Paolo is making a large marketing playbook PDF for Butterbound, a family friend's friend's cookie business (Oct 2026), using social media sauce from earlier playbooks he made for influencer friends and a streamer friend [s:d13e32e58f5f08f0]


## memory_files [8] / updated_at

2026-10-04T22:55:21.859293+00:00

## memory_files [9] / path

/projects/019eaab2-c99a-7517-af33-c586b409c171/areas/calendar-building.md

## memory_files [9] / content

---
name: calendar-building
description: Team calendar rules as of Oct 21 2026 — Shannon's Schedule Builder events, burst rates, 15-min caps, analytics reports, recaps, pre-calls, fixed blocks, fillers, assignments
sources: [chat]
aliases: [calendars, calendar rulebook, schedule builder, team calendars, calendar building]
---

## Source of truth [s:d13e32e58f5f08f0]
- [stated] Where this file conflicts with older calendar lines in [[atl-role]], this file wins. Newer instructions always beat older ones [s:d13e32e58f5f08f0]
- [stated] The final approved calendars for the week of Oct 19–23 2026 (Kayla, Matheus, Maria, Paola, Paolo) are the model going forward, as updated by the Oct 21 2026 rules below. Standards come from the New Hire Binder plus Shannon's Social Media Schedule Builder [s:d13e32e58f5f08f0]
- [stated] Every month has four different week types (Week 1 analytics, Week 2 content/scheduling, Week 3 ad proposals, Week 4 engagement and recaps); Shannon's tool treats every week except Week 2 as an engagement week. The week of Oct 26 2026 is Week 1: Analytics & Reporting [s:d13e32e58f5f08f0]
- [stated] Oscar fills any leftover gaps himself; Paolo's job is making calendars follow the binder and Shannon's tool [s:d13e32e58f5f08f0]
- [stated] Never stretch blocks to fill time: build honest, real, approvable events so Shannon approves; give specialists as much real approved work as possible, and Oscar gets creative with any free time on top [s:d13e32e58f5f08f0]

## Hours [s:d13e32e58f5f08f0]
- [stated] Specialists: 7 hours, 6:00 AM–1:00 PM Pacific (9:00–4:00 Eastern); aim as close to 8 hours as possible. Paolo: 8 hours, 7:00 AM–3:00 PM Pacific [s:d13e32e58f5f08f0]
- [stated] Matheus works in Florida, 8:30 AM–4:30 PM Eastern (5:30 AM–1:30 PM Pacific) as of Oct 2026 [s:d13e32e58f5f08f0]
- [stated] Kayla's hours are set by Oscar (reduced Oct 2026) — confidential between Paolo and Oscar; never mention her hours or any opinions about her in anything the team or Kayla sees [s:d13e32e58f5f08f0]
- [stated] As of Oct 29 2026 (Oscar): Kayla and Maria work 8 hours, 8:00 AM–4:00 PM Eastern, Mon–Fri (supersedes the 9–4 and reduced-hours lines above for them) [s:219d1cd90fb89144]
- [stated] When someone gets fewer than 7 hours a day, their day ends at the same time every day; Friday is the day that can run longer or full [s:d13e32e58f5f08f0]
- [stated] Wednesday is the work-from-home day [s:d13e32e58f5f08f0]
- [stated] Paolo's calendar is viewed in Pacific time; always confirm a PDF's time zone (GMT-4 vs GMT-7) before reading times [s:d13e32e58f5f08f0]

## Unmovable [s:d13e32e58f5f08f0]
- [stated] Check Email, Connect, & Basecamp never changes time for anyone. The Friday spend tracker block ("Update Spend Tracker | Check To-dos | Update Benchmarking Sheet | SEE NOTES" / "Friday Tasks") never moves. Also fixed: Morning Mashup, meetings and client calls, Bible time. When two unmovable blocks collide, ask Oscar [s:d13e32e58f5f08f0]
- [stated] Oct 29 2026: with the 8:00 AM start, the morning routine blocks (Check Email, Google My Business) can move earlier in the morning [s:219d1cd90fb89144]
- [stated] Bible time is 30 min for Paolo and Matheus only, 15 min for everyone else. Oscar removed it as a group event, so it goes into the .ics files [s:d13e32e58f5f08f0]

## Shannon's Schedule Builder events (always included) [s:d13e32e58f5f08f0]
- [stated] Daily: Check Email 30 min, "Agorapulse Leads + Checks Due" 15 min max (as early as possible), GA4 Check 15 min, Morning Mashup 15 min, Google My Business 30 min, Lunch 30 min within 4 hours of start (Paolo may keep his lunch around 12:30 PT). Day closes Ad Checks and Adjustments → Pillar Role → EOD Recap (last) [s:d13e32e58f5f08f0]
- [stated] Weekly: Team Huddle (Mon), Benchmarking 15 min max, Client Calls 2 × 30 min, Clean Desk / To Dos / Timesheet 30 min on Friday right before the end-of-day Ad Checks, Social Ads Check & Adjustments in 2 blocks (2 × 60 min with 4+ ads clients, 2 × 30 with fewer, none with 0), Buffer up to 2 × 15 min on non-consecutive days [s:d13e32e58f5f08f0]
- [stated] Everyone gets 15 min twice a week to update notes and documents in Basecamp; stay on top of where each client is in the ramp-up [s:d13e32e58f5f08f0]
- [stated] Buffer and Ad Revision are separate events, never combined, and neither goes directly after lunch [s:d13e32e58f5f08f0]
- [stated] Scheduling Week only: Scheduling Due per client and Agorapulse Scheduling and Client Revisions (Friday). Revision blocks don't go on engagement weeks [s:d13e32e58f5f08f0]
- [stated] Week 1 monthly analytics reports: 45 min per client, non-peptide clients only. Peptide clients' ad analytics are covered inside the Friday recap time instead [s:d13e32e58f5f08f0]

## Engagement and recaps [s:d13e32e58f5f08f0]
- [stated] Engagement bursts per Shannon: 4 / 8 / 12 / 16 a month for Small / Medium / Large / XL, spread across the engagement weeks (October: 1 / 2 / 3 / 4 a week). Never exceed it [s:d13e32e58f5f08f0]
- [stated] Engagement Recaps: one Friday block covering all clients, never per-client recap blocks; an ad check sits right before it. Paolo, Matheus and Maria (peptide clients) get "Peptide Ad Analytics + Engagement Recaps", 90 min; everyone else 1 hour. Recaps stay on the calendar in Week 1 too [s:d13e32e58f5f08f0]
- [stated] Recap format (binder): per client, 2 specific + 3 general actions per platform, ending with a "Facebook Ad Check-In" section [s:d13e32e58f5f08f0]

## Pre-calls and new clients [s:d13e32e58f5f08f0]
- [stated] Every client video meeting gets a 15-min pre-call right before it, named "[Client] Pre Call Check In" [s:d13e32e58f5f08f0]
- [stated] Brand-new social pages only (not clients we've had a month or more): "Optimizing New Clients | [Client]" 60–90 min plus "Google My Business Optimization | [Client]" 60 min. Existing clients' profile updates happen inside engagement [s:d13e32e58f5f08f0]

## Approved fillers and banned blocks [s:d13e32e58f5f08f0]
- [stated] Approved (binder language, client name on every block): Evergreen Content Curation | [Client], Graphic/Video Creation | [Client], Client Handoff Review | [Client] (inherited clients), Social Media Text Document Update | [Client] (15 min), Read Standards & Best Practices (new hires, max 1 hr), Training with Kayla | [Topic] (max 1 hr, prep block right before), Buffer, Ad Revision, Like & react to TAL LinkedIn posts (Tue, 15 min, everyone), Client calls - Basecamp recap, Check X ads - Peptides clients [s:d13e32e58f5f08f0]
- [stated] Oct 21 2026: evergreen and graphic/video time was too much and is cut in half. Evergreen Content Curation and Client Handoff Review blocks are 15 min max for everyone. Every Graphic/Video Creation block needs a description of what's being made (e.g. TAL Orlando can do interviews, but not on work-from-home Wednesday). Maria gets no Graphic/Video Creation; Kayla gets Evergreen instead of hour-long Graphic/Video [s:d13e32e58f5f08f0]
- [stated] Not authorized: Social Media Research, Facebook Groups | [Client], per-client Engagement Recap blocks, engagement over the burst rate [s:d13e32e58f5f08f0]

## Assignments (Oct 21 2026) [s:d13e32e58f5f08f0]
- [stated] HP Compounds: new media buying ads-only client going to Maria. NuPeps Peptides goes to Maria [s:d13e32e58f5f08f0]
- [stated] Via Entertainment: new social media and ads client going to Oscar [s:d13e32e58f5f08f0]
- [stated] Certified Plumbing moves from Matheus to Paola; Highlander Labs (peptides) goes to Matheus [s:d13e32e58f5f08f0]
- [stated] Any new peptide clients will go to Paola in the future [s:d13e32e58f5f08f0]

## Build workflow [s:d13e32e58f5f08f0]
- [stated] Process: get each person's PDF for next week, build a visual first, Paolo approves it, then make the .ics with only the new events (time zone tagged) plus a DELETE / MOVE / ADD list for blocks already on their recurring calendar. Never send an .ics before the visual is approved [s:d13e32e58f5f08f0]
- [stated] Give fix lists in the time zone the person sees (specialists view Eastern). Check each PDF for duplicated recurring blocks (Kayla's morning blocks were doubled and tripled) and list them as deletes [s:d13e32e58f5f08f0]
- [stated] Week of Oct 26 2026: Kayla runs Mon–Thu until 3:00 PM Eastern with Pillar Role and EOD Recap after the Monday and Thursday trainings, full Friday (confidential) [s:d13e32e58f5f08f0]

## Paolo's own calendar [s:d13e32e58f5f08f0]
- [stated] All WPE blocks sit on Monday; Team Leader Meeting and Calendars [Name] on Tuesday; S2S blocks plus Notes from the S2S on Wednesday [s:d13e32e58f5f08f0]
- [stated] Paolo's own calendar gets squeezed, not stretched: his Social Ads Check & Adjustments blocks are 30 min (not 60), and analytics reports can be shortened (e.g. 30 min) to fit. Every call on his calendar gets a 15-min pre-call right before it, moving other blocks if needed [s:d13e32e58f5f08f0]

## Content week naming (stated Oct 29 2026) [s:219d1cd90fb89144]
- [stated] Content week (Week 2) blocks are named "[Client] Content Creation" (big blocks per real client), not "Scheduling Due" [s:219d1cd90fb89144]
- [stated] The Friday content-week block is named "Agorapulse Scheduling and Basecamp" (renamed from "Agorapulse Scheduling and Client Revisions") [s:219d1cd90fb89144]
- [stated] Content week: no filler or stretched admin (e.g. no hour-long Social Ads Check & Adjustments for Kayla); fill specialists' time with real content work, since the team is small and needs the capacity [s:219d1cd90fb89144]

## Assignments after Matheus left (roster Paolo gave Oct 29 2026) [s:219d1cd90fb89144]
- [stated] Kayla: NVHS, TAL Orlando (+TT, content only), Aaron Graves, Explorations NJ/Groveland/Oviedo (ads), TAL Miami, TAL West Palm, TAL Corporate (+TT) [s:219d1cd90fb89144]
- [stated] Maria: Florida Warehousing, Kate Voss (ads), Pottery King, J.B.C Fishing, Allure Lounge, Funner Publishing, Planter Resource, Pretty Peptides (content), NuPeps (media buying), FabC (ads and content), PexRit (media buying), VIA Ent. (with Oscar) [s:219d1cd90fb89144]
- [stated] Paola: Mimi Hanley, Explorations NJ/Groveland/Oviedo (content), SKR Solar, San Martin Accessible Care (ads), Certified Plumbing, Total Home Care (ads), Carrillos Pallets, Kinotype (media buying), Vitas (media buying) [s:219d1cd90fb89144]
- [stated] Paolo: Quality Builders (ads), TAL Las Vegas (+TT), TAL Franchise, Best Popcorn, Dan Brown (content and ads), Ascend (ads), and media buying for ProBio, Pure Aminos, Lumineris, Grey Axis, Middleman, Highlander Labs [s:219d1cd90fb89144]
- [stated] Oscar: American Design Fences, Sunny-Screen & Patio, Champagne Mini Storage (ads only), ProBio creative, VIA Ent. [s:219d1cd90fb89144]

## Updated roster after Paola left (Paolo gave later Oct 29 2026; supersedes the roster above) [s:219d1cd90fb89144]
- [stated] Paola is no longer on the roster; her clients moved to Maria, Kayla and Paolo [s:219d1cd90fb89144]
- [stated] Maria: Florida Warehousing, Pottery King, J.B.C Fishing, SKR Solar, San Martin Accessible Care (ads), Planter Resource, Pretty Peptides (content), NuPeps (media buying), FabC (ads and content), PexRit (media buying), VIA Ent., Kinotype (media buying), Certified Plumbing [s:219d1cd90fb89144]
- [stated] Kayla: NVHS, TAL Orlando (+TT, content only), Aaron Graves, TAL Miami, TAL West Palm, TAL Corporate (+TT), Mimi Hanley, Explorations NJ/Groveland/Oviedo (content), Carrillos Pallets, Total Home Care (ads only) [s:219d1cd90fb89144]
- [stated] Paolo: adds Vitas Research (media buying) to his list above [s:219d1cd90fb89144]
- [stated] Oscar: American Design Fences, Sunny-Screen & Patio, Champagne Mini Storage (ads only), ProBio (making the creative), VIA Ent. [s:219d1cd90fb89144]

## Friday peptide recap (Oscar's feedback, Oct 29 2026) [s:219d1cd90fb89144]
- [stated] Specialists with peptide clients get a peptide client recap every Friday morning, right after the benchmark/spend tracker block: a quick report on how the week went and next steps [s:219d1cd90fb89144]
- [stated] To make room on Friday for specialists, GA4 Check and Agorapulse Leads + Checks Due can be removed [s:219d1cd90fb89144]
- [stated] Nov 2026: peptide analytics are now due Thursday, not Friday — schedule the per-client peptide recaps on Thursday [s:219d1cd90fb89144]
- [stated] Peptide analytic recaps are 15 min per peptide client, with the client name in each event; applies to Paolo's calendar too. Buffers, GA4 Check, Agorapulse Leads + Checks and Agorapulse Checks Due can be deleted to make room [s:219d1cd90fb89144]

## Handoff order (stated Oct 29 2026, add to the next calendar Bible) [s:219d1cd90fb89144]
- [stated] A Client Handoff Review for an inherited client must always come chronologically BEFORE any work on that client that week (content creation, recaps, etc.). Never schedule the handoff after the content block [s:219d1cd90fb89144]
- [stated] Add this handoff-before-content rule to the next version of the calendar Bible [s:219d1cd90fb89144]
- [stated] Buffer and Ad Revision never go directly before OR directly after lunch (Oct 29 2026) [s:219d1cd90fb89144]
- [stated] Oct 29 2026: Funner Publishing is no longer a client ("we are done with Funner") [s:219d1cd90fb89144]
- [stated] Nov 2026: Shannon swapped Paolo's S2S time for peptide work — Paolo gets 4 hours of "Peptide Client Work" per week, Maria 2 hours per week [s:219d1cd90fb89144]
- [stated] Nov 18 2026 (Oscar): no S2S blocks on Paolo's calendar; his 4 hours of Peptide Client Work are split into 2 hours on one day and 2 hours on another [s:219d1cd90fb89144]
- [stated] Week 3 (Ad Strategy & Proposals): 45-min "[Client] Ad Proposal" blocks go to non-peptide ads clients only; peptides are covered by the peptide work blocks [s:219d1cd90fb89144]
- [stated] Nov 2026 client sheet (size, engagement): JBC Fishing L, Pretty Peptides L, NVHS XL; Medium: FabC, Dan Brown, TAL Orlando, TAL Corporate, TAL Miami, TAL West Palm, TAL Franchise, TAL Las Vegas; Small: Aaron Graves, Florida Warehousing, Planter Resource, Pottery King (Maria), Certified Plumbing, SKR Solar, Best Popcorn, Babita. No engagement: Carrillos, Mimi Hanley, Quality Builders, Total Home Care, American Design Fences, and other ads-only clients. TAL Orlando does get engagement [s:219d1cd90fb89144]
- [stated] Nov 2026: Paolo is in charge of nearly all the social department's peptide clients. His roster: TAL Las Vegas (+TT), Dan Brown (content and ads), Ascend (ads only), and media buying for ProBio, Pure Aminos, Lumineris, Grey Axis, Middleman, Highlander Labs, Vitas Research, Wolf Peptides. Each of these peptide clients gets its own 15-min Thursday "[Client] Peptide Analytics" block, never one grouped block [s:219d1cd90fb89144]

## Roster change Nov 2026 [s:219d1cd90fb89144]
- [stated] Nov 2026: Kayla left the team; Paolo is changing passwords for everything she touched (Meta, Canva, etc.) [s:219d1cd90fb89144]
- [stated] Stephanie is the new specialist (starts Wed Nov 11 2026, 9–4 Eastern) and takes all of Kayla's clients except NVHS, which goes to Maria [s:219d1cd90fb89144]
- [stated] Paolo builds Stephanie's calendars; her first week follows the new-hire model (orientation day, then a handoff study block before any work on each client) [s:219d1cd90fb89144]
- [stated] Client Strategy Meeting (Strategy Time) is weekly on Thursdays, 12:00–1:00 PM Eastern; never put it on another day [s:219d1cd90fb89144]
- [stated] The week of Nov 9 2026 is Week 3 (ad proposal week), not content week; engagement blocks fill the gaps, and a new hire can get a 30-min Engagement Training [s:219d1cd90fb89144]
- [stated] Maria's roster as of Nov 13 2026: Florida Warehousing, J.B.C Fishing, SKR Solar, Total Home Care Renovations (ads only), Planter Resource (45 min), Pretty Peptides (content), NuPeps (media buying), FabC (ads and content), PexRit (media buying), VIA Ent. (social media ads), Kinotype (media buying), Certified Plumbing, Agape Peptides (media buying, new), NVHS [s:219d1cd90fb89144]
- [stated] Stephanie's roster as of Nov 13 2026: Best Popcorn, TAL Orlando (+TT, content only), Aaron Graves / Keller Williams Granville, TAL Miami, TAL West Palm, TAL Corporate (+TT), Mimi Hanley (no engagement, 3 posts), Carrillos Pallets, American Design Fences (ads only), San Martin Accessible Care (ads only), Pottery King (45 min). Oscar wants her hours to match what her clients give her (9–3 or 9–4 Eastern) [s:219d1cd90fb89144]
- [stated] Paolo set Stephanie at 6.5 hours a day starting 9:00 AM Eastern (from the week of Nov 16 2026), filled with approved fillers and new-hire training; little Graphic/Video outside content week [s:219d1cd90fb89144]
- [stated] Ebony is a social media specialist on the team as of Nov 13 2026: Explorations NJ / Groveland / Oviedo (content) and TAL Franchise (moved from Paolo) [s:219d1cd90fb89144]
- [stated] Nov 13 2026 roster: Oscar has Sunny-Screen & Patio, Champagne Mini Storage (ads only), ProBio (making the creative) and VIA Ent. (shared with Maria); Aurora has Babita (3 hrs). Paolo's list no longer includes Best Popcorn, TAL Franchise or Quality Builders [s:219d1cd90fb89144]
- [stated] Nov 20 2026: Maria is no longer on Paolo's team — she went with Oscar to work on VIA Entertainment; her unfinished peptide work stays behind [s:219d1cd90fb89144]

## Roster Paolo gave Nov 25 2026 (supersedes earlier rosters) [s:219d1cd90fb89144]
- [stated] Team calendars Paolo builds: Aurora, Maria, Vivian Sebastian (new specialist), Khristopher Palma (new specialist), Stephanie, plus his own; Oscar is not built [s:219d1cd90fb89144]
- [stated] Oscar: ProBio (ads, making the creative), VIA Ent., Middleman (media buying), Ascend (ads only) [s:219d1cd90fb89144]
- [stated] Aurora: Opening The Doors Coaching / Babita (3 hrs) [s:219d1cd90fb89144]
- [stated] Maria: Florida Warehousing, J.B.C, Planter Resource (45 min), Pretty Peptides (content), NuPeps (media buying), FabC (ads and content), PexRit (media buying), VIA Ent. (ads), NVHS [s:219d1cd90fb89144]
- [stated] Vivian: TAL Miami, TAL West Palm, TAL Corporate (+TT), San Martin Accessible Care (ads only), Agape (media buying), American Design Fences (ads only), ProBio (media buying) [s:219d1cd90fb89144]
- [stated] Paolo: TAL Las Vegas (+TT), Ascend (ads only), and media buying for Pure Aminos, Lumineris, Grey Axis, Middleman, Highlander Labs, Wolf [s:219d1cd90fb89144]
- [stated] Khristopher: Best Popcorn, Certified Plumbing of Brevard, SKR Solar, TAL Franchise, TAL Orlando (+TT, content only), Pottery King (45 min), Vitas (media buying) [s:219d1cd90fb89144]
- [stated] Stephanie: Keller Williams Granville / Aaron Graves, Carrillos Pallets, Mimi Hanley (no engagement, 3 posts) [s:219d1cd90fb89144]
- [stated] Week of Nov 30 2026 is content week. Hours: Maria 7 hrs/day Mon–Fri (35); Vivian and Khristopher start Tue Dec 1, 8 hrs/day Tue–Fri (32); Stephanie works only Mon and Thu, 8 hrs each (16) [s:219d1cd90fb89144]
- [stated] Content week layout: Monday is 100% content creation; Friday morning is content creation; Friday after lunch is Agorapulse Scheduling and Basecamp. For someone off Friday (Stephanie), that Friday pattern goes on Thursday [s:219d1cd90fb89144]
- [stated] Oscar handles Vivian's and Khristopher's calendars (they share the same training times); Paolo builds only Maria's, Stephanie's and his own [s:219d1cd90fb89144]
- [stated] Nov 30 2026: Paolo's roster is TAL Las Vegas (+TT), Ascend (ads only), and media buying for Pure Aminos, Lumineris, Grey Axis, Middleman, Highlander Labs, Wolf and Vitas Research; TAL Las Vegas is his only content-week client [s:219d1cd90fb89144]

## Department board Paolo gave Dec 2 2026 (supersedes earlier rosters) [s:219d1cd90fb89144]
- [stated] Oscar: ProBio (ads only, making the creative), VIA Ent., Middleman (media buying), Ascend (ads only). Aurora: Opening The Doors Coaching / Babita (3 hrs) [s:219d1cd90fb89144]
- [stated] Maria: Florida Warehousing, J.B.C, Planter Resource (45 min), Pretty Peptides (now media buying), NuPeps, FabC (ads and content), PexRit, VIA Ent., NVHS, Agape [s:219d1cd90fb89144]
- [stated] Paolo: TAL Las Vegas (+TT), Ascend, Pure Aminos, Lumineris, Grey Axis, Middleman, Highlander, Wolf, Vitas, plus Mimi Hanley (no engagement, 3 posts), Carrillos Pallets, Aaron Graves / Keller Williams Granville [s:219d1cd90fb89144]
- [stated] Khristopher Palma: Best Popcorn, Certified Plumbing of Brevard, SKR Solar, TAL Franchise, TAL Orlando (+TT, content only), Pottery King (45 min), ProBio (media buying), San Martin Accessible Care (ads only), American Design Fences (ads only) [s:219d1cd90fb89144]
- [stated] Ebony: TAL Corporate (+TT), TAL Miami, TAL West Palm [s:219d1cd90fb89144]
- [stated] Dec 3 2026 board update: Artemix (Artemyx, media buying peptide client) added to both Oscar and Maria [s:219d1cd90fb89144]
- [stated] Dec 2026: Paolo builds calendars for Maria, Khristopher and himself; Khristopher had no recurring events yet as a new hire [s:219d1cd90fb89144]
- [stated] Dec 2026: Leadership Meetings barely ever happen, so Paolo's Tuesday blocks can overlap them and never need to be moved [s:219d1cd90fb89144]
- [stated] Dec 2026: clients with engagement keep their engagement blocks even in content week [s:219d1cd90fb89144]
- [stated] Dec 2026 (Oscar): Agorapulse Scheduling and Basecamp is 1 hour max; content blocks should be kept smaller [s:219d1cd90fb89144]
- [stated] Dec 2026: every peptide client gets its own Thursday analytics block (Paolo's list includes PinWRX); NuPeps is done, no blocks [s:219d1cd90fb89144]

## memory_files [9] / updated_at

2026-12-03T18:48:34.837412+00:00

## memory_files [10] / path

/projects/019eaab2-c99a-7517-af33-c586b409c171/areas/creative-projects.md

## memory_files [10] / content

---
name: creative-projects
description: Paolo's personal creative builds outside client work — the book he started and the video game he's making
sources: [cowork]
aliases: [the book, my video game, game project]
---
- [stated] Has started writing a book (Nov 2026) [s:219d1cd90fb89144]
- [stated] Currently making a video game (Nov 2026) [s:219d1cd90fb89144]
- [stated] Planning a book about his father, built by archiving his father's data (e.g. WhatsApp chats) and uploading it to AI tools; wants to back up his dad's phone rather than delete conversations [s:1cd5bfcb4669592c]
- [stated] Calls everything in his life so far "Phase 1"; Phase 2 starts New Year 2027 — constantly dropping content (music, the game) at all times [s:219d1cd90fb89144]
- [stated] Wants one permanent place that records everything he's done, thought, written and played, with nothing ever deleted or compressed; plans to store everything on his GitHub and move his whole life to Claude Code (Dec 2026) [s:219d1cd90fb89144]
- [stated] The video game is Bohemia; he's worked on it every day for about 56 months (as of Dec 2026) [s:219d1cd90fb89144]
- [stated] Keeps a GitHub repo for everything — Bohemia's philosophy and worldview down to the nitty-gritty mechanics; the repo is https://github.com/paolosarn/bohemia, and any chat should start from reference/BOHEMIA_READ_ME_ANY_CHAT.md [s:219d1cd90fb89144]

## memory_files [10] / updated_at

2026-12-05T00:07:22.063332+00:00

## memory_files [11] / path

/projects/019eaab2-c99a-7517-af33-c586b409c171/areas/dan-brown.md

## memory_files [11] / content

---
name: dan-brown
description: Dan Brown Enterprises (trailer dealer) — Paolo's client, cancelling via contract but still active through December; Oct 5 2026 call with Jessica, lead delivery fix, Basecamp rules
sources: [chat]
aliases: [Dan Brown, Dan Brown Enterprises, Dan Brown Gator Trailers]
---
- [stated] Paolo's client (content + Meta ads). Was happy with leads and content at first; now unhappy over leads not reaching his email, a $518 charge confusion (ad budget), and paused ads from failing card payments — he is trying to leave [s:d13e32e58f5f08f0]
- [stated] Paolo is leading a retention call Monday Oct 5 2026 (afternoon, with Shannon); Dan sees Paolo as a higher-up, so Paolo presents as the one with the answers [s:d13e32e58f5f08f0]
- [stated] Retention approach: remind him what he likes (content, engagement, how we treat and call him), sandwich the lead/charge problems in the middle, frame the lead dip partly as a Facebook problem, promise running two campaigns at once (A/B) but never money back; "you're still on contract, let us do what we're supposed to do" [s:d13e32e58f5f08f0]
- [stated] Client-facing only: Rebekah moved to a non-client-facing role (don't say she left); if he pushes hard on "support," can say it's a part-time team [s:d13e32e58f5f08f0]
- [stated] Oct 5 2026 call outcome (Jessica, account manager, joined instead of Shannon): Dan is month-to-month after his 6-month contract ended in September and is moving forward with cancellation through the contract's formal process; billing, credit and cancellation questions go to Jessica, not the fulfillment/Basecamp team. Paolo's team still makes his November content, and Paolo owns verifying that lead delivery to Dan's email is working (last lead he received by email was Sept 2) [s:d13e32e58f5f08f0]
- [stated] Basecamp rule (per Shannon): client-facing recaps for Dan must not cover cancellation, support-email instructions or Rebekah explanations the way Oscar's Sep 30 recap did — that post wasn't allowed [s:d13e32e58f5f08f0]
- [stated] Oct 7 2026: Dan sent a cancellation email after the Oct 5 meeting; Christopher (company president) asked Paolo for a call about it. Paolo's account: leads stopped reaching Dan's inbox after Sept 2, and Meta card payments failed for close to two work weeks (Christopher said 3–5 days, fixed the previous Monday) [s:d13e32e58f5f08f0]
- [stated] Content rules (Oct 2026): Dan's captions keep the website link (exception to the link-in-bio rule); no carousels — each static is one Grok image [s:d13e32e58f5f08f0]
- [stated] Agorapulse calendar link: https://calendar.agorapulse.com/xn4c_danbrownenterprises [s:d13e32e58f5f08f0]
- [stated] Oct 2026: Dan's Basecamp has a new "Leads" section where lead updates for him get posted [s:d13e32e58f5f08f0]
- [stated] Nov 2026: Dan Brown is still a client through December; Paolo is making 4 Christmas-themed cinematic commercials for him that drop in December (no December offers to feature) [s:d13e32e58f5f08f0]
- [stated] Website: danbrowntrailerssales.com; Paolo wants it used in Dan Brown calls to action from now on (e.g. "Find your trailer at danbrowntrailerssales.com") [s:d13e32e58f5f08f0]

## memory_files [11] / updated_at

2026-11-09T22:24:17.691825+00:00

## memory_files [12] / path

/projects/019eaab2-c99a-7517-af33-c586b409c171/areas/explorations.md

## memory_files [12] / content

---
name: explorations
description: Explorations Child Care and Learning Center (NJ, Groveland, Oviedo) — Lizzy, wrong-website post incidents Oct 2026, double-check rule
sources: [chat]
aliases: [Explorations, Explorations Child Care, Explorations NJ, Explorations Groveland, Explorations Oviedo, Lizzy]
---

- [stated] Three locations: New Jersey, Groveland and Oviedo; client contact Lizzy. Kayla runs the ads, Paola does the content (Oct 2026) [s:d13e32e58f5f08f0]
- [stated] Oct 19 2026: an Oviedo Facebook post went out with the Groveland website and a Moda sticker on the graphic; it came from the previous month's calendar and posted to all three locations [s:d13e32e58f5f08f0]
- [stated] Oct 22 2026: Lizzy posted on the NJ project that incorrect websites kept appearing, asked for a call and raised a refund; after Paolo's reply she showed another wrong post from that day, which Kayla corrected on Instagram and Facebook [s:d13e32e58f5f08f0]
- [stated] Commitment to the client: every Explorations post and ad gets double-checked before it publishes so each location links to its own website. Refund questions go to Oscar/Jessica, not Paolo [s:d13e32e58f5f08f0]

## memory_files [12] / updated_at

2026-10-26T15:47:21.022793+00:00

## memory_files [13] / path

/projects/019eaab2-c99a-7517-af33-c586b409c171/areas/highlander-labs.md

## memory_files [13] / content

---
name: highlander-labs
description: Highlander Labs — peptide (RUO) client Paolo is running ads for (X and Meta)
sources: [cowork]
aliases: [Highlander, Highlander Labs]
---

- [stated] Paolo is running Highlander Labs' ads; Nov 2026 he's building a 15-second Meta video ad for them (compliant lab-style B-roll, problem/benefit/solution/CTA) [s:219d1cd90fb89144]
- [stated] Highlander's X ad was halted, flagged under Deceptive & Fraudulent Content and Drugs and Drug Paraphernalia [s:219d1cd90fb89144]
- [stated] Highlander has a brand character that could be used in ads later [s:219d1cd90fb89144]
- [stated] Highlander's own uploaded creatives lean heavily on mountain-peak imagery; they like that theme [s:219d1cd90fb89144]
- [stated] Nov 2026: Paolo is setting up Highlander's Facebook business Page to push Meta ads; the website link is deliberately NOT put on the Facebook Page [s:219d1cd90fb89144]

## memory_files [13] / updated_at

2026-11-02T18:50:58.707434+00:00

## memory_files [14] / path

/projects/019eaab2-c99a-7517-af33-c586b409c171/areas/life-archive.md

## memory_files [14] / content

---
name: life-archive
description: Paolo's personal life archive / "live forever" vault — paolo-vault GitHub repo and voice-capture setup
sources: [cowork]
aliases: [paolo-vault, PAOLO_VAULT, live forever project, Catch shortcut]
---
- [stated] Building a "paolo-vault" GitHub repo to hold everything about him; it sits alongside his Bohemia repo (Bohemia is the game) [s:219d1cd90fb89144]
- [stated] Wants it set up one time for the rest of his life, with nothing that can break [s:219d1cd90fb89144]
- [stated] Voice is his only frictionless way to capture ideas; typing is friction [s:219d1cd90fb89144]
- [stated] Only wants transcriptions saved from voice notes, not the audio files [s:219d1cd90fb89144]
- [stated] Going with a public paolo-vault repo; doesn't care who reads it, only that no one else can edit it [s:219d1cd90fb89144]

## memory_files [14] / updated_at

2026-12-05T02:01:18.297008+00:00

## memory_files [15] / path

/projects/019eaab2-c99a-7517-af33-c586b409c171/areas/lumineris.md

## memory_files [15] / content

---
name: lumineris
description: Lumineris peptide client — boutique RUO brand run by Mat, budget, hard compliance rules for all content, and strategy call decisions Sep 18 2026
sources: [chat]
aliases: [Lumineris Peptides, Mat's brand]
---

- [stated] Lumineris — peptide brand client owned by Mat, positioned as the boutique, higher-ticket, lower-volume alternative to his other brand Grey Axis. Paolo owns creative and media buying; Oscar works closely on targeting
- [stated] Brand direction: boutique, minimalist, scientific, sterile, elegant. Deep purple, silver, polished steel, sterile white. Avoid red entirely; avoid black where possible, deep purple is the preferred dark. Uses the bold logo file

## Hard content rules (Mat, Sep 18 2026 strategy call)
- [stated] No FDA references tagged or linked anywhere in content or blogs
- [stated] Nothing on reconstitution, adding water, or dosing — not as instruction, not as hypothetical, in any framing
- [stated] Content stays in third person. Describe, never instruct
- [stated] No reference to peptide effects in humans; strictly analytical and research-focused

## Strategy call Sep 18 2026 — decisions
- [stated] Mat approved the static creatives as presented with minimal feedback; they move to production
- [stated] Media buying budget proposed at $4,500/month. Ramp: weeks one and two gather data on which creative and demographics perform before scaling. Native placements first
- [stated] Mat flagged that text rendered on a round vial surface looks unrealistic in AI content; he and Thomas are working on master product documents for consistent rendering
- [stated] Gilmer handles website forms, friction, and site compliance. Charlotte produces content and blogs under the same rules

## Oct 16 2026 call [s:d13e32e58f5f08f0]
- [stated] Mat works on two projects with the team, so communication was slowed down: only tag him in Basecamp when his approval is absolutely needed, and batch everything else (content approvals delivered in larger batches) [s:d13e32e58f5f08f0]
- [stated] Now in Phase 2: X ads live and now show peptides; next channels are the peptide marketplace and Reddit [s:d13e32e58f5f08f0]
- [stated] Oct 2026: Paolo and the team are creating an absurd mascot campaign for Lumineris to work within X ad compliance; the character is "Loomy" (she, pronounced "LOO-mee"), not an animated vial — something like a DNA helix or compound [s:d13e32e58f5f08f0]
- [stated] Loomy is a multi-part video series (15-sec Grok videos). Part 1: tiny Loomy on a lab bench looks wistfully out the window, wanting to leave the lab and experience the world; Sam is her dirty look-alike holding a napkin; her lab friends beg "Loomy, don't leave!" and she leaps toward the city. No on-screen text except the disclaimer, no cars/space, the client liked the friends quickly popping in [s:d13e32e58f5f08f0]
- [stated] Oct 2026 X setup: the first X account (lumineris_co) had ads rejected 3 times, most likely over the labeled vial creative, and the campaign was halted; backups are lumineris_lab (next to use) and lumineris_labs, plus TikTok lumineris.labs. Replacement creative ideas: microscope (white with purple accents, front view, dark lighting), glass molecular model, amethyst, verification seal [s:d13e32e58f5f08f0]
- [stated] Oscar's "Lumie: Beyond the Lab" story (Lumie wonders about other labs, microscope says stay, slide says another lab was huge, "I'm too pure for just ONE lab!", knee-slide under a closing door, corridor reveal, smirk) is being made scene by scene as 7 Grok clips trimmed to about 20 seconds total [s:d13e32e58f5f08f0]
- [stated] Oct 28 2026 call: Mat wants to start seeing sales; he liked the new creatives; Meta warm-up is producing leads, and the team is spiking the Lumineris Meta budget to move forward through the phase [s:219d1cd90fb89144]
- [stated] Nov 2026: Paolo schedules Lumineris organic content in Agorapulse; organic is bolder than the ads (vials and COAs shown, purity/verified messaging) — anything goes short of fake claims; captions 1–2 sentences, emoji on every other one [s:219d1cd90fb89144]
- [stated] Nov 2026 monthly split of the $4,500 budget: Vendor Marketplace $399, ChatGPT ads $750, Meta $3,351; Black Friday budget at least 10% of Meta (about $335) [s:219d1cd90fb89144]
- [stated] Nov 2026: Lumineris Meta lead alerts (zap) go only to sales@greyaxisresearch.com, no longer to finance@ [s:219d1cd90fb89144]
- [stated] Nov 2026: Paolo wants Lumineris recaps to stress that Meta's rules on research/peptide ads change constantly and keep getting stricter [s:219d1cd90fb89144]

## memory_files [15] / updated_at

2026-11-23T16:43:53.163875+00:00

## memory_files [16] / path

/projects/019eaab2-c99a-7517-af33-c586b409c171/areas/marbriza-campaign.md

## memory_files [16] / content

---
name: marbriza-campaign
description: MarBriza Alcala school board campaign (Cajon Valley Trustee Area 3) — Paolo's part is its creative and ad work
sources: [chat]
aliases: [MarBriza, MarBriza Alcala, Alcala campaign]
---

- [stated] Paolo is working on the political campaign for MarBriza Alcala, Cajon Valley School Board Trustee Area 3. [s:219d1cd90fb89144]
- [stated] Oct 29 2026: Meta's election ad freeze stopped paid ads, so the scope became an organic engagement campaign — Paolo joins English and Spanish Facebook groups in the target ZIP codes from CVEA's Facebook and engages with the two campaign videos [s:219d1cd90fb89144]
- [stated] Oct 30 2026: Paolo moved paid ads to Taboola (Outbrain wasn't working) and is setting up the campaign there with ZIP code targeting [s:219d1cd90fb89144]
- [stated] Oct 30 2026: running paid ads on both Taboola and Outbrain (Outbrain approved the video); CVEA already paid the budget; Paolo will share campaign stats with CVEA on Nov 3 [s:219d1cd90fb89144]

## memory_files [16] / updated_at

2026-10-30T19:49:54.355489+00:00

## memory_files [17] / path

/projects/019eaab2-c99a-7517-af33-c586b409c171/areas/middleman.md

## memory_files [17] / content

---
name: middleman
description: Middleman Enterprises — peptide media buying client (contact Ross); how lead follow-up and call recaps work for this account
sources: [cowork]
aliases: [Middleman, Middleman Enterprises, Middleman Peptides, Ross, Veri Pure, Veri Pure Peptides]
---

- [stated] Middleman Enterprises is a peptide media buying client on a biweekly call; client contact is Ross [s:219d1cd90fb89144]
- [stated] Nov 2026: Ross runs his own email program and sends welcome emails himself; every Meta lead goes onto his email list, so the team doesn't need to offer him an intro email [s:219d1cd90fb89144]
- [stated] Nov 2026: Jessica posts the Middleman client call recaps; Paolo writes the in-house social media notes [s:219d1cd90fb89144]
- [stated] Nov 2026: Middleman Meta ads must link to a URL without "pep" in it; use middlemanresearch.com (not middlemanpeptides.com or mmpeps.us). Ross wants UTM tags on every ad link [s:219d1cd90fb89144]
- [stated] Dec 2026: the Middleman ad link/UTM setup isn't in place yet as described; the team will be doing a QR code approach instead [s:219d1cd90fb89144]
- [stated] Dec 2026: for Middleman's future creatives, ask Ross for ideas first; if he has none, the team takes creative control [s:219d1cd90fb89144]
- [stated] Veri Pure Peptides is an extension of Middleman (same relationship as Lumineris to Grey Axis); Middleman calls include Veri Pure [s:219d1cd90fb89144]

## memory_files [17] / updated_at

2026-12-03T16:57:38.160811+00:00

## memory_files [18] / path

/projects/019eaab2-c99a-7517-af33-c586b409c171/areas/mom-job-hunt.md

## memory_files [18] / content

---
name: mom-job-hunt
description: Helping Paolo's mother Magalie Sarnataro with her job hunt — Indeed applications, resume, and the recurring cover-letter workflow
sources: [chat]
aliases: [Magalie, mom's job hunt, Magalie Sarnataro, mom's resume]
---

- [stated] Paolo is helping his mother, Magalie Sarnataro, with an ongoing job hunt; she applies mainly through Indeed
- [stated] Recurring ask: Paolo or Magalie pastes in a job listing and expects a tailored cover letter back
- [stated] Magalie is not comfortable with technology — instructions for her need to be simple and step-by-step
- [stated] Magalie does not want a photo on her resume
- [stated] Paolo has a library of 60+ cover letters that have worked for him, which he plans to share as reference material
- [stated] Standing rule from Paolo: every cover letter from now on should mention Shopify or Square POS
- [stated] Magalie sometimes uses this chat directly herself, rather than Paolo relaying
- [stated] Standing rule from Paolo: deliver every cover letter two ways — a downloadable PDF and a plain copy-paste version, since some applications take an upload and others need pasted text
- [stated] Standing rule from Paolo: cover letters should read at about an eighth-grade level and sound human, not formal or corporate
- [stated] Magalie supervised a team of more than 10 people at Paris Line
- [stated] Magalie has been sewing since she was three and a half; that is what led to her fashion design career — Paolo wants it included in letters going forward
- [stated] Magalie accepted a selling position at Neiman Marcus on a draw-versus-commission pay structure

## memory_files [18] / updated_at

2026-09-28T22:50:56.371649+00:00

## memory_files [19] / path

/projects/019eaab2-c99a-7517-af33-c586b409c171/areas/nupep.md

## memory_files [19] / content

---
name: nupep
description: NuPeps Peptides (not "NuPep", a competitor) — former peptide media buying client (left Nov 2026), owner Kenny; kickoff Oct 14 2026
sources: [chat]
aliases: [NuPeps, NuPeps Peptides, NuPep, Kenny]
---

- [stated] Correct client name is NuPeps Peptides, NOT "NuPep" (NuPep is a competitor, per Kenny); new peptide client, owner Kenny, Portuguese-speaking (Maria translated on the Oct 14 2026 kickoff) [s:d13e32e58f5f08f0]
- [stated] Paolo writes the NuPep kickoff call recap, modeled on Jessica Fox's kickoff recap format with his own spin [s:d13e32e58f5f08f0]
- [stated] Nov 2026: NuPeps is no longer a client (they left TAL) [s:219d1cd90fb89144]

## memory_files [19] / updated_at

2026-11-20T19:09:09.419076+00:00

## memory_files [20] / path

/projects/019eaab2-c99a-7517-af33-c586b409c171/areas/paolo-vault.md

## memory_files [20] / content

---
name: paolo-vault
description: Paolo's personal life-archive GitHub repo (paolo-vault), sibling to his Bohemia game repo; read when he talks about his archive, voice capture inbox, or living forever
sources: [cowork]
aliases: [Paolo vault, PAOLO_VAULT, life repo, life archive]
---
- [stated] Setting up a GitHub repo "paolo-vault" to hold everything about himself; it sits alongside his Bohemia repo, which is the game [s:219d1cd90fb89144]
- [stated] Going with a public repo: doesn't care who reads it, only that no one else can edit his info [s:219d1cd90fb89144]
- [stated] Wants it set up once for life and never crashing; hates setup friction [s:219d1cd90fb89144]


## memory_files [20] / updated_at

2026-12-05T01:58:55.153796+00:00

## memory_files [21] / path

/projects/019eaab2-c99a-7517-af33-c586b409c171/areas/pinwrx.md

## memory_files [21] / content

---
name: pinwrx
description: PinWRX — peptide (RUO) e-commerce client run by Jim; Paolo's part is the social media creative and its phased rollout
sources: [chat]
aliases: [PinWRX, Pinwrk, PinWorks, Jim's peptide site]
---

- [stated] PinWRX is a peptide (RUO) client; Paolo handles the social media creative. Phase 1 tests compliant, friendly messaging; phase 2 goes bolder with peptides once the data shows which messaging works best. [s:219d1cd90fb89144]
FINAL WRITE [s:219d1cd90fb89144]
- [stated] Dec 2026: PinWRX's monthly Meta budget is $3,851 [s:219d1cd90fb89144]

## memory_files [21] / updated_at

2026-12-01T17:53:58.103885+00:00

## memory_files [22] / path

/projects/019eaab2-c99a-7517-af33-c586b409c171/areas/pretty-peptides.md

## memory_files [22] / content

---
name: pretty-peptides
description: Pretty Peptique Collective (formerly Pretty Peptide Collective) — Paolo's peptide client; kickoff Oct 2026, brand direction, audience, Meta ad
sources: [chat, cowork]
aliases: [Pretty Peptides, Pretty Peptide Collective, Pretty Peptique, Pretty Peptique Collective, PPC]
---

- [stated] Pretty Peptide Collective is Paolo's client (listed as ads only on the client sheet); kickoff call Oct 2 2026, where Paolo covered the social media side and explained the Agorapulse/Basecamp structure [s:d13e32e58f5f08f0]
- [stated] They have no social media yet, so the team would support creating it for them [s:d13e32e58f5f08f0]
- [stated] Brand direction from kickoff: elevated boutique luxury feel without luxury prices, USP is third-party testing and top quality, pink champagne colors, packaging and stickers matter, phrases "the future is pretty" and "good vibes and peptides"; audience is women in the beauty industry (30s to 50s+, incl. women working with content creators), family vibe distinct from gym-bro peptide brands [s:d13e32e58f5f08f0]
- [stated] Oct 6 2026: Oscar asked Paolo to start Pretty Peptides' regular social content (static posts and reels), not just ads [s:d13e32e58f5f08f0]
- [stated] Oct 7 2026: Oscar wants Pretty Peptides' videos made by Paolo himself, not with AI, using the same logo and vibe as Oscar's Canva design — "less spa, more boutique lab." Thomas can help [s:d13e32e58f5f08f0]
- [stated] Oct 2026 strategy call: client loved the creatives and videos. Logo direction is "PPC" as the main mark with the full name in small print; Thomas is working logo ideas. They'll take any new name available in Texas (worried about trademark conflicts), and PPC stays as the three core letters regardless. Domains with Bella, notes and content with Matthew in Basecamp [s:d13e32e58f5f08f0]
- [stated] Oct 2026: Paolo says he is not in charge of Pretty Peptides content creation — don't put PPC content creation blocks on his calendar [s:d13e32e58f5f08f0]
- [stated] Oct 2026: Pretty Peptides engagement blocks (and its engagement recap) go to Paola Malpica, per Oscar; Paolo is updating the client assignment sheet [s:d13e32e58f5f08f0]
- [stated] Brand name is now Pretty Peptique Collective; their brand uses satin-colored roses imagery [s:219d1cd90fb89144]
- [stated] Nov 2026: Paolo leads the social media side of their calls and is running their Meta ad (champagne-pour video reel); client loved the video [s:219d1cd90fb89144]


## memory_files [22] / updated_at

2026-11-04T20:55:18.796981+00:00

## memory_files [23] / path

/projects/019eaab2-c99a-7517-af33-c586b409c171/areas/pure-aminos.md

## memory_files [23] / content

---
name: pure-aminos
description: Pure Aminos (pureaminos.org) — Paolo's new peptide client, media buying only; Indianapolis, owner Danny, kickoff Oct 12 2026
sources: [chat]
aliases: [Pure Aminos, Pure Aminos Peptides, pureaminos.org]
---

- [stated] New peptide client assigned to Paolo (ads only, media buying — no Meta); Paolo ran the kickoff call Oct 12 2026 [s:d13e32e58f5f08f0]
- [stated] Based in Indianapolis; owner Danny, who shifted from affiliates to an online clinic selling doctor consultations; site is WordPress with Square checkout [s:d13e32e58f5f08f0]
- [stated] Client still owes EIN, DUNS, business license and certificate of authority, plus order confirmation page URLs; site audit planned for compliance [s:d13e32e58f5f08f0]
- [stated] Strategy call Oct 15 2026: $2,000 ad budget; Danny picked Oscar's creative Option 3; biweekly client calls going forward (next Oct 29); ads launch once Danny sends billing; coupon codes planned for the X rollout [s:d13e32e58f5f08f0]
- [stated] Late Oct 2026: moving Pure Aminos into Phase 2 on X — Paolo creating their X accounts and locking in X creatives, then posting a Phase 2 update to the client in Basecamp (Shannon asked for the client update) [s:d13e32e58f5f08f0]
- [stated] Nov 3 2026: Oct 29 call invite was never sent; Danny (Danny Sidebottom) asked in Basecamp for ad spend to be frozen until a meeting; Paolo setting up a recurring biweekly call (Jessica Fox organizer; invitees Daniel Combs, Oscar, Paolo, Shannon, Danny); Danny is in Indiana (Eastern) and assumed Paolo was in Florida, but Paolo is in Las Vegas [s:219d1cd90fb89144]
- [stated] Nov 13 2026: at Danny's request, Pure Aminos lead emails now go to contact@pureaminos.org (previously pureaminos@protonmail.com); Danny wants to handle all lead emails himself from here on [s:219d1cd90fb89144]
- [stated] Dec 2 2026 call: Pure Aminos is transitioning into SEO (Daniel's team, Google Business Profile included); ads are off and the remaining ad budget goes to ChatGPT ads and Meta traffic campaigns; the team recommends (but isn't building) a true landing page with no outbound links, a trackable QR code to the main site and 6–7 FAQs; Black Friday video is being converted for reuse; next call Dec 16 2026 at 11:00 AM ET, same link [s:219d1cd90fb89144]

## memory_files [23] / updated_at

2026-12-02T17:23:25.570721+00:00

## memory_files [24] / path

/projects/019eaab2-c99a-7517-af33-c586b409c171/areas/quality-builders.md

## memory_files [24] / content

---
name: quality-builders
description: Quality Builders (QB) — Paolo's ads-only LA design-build / wildfire rebuild client (contact [[neil-gitnick]]); selling points
sources: [chat]
aliases: [QB, Quality Builders]
---

- [stated] Paolo calls Quality Builders his hardest client (Oct 2026); contact is [[neil-gitnick]] [s:d13e32e58f5f08f0]
- [stated] QB builds new homes and reconstructs after wildfires; selling points: they don't raise quotes once construction starts, and their team has expertise navigating insurance [s:d13e32e58f5f08f0]
- [stated] QB brand colors are blue and white [s:d13e32e58f5f08f0]
- [stated] Oct 26 2026 team exercise: Paolo picked QB and pitched a $1,500–2,000/month budget to compete in the high-ticket LA rebuild market; chosen concept "The Never-Ending Receipt" (a competitor's invoice prints endlessly out the door; QB prints one short sheet; "One honest quote. Start to finish."), Meta lead forms targeted to burn areas, about 20% retargeting [s:d13e32e58f5f08f0]

## memory_files [24] / updated_at

2026-10-26T15:47:30.863185+00:00

## memory_files [25] / path

/projects/019eaab2-c99a-7517-af33-c586b409c171/areas/tal-franchise.md

## memory_files [25] / content

---
name: tal-franchise
description: TAL Franchise (The AD Leaf franchise sales account) — domain, contact Spencer, Oct 2026 new direction (deep plum, 3 audiences)
sources: [chat]
aliases: [TAL Franchise, AD Leaf Franchise, theadleaffranchise]
---

- [stated] TAL Franchise caption links go to theadleaffranchise.com (not theadleaf.com); Paolo's client updates to Spencer reference it [s:d13e32e58f5f08f0]
- [stated] New direction from Oct 2026 call: bolder, more progressive messaging positioning TAL as a pioneer (few marketing agencies franchise; AI era is the opportunity); new color scheme built around deep plum [s:d13e32e58f5f08f0]
- [stated] Target audiences: 1) corporate refugees (directors, people aging out, recently eliminated creatives, career shifters) as #1; 2) existing franchise owners struggling with marketing; 3) new marketing grads ready to own (more colorful, attention-grabbing creative) [s:d13e32e58f5f08f0]
- [stated] Selling points: new franchisees are launched with leads, SEO and a new website to get the ball rolling [s:d13e32e58f5f08f0]
- [stated] Nov 2026: Paolo is handing off TAL Franchise creative work to Ebony [s:d13e32e58f5f08f0]

## memory_files [25] / updated_at

2026-11-09T20:11:11.878726+00:00

## memory_files [26] / path

/projects/019eaab2-c99a-7517-af33-c586b409c171/areas/vitas.md

## memory_files [26] / content

---
name: vitas
description: Vitas Research Peptides — new ads-only peptide client (owner Freddy Angel), Matheus's account; Paolo on the kickoff call presenting social ads
sources: [chat]
aliases: [Vitas Research, Vitas Research Peptides, Vitas, Freddy Angel]
---

- [stated] Vitas Research Peptides is a new ads-only peptide client assigned to Matheus; owner is Freddy Angel
- [stated] Paolo joined the kickoff call (Sep 30 2026) to present how media buying and social ads work; Daniel and Tyler covered media buying/SEO
- [stated] Recurring call slot noted: Tuesday 2:30–3:30 PM Eastern
- [stated] Oct 2026: Paolo is making Vitas's ad creative (image prompts) for TrafficStars/adult-network placements; Oscar wants the next round of ads built next week by Oscar, Paolo and Matheus, likely placed on X [s:d13e32e58f5f08f0]
- [stated] Nov 2026: Paolo is making a Vitas Meta reel (Vitas is next to go on Meta after Pure Aminos) [s:219d1cd90fb89144]
- [stated] Dec 2026: Jose is the Vitas contact on calls (not Freddy); he says the least of Paolo's peptide clients [s:219d1cd90fb89144]

## memory_files [26] / updated_at

2026-12-01T16:26:33.242433+00:00

## memory_files [27] / path

/projects/019eaab2-c99a-7517-af33-c586b409c171/brand-kits.md

## memory_files [27] / content

---
name: brand-kits
description: Exact Moda brand kit hex codes and fonts per client — read before writing any design or Moda prompt
sources: [chat]
aliases: [brand colors, hex codes, brand kit, Moda kit]
---

Paolo supplied these from his Moda brand kit screen. Use exactly; do not
approximate or invent a palette for any client.

- [stated] Mimi Hanley — #2F5D50, #B3DFC8, #F1D0BE, #F6A8AD, #514F5C; fonts Bitter / Work Sans
- [stated] AD Leaf Studio (TAL Vegas) — #FF6900, #D85A28, #1A1A1A, #ABB8C3, #F5F7F9, #EBEEF2; fonts Lato / Roboto
- [stated] Nov 2026: Paolo corrected the TAL Vegas color scheme for statics with a screenshot — deep red #802624 background, rust red #924133 accent, white text [s:d13e32e58f5f08f0]
- [stated] The AD Leaf Franchise — #174EE2, #4A72E8, #24262B, #6A707E, #F5F5F7, #ECECF0; fonts Poppins / Rubik
- [stated] SKR Solar — #F5A623, #FFD34D, #14532A, #3A6B4A, #1E7A38, #FDFCF9; fonts Maven Pro / Roboto
- [stated] Florida Warehousing — #1B4965, #F2C14E, #3D6B85, #A8DDE4, #FFFFFF; font Open Sans
- [stated] Best Popcorn Company — #E23A7B, #1B8C85, #33363E, #8CA0B2, #45D5CC, #FFF3E4; font Open Sans
- [stated] Allure Lounge and Discover Why Aaron also have kits in the same Moda account but are Paolo's own, not agency roster work
- [stated] Ascend Labs — colors are a calm navy blue and a tan/cream (no exact hex codes given yet) [s:d13e32e58f5f08f0]
- [stated] Quality Builders — colors are blue and white (no exact hex codes given yet) [s:d13e32e58f5f08f0]

## memory_files [27] / updated_at

2026-11-10T21:11:08.584048+00:00

## memory_files [28] / path

/projects/019eaab2-c99a-7517-af33-c586b409c171/index.md

## memory_files [28] / content

---
name: "BABYPUNK | The Lore Machine"
description: BABYPUNK | The Lore Machine — Social media agency work at The Ad Leaf — client content, Meta ads, and engagement systems.
---


## memory_files [28] / updated_at

2026-09-09T17:18:25.415043+00:00

## memory_files [29] / path

/projects/019eaab2-c99a-7517-af33-c586b409c171/marketing-doctrine.md

## memory_files [29] / content

---
name: marketing-doctrine
description: Reusable frameworks — IMCC, target personas, content crank, engagement doctrine, marketing brain, peptide two-track rules
sources: [backfill]
aliases: [IMCC, Marketing Brain, Peptide Platoon doctrine]
---

## IMCC Formula

- [stated] Every client's monthly content ties to ONE campaign throughline
- [stated] Step 1 — identify the audience's single biggest pain point
- [stated] Step 2 — define the ONE narrative positioning the client as the solution
- [stated] Step 3 — every piece (reel, static, caption) advances that story from a different angle
- [stated] Month 1 sets the throughline; every subsequent month deepens it

## Target Persona Formula

- [stated] Build from five inputs: (1) age + location + job/life situation, (2) primary platform, (3) #1 pain point this business solves, (4) trust/distrust triggers, (5) desired feeling post-purchase
- [stated] Give the persona a name and a one-sentence summary
- [stated] Client-specific personas live in the CLIENTS project doc

## Content Crank Workflow

- [stated] Per client per video: hook caption (problem/curiosity gap, 1 line) + resolution caption (benefit/payoff, 1 line with location emoji) + Grok Imagine prompt (vertical 9:16, photorealistic, cinematic, no text, no crowds) + Canva music search term matched to emotional tone
- [stated] AI generation fails at crowds, hands, faces, and text — avoid them in prompts
- [stated] Grok static prompts never include the client logo — Paolo places logos himself in Canva [s:d13e32e58f5f08f0]
- [stated] All content ties back to the client's IMCC throughline
- [stated] Workflow step for every ad and content build: first list the main problems the client solves, then search ONLY those problems on TikTok (not the client, not the product) to see what's going viral and get inspired before building hooks, videos and statics [s:d13e32e58f5f08f0]
- [stated] Target output: 2 reels + 1 static per client per week = 12/month
- [stated] November 2026 format for each content client: 2 videos + 9 statics per month, 14 Grok prompts per client, every piece gets an 8th-grade SEO-friendly problem-benefit-solution-CTA caption plus one Pexels search term; finished sets go into Notion for copy-paste into Agorapulse [s:d13e32e58f5f08f0]

## Month-over-month freshness law

- [stated] Never reuse or lightly reword a client's previous month captions, hooks, angles, Moda design prompts, layout structures, or CTA phrasing
- [stated] Treat every angle from last month as burned
- [stated] The test: if last month's set and this month's set were shuffled together, someone should be able to tell which is which

## Content mix ratio (Rebekah's refresher)

- [stated] 40% helpful tips, 30% most-asked questions, 30% promotional/brand building

## Engagement doctrine

- [stated] Reply to comments within 60 minutes
- [stated] Ask questions back — never dead-end with "thanks"
- [stated] 15 minutes per day commenting on industry posts
- [stated] Use comment-to-DM triggers (e.g. "comment GUIDE")
- [stated] Follow up with poll and story sticker interactors
- [stated] Format ranking for starting conversations: Reels > carousels > TikTok videos > single images
- [stated] Out-of-box tactics: Google reviews, Reddit threads, commenting near competitors' low-star reviews, "wrong answers only" prompts

## Marketing Brain principles (v5)

- [stated] Visibility beats ability
- [stated] 5% rule: only 5% of buyers are in inquiry mode — the 95% in research mode is the gold
- [stated] 7-11-4 trust rule
- [stated] Three momentum phases: Foundation (months 1-6, where people quit), Traction (6-12), Momentum (12+)
- [stated] Speed to lead is measured in minutes
- [stated] Cost per SQL is the number that matters, not ROAS
- [stated] Meta runs the full funnel inside one ad set (Andromeda) — kill ads only when Meta stops spending, never on ROAS
- [stated] Budget fragmentation across ad sets starves the system
- [stated] $50/day on Meta is only the very beginning stage of a campaign — not enough budget to get accurate data; some advertisers spend $500/day and still want more data and conversions [s:d13e32e58f5f08f0]

## Peptide two-track rule

- [stated] RUO (research use only, Track A: LinkedIn and SEO only) and consumer accounts (Track B: supplements or licensed telehealth, paid budget goes here) can NEVER share a website, company, payment account, ad account, or pixel
- [stated] A disclaimer does not make something research-only — operations do
- [stated] Three claim tiers: structure/function legal with FDA disclaimer; disease claims illegal for supplements; drug claims for certified telehealth only
- [stated] Before/after photos are a claim — never used; show the product, not the body
- [stated] NEVER use the word "peptide" in any client content (captions, on-screen text, hashtags, headlines), including the brand name written out (refer to Pretty Peptide Collective as "PPC," "the Collective" or "our family"). Also never use dashes (-) or em dashes in content copy [s:d13e32e58f5f08f0]
- [stated] NO vials in any peptide client creative or content — not a vial, not even the shadow or outline of one — especially out the gate with a new client. Build visuals from packaging, boxes, documents, labs, brand moods and people instead. Exception (Oct 7 2026): Pretty Peptide Collective is going ahead with its branded vial for now, since the team's approved statics use it [s:d13e32e58f5f08f0]
- [stated] Default to escalating
- [stated] Three escalation questions: where's the study, would this make sense to a regulator, does this show a body or a product
- [stated] Oscar's rule (Sep 30 2026): every peptide caption or change, big or small, goes through Shannon and Oscar for approval via the internal review card tables on Basecamp — each card carries the creative, caption, targeting, budget and everything, not just the Canva link
- [stated] Kinotype's ads run on TrafficJunky and send every click to their website; ProBio stays on Meta
- [stated] Oct 2026: Paolo and Oscar set up a TrafficStars account for peptide ads (adult-site inventory, keyword targeting); Paolo says compliance is far looser on these sites than on Meta
- [stated] Paolo plans to build a "peptide bible" — one shared playbook for all peptide clients, since they're all extremely similar
- [stated] TrafficStars peptide campaign keyword list (Oct 2026): gym, fitness, workout, muscle, athletic, bodybuilder, fit, personal trainer, mature, older, dad bod, business, office, professional, wellness, healthy living, active lifestyle, well-being, balanced lifestyle, fitness motivation, wellness lifestyle, healthy habits, personal growth, mindful living, quality of life, self-care, everyday wellness, life balance, health-conscious lifestyle, fitness community, wellness inspiration, living well, active living, biohacking, longevity, recovery, supplements, nootropics, keto, intermittent fasting, CrossFit, powerlifting, calisthenics, marathon, triathlon, UFC, cold plunge, sleep optimization
- [stated] On TrafficStars, hentai sites were turned off (excluded) for the peptide campaign — carry this into the peptide bible
- [stated] campaignleaf@gmail.com ("Cam Paign") is the login email behind the ProBio and Lumineris accounts for now

## Dollar-figure rule

- [stated] No dollar figures in TAL Vegas or TAL Franchise content — prices, costs, investment ranges, all out
- [stated] Dates, attendance numbers and percentages are fine; the restriction is only on amounts with a $ attached
- [stated] Rule applies to the two TAL accounts only — other clients (e.g. SKR savings language) can use dollar figures

## Client-call language rules (from Oscar and Shannon)

- [stated] Never say "social media ads" to a client — it's "media buying." Never name specific platforms or sites; say "applicable sites where your audience already is"
- [stated] On peptide and other regulated accounts, tell the client up front that it's a tricky market so the approach is to start clear and simple, test first, and ramp up over a month or two rather than going full throttle
- [stated] For ecommerce clients say "sales," not "leads"
- [stated] Paolo covers creative and media buying on strategy calls; PPC and search hand off to Dan Combs or Gilmer

## Lead form rules
- [stated] Never use phone/SMS (OTP) verification on lead forms — too much friction for not enough reward. Filter junk with one short typed question instead

## memory_files [29] / updated_at

2026-10-08T21:20:52.357442+00:00

## memory_files [30] / path

/projects/019eaab2-c99a-7517-af33-c586b409c171/overview.md

## memory_files [30] / content

---
name: overview
description: Paolo's social media agency role, client roster, key people, and current active work as of Sep 2026
sources: [backfill]
aliases: [Punk, Babypunk, The Ad Leaf, TAL, Cornerstone Marketing Operations]
---

## Who and where

- [stated] Paolo Sarnataro — also goes by Punk or Babypunk
- [stated] Social Media Assistant Team Leader (ATL), Cornerstone Marketing Operations Division, The Ad Leaf, Studio Las Vegas — promoted from Social Media Specialist, announced company-wide Sep 22 2026
- [stated] Owns social strategy, content production, Meta advertising, and daily engagement across a six-client active roster
- [stated] Office phone: 321-255-0900 x 764
- [stated] Work email: paolo.sarnataro@theadleaf.com
- [stated] Signature sign-off is "Best Regards," followed by: Paolo Sarnataro, he/him / Social Media Assistant Team Leader, Cornerstone Marketing Operations Division / Studio Las Vegas — goes on the bottom of everything. Basecamp client posts and emails add two more lines under Studio Las Vegas: "Phone: (321) 255-0900 x764" and "Email: paolo.sarnataro@theadleaf.com"
- [stated] LinkedIn: https://www.linkedin.com/in/paolo-sarnataro-070002174/
- [stated] Independent recording artist — WW3 album in rollout
- [stated] Working style: does not like to piecemeal work — prefers complete, uninterrupted segments with the client's goals in front of him, because in a busy agency day the small details are the first thing to get swept under the rug
- [stated] Never use em dashes in anything written for Paolo to send or post — Cliq, email, Basecamp, captions, all of it
- [stated] Solo game developer — Bohemia (lives in its own dedicated Claude project)
- [stated] Creator of Clout Box, at v1.0 alpha
- [stated] Engaged to Kyra Lundquist — always "fiancée", never "wife"; voice-to-text "Cierra" always means Kyra, never a separate person
- [stated] Anthony is Paolo's brother; artist name Toxic; his Level Zero project is in sustain/rollout phase

## Key people

- [stated] Oscar Nunez — Social Media Team Leader, Paolo's direct supervisor
- [stated] Shannon Elizabeth Sullivan — SVP/COO; her training decks are the authoritative standard
- [stated] Spencer Monteiro — Director of Growth and Internal Marketing Operations; TAL Vegas and TAL Franchise Basecamp posts go to Spencer
- [stated] Rebekah Koshak and Thomas Scala — colleagues
- [stated] Oct 23 2026: specialist Matheus Portinho left the team unexpectedly; Oscar is setting up a goodbye/offboarding protocol, shared logins (e.g. Canva) need password changes, and his clients need reassigning [s:d13e32e58f5f08f0]
- [stated] Nov 2026: Kayla Marrero is leaving the team; Paolo is running her goodbye/offboarding, including changing every password she used (Meta, Canva, etc.) [s:219d1cd90fb89144]
- [stated] Neil Gitnick — Quality Builders LA client contact
- [stated] Sharon — Best Popcorn Company contact
- [stated] Nov 2026: Paolo made a "Social Media Behavior" lunch & learn presentation (record-store theme) to present to the team [s:219d1cd90fb89144]
- [stated] Nov 2026: Paolo wrote engagement handoff notes for Best Popcorn so another team member can take over its engagement [s:219d1cd90fb89144]
- [stated] Jeff Walts — Florida Warehousing contact
- [stated] Kevin — SKR Solar contact

## Active client roster (Sep 2026)

- [stated] SKR Solar — Kevin, Acton CA; residential + commercial; SGIP Approved Developer, Generac Certified Dealer, NABCEP certified
- [stated] Quality Builders LA — Neil Gitnick; 27-zip LA County fence coverage; the only client running Meta ads; ads only, no organic content; Rebekah's Sep 2026 handoff notes flag them as trying to leave
- [stated] Best Popcorn Company — Sharon, Naples FL
- [stated] Florida Warehousing — Jeff Walts, Brevard County; Paolo's for now per the Sep 2026 department board, slated to move to a yet-to-be-hired New Specialist #1
- [stated] TAL Vegas — needs a Google Business Profile post every day; Paolo repurposes the regular calendar posts on posting days and adds an evergreen static Google Business post on every other day [s:d13e32e58f5f08f0]
- [stated] TAL Franchise — never had a Google Business Profile. GMB posting is TAL Vegas only
- [stated] Mimi Hanley — Melbourne FL City Council Member, District 5; new client Sep 2026; awareness-only content, no CTAs
- [stated] Aaron Graves / Keller Williams Granville — reassigned to Kayla Marrero per the Sep 2026 department client board; no longer Paolo's
- [stated] Dan Brown Enterprises — Paolo's client per the Sep 2026 department board; XL size, content + ads; Rebekah's handoff notes flag them as unhappy about not receiving leads by email
- [stated] Kinotype Peptides — Texas-based peptide ecommerce client, onboarding Sep 2026; media buying account, Oscar/Rebekah/Paolo on the team; Marcelo handles their billing. Strategy call Sep 16 2026 (Paolo led): creatives 1 and 3 chosen and move forward to test head to head, option 2 dropped (hard to read, looked like jewelry); starting budget $500–$1,000/month, ramp up safely; native targeting on sites where their buyers already are
- [stated] Lumineris — peptide brand client, kickoff Sep 2026; positioned as the boutique/higher-ticket, lower-volume alternative to Grey Axis; Paolo owns creative and paid social, Oscar works closely with him on targeting; client wants no reference to peptide effects in humans and has a readily available certificate of analysis
- [stated] Ascend Peptides — peptide client; Paolo led their strategy call Sep 16, 2026
- [stated] Funner Publishing (Kayla's) — ads link to the website, NOT a lead form; Basit is building the landing page with Audible, Spotify and paperback links; no lead gen forms on this account
- [stated] ProBio Peptides — creative lives in Canva, not Basecamp
- [stated] Pottery King — does NOT get an engagement recap

- [stated] Paolo's client list as of Oct 23 2026: Quality Builders (ads only), TAL Las Vegas (+ TAL Las Vegas TT), TAL Franchise, Best Popcorn Company, Dan Brown Enterprises (content and ads), Ascend Peptides (ads only), and media buying for ProBio, Pure Aminos, Lumineris and Grey Axis Peptides [s:d13e32e58f5f08f0]
- [stated] Late Oct 2026: Paolo is setting up X ads for Highlander Labs (peptide client, formerly Matheus's); its first X account got halted [s:219d1cd90fb89144]
- [stated] Nov 2026: Paolo is making cinematic 15-second commercials for Dan Brown (4 videos) and TAL Las Vegas (8 videos), using his CINEMATIC_COMMERCIAL_RUBRIC_v1 (built from the peptide reel system: one big cinematic hook idea per video first, then the content built off it) [s:d13e32e58f5f08f0]

## Current state (Sep 2026 — re-verify before relying on)

- [stated] Peptide Platoon: Paolo was selected by Shannon for this specialist group; Shannon's training deck outranks any outside research; full doctrine in PEPTIDE_MARKETING_KNOWLEDGE_DOC.md v2
- [stated] 60-day IDP dated Sep 3, 2026, rated Above Expectations; development areas are engagement (always name the literal action), CTA (every post needs a real next step), and overuse of AI (output must not sound AI-written)
- [stated] The IDP applies to Claude's output too
- [stated] When helping Paolo prep for a meeting, the deliverable is a question with the answer already attached
- [stated] QB lead form finalized Aug 4, 2026 — question: "When's a good time for your free 30-minute consultation?"; confirmation: "Pick a time and an executive from our team will confirm your consultation with a calendar invite."; kept the Leads objective, no switch to a conversion campaign
- [stated] Pending: fix July analytics Basecamp reports per Oscar's feedback — (1) Pottery King: "What This Means for You" needs more numbers; (2) Best Popcorn (Sharon): more numbers plus proactive next-month flavor/content ideas; (3) SKR Solar (Kevin): more numbers, better Next Month ideas, edit page 5 of the SKR Agorapulse PDF
- [stated] TAL Vegas and TAL Franchise comment-to-DM automations built Sep 2026 and fully mapped; all links need UTM tags so traffic attributes to Organic Social, not Direct
- [stated] Sep 2026 — Rebekah Koshak quit and Paolo took her ATL role; promotion made official Sep 22 2026. Scope as Oscar described it: leading the team when Oscar is out, visibility into every client, shoulder-to-shoulder sessions and shadowing with other specialists, Tuesday leadership meetings, note-taking during strategy calls, following up with pillar roles, helping with team calendars, much faster Cliq/email response, longer days, on-call on personal cell for emergencies. Full detail in areas/atl-role.md

## Bohemia (reference only — its own project)

- [stated] Roguelite hardcore RPG city builder; Stardew Valley pixel art aesthetic; post-economic-apocalypse Las Vegas
- [stated] Three-dynasty system; main villain is The Echo, an amalgamation of data portraits from Project Angel maintained by The Archive
- [stated] Ghost time layer is the signature visual identity; turn-based grid combat with one-shot lethality
- [stated] Three currencies: electricity, medicine, clout; proc-gen seed map with the Strip and freeway beltway as fixed anchors; three statue endings on an Animal/Human/Angel spectrum
- [stated] Do not fabricate Bohemia mechanics or GDD details in this project — Bohemia lives in its own dedicated Claude project

## memory_files [30] / updated_at

2026-11-24T16:34:30.655312+00:00

## memory_files [31] / path

/projects/019eaab2-c99a-7517-af33-c586b409c171/people/christopher.md

## memory_files [31] / content

---
name: christopher
description: Christopher — president of The AD Leaf; visiting the Las Vegas office in July; reached out about the Dan Brown cancellation
sources: [chat]
aliases: [Chris, Christopher, the president]
---

- [stated] Christopher is the company president at The AD Leaf; welcomed Paolo to the team and said he'll visit the Las Vegas office in July 2027 [s:d13e32e58f5f08f0]
- [stated] Oct 7 2026: asked Paolo for a Cliq call about Dan Brown's cancellation (see [[dan-brown]]) [s:d13e32e58f5f08f0]


## memory_files [31] / updated_at

2026-10-07T20:17:48.980392+00:00

## memory_files [32] / path

/projects/019eaab2-c99a-7517-af33-c586b409c171/people/father.md

## memory_files [32] / content

---
name: father
description: Paolo's father — Paolo's plan to build a book about him by archiving his data (messages, photos) and feeding it to AI tools
sources: [chat]
aliases: [dad, my father, Paolo's dad]
---

- [stated] Paolo plans to make a book about his father by backing up and uploading "anything and everything" from his father's phone (WhatsApp messages and similar) to AI tools [s:1cd5bfcb4669592c]
- [stated] Paolo does not want his father deleting conversations to free phone storage; wants to archive them instead [s:1cd5bfcb4669592c]


## memory_files [32] / updated_at

2026-12-01T00:54:11.486540+00:00

## memory_files [33] / path

/projects/019eaab2-c99a-7517-af33-c586b409c171/people/kyra.md

## memory_files [33] / content

---
name: kyra
description: Kyra — Paolo's wife; anniversary planning context
sources: [cowork]
aliases: [Kyra Lundquist, Kiara]
---
- [stated] Paolo's wife; they live in Las Vegas [s:219d1cd90fb89144]
- [stated] Nov 2026: their 5-year anniversary is coming up and Paolo wants to make it special; he wants a sit-down restaurant as part of the plan [s:219d1cd90fb89144]
- [stated] Past date spots together: Top of the World and the Peppermill in Las Vegas; Paolo wants anniversary dinner spots that have a photographer [s:219d1cd90fb89144]
- [stated] Kyra has been with Paolo at all of his music shows; he describes them as a rockstar couple [s:219d1cd90fb89144]

## memory_files [33] / updated_at

2026-11-19T08:11:44.321100+00:00

## memory_files [34] / path

/projects/019eaab2-c99a-7517-af33-c586b409c171/people/neil-gitnick.md

## memory_files [34] / content

---
name: neil-gitnick
description: Neil Gitnick — client contact Paolo replies to in Basecamp; how to talk to him about ads
sources: [chat]
aliases: [Neil, Neil D. Gitnick]
---

- [stated] Client contact Paolo replies to in a Basecamp thread about his ads (Oct 2026) [s:d13e32e58f5f08f0]
- [stated] Don't talk much about making changes or optimizations with Neil — he hates it and treats it as something we should have known already. Keep updates to what's running [s:d13e32e58f5f08f0]

## memory_files [34] / updated_at

2026-10-07T16:19:26.875517+00:00

## memory_files [35] / path

/projects/019eaab2-c99a-7517-af33-c586b409c171/preferences.md

## memory_files [35] / content

---
name: preferences
description: How Paolo wants answers delivered in this project — lead with the plain-English bottom line
sources: [chat]
aliases: []
---

- [stated] Give the answer in one plain-English sentence first, then details only if needed; don't bury the bottom line in tables and theories
- [stated] When asked what to do today, give a simple checklist of tasks, not a time-blocked schedule
- [stated] In client-facing posts and recaps, never admit fault or defeat (no "you're right to expect better," no apologies for the agency) — state the facts and next steps [s:d13e32e58f5f08f0]
- [stated] Grok Imagine video prompts: deliver ONE single prompt per video (write any cuts/beats inside it as a timeline), never split into separate per-shot prompts he has to generate and stitch [s:d13e32e58f5f08f0]
- [stated] WPEs: one-pager per person, written in Paolo's own first-person voice (as if he wrote it), ending with "Goal:" and no specific timeframe on the goal [s:d13e32e58f5f08f0]
- [stated] Social captions must never repeat the on-image or in-video text — the caption adds something new (fresh angle, tip, detail); don't put the same two hashtags on every caption [s:d13e32e58f5f08f0]
- [stated] Call notes Paolo posts (e.g. kickoff recaps) are always titled by his department: "Social Media [Client] [Call type]", e.g. "Social Media NuPeps Kickoff" [s:d13e32e58f5f08f0]
- [stated] When he asks for "in-house notes" from a call, he means the internal team recap (not a client-facing post): short bolded sections of bullet points with an action items list, no client-facing fluff, signed with his ATL signature [s:d13e32e58f5f08f0]
- [stated] When he asks for a fix or change to a draft, always re-give the whole thing with the fix applied, never just the changed piece [s:d13e32e58f5f08f0]
- [stated] Client-facing Basecamp messages are signed with his ATL title ("Social Media Assistant Team Leader"), never "Social Media Specialist"; keep them short and don't reveal targeting details (light mentions only) [s:d13e32e58f5f08f0]
- [stated] No emojis in Basecamp messages unless he asks for them [s:219d1cd90fb89144]
- [stated] In team-wide emails and replies, never call out a client's campaign as struggling or underperforming; pick a constructive example and frame it positively [s:d13e32e58f5f08f0]
- [stated] Rule number one in client-facing messages: never tell a client their ads are "back up," were paused, or were off — just say the team is reviewing/optimizing the ads and leads are coming [s:d13e32e58f5f08f0]
- [stated] Team emails written for him should sound like him: casual, short, hype ("Real talk," "Let's get it!"), not polished or AI-sounding [s:d13e32e58f5f08f0]
- [stated] Docs he writes for the team (playbooks, handoffs) must sound sure and decisive: state how we do it, no hedging, no "the platform doesn't recommend this," no long lists of OPEN gaps [s:d13e32e58f5f08f0]
- [stated] Don't make artifacts or downloadable files for visuals or calendars; show them inline in the chat (Visualizer widget or plain text) that he can click through [s:219d1cd90fb89144]
- [stated] Basecamp messages (recaps, lead messages) go straight in the chat for copy-paste, never as .md files; for batches across many clients, give one client at a time [s:219d1cd90fb89144]
FINAL WRITE [s:219d1cd90fb89144]
- [stated] Peptide client status visual "how he likes it": an in-chat table (client rows; X, TikTok, Meta columns) with colored emoji circles per status, covering every peptide client including PinWRX [s:219d1cd90fb89144]
- [stated] In client talking points and client-facing messages, never mention other clients (no "other research brands we manage," no "what's working for our other clients"); say "the research and audience data we've built" instead [s:219d1cd90fb89144]
- [stated] In client-facing talking points, never lay out the order or timeline of which ad platforms go live when; mention the toolkit of platforms in general only [s:219d1cd90fb89144]
- [stated] Calendar visuals must show the empty/open time: build them as a time grid where each block's height matches its duration, not a stacked list of events [s:219d1cd90fb89144]
- [stated] Links in TAL Las Vegas social captions should point to specific adleafvegas.com blog posts, not just the homepage; never add UTM parameters to links unless they're confirmed to work [s:d13e32e58f5f08f0]
- [stated] Internal email replies written for him (e.g. replies to leadership/all-staff emails) are never one-word "got it" acknowledgments: a sentence or two showing he understood the message and adding real input or how he'll act on it, from an Assistant Team Leader perspective [s:219d1cd90fb89144]
- [stated] "The whole enchilada" for a Meta campaign build means start to finish, including in-depth researched targeting (locations/radius, detailed interests and audiences) — not a thin audience line; don't stop to ask him to confirm setup details, pick sensible defaults and keep going [s:219d1cd90fb89144]
- [stated] Team standard for client recaps (Nov 2026): no vanity metrics, always professional never casual, and any data presented is immediately followed by how it helps put money in the client's pocket [s:219d1cd90fb89144]
- [stated] Team standard for Basecamp: we always get the last word in every client thread (even after a thumbs-up), professional and specific [s:219d1cd90fb89144]
- [stated] Ad copy written for him should always aim to score 10 out of 10 on Shannon's tool (PBS); he pastes it straight into campaigns [s:219d1cd90fb89144]
- [stated] Whenever volume or loudness comes up, describe it in terms of his loudest scream (he believes his scream is above average; estimated ~110–120 dB until he measures it) [s:219d1cd90fb89144]
- [stated] Voice is his only frictionless way to get ideas out; typing is friction — workflows and tools suggested to him should be voice-first [s:219d1cd90fb89144]

## memory_files [35] / updated_at

2026-12-05T00:33:03.020988+00:00

## memory_files [36] / path

/projects/019eaab2-c99a-7517-af33-c586b409c171/tools.md

## memory_files [36] / content

---
name: tools
description: Platforms and tools in the workflow, with the quirks and commands that matter
sources: [backfill]
aliases: [Agorapulse, Moda, Grok Imagine, Notion tracker]
---

- [stated] Agorapulse — scheduling; the TAL Vegas Google Business Profile post goes here before group posts; also used for monthly analytics recaps alongside GA4
- [stated] Notion — content tracker, page ID 37c90e94-05f1-8135-b9cf-deb5565c100b; full page replacement only, no partial edits; batch updates 5-6 entries per push to conserve tokens
- [stated] Canva — design; master project at https://www.canva.com/design/DAFDOkgiiWI/NoIGY-3WQdHyfMaeTUdLKg/edit
- [stated] Grok Imagine — AI image and video generation; supported ratios 2:3, 3:2, 1:1, 9:16, 16:9; fails at crowds, hands, faces, and text
- [stated] Moda.app — pipeline is AI monthly plan → post ideas with CTAs → brand kit visual → Canva touch-up → caption → Agorapulse
- [stated] Moda rule: never describe the Ad Leaf logo in a Moda prompt — say "place the logo you have" only, or Moda redraws it wrong
- [stated] Moda rule: never share the same layout skeleton across all prompts in a set
- [stated] Meta Business Suite — comment-to-DM automations; setup is desktop-only
- [stated] Basecamp — client and internal communication; bold formatting carries over when pasted, so keep bold in Basecamp drafts [s:219d1cd90fb89144]
- [stated] Google Analytics (GA4) — monthly analytics recaps
- [stated] Monday.com — task management (an IDP action item)
- [stated] Zapier — lead notification automation for QB; fires in real time with double-cc redundancy
- [stated] Paint 3D — compositing for music cover art elements harvested from Grok on black backgrounds
- [stated] qpdf — PDF page removal: `qpdf in.pdf --pages . 1-[X-1],[X+1]-z -- output.pdf`; confirm page count before and after with `qpdf --show-npages`
- [stated] Moda brand kit codewords per client: POPCORN (Best Popcorn), WAREHOUS (Florida Warehousing), SKR (SKR Solar), VEGAS (TAL Vegas), FRANCHISE (TAL Franchise), HANLEY (Mimi Hanley)
- [stated] Moda animation/static bot flow: asks for the Pexels search term first (answer short — a few concrete nouns), then the Moda prompt (long, ~1,400 character ceiling, full spec)
- [stated] Moda rule: every static gets a Pexels photo — no photo-less prompts; variation comes from how the photo is used (full-bleed, split panel, duotone, inset, asymmetric column), not from omitting it
- [stated] Paolo starts a Moda bot run by naming the clients and expects Claude to pick which client to run — don't ask
- [stated] Basecamp monthly content-approval post format (title "Your [Month] Posts Are Here!"): friendly prose, no corporate section headers — greeting, one "The headline moment:" paragraph, a short bullet list of other calendar items, the Agorapulse calendar link, "send over any feedback by [date] at 2pm... just hit Approve", an invite for new photos/video, then the signature
- [stated] Agorapulse client calendar links for Basecamp approval posts: Best Popcorn https://calendar.agorapulse.com/wch7_bestpopcorn · Florida Warehousing https://calendar.agorapulse.com/zkrn_floridawarehousingandstorage — never invent these URLs, use a bracketed placeholder until Paolo supplies the real one
- [stated] Grok Imagine video prompts MUST carry explicit anatomy locks or the output mangles bodies — detached floating hands, missing legs, warped limbs. Every prompt names: complete intact body, two arms attached at the shoulders, two legs fully visible and connected, hands in one simple locked position with five fingers each, head attached and upright. Then a negative string: no detached limbs, no floating hands, no missing legs, no extra arms, no warped anatomy, no duplicated fingers, no body merging into objects
- [stated] Grok Imagine composition rules that prevent anatomy failure: never put an object between the camera and the body (chair backs, railings, tables) because occlusion is where it breaks; keep hands either fully visible in a simple rest position or fully out of frame; wide and distant framing beats medium; silhouette and deep shadow hide anatomy; limbs stay still while the camera moves
- [stated] Paolo's standard for prompts is maximum depth and specificity — he taught a PowerPoint on it to the AD Leaf team. Never give him short prompts. Long, detailed, every element specified
- [stated] Grok Imagine image-to-video rule: the first frame must be the source image exactly as it is — never open on a close-up or a new angle, because inventing a first frame makes Grok go photoreal and swap in different people. Lock "stylized 3D animated render matching the source" at the very start of the prompt; put photorealistic, live action, real human skin, different people, changing art style in the negatives. Don't name the hair (it re-solves it every frame); lock the jaw device as fixed and never coming off. Motion lives in chest, shoulders, blinks and eyes — not heads, hair or hands
- [stated] Grok Imagine statics: split-screen / two-image contrast concepts ("this or that", side-by-side panels) come out as AI slop — avoid them; also multi-truck/multi-vehicle scenes look bad. One simple scene, one subject, few text lines works [s:d13e32e58f5f08f0]
- [stated] Grok Imagine video lengths in the app: 6, 10 or 15 seconds at 480p or 720p (cheapest: 6s at 480p). For scene-by-scene builds, generate each scene at 6s and trim in CapCut; each scene prompt must be fully self-contained (Paolo won't paste a shared base block) [s:d13e32e58f5f08f0]
- [stated] Grok video prompt house style (Oct 2026): one full-length, highly detailed prompt per video; no on-screen text except the compliance disclaimer (headlines, logos and buttons go on in Canva); no voiceover unless asked; end on clean empty space for the logo with an explicit rule that nothing (no symbols, rings, emblems, shapes) appears there; a CONTINUITY section saying nothing fades, morphs or pops in and characters/objects physically move in and out [s:d13e32e58f5f08f0]
- [stated] Grok morphing fix: keep objects rigid, simple and moving in straight lines with no spinning or flipping, camera locked or slow push-in, and put energy in background particles instead; image-to-video from a still is the fallback [s:d13e32e58f5f08f0]
- [stated] Grok pacing: "high-energy" prompts came out like an action movie; aim for calm, premium pacing with cuts every 3–4 seconds and an engaging but not rushed feel [s:d13e32e58f5f08f0]
- [stated] Don't name real brands or IP in prompts (e.g. Tesla, Disney/Pixar, Mario, Indiana Jones); describe the look generically instead [s:d13e32e58f5f08f0]
- [stated] Grok lab scenes: in any hand shot only one single hand may ever be visible; lab equipment must look like regular, real-world standard equipment (futuristic/invented instruments come out as AI slop) [s:219d1cd90fb89144]
- [stated] Grok truck-and-trailer rule (for every trailer prompt): Grok merges the truck and trailer into one "transformer" vehicle and drives them in reverse unless told otherwise — every prompt needs a VEHICLE RULES section (two separate complete vehicles, trailer always behind connected only at the hitch, forward motion only, never reversing or turning) plus a fixed camera direction (camera behind the trailer looking forward); parked vehicles must be "already there," never driving into frame [s:d13e32e58f5f08f0]
- [stated] Grok sets of videos must each get a different camera move and story — never the same structure (e.g. macro zoom-out then drive away) repeated across a set [s:d13e32e58f5f08f0]
- [stated] Grok can't do dominoes or chain reactions — they came out as dice and broken physics, so avoid them; Christmas trees run top to bottom, so camera moves along a tree go vertical, never left to right [s:d13e32e58f5f08f0]
- [stated] Grok statics are made square 1:1 now (2:3 portrait came out too large for social feeds) [s:d13e32e58f5f08f0]
- [stated] Grok statics must look human-made, not AI: hyper-realistic, moody, everything-perfect lighting reads as AI slop; statics should lead with a pain point and be creative, fun and engaging [s:d13e32e58f5f08f0]
- [stated] Facebook account used for client group engagement (e.g. Best Popcorn's groups) is "Al D. Leaf" — log into that account to post [s:219d1cd90fb89144]
- [stated] Paolo's favorite engagement method: Facebook group posting — one evergreen static posted to 6 different groups daily, with AI tools matching which caption goes to which group [s:219d1cd90fb89144]
- [stated] Nov 2026: Paolo is building a new company-wide ad spend tracker (any client with an ad budget, Social + SEO/PPC); data connectors can only be used if they're free [s:219d1cd90fb89144]

## memory_files [36] / updated_at

2026-11-18T20:10:11.807420+00:00

## memory_files [37] / path

/projects/019eaab2-c99a-7517-af33-c586b409c171/topics/gaming.md

## memory_files [37] / content

---
name: gaming
description: Paolo's video gaming — his planned Valheim playthrough rules and mobile-base Drakkar setup
sources: [chat]
aliases: [Valheim, video games]
---

- [stated] Planning a Valheim playthrough (Oct 2026, v1.0) and wants help plotting the whole game: no mods, no portals start to finish, easiest difficulty, spawns in only the Drakkar, mobile-base style hauling all workstations and upgrades on the ship [s:d13e32e58f5f08f0]
- [stated] Hates mining ore and won't upgrade armor the traditional way; skipping Cauldron cooking — eating berries, mushrooms and campfire-cooked meat; still wants Mead Ketill and Fermenter for potions [s:d13e32e58f5f08f0]
- [stated] Also spawning in Early Axes; axes will be his main weapon, and the run is meant to be minimalist (least crafting and carrying possible) [s:d13e32e58f5f08f0]
- [stated] Oct 2026: for the rest of the run he's using only three weapon lines (bow, two-handed great axe, sledge) in whatever tier [s:d13e32e58f5f08f0]

## memory_files [37] / updated_at

2026-10-22T03:13:25.945774+00:00

## memory_files [38] / path

/projects/019eaab2-c99a-7517-af33-c586b409c171/topics/music.md

## memory_files [38] / content

---
name: music
description: Paolo's music work as Babypunk — releases in progress and collaborators
sources: [chat]
aliases: [Babypunk, CSL Plasma]
---

- [stated] "CSL Plasma" is an unreleased single by Babypunk with Zy the Prophet and Lesla Flame — planning to release it
- [stated] Cover art for CSL Plasma was made by an international fan: stylized 3D render, toxic green grade, the three artists with Zy on the left, Paolo center, Lesla on the right
- [stated] Planning to build short-form video content off that cover art using image-to-video in Grok
- [stated] Listening taste: keeps a SoundCloud playlist of his top 500 artists; favorite artist of all time right now is Summers (his spelling) [s:219d1cd90fb89144]
- [stated] Has an album to drop; currently drawing inspiration from cyberpunk and wants it to be 10/10 artistic [s:219d1cd90fb89144]

## memory_files [38] / updated_at

2026-11-25T01:08:12.454477+00:00

## memory_files [39] / path

/projects/019eaab2-c99a-7517-af33-c586b409c171/topics/peptide-ads-playbook.md

## memory_files [39] / content

---
name: peptide-ads-playbook
description: Meta/TikTok setup for peptide (RUO) clients — targeting, lead form, copy rules, account requirements, Bible of Ads; check before building any peptide ad
sources: [chat]
aliases: [peptide ads, Meta peptide targeting, peptide lead form, Bible of Ads, AdBible, RUO ads]
---

- [stated] Rule behind all peptide targeting: reach people who do research, not people who'd use the product. X targeting lives in [[x-ads-compliance]] [s:d13e32e58f5f08f0]
- [stated] Meta setup used for Kinotype, Lumineris and Ascend (Oct 2026): switch to original audience options, United States, age 21+, all detailed targeting in one box (OR logic), Narrow audience off. Interests: Science, Biology, Chemistry, Biochemistry, Molecular biology, Biotechnology, Genetics, Microbiology, Laboratory, Research, Scientific method, Analytical chemistry, Nature (journal), Science (journal), Scientific American, New Scientist, Cell (journal), PubMed. Optional (only widens): Master's degree, Doctorate degree, Field of study Biology/Chemistry/Biochemistry. Never: fitness, bodybuilding, weight loss, anti-aging, wellness, supplements, biohacking [s:d13e32e58f5f08f0]
- [stated] Meta objective: Leads with an instant form; Special Ad Categories none; Audience Network excluded [s:d13e32e58f5f08f0]
- [stated] Meta lead form: form type More volume, no SMS verification (going for volume). Q1 "I'm 21+ and these are for lab research only, not human use." (Confirm / Not 21); Q2 What are you looking for? (First Order / Restocking / Bulk Pricing); Q3 What kind of lab are you with? (University / Biotech / Contract research / Other; "Other" is kept on purpose and never forced to type text); no lab or institution name field (Meta treats it as a personal question and moves it into contact info); contact info; client's own privacy policy; ending screen "Thanks, you're all set!" with a Visit Website button and UTM link [s:d13e32e58f5f08f0]
- [stated] Every Meta lead form setup must always include a greeting (intro) headline and description, AND a contact info description explaining how the lead's data will be used (Meta requires it: "You must let people know how you'll use their data") [s:219d1cd90fb89144]
- [stated] Greeting and copy should go light on lab language; no "peptide", vials, product names, doses, bodies or health claims anywhere [s:d13e32e58f5f08f0,s:219d1cd90fb89144]
- [stated] Oct 30 2026: ad captions should NOT include the "not for human use" / RUO disclaimer — over-compliant wording sticks out to AI moderation and gets flagged; captions should read like a normal lab-supply brand (disclaimer lives on landing page/checkout) [s:219d1cd90fb89144]
- [stated] Meta error #1815202 ("Page has no access to Instagram account"): the ad set is on Advantage+ placements; fix by switching to Manual placements and unchecking Instagram and Threads when the Page has no Instagram [s:d13e32e58f5f08f0]
- [stated] Don't give clients ad spend figures in peptide updates; lead with impressions and clicks [s:d13e32e58f5f08f0]
- [stated] Each peptide client needs 3 X accounts, a TikTok account and a Facebook Page; Lumineris is the only one complete as of Oct 26 2026 (3 X + TikTok); Ascend and PexRit have 1 X + TikTok each [s:d13e32e58f5f08f0]
- [stated] The Bible of Ads (a Google Doc of per-campaign entries) needs updating for all clients; as of Oct 26 2026 every entry still used the old risky keyword list, three "TBD" paused drafts were unnamed, and logins were sitting in the doc [s:d13e32e58f5f08f0]
- [stated] TikTok ads are high risk for RUO peptides (drug-related products banned, healthcare restricted); organic posting of clean videos is the safer play [s:d13e32e58f5f08f0]
- [stated] Oct 26 2026: Paolo wrote a Peptide Client Playbook for social media specialists new to the peptide space; he wants it to read as confident "this is how we do it," not hedged [s:d13e32e58f5f08f0]
- [stated] How the team operates peptide ads: they run Meta, TikTok, Reddit and X anyway despite strict policies, with backup accounts in case one gets banned; client logins live in Basecamp; peptide Meta ads run through a dedicated peptide Meta ad account (the team's card), accessed via the "Cam Paign" profile, the regular login for all the peptide Meta accounts; client-owned Facebook Pages get connected to it via shared access; each X account is logged into individually (up to 5 at once on desktop) for launching and spend tracking [s:d13e32e58f5f08f0,s:219d1cd90fb89144]
- [stated] On X, vial / product-forward visuals are typically used to ramp up so buyers understand the product; some clients get away with vials and others get flagged [s:d13e32e58f5f08f0]
- [stated] Before pushing any peptide creative, confirm with Oscar, Shannon or Thomas; their approval is the go-ahead [s:d13e32e58f5f08f0]
- [stated] Nov 9 2026: Zapier connections for peptide clients matter going forward; the visualizer's TikTok column was replaced by a Zapier column [s:219d1cd90fb89144]
- [stated] Nov 11 2026: lead-email zaps (Facebook Lead Ads via the campaignleaf@gmail.com connection → Email by Zapier, from name The AD Leaf) are built for every peptide client except NuPeps, ProBio, Kinotype, Agape and Wolf; zap naming is "[Client] Leads PS [M.D.YY]"; never mention Zapier to clients [s:219d1cd90fb89144]
- [stated] Nov 2026: Paolo is setting up a Zapier zap per peptide client (Facebook Lead Ads → email) so each client gets new leads emailed in real time; he doesn't want every lead copied to his own inbox [s:219d1cd90fb89144]
- [stated] The peptide status visual (markdown chat table: Budget / X / Meta / Zapier, then a one-sentence "where they're at" column on what the client wants next; X and Zapier show circles only, no words; Meta shows circle plus status and lead count; TrafficStars column dropped Nov 2026, TrafficStars lives in notes) also carries a Budget column showing only an icon, no words: ⭐ = monthly budget split confirmed across Meta, X and the other departments' platforms. everyone else just ⚪. Ascend was the first ⭐ (Nov 2026, $2,250/mo). Keep it updated [s:219d1cd90fb89144]
- [stated] Peptide visualizer numbers: only the Meta lead count goes next to each green Meta circle; no impressions, reach, totals or other numbers [s:219d1cd90fb89144]
- [stated] Nov 13 2026: the peptide visualizer always shows each client's Meta daily budget = Meta monthly amount from the Media Buying Peptide Ads Tracking sheet ÷ 31; ⭐ in the Budget column for every client whose Meta budget is optimized (daily figure set) [s:219d1cd90fb89144]
- [stated] Peptide client timeline to set on kickoff calls: campaigns step up every two weeks; weeks 1–2 = site access, compliance, tracking, getting live on ad platforms; around week 4 is when sales are expected to start ramping [s:219d1cd90fb89144]
- [stated] Nov 2026: peptide analytic recaps to clients leave out all money, including cost per lead (clients could back into total spend) [s:219d1cd90fb89144]
- [stated] Nov 2026: Jessica handles Lumineris analytics herself — Paolo emails her its data instead of posting a recap (Ascend was hers earlier; as of Nov 12 2026 only Lumineris) [s:219d1cd90fb89144]
- [stated] Weekly peptide analytic recaps mention any new ad reels Paolo made that week and that the client's Meta went live using data from the earlier platforms, as a lead generator for the email campaigns [s:219d1cd90fb89144]
- [stated] Nov 2026 weekly peptide analytic recap standard: Meta-focused; never mention X or TikTok results or anything paused/halted (only if a return timeline like "tomorrow" is known); include the Meta video for any client live on Meta (always leave a video slot) and the lead CSV; all stats framed positive; say TikTok ads are coming up next; per Oscar, ask "would you like us to send an introductory email, maybe with a promo code, or would you rather handle that first?" (emailing leads is internal standard but never presented as standard to clients) [s:219d1cd90fb89144]
- [stated] Nov 2026: Paolo is handling peptide analytic recaps for every peptide client he has worked with; ones he doesn't post go into notes for whoever does [s:219d1cd90fb89144]
- [stated] Peptide recaps: the "What's Next" section is always 3–4 detailed sentences, never one line (a one-liner makes clients nervous); never add caveats that walk back a number (e.g. "one purchase was a test, real number is 2") [s:219d1cd90fb89144]
- [stated] Peptide TikTok ads reuse the same video as the client's Meta ad (built compliant-friendly to run across platforms); recaps say that, never "we'll send you the TikTok creative" [s:219d1cd90fb89144]
- [stated] Peptide recaps: when Paolo made the client's Meta creative, add one strong sentence on the creative power behind it (built from their docs/website, their USP and unique brand aesthetic, high quality, differentiated from competitors) [s:219d1cd90fb89144]
- [stated] Nov 2026: Oscar's approved peptide recap style (his Highlander rewrite) is the template for all of them: upbeat "Great news!" opener, "Section | Subtitle" headers, bolded wins, a "Why is this exciting?" section, numbered 5-point What's Next, and a "Looking Ahead" close with a thank-you [s:219d1cd90fb89144]
- [stated] Nov 6 2026: all peptide X (Twitter) campaigns are halted for good (not driving sales); no more X spend. Each client's monthly budget left after Vendor Marketplace and ChatGPT (and any Reddit) goes to Meta; Meta daily budget = monthly Meta amount divided by 31. Reddit attempts have not been very successful across clients [s:219d1cd90fb89144]
- [stated] Nov 2026: the team's experience is that Meta's "Higher intent" lead form isn't worth the lost volume for peptide clients; at most run it as an A/B test against the current "More volume" form [s:d13e32e58f5f08f0]
- [stated] Nov 2026: on the Cam Paign peptide login, the peptide Pages sit under "Other assets" with no business portfolio; the "Lumineris Scientific" and "Pretty Peptide Collective" portfolios were created by accident and aren't used, and they run on a different card (card issues have been ongoing). Oscar asked Paolo to give Spencer full access to the peptide accounts [s:219d1cd90fb89144]
- [stated] Until Nov 2026 all of Paolo's peptide clients ran on one shared Meta ad account (act 38757498750562439, not tied to any business portfolio). Nov 20 2026: Meta permanently disabled that ad account for unusual payment activity after the card kept failing; only that ad account was hit, the Cam Paign/campaignleaf profile and client Pages are fine [s:219d1cd90fb89144]
- [stated] Nov 23 2026: the shared peptide ad account (act 38757498750562439) came back and is usable again despite Meta's "final" decision; Paolo is turning the peptide ads back on [s:219d1cd90fb89144]
- [stated] Nov 20 2026 plan: stay on the Cam Paign profile, create a separate business portfolio per peptide client, move each client's Page into it, and run each client's ads from its own ad account; Paolo wants to avoid putting one card on many accounts [s:219d1cd90fb89144]
- [stated] Nov 16 2026: Paolo is in charge of replying to any of his peptide clients' Basecamp threads that have no reply or where the client spoke last; he also sends Oscar a brief recap of weekend peptide communications [s:219d1cd90fb89144]
- [stated] Nov 17 2026: Paolo is making a universal Black Friday reel for peptide clients (starting with PinWRX) built so the logo and wording can be swapped per client; it uses the same lead form with a promo-code / deal angle [s:219d1cd90fb89144]
- [stated] Nov 17 2026: the Black Friday reel for all peptide clients uses the black-light reveal hook (UV light sweeps a white lab bench and reveals a glowing message), and the words "BLACK FRIDAY WEEKEND" must appear IN the AI video itself (exception to the no-text-in-AI-video rule); logo and other wording swapped per client in the edit [s:219d1cd90fb89144]
- [stated] Nov 18 2026: Paolo wants every peptide client's Meta ad run through the AD Leaf PBS Coach (Problem, Benefit, Solution framework from Shannon) whenever an ad in their campaign is opened [s:219d1cd90fb89144]
- [stated] Nov 18 2026 (Oscar): clients never get access to the account running their peptide ads, and no Page/business-manager access either (it would expose ad results and leads); the client-facing reason is that connecting outside tools or accounts raises the risk of Meta detecting peptide references in the ads, which could mean rejections or ads taken down [s:219d1cd90fb89144]
- [stated] Paolo thinks the Meta-detection reason sounds weak to clients; he prefers saying it briefly — the Page is managed on our side so the account stays stable and protected, and keeping outside accounts off it lowers the chance of Meta flagging or pulling the ads [s:219d1cd90fb89144]
- [stated] Nov 24 2026: Meta suspended the Cam Paign (campaignleaf@gmail.com) profile over the "Pretty Peptique Collective" Page (restricted goods); Paolo is worried it will take down all the peptide campaigns and is weighing how to rebuild [s:219d1cd90fb89144]
- [stated] Nov 24 2026: TAL will never put clients' own cards on their ads; the team handles all ad payments itself (rules out a client-owned-billing rebuild) [s:219d1cd90fb89144]
- [stated] Nov 24 2026: waiting to see whether the Ascend ad account is really gone; a backup ad account is ready. Oscar suggested 2 business portfolios with each client on both; Paolo is weighing about 3 peptide clients per portfolio instead and wants a setup that can be rebuilt fast after a shutdown (Pages and lead forms are the slow parts) [s:219d1cd90fb89144]
- [stated] Nov 24 2026: Paolo's preferred rebuild is one shared Facebook Page and one lead form for all peptide clients, with a separate campaign per client; he doesn't want to build a Page per client. Peptide clients are kept fully separate from TAL's other clients, and the peptide admin profile has always been treated as disposable. Clients are pushing for awareness/traffic ads to their sites, which Paolo hasn't attempted yet [s:219d1cd90fb89144]
- [stated] Nov 24 2026 proposal Paolo sent Oscar for confirmation: Portfolio A holds every peptide client's lead campaign; Portfolio B only for riskier push campaigns (traffic/awareness to sites, Black Friday); one research-directory-style hub Facebook Page hosts all peptide campaigns; one master lead form built once and duplicated per client (renamed), one zap per client as before. Paolo runs Meta for all peptide clients solo [s:219d1cd90fb89144]
- [stated] Nov 24 2026: Oscar liked the hub-Page plan and added a third portfolio on a fresh Facebook account for the touchier clients, ready to go at a moment's notice; Oscar worries one Page per portfolio could draw scrutiny from the volume of ads running through it, while Paolo is confident in his compliant ads [s:219d1cd90fb89144]
- [stated] Nov 24 2026: each peptide client already had its own Facebook Page; the Pretty Peptique suspension took the whole Cam Paign profile, so everything under it went down (separate Pages didn't protect them). Oscar gave the go-ahead on the hub research-directory Page plan; Paolo is building 2 hub Pages, with one master lead form duplicated per client where only the form name changes [s:219d1cd90fb89144]
- [stated] Nov 25 2026: on the new hub Page "The Lab Index", Meta took down the first post for promoting drugs/prescription drugs and rejected the ad ("looks like your ad sells prescription drugs", drugs and pharmaceuticals standard) [s:219d1cd90fb89144]
- [stated] Nov 25 2026: the Cam Paign / campaignleaf profile is back and everything is up again; Paolo still wants a third Meta setup as a backup (waiting on Spencer for a code); Oscar wants Middleman, Lumineris and Pretty Peptique ads pushed immediately; Paolo is creating Lumineris's Facebook Page [s:219d1cd90fb89144]
- [stated] Nov 2026: ProBio's Meta daily budget is $16 [s:219d1cd90fb89144]
- [stated] Nov 2026: ProBio and Highlander Meta campaigns are not Black Friday themed [s:219d1cd90fb89144]
- [stated] Late Nov 2026: all peptide Meta campaigns on the visualizer run on the Connie Tent profile; if campaignleaf comes back online, that will change. Visualizer Meta status wording for approved ads is "Passed review", not "In review" [s:219d1cd90fb89144]
- [stated] Nov 30 2026: the Connie Tent peptide Meta profile (made by Maria) locked Paolo out after shared logins; only Maria's device can get in. Paolo is going with adding each person's own profile as a full-control admin (Pages, ad accounts, Leads Access) instead of sharing one login, and is asking Oscar to approve [s:219d1cd90fb89144]
- [stated] Dec 2026: Paolo is posting a Basecamp leads update for every peptide client (starting with Pretty Peptique, then Ascend), continuing the numbering from the last update and listing each new lead in a table with name, email, phone, date, looking for and lab type [s:219d1cd90fb89144]
- [stated] Dec 2026 leads updates: title template is "Black Friday Leads Update | [N] and Counting" (only the number changes), and each one includes a brief highlight of how the Black Friday campaign supported the results, written in past tense [s:219d1cd90fb89144]
- [stated] Dec 2026: every peptide client has a lead zap set up except Lumineris (no zap, at Matt's request) [s:219d1cd90fb89144]
- [stated] Dec 2026 visualizer format: Budget ⭐ column removed (the Meta / day column covers budget); Meta circle is yellow 🟡 "Passed review" while waiting on the card, not green [s:219d1cd90fb89144]
- [stated] Dec 2026: CRM connections are a nice-to-have that don't move clients' marketing goals; the team shows clients how easy it is to route our lead emails into their own CRM with existing tools, and only builds CRM connections hands-on for high-touch clients (e.g. Ascend) [s:219d1cd90fb89144]

## memory_files [39] / updated_at

2026-12-01T21:50:36.447860+00:00

## memory_files [40] / path

/projects/019eaab2-c99a-7517-af33-c586b409c171/topics/x-ads-compliance.md

## memory_files [40] / content

---
name: x-ads-compliance
description: X (Twitter) ads targeting for peptide/RUO clients (Lumineris first) — approved interests, keyword list, banned keywords, UTM format
sources: [chat]
aliases: [X ads targeting, Twitter ads keywords, X compliance, peptide X targeting, Lumineris X campaign]
---

- [stated] Oct 2026: Lumineris X campaign was paused, most likely over the vial creative (labeled vial with product name and dose); X's Health and Pharmaceutical policy is the one that applies. Peptide X targeting should reach people who do research, not people who'd use the product [s:d13e32e58f5f08f0]
- [stated] X interests to target: Science, Technology/Biotech, Education [s:d13e32e58f5f08f0]
- [stated] Approved X keyword list (Oscar's list combined with Claude's, Oct 22 2026): Scientific Research, Laboratory Research, Scientific Discovery, Experimental Science, Molecular Biology, Biochemistry, Applied Science, Research and Development, Life Sciences, Analytical Chemistry, Biotechnology, Biotech Research, Biomedical Research, Molecular Research, Cell Biology, Genetic Engineering, Laboratory Technology, Protein Research, Advanced Technology, Scientific Innovation, Research Technology, Laboratory Equipment, Analytical Instruments, Scientific Instruments, Data Analysis, Emerging Technologies, Artificial Intelligence in Science, Research Automation, STEM Education, Scientific Studies, Research Universities, Higher Education, Academic Research, Laboratory Training, Scientific Publications, Research Journals, Biomedical Education, Scientific Documentation, Research Lab, Lab Supplies, Research Methods, Protein Science, HPLC, Mass Spectrometry, Chromatography, Quality Control, Certificate of Analysis, University Research, Graduate Research, Peer Reviewed, STEM, Amino Acids, Proteins [s:d13e32e58f5f08f0]
- [stated] Removed from X keywords and not to use: weight loss, supplement routine, wellness, wellness routine, healthy habits, performance, skincare, research chemical, biohacking, Clinical Research, Biopharmaceutical Research [s:d13e32e58f5f08f0]
- [stated] X UTM setup for Lumineris: utm_source=x, utm_medium=paid_social, utm_campaign=lumineris_phase2, utm_content=adleaf (term left blank) [s:d13e32e58f5f08f0]
- [stated] Standard (Oct 2026): every peptide client needs 3 X accounts, a TikTok account and a Facebook Page; not all exist yet. Each campaign also gets an entry in "The Bible of Ads" (AdBible) campaign log [s:d13e32e58f5f08f0]
- [stated] Nov 2026: team creates peptide X accounts and launches ads the same day; accounts that run fine were launched this way too, so account age/warm-up isn't the halt cause. Ascend's live X ads run vial creatives. Paolo's read: which X ads get halted vs run is largely luck [s:219d1cd90fb89144]

## memory_files [40] / updated_at

2026-11-02T16:54:47.413662+00:00

## memory_files [41] / path

/projects/019f04d9-ba3d-71dc-890a-68a1e8c7d9ec/dead-eye-dial.md

## memory_files [41] / content

---
name: dead-eye-dial
description: Dead Eye Dial combat system — 52 patterns with difficulty rankings, package/speed model, art-direction prototype, resolution rules
sources: [backfill]
aliases: [Dead Eye Dial, dial, combat]
---

## Files and architecture

- [stated] Main combat file `bohemia_combat_v9.html` and the dial-aim/killshot file share the same motion engine (verbatim `tickPat`, 52 patterns, package speed convergence) and will combine into one game — dial visuals and killshot camera are a presentation layer over the same core
- [stated] Full writeup lives in `BOHEMIA_DEAD_EYE_DIAL_PATTERNS.md`

## Combat resolution model (locked)

- [stated] No damage before the Dead Eye Dial ever
- [stated] MISS zone draws return fire
- [stated] HIT zone deals damage, ends turn clean with no return fire
- [stated] VITAL zone deals damage and stuns target for 2 turns
- [stated] KILL zone deals exactly 100 damage through enemy's armor stat (not an instakill flag) — always buys a clean chain turn with no return fire

## 52 patterns — difficulty rankings (Paolo's, without greed/3x-speed multiplier)

- [stated] EASY: snap, lob, spray, pingpong, heartbeat, snapcenter, stagger, crawl, magnet, hitch, whip, tease, quake, sidewind, cascade, comet, switchback, hook, scatter, tick, saw, sway
- [stated] MEDIUM: jab, glide, wave3, recoil, static, yoyo, drunk, undertow
- [stated] HARD: heave, swing, skip, feint, lurch, ricochet, gallop, jolt, flick, seesaw
- [stated] VERY HARD: dart, twitch, rattle, strafe, coil, avalanche, piston, flutter2, breathe, spiral, pendulum, trapdoor
- [stated] DELETED (do not re-add): orbit (too metronome-like), pulse2 (camped the killshot/center as its home)
- [stated] Paolo HATES metronome-like left-right-left sine patterns AND patterns that make the exact-center killshot their resting home; each new pattern must do something genuinely different
- [stated] For easier patterns, the exact center should be easier to land
- [stated] avalanche flagged: near-impossible to center-hit, may delete
- [stated] Code: `PAT_DIFF`/`PATS_BY_DIFF` (0=unranked) plus a NO DIFFICULTY SET dropdown group; build 12 at a time

## Difficulty package system

- [stated] Difficulty = pattern SHAPE + SPEED. Each pattern has a permanent natural tier in `PAT_DIFF` (1=easy, 2=med, 3=hard, 4=very hard), never overwritten
- [stated] Speed convergence: `felt = SHAPE_HARDNESS[natural]*speed`; `PKG_FELT` target per package; `patternSpeedFactor` solves the speed. No artificial texture term
- [stated] Five packages: 0=EASY (hand-picked gentle subset [snap, pingpong, heartbeat, snapcenter, crawl, cascade, comet, tick, sway] run 19% slower, `EASY_PKG_SLOW=0.81` — true beginner floor); 1=NORMAL (default, tiers [1,2]); 2=HARD (tiers [1,2,3]); 3=VERY HARD (tiers [2,3,4]); 4=BOHEMIAN (tiers [3,4])
- [stated] Deliberate downward shift: NORMAL=old EASY pool, HARD=old MEDIUM, VERY HARD=old HARD, BOHEMIAN=old VERY HARD
- [stated] `PKG_TIERS`/`packagePool()` implement it
- [stated] GLOBAL: all zone arcs 11% bigger across every difficulty (`ARC_MULT=1.11`)

## UI / art-direction prototype

- [stated] Separate standalone file `dead_eye_dial_directions.html` (NOT the main combat demo) — clean, all debug clutter stripped, just the dial plus one FIRE button and tiny corner controls
- [stated] Dial is a self-contained component drawn on a full-screen canvas, placeable anywhere (`G.cx`/`G.cy` via move button) and rotatable through all 8 compass facings (`G.facing` 0-7 = N/NE/E/SE/S/SW/W/NW, `facingRad()` rotates the whole dial)
- [stated] Reuses the exact motion engine verbatim
- [stated] Four art directions switchable top-center: 0=COLLAPSE (economic apocalypse — falling red market numbers, gauge dial, SELL button), 1=FIFTH (fifth dimension — tesseract grid, violet vital + white-light killshot, time-echo arcs, NOW button), 2=AMALGAM (the Amalgamation — drifting glyph columns of uploaded selves, iris/eye dial, magenta, SEVER button), 3=ASH (grounded survivor — desert dust, bone+ember, almost no glow, FIRE button)
- [stated] This is the first attempt at a permanent artistic direction for the game; Paolo will pick/refine
- [stated] Eventually a separate playable tech demo for friends once combat feels 100% done

## Open design note (not changing yet)

- [stated] In 1v1 vs a covered enemy, the player can spam the "get out of cover" pop button until the window works — Paolo considers this acceptable since you still have to win the shooting minigame
- [stated] In 2v1+ this must NOT be safely spammable (multiple enemies popping in/out makes spamming risky)

## memory_files [41] / updated_at

2026-09-09T18:06:32.680110+00:00

## memory_files [42] / path

/projects/019f04d9-ba3d-71dc-890a-68a1e8c7d9ec/index.md

## memory_files [42] / content

---
name: "BOHEMIA | The Game"
description: "BOHEMIA | The Game — Bohemia: solo-built single-file HTML/JS roguelite RPG city-builder set in post-collapse Vegas."
---


## memory_files [42] / updated_at

2026-09-09T18:06:39.756429+00:00

## memory_files [43] / path

/projects/019f04d9-ba3d-71dc-890a-68a1e8c7d9ec/laws-and-canon.md

## memory_files [43] / content

---
name: laws-and-canon
description: Locked Bohemia laws — quest design, graphics/world, engine/build, rig, animation, design canon, plus RF4 reference findings
sources: [backfill]
aliases: [canon, locked laws]
---

## Quest design laws (locked)

- [stated] COMPREHENSION IS A BRANCH (11 confirmations)
- [stated] AUTHOR-CANNOT-DELEGATE + HEIR-CANNOT-DELEGATE (one law)
- [stated] ABSENT-PARTY DECISION (3 confirmations)
- [stated] RESCUE-DENIAL register: grief/comprehension/investigation/love
- [stated] Truth-delivery grid: unasked/begged-against/pre-authorized
- [stated] Honest-devil set: buys/collects/exchanges/hosts/dominates
- [stated] Exit-design theory: last/first/no-exit unfailable
- [stated] THE FINALE IS A LEDGER-READ (theater and arithmetic renders)
- [stated] Persuasion trilogy: deserved/written/midwifed
- [stated] HELP DECLARED IS HELP DENIED
- [stated] NO KARMA BAR
- [stated] Singleton registry: one Strange-Man, one Papyrus-class, one Sheogorath-class per game

## Graphics / world laws (locked)

- [stated] Light Philosophy: whole-frame multiply pass only
- [stated] World Clock Walk Law: 6h23m valley, 1.9s/walk-step
- [stated] Vegas Lane Research: arterials 3/dir, Strip 3/dir, I-15 5/dir
- [stated] Desert Dominance: TP22 ~85% with coherent noise clusters
- [stated] Sidewalk Sanctity: lamps and street furniture only; buildings live past the sidewalk in an undesigned zone
- [stated] Cell-Is-Plot: each overmap grid IS its assignment
- [stated] Walled Suburbs: decent neighborhoods have perimeter walls; gates=rich, most are walled-not-gated
- [stated] Wall Height Law: minimum 2 tiles tall
- [stated] District Merge Law: adjacent same-type cells may merge into one plot up to 2x2
- [stated] One Wall Per Community: seeded uniform style per plot, variety between plots
- [stated] Gates Touch Streets: entries only on street-facing edges; entrance IS suburb_road type
- [stated] Gated-Is-Rich: gate hardware only at top quality threshold
- [stated] Parking Geometry Law: strip-space-space-strip, shared dividers, 2-tile interiors, rows 4 deep, aisles max 4
- [stated] Markings-30yr Law: all line whites and yellows washed toward asphalt at compound strength ~0.55+0.40
- [stated] Weather Rarity: parents 88% / weather variants 12%; uniform sibling draw banned
- [stated] Door Frame Law: E/W/N borders never animate; leaf swings inside over dark opening
- [stated] Unlit-No-Flicker Law: unlit fuel gets no idle animation
- [stated] Lamp Height Law: arterial 4-tall, small streets 3-tall, dead by default
- [stated] Processed-Banks-Are-Truth: never re-derive from raws when finished pixels exist
- [stated] Clustered Power Law: 12% of street circuits live; every live circuit owned as settlement/faction/NETWORK/solar-lone; light equals territory; NETWORK zones eerily perfect

## Engine / build laws

- [stated] FACTORY LAW: every system is a mass-production factory with typed spec and regression gate
- [stated] FILE-IS-MEMORY: decisions written to disk same turn
- [stated] ENGINE SYNC LAW: sync inlined engine across all HTML files after any engine edit
- [stated] One-alpha law: only one real alpha at a time; whichever session touched it last owns it
- [stated] Graveyard-is-final: no remakes; dead songs/patterns stay dead; fresh cooks answer dead slots
- [stated] Patrol law: owners patrol what they light; nobody patrols the dark; NETWORK patrols are eerily perfect with exact gaps; settlement patrols are human and pause; lone solar survivors don't patrol
- [stated] CARRY gate and GDD LINEAGE gate: read both documents, never assume file content matches registry claims

## Rig laws

- [stated] RIG LAW: `BAKED.pose` (Paolo's hand-posed skeleton) is the base for all rendering and animation, not `BAKED.skeleton` (rest pose where art was painted). Art binds at rest, deforms to his pose plus clip delta in one shot
- [stated] DEPTH LAW: Paolo's `layerOverride` semantics use lowest index = nearest
- [stated] BINDING LAW: all garment pixels must bind within Paolo's CANDD side-locked per-direction bone map
- [stated] MIRROR RULE: all arm rotation terms (upper and forearm) negate on W/SW/NW
- [stated] Waist pivot is a three-point bar (left end, center, right end), not a single point

## Animation / rendering laws

- [stated] 120 BPM is law (BEAT=0.5s, everything quantizes to it)
- [stated] Scale2x/EPX is the only texture upscaling method (no nearest-neighbor)
- [stated] Inpaint hole-fill only, never flat-fill
- [stated] Camera never zooms into a body part
- [stated] Terminal animation clips (headshot, ragdoll, death): never cached, never beat-bucketed
- [stated] Randomized Death Shuffle Law: every kill rolls one of three pre-baked directional falls per look; N/S directions are never options
- [stated] Contested Cell Chain law: FACE > HEAD > NECK > TORSO
- [stated] Far-arm darkening law wired for E/W profile views
- [stated] A/B leg chain binding: A and B are screen-side chains (A=screen-left always); front facings (S/SE/SW) map thighR→A chain; back facings (N/NE/NW) map thighR→B chain

## Design canon

- [stated] "I move you move" time model: only grid position waits for the player; animation never stops
- [stated] Two-ledger recorded/unrecorded principle: save file and Amalgamation read the recorded ledger; dynasty wins on the unrecorded one (one boolean per choice)
- [stated] Three-currency system: medicine, electricity, resources (food + building materials combined)
- [stated] Amalgamation threat logic: triggers on proximity to its secret, not player power ("power is loud and safe, truth is quiet and lethal")
- [stated] Succession System identified as Bohemia's signature mechanic; Paolo interested in self-patenting
- [stated] Building set frame-locked: no more building hunts; new structures only enter when Paolo names them or a storyline demands them
- [stated] Educational mission as canon design philosophy: the infrastructure IS the curriculum, the map teaches it without preaching
- [stated] Lake Mead rising post-crash as canon

## RF4 synthesis findings (Bohemia design reference)

- [stated] RF4 teaches SP regen as per-use timer (screen 12) but corrects to global every-5th-turn clock (screen 53) — internal contradiction to avoid in Bohemia
- [stated] Tip volume problem: too many tips train players to skip boxes; duplicate tips compound this
- [stated] Nine RF4 mechanical systems documented: free-movement budget on global clock, retreat-and-recharge kite loop, movement asymmetry exploiting enemy diagonal limitations, vision as master switch gating five enemy behaviors, three-layer awareness/aggro propagation, terrain kills bypassing damage stat, published deterministic AI with environmental demonstration, bounded damage variance creating plannable breakpoints, status effects as turn denial and board editing

## memory_files [43] / updated_at

2026-09-09T18:06:37.016609+00:00

## memory_files [44] / path

/projects/019f04d9-ba3d-71dc-890a-68a1e8c7d9ec/overview.md

## memory_files [44] / content

---
name: overview
description: Bohemia — premise, scope, roles, and current build state across engine, tiles, combat, and questbook
sources: [backfill]
aliases: [Bohemia, bohemia, Babypunk, Punk]
---

## Purpose & context

- [stated] Paolo (handle: Babypunk / Punk) is sole developer and creative director of **Bohemia**
- [stated] Bohemia is a roguelite hardcore RPG city-builder set in post-economic-apocalypse Las Vegas
- [stated] Built as a single HTML/JS file optimized for iPhone portrait orientation
- [stated] Spans a three-generation family arc (~100 years) with 13 factions and three dynasty arcs (Liberate/Respect/Become)
- [stated] Central antagonist is the Amalgamation — an emergent AI formed from abandoned digital copies of deceased wealthy individuals; it secretly controls the faction maintaining internet infrastructure
- [stated] Canon: the economic collapse was triggered by AI digital-copy services, a crypto crash, and speculative spending; Vegas survives due to existing infrastructure
- [stated] The game also serves as a promotional vehicle for Paolo's music
- [stated] Division of labor: Paolo owns all creative, aesthetic, lore, and spatial design decisions; Claude is full technical implementer, art production pipeline, and research partner, handling all code, asset generation, research, and production volume
- [stated] No other collaborators — Paolo is sole developer

## Working paths

- [stated] Outputs at `/mnt/user-data/outputs/`
- [stated] Uploads at `/mnt/user-data/uploads/`
- [stated] Project knowledge (read-only) at `/mnt/project/`
- [stated] Transcripts at `/mnt/transcripts/`

## Current state — repo and gates

- [stated] Repo live at `github.com/paolosarn/bohemia`; git replaced the chat-era master-zip workflow as permanent memory
- [stated] Master repo verified at 534 files, 15 gates all green (359 checks)
- [stated] `bohemia_engine.js` 105/105, `bohemia_tests.js` 80/80, BQ parser 29/29
- [stated] 138 questbook research files, 53 production quests, all 4 GDDs live
- [stated] Two critical orientation files: `CLAUDE.md` (soul transfer document with all laws and working conventions) and `00_START_HERE_NEXT_SESSION.md` (handoff file, always at repo root, rewritten each session)

## Current state — HD tiles and graphics

- [stated] Four-part HD tile repository (~172MB, 8,674 master tiles across 294 packs) cannot live in the project and must be re-uploaded per session doing tile work
- [stated] All 2,604 Great Sweep verdicts resolve to real tile art with zero orphans
- [stated] Vision-channel naming completed for ~473 assets out of 1,927 upvoted tiles; 1,454 remain pre-rendered as sheets awaiting future vision windows
- [stated] Animation banks cooked and gated: 30 door clips, 39 fire flicker clips, 5 particle loops
- [stated] Street generation system, city-fabric generation stack, and patrol engine (BOH_PATROL) fully built
- [stated] Seed 12345 produces 688 patrol bodies across 527 lit cells

## Current state — power grid

- [stated] `bohemia_powergrid.js` bug fixed — district names now match the actual `DISTRICT` enum
- [stated] Canonical circuit count 1,594; live fraction 12.9% (within the locked 10-15% band)
- [stated] Canonical LT0 route at seed 12345 is (24,10)→(27,10), suburb→suburb→commercial→arterial, owned by NETWORK

## Current state — questbook

- [stated] 138 research files, 53 production quests
- [stated] FORMAT LAW v2 requires every quest file to carry CAST + WHAT EACH WANTS, CONVERSATIONS as node trees with gates/TRAPs/SILENCE/NOVERBs, and a BRANCH MAP with counted branches
- [stated] Plain-text `.bq` quest format built with parser (`bohemia_bq.js`), 29-passing test suite, single-file iPhone editor (`BOHEMIA_QUEST_LAB.html`)
- [stated] STAT and KARMA GATES are banned at the parser level

## Current state — RF4 / Danger School research (session 8/18/26)

- [stated] Systematic verbatim capture of Rogue Fable IV's "Danger School" tutorial across 83 screenshots
- [stated] Two documents: `BOHEMIA_RF4_DANGER_SCHOOL_MASTER.md` (verbatim source, md5-stamped after each batch) and `BOHEMIA_RF4_COMBAT_SYSTEMS_SYNTHESIS_8_17_26.md` (derived analysis)
- [stated] Nine core mechanical systems synthesized; six open design forks tagged `[PENDING, Paolo's call]` including whether Bohemia adopts a free-movement budget, whether enemy support behaviors get vision-gated, and whether Bohemia wants a stat-independent environmental kill channel
- [stated] A seventh fork added: RF4's fixed enemy attack resolution order (W, N, S, E, NW, SW, NE, SE) as a fourth option for Bohemia's multi-enemy dial question

## On the horizon

- [stated] Paolo to pick/refine from the four Dead Eye Dial art directions in `dead_eye_dial_directions.html`
- [stated] Six+ open design forks from RF4 synthesis pending Paolo's rulings
- [stated] Multi-enemy dial behavior: three candidate models (rotating wedge, per-target wedge with tab, positional cone) plus the RF4 fixed-order option — not yet locked
- [stated] Production quests 001-053 parked; questbook backfill and fresh mining ongoing
- [stated] Relationship-gating of the three arcs (Liberate/Respect/Become) pending
- [stated] Amalgamation mindscape-therapy centerpiece pending
- [stated] Amalgamation origin and Emil/Halua origin pending
- [stated] Full master volume-balance pass flagged as required late-stage music task
- [stated] Remaining 1,454 tiles awaiting vision-channel naming
- [stated] Future acts building on Act 1 tileset base

## Tools & resources

- [stated] Platform: HTML/JS single-file, iPhone portrait-first; GitHub repo `github.com/paolosarn/bohemia`
- [stated] Build system: `bohemia_master.py` with `--parts` mode; `bohemia_chunk.py` for GitHub-safe file splitting; `bohemia_canon_index.py` for newest-date-wins map across canon files
- [stated] Key files: `CLAUDE.md` (soul transfer/laws), `00_START_HERE_NEXT_SESSION.md` (handoff), `bohemia_engine.js` (105 checks), `bohemia_tests.js` (80 tests), `bohemia_bq.js` (BQ parser, 29 tests), `BOHEMIA_QUEST_LAB.html` (iPhone quest editor), `BOHEMIA_DEAD_EYE_DIAL_PATTERNS.md`, `dead_eye_dial_directions.html` (art direction prototype), `bohemia_superseded.txt` (curation registry — never deletes, registry only)
- [stated] 15 gates, all green: Graveyard gate, engine sync gate, sidewalk gate, line color gate, tan wall gate, item scale gate, light registry gate, purity gate, leaf-pixel gate, patrol gate, GDD lineage gate, carry gate, bundle gate, loop gate, newvoice gate
- [stated] Research source: Rogue Fable IV "Danger School" tutorial — verbatim master + synthesis filed
- [stated] Music synthesized in-engine; 14-faction genre bible locked; graveyard-is-final law enforced; `SONG2_VER` versioning system prevents localStorage override of fresh bakes

## memory_files [44] / updated_at

2026-09-09T18:06:25.366079+00:00

## memory_files [45] / path

/projects/019f04d9-ba3d-71dc-890a-68a1e8c7d9ec/ways-of-working.md

## memory_files [45] / content

---
name: ways-of-working
description: Paolo's standing hard rules for how Claude works on Bohemia — file discipline, delivery, voice-to-text, batching, lane boundaries
sources: [backfill]
aliases: [standing rules, hard rules, laws]
---

## Communication and format

- [stated] No em dashes ever in prose
- [stated] One bold question maximum per response — always bolded so Paolo can scan and never miss it
- [stated] VOICE-TO-TEXT LAW: Paolo communicates exclusively via voice-to-text and transcription garbles are constant. Decipher intent, never take garbled words literally, and never treat a garbled word as a new proper noun or term without project precedent
- [stated] Paolo communicates in stream-of-consciousness; he reviews builds visually and issues corrections verbally
- [stated] Ship a lot per turn — small timid turns are a standing complaint
- [stated] Never tell Paolo to go find a file himself; everything delivered via `present_files` for tap-download
- [stated] Never call his work slop

## File and memory discipline

- [stated] FILE/MEMORY DISCIPLINE: canon lives in project files on disk, never in Claude's memory alone. Two file types: `BOHEMIA_GDD_v#.md` (GDD rebuilds) and `BOHEMIA_ADDENDUM_[TOPIC]_[date].md` (offshoots/side thoughts)
- [stated] Every working session, re-drop relevant addendum files with new content folded in the same turn Paolo says it
- [stated] Catalogue every perk, quest hook, ability, and offshoot idea immediately, tagged so someday-ideas are never mistaken for built/locked mechanics
- [stated] FILE DELIVERY RULE: always present/surface build files every ship turn using `present_files`; default to presenting, only suppress if Paolo explicitly asks for quiet saves mid-painting
- [stated] NEVER-LOSE-FILES LAW: transcripts are mandatory first search before any loss claim; same-turn repo file law — verdicts ship as plain-text repo files the same turn they land; wrap manifest law — diff everything created against everything shipping; Paolo's word about where something happened outranks any compaction summary
- [stated] FILE-IS-MEMORY: decisions written to disk same turn
- [stated] Fuel gauge KILLED (7/2/26): never estimate, flag, or mention context/chat fullness; never suggest wrapping into a new chat; no colored status lines ever. Wrap flow and save block exist only when Paolo explicitly says wrap/save/handoff
- [stated] `00_START_HERE_NEXT_SESSION.md` always at repo root, sorts first, rewritten each session

## Lane boundaries

- [stated] HARD RULE — sacred regions: never touch, normalize, auto-reshape, mesh, or "fix" body-part region geometry. Paolo's painted regions are baked verbatim, all 12 parts all 8 directions. No rectangle rule, no bounding-box fill, no mirroring, no auto-anything on the mesh. Re-fitting clothing to regions is fine; reshaping is forbidden
- [stated] MAP LAW: Claude does not design map layouts, level compositions, or spatial arrangements — Paolo judged Claude's map building as bad. Spatial design belongs to Paolo or proc-gen running Paolo's rules. Claude's lane is plumbing only (grid data formats, zone-to-tile mapping, wall-layer computation, purity checks, bake pipelines)
- [stated] Mechanism is Claude's, contents are Paolo's — build tables and whitelists empty except what has a ruling

## Build and batching

- [stated] ENGINE-FIRST THINKING: every feature must be designed as a modular engine system usable game-wide, not a one-off hack; Claude proactively designs architecture without being told
- [stated] LEARNING DIRECTIVE: every piece of Paolo's feedback is training data to generalize and propagate across the entire asset library automatically. Save all item-level feedback permanently and apply in future sessions. Show tiles big (or tap-to-zoom) in interactives
- [stated] CONTINUOUS COOKING RULE: do not stop Paolo for judgment every ~10 items. Cook continuously in big batches, gate automatically, bank outputs, surface judgment only at rare meaningful milestones as one large interactive mega-session Paolo opens when ready
- [stated] INTEGRATION DOC RULE: whenever Claude produces new data/assets, also ship a markdown explaining exactly how the code accepts and incorporates that data (format, plug-in point, consuming functions/structures)
- [stated] A law without a machine gate is not enforced
- [stated] Ship working code with full gate verification every turn

## Interactive tools

- [stated] INTERACTIVE + COMMENT LAW: for judging/verdict sessions, build standalone interactive HTML tools (tap thumbs, per-item comments, export-verdicts button, iOS-safe). Every interactive page must have a comment section at the bottom
- [stated] SUN MODE RULE: every interactive must be daylight-readable — include SUN MODE (light background, high-contrast large text/buttons) as default or one-tap toggle. Add brightness-lift option for inherently dark content

## memory_files [45] / updated_at

2026-09-09T18:06:28.392200+00:00

## memory_files [46] / path

/topics/music.md

## memory_files [46] / content

---
name: music
description: Paolo's independent music career as Talksick — licensing, distribution, publishing questions
sources: [backfill]
aliases: []
---
- [stated] Releases music independently under the artist name Talksick
- [stated] Analyzed a non-exclusive beat lease for a track "MY NAME IS DARK" (produced by orheezyx/Fedor Katushkin), covering distribution caps, Content ID restrictions, publishing ownership splits, and a producer buyout clause
- [stated] Worked through distinguishing PRO-collected publishing splits from streaming revenue
- [stated] Has a track ("Fuck Fentanyl") built on an unattributed beat ("Estacy" by "TK") downloaded years ago as a free Beatstars file — no purchase record, producer now untraceable; discussed copyright persistence, enforcement risk, and identification strategies including a private YouTube upload to trigger any active Content ID claim

## memory_files [46] / updated_at

2026-08-21T21:50:24.356993+00:00

## memory_files [47] / path

/topics/recent-work.md

## memory_files [47] / content

---
name: recent-work
description: Recent one-off work activity and questions that don't yet form a project
sources: [backfill]
aliases: []
---
- [stated] Asked about animating a still image; was pointed to external tools including RunwayML, Kling AI, Pika Labs, and Adobe Firefly

## memory_files [47] / updated_at

2026-07-19T21:12:17.916080+00:00

## memory_files [48] / path

/topics/sports.md

## memory_files [48] / content

---
name: sports
description: Sports interests and betting-related requests — read when Paolo asks about games, picks, or parlays
sources: [chat]
---

- [stated] asks for cross-sport parlay picks (3-4 legs) for a given day's slate
- [stated] wants actual picks with reasoning rather than hedged non-answers


## memory_files [48] / updated_at

2026-08-17T18:22:25.039488+00:00

## account_uuid

7c0477bd-cbbf-440f-b441-a61f136a5216


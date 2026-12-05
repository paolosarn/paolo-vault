---
title: Meta Ad Launch, End to End (the whole enchilada)
bubble: work
tags: [meta-ads, playbook, launch, peptide, ads-manager]
sources: [archive/projects/babypunk-the-lore-machine/claude-meta-ad-launch-guide.md, claude-ad-bible.md, claude-cinematic-commercial-rubric-v1.md, archive/claude-memory.md (peptide-ads-playbook)]
updated: 2026-12-05
---
# Meta Ad Launch, End to End

> Research, creative, copy, Ads Manager setup, launch, monitoring. Follow every step in order, every time.

This is the full build Paolo runs for every Meta campaign, peptide or not. Peptide-specific overrides are marked **[PEP]**.

## Step 0: Research (before anything gets made)
- Read the client's website, docs, brand kit and Basecamp. Every proof point must come from the client's own materials. Never invent a claim.
- Read the client note in [[clients/_index]] for voice, colors, banned words and history.
- Build or reuse the persona: name, age, job, pain, what they buy. One concept = **persona + angle + offer** (see [[marketing-brain]]).
- Check the off-limits list (words, images, competitors, styles the client hates).
- **[PEP]** Decide the track: RUO or consumer. See [[peptide-marketing]]. Phase 1 = no "peptide", no vials.

## Step 1: Gather client info (Part 1 of the guide)
Checklist before you touch Ads Manager:
- [ ] Client name, industry, offer
- [ ] Landing URL (the real one, the right location, never the homepage when a service page exists)
- [ ] Privacy policy URL (required for every lead form, decision Oct 27 2026)
- [ ] Brand kit: hex codes, fonts, logo (bold version reads better small)
- [ ] Off-limits list and compliance notes
- [ ] 2+ approved creatives (3 is better)
- [ ] Monthly budget and the goal (leads, sales, traffic)
- [ ] Who approves (Oscar, Shannon or Thomas internally; client contact externally)

Access checklist:
- [ ] Facebook Page admin
- [ ] Instagram login, or confirm there is none (drives the placement fix below)
- [ ] Business Manager / ad account with **its own payment method** (no card = no delivery; Lumineris sat dead Oct 26 for this)
- [ ] Pixel + Conversions API firing
- [ ] Special ad category decided (housing, employment, credit, politics; peptides = None)

## Step 2: Creative
- Use the [[meta-ads/cinematic-commercial-rubric]]: 15 seconds, 0-2 hook, 2-5 problem, 5-9 benefit, 9-13 solution, 13-15 CTA.
- Grok Imagine rules in [[meta-ads/grok-prompt-rules]]. One continuous shot, sound effects only, no text in the AI video (text goes on in the edit). Exception: the Black Friday reel had "BLACK FRIDAY WEEKEND" in the video itself.
- Score every concept: ship at 40+/50, rethink under 35.
- Creative rules (Part 3): minimal text on the image (the compliance AI dislikes heavy text), no text on curved labels (round vials render badly), no flagged words, the brand colors exact.
- **[PEP]** no "peptide", no vials in Phase 1, no bodies, no dosing, no needles, no water. Lead with purity: third-party testing, COAs, QC.
- Run the ad through the PBS Coach (Problem, Benefit, Solution, from Shannon) every time an ad is opened.
- Get approval from Oscar, Shannon or Thomas before pushing.

## Step 3: Copy (Part 2 of the guide)
| Field | Rule |
|---|---|
| Primary text | Persona callout first. 1-2 sentences, hook then proof. 8th grade. No em dashes. Max 1 emoji. |
| Headline | The feeling, short. e.g. "Precision Research Supply" |
| Description | The facts, short. e.g. "Boutique sourcing. Documentation included." |
| CTA button | Learn More is the safe default |
| Form intro | Greeting headline + description (always required) |
| Questions | 3-4 |
| Contact message | How the lead's data is used (Meta requires it) |
| Privacy link | Client's own page |
| Thank-you | Headline, description, button |
| UTM | Every link. Ross (Middleman) demands it. |

**[PEP]** As of Oct 30 2026, captions do NOT carry the "not for human use" disclaimer. Over-compliant wording sticks out to AI moderation. The disclaimer lives on the landing page, the form and the thank-you screen. (The Oct 27 ad bible said every ad carries it; the Oct 30 decision overrides for captions.)

## Step 4: Ads Manager setup (Part 4)
### Naming
- Campaign: `[Client] - [Type] - [Mon YY] - [Initials]`
- Ad set: `[Client] - [Audience] - [Placement]`
- Ad: `[Client] - [Concept] - [Format] - v#`

### Campaign
- Objective: Leads, instant form (or Sales/Traffic when that is the goal).
- Special ad categories: none for peptides.
- Budget: **daily = monthly Meta budget / 31.** Example: ProBio ran $16/day.

### Audience
- Switch to **original audience options**, not Advantage+. Advantage+ treats interests as suggestions.
- United States. **[PEP] Age 21+.**
- All detailed targeting in one box (OR logic). **Narrow audience OFF.**
- Interests describe the buyer, not the user. Peptide saved audience is called **"Research"**: Science, Biology, Chemistry, Biochemistry, Molecular biology, Biotechnology, Genetics, Microbiology, Laboratory, Research, Analytical chemistry, Nature. (Removed Oct 27: Scientific American, Scientific method, New Scientist, Cell, PubMed.)
- Never: fitness, bodybuilding, weight loss, anti-aging, wellness, supplements, biohacking.
- Optional widen: Master's, Doctorate, Field of study Biology/Chemistry/Biochemistry.

### Placements
- Audience Network OFF.
- **Error 1815202** ("Page has no access to Instagram account") = ad set is on Advantage+ placements. Fix: Manual placements, uncheck Instagram and Threads.

### Ads
- 2+ ads per ad set, 3 is better. One concept per ad set.
- Do not use the A/B test tool.

### Lead form
- Type: **More volume**, no SMS verification. (Higher intent costs too much volume for peptides; at most A/B it.)
- Peptide standard questions:
  1. "I'm 21+ and these are for lab research only, not human use." (Confirm / Not 21)
  2. What are you looking for? (First Order / Restocking / Bulk Pricing)
  3. What kind of lab are you with? (University / Biotech / Contract research / Other, "Other" never forces text)
- No lab-name text field: Meta treats it as personal and shoves it into contact info.
- Contact info, client privacy policy, ending screen "Thanks, you're all set!" with Visit Website + UTM, or a Download file (JPG) button.
- Free text in budget fields produced junk on Kate Voss (23% junk). Use dropdowns.

### Lead routing
- Zapier: Facebook Lead Ads (campaignleaf connection) to Email by Zapier, from name The AD Leaf. Zap name: `[Client] Leads PS [M.D.YY]`.
- Never mention Zapier to clients. Lumineris has no zap at the client's request.
- Speed to lead is the whole game.

### Pre-launch checklist
- [ ] Payment method on the account and working
- [ ] Pixel firing, GA4 tracking confirmed
- [ ] Every link goes to the right page (Explorations posted the wrong location's site twice, Allure "Book Now" went to the homepage)
- [ ] UTMs on
- [ ] Privacy policy attached
- [ ] Naming convention followed
- [ ] Approvals logged in Basecamp
- [ ] Entry in the Bible of Ads campaign log ([[meta-ads/ad-bible]])

## Step 5: Launch
- Publish, then check delivery the same day: Active, not In review / Rejected / payment issue.
- Approved status wording on the peptide visualizer: "Passed review" (yellow while waiting on the card, green when live).
- If rejected: appeal citing the specific violation code (30-35% overturn). If assets are burned, start clean.

## Step 6: Monitoring (Part 5)
- Judge at the **ad set** level, not single ads.
- Never kill an ad on ROAS. Only when Meta itself stops spending on it.
- Don't inject new ads into an ad set hitting KPI. It resets learning.
- Cold frequency never above 2.
- Roughly one fresh creative per $1,000 of spend.
- Sequencing: cold, then warm retargeting, then offer.
- Daily 5-minute check: see [[meta-ads/ads-status-checklist]].

### When to act
| Signal | Action |
|---|---|
| Rejected / In review stuck | Read the code, fix the creative or copy, appeal specifically |
| Zero delivery | Payment method, bid, audience too narrow |
| Spend but no leads | Form, landing page, tracking |
| Frequency over 2 cold | New creative |
| Meta stops spending on an ad | Now it can go |

### Client updates
- Never share spend, never cost per lead (they could back into spend). Lead with impressions, clicks, leads.
- Never say ads were off or "back up and running". Say "we're taking a look at your ads."
- Internal recaps (Oscar, Shannon) can carry problems and numbers.

## Step 7: Lessons table (Part 6, real misses)
| Client | What happened | Lesson |
|---|---|---|
| Ascend (X) | 186,288 impressions, 335 clicks, 0 purchases | Check checkout tracking before blaming ads |
| ADF | 39 leads at $3.88, untracked | Tracking first |
| Allure Lounge | Book Now linked to the homepage | Link the action page |
| Vitas (TrafficStars) | $0.01 CPC bid, 0 impressions | Winning bids run $0.04-$0.15 |
| Lumineris (X) | Rejected 3x on lumineris_co (labeled vial) | Product-forward creative is luck on X |
| Lumineris (Meta) | No payment method Oct 26 | Billing is part of setup |
| Pretty Peptique Page | Got the whole Cam Paign profile suspended Nov 24 | Separate Pages don't protect you; plan for rebuilds |
| The Lab Index hub Page | First post pulled, ad rejected "sells prescription drugs" Nov 25 | Hub Pages get no free pass |

## Related
- [[meta-ads/_index]]
- [[meta-ads/ad-bible]]
- [[meta-ads/ads-status-checklist]]
- [[meta-ads/cinematic-commercial-rubric]]
- [[meta-ads/grok-prompt-rules]]
- [[meta-ads/peptide-account-structure]]
- [[peptide-marketing]]
- [[peptide-client-calls]]
- [[marketing-brain]]

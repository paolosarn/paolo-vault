---
title: Phase 2 content strategy
bubble: me
tags: [content, phase-2, social, strategy]
updated: 2026-12-05
---
# Phase 2 content strategy (set with Paolo, Dec 5 2026)
> The aura guy who makes games and music. Face, fits, vibe. Barely talks.

## Paolo's direction, in Paolo's words
- "I really am an attractive, handsome male like I wanna play into that... not overly"
- "I don't wanna be an actor... I really don't wanna be speaking in all my videos, maybe like once every two weeks like I got some crazy knowledge bomb to drop"
- "motherfucker just be speaking speaking and speaking into the camera like bro no one gives a fuck"
- "some clavicular... made video games, made music, that's my vibe for real"
- Comedy is the main weapon. Comedy can carry a philosophical/spiritual truth. Switch it up so it never gets boring.
- Wants daily content with Kyra (fiancée).
- Does NOT care about a Las Vegas theme. Don't force themes.
- Hates setup friction. Wants support and autonomy; Paolo has final creative say.

## Formats
- **Desk reaction (main weapon):** Trelltro format. ~10s. One line of text on top, Paolo's face, punchline cutaway image, Paolo's face. Silent.
- **Aura posts:** slow-mo walks, mirror fits, car/night shots, Paolo's own songs as audio (every aura post = music ad). One-line cocky or deep text.
- **Paolo + Kyra:** silent couple bits, text sets it up, faces deliver.
- **BOHEMIA DAY X devlog:** halfbraindev format (big yellow "DAY X" center, one absurd close-up, one joke per day). Claude makes these autonomously from the bohemia repo.
- **Knowledge bomb:** the only talking format, every ~2 weeks, so it lands like an event.

## Weekly rotation
Mon desk reaction · Tue aura + music · Wed desk reaction · Thu Paolo + Kyra · Fri aura + music · Sat BOHEMIA DAY X · Sun free / knowledge bomb every other week

## Reference creators studied
- @trelltro_official: desk reaction, 9-11s, same room every time, no caption, original audio, 2M+ views per hit. Paolo loves him. (Many of his biggest jokes are race jokes; Claude doesn't write those.)
- @halfbraindev: "Sumalia" satirical piracy game devlog, 57K followers off 21 posts, DAY X covers.
- Clavicular: clipping machine + aura; the lesson is volume and clips, not the stunts.

## Tools connected (Dec 5 2026)
- Full internet on the vault environment.
- Apify connector + custom "Apify Social" (instagram-scraper, tiktok-scraper) for studying creators.
- BOHEMIA repo readable; Claude can run the game locally and record clips.

## Devlog lesson (Dec 6 2026)
Paolo hated: lore jokes, skits about game mechanics, "I added X to my game" bits, cute Kyra/cat bits. All "so bad."
Paolo said "Fr" to: dark, TRUE, self-referential lines tying his real life to the game (therapist + healthy hobby; put myself in the game so I could die more times than I almost did in real life; building a digital clone of myself while the final boss is a clone of the dead, "it's not fiction it's a rehearsal"). Analog horror look, VHS static, silence then the WW3 beat. Real life > written jokes.

## Dec 17 2026: post every video to ALL platforms at once (Paolo: "lets do that now")
- Pick: METRICOOL FREE (metricool.com/pricing, checked Dec 17): 1 brand, all networks except LinkedIn and X, 20 scheduled posts/month, 30 days analytics, includes the Metricool MCP. Connect TikTok, Instagram, YouTube, Facebook, Threads to the one brand; upload the video once in the Metricool app, tick every network, post or schedule. (One-account-per-network on Free read from a comparison table, not verbatim.)
- Over 20 posts/month or need X/LinkedIn: Metricool Starter (~$20/mo) or Buffer ($5/channel/mo Essentials; Buffer Free = 3 channels, 10 queued posts each).
- Official Metricool Claude connector exists (claude.ai/directory/metricool-social-media-management): schedule posts across networks from chat, works on Free. Video upload through the connector NOT confirmed yet.
- Dec 17 2026 UPDATE (Paolo: needs FREE, 31 posts/month): Metricool Free (20/mo) is out. Use BUFFER FREE: limit is queue size, not monthly (10 queued per channel, slots refill as posts publish), so 1 a day forever works. 3 channels = TikTok, YouTube, Instagram. Facebook free via Instagram Accounts Center > Sharing across profiles > auto-share Reels to Facebook (iPhone/Android app only). Caveats: free-tier video to all 3 not 100% confirmed; Buffer may send a reminder notification to finish IG/TikTok posts in-app; IG/TikTok may need business/creator accounts. Threads not covered.
- Dec 17 2026: checked alternatives. Zoho Social Free = FB, IG, X, LinkedIn, Google Business only (no TikTok/YouTube/Threads). Short AI free 3 channels/10 per day; Pallyy free 15/mo; Later free disputed. Buffer Free + IG auto-share stays the best free pick.
- Dec 17 2026: IG > Facebook auto-share = YES (Accounts Center toggle for reels). IG > Threads auto cross-post exists for posts, but REELS to Threads only tested (2024), not confirmed live; check the Threads toggle on IG's share screen. IG > X = NO, native X sharing is gone. X needs a manual upload or a Buffer channel.
- Dec 17 2026: Buffer Claude connector is free on every plan (buffer.com/mcp). Claude can draft, schedule, edit the queue, save ideas, list channels, read insights. Everything lands in the Buffer queue for review, nothing goes live straight from Claude. Video/image attaching through the connector NOT documented. Connect: claude.ai Customize > Connectors > Browse > Buffer > Connect. Test: 'List my Buffer channels.'
- Dec 17 2026: Paolo connected Buffer on claude.ai. Connectors load at session START, so Buffer tools show up in the NEXT new session, not the one where he connected it.
- Dec 17 2026: BUFFER CONNECTED AND WORKING in Claude. Org "My organization" (6b23395d490fa626e7cc46ff), Free: 3 channels, 10 scheduled posts, timezone America/Los_Angeles. Channels: TikTok punk4prez (6b233a47b77058c040f1f99c), YouTube BABYPUNK (6b2339eab77058c040f1f5da), Instagram punk4prez business (6b2339cab77058c040f1f4d0). IG is a business account, so posts auto-publish (no reminder needed). Claude can upload video (upload_asset from a file or public URL) and schedule to all 3. YouTube posts need a title + type short + categoryId.

## Buffer post log
- Dec 17 2026, 1:15 PM PT: "rage against the machine 2" (TikTok, YouTube Short, IG reel). Scheduled by Paolo.
- Dec 18 2026, 1:15 PM PT: "rage against the machine 3" (TikTok, YouTube Short, IG reel). Scheduled by Claude via Buffer MCP. Caption: same as #2 with "3", plus COMMENT "VAMILY" FOR THE FREE 2027 SOCIAL MEDIA AUTOMATION PLAYBOOK. YouTube category set to People & Blogs (Paolo's #2 defaulted to Autos & Vehicles).
- Dec 19 2026, 1:15 PM PT: "rage against the machine 4" (TikTok, YouTube Short, IG reel). Paolo roasting Claude over half-baked BOHEMIA features ("tripping over your shoelaces"), 10.5s. Not the scripted ArthriCare roast; that one is still unused.
- Each channel has 3 of its 10 free queue slots used (Dec 17).

## "Rage Against the Machine" series (Paolo's personal, Dec 17 2026)
- Format: Paolo yelling one real AI tip, angry and funny, as a lesson. "Yell the sauce at the top of my lungs for the whole world to use AI tools better." About 22 seconds. Split screen: Paolo's face on top, the AI fail on the bottom.
- Notes on #3 (the Grok flood): it landed. Next time add a big text hook at the top for the first 2 seconds, crop the bottom half to the clip only (no tiny prompt text), and say "comment VAMILY" out loud at the end.
- #4 pitched Dec 17: roast Claude for writing the ArthriCare ad without ever opening the site (the site blocked bots). The tip: "Quote me the first line of that page." If it can't, it's guessing.

- Dec 17: Hide likes/views on IG: Buffer has no setting for it (checked the post fields), and IG has no account-wide default for your own posts. Hide it per post after it goes live (three dots > Hide like count). The Settings > Posts toggle only hides counts on other people's posts in your feed.

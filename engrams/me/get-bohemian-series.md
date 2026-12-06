# GET BOHEMIAN (series, born Dec 6 2026)
Paolo's "real shit I wanted to push out." Pixel Babypunk (BOHEMIA locked look) teaches AI tools + marketing sauce, Paolo voiceover, no face, no lip sync. Game assets + Grok Imagine animation. Every episode is a real thing Paolo does. Outro always "Get Bohemian." + BOHEMIA logo. Pushes the game passively. Feeds TAL / Vamily credibility.
Episode list: 1 digital clone (vault) / 2 game without code / 3 spy on creators' top posts / 4 one upload every platform / 5 Meta ads for 10 clients / 6 video from one image / 7 AI that remembers you / 8 content calendar in 10 min / 9 voice memos into a system / 10 phone = whole studio.
Episode 1 script delivered in chat Dec 6.

## EP1 fact check (Dec 6 2026)
- Claude export: web or desktop only (NOT the iOS/Android app). Settings > Privacy > Export data. Link expires 24h. Doesn't include uploaded files. Free/Pro/Max. Source: support.claude.com/en/articles/9450526
- ChatGPT export: Settings > Data controls > Export data > Confirm. Can take up to 7 days. Link expires 24h. Not self-service on Business/Enterprise. Source: help.openai.com/en/articles/7260999
- Grok export: UNCONFIRMED. Third-party guides point to accounts.x.ai/data; Grok chats inside X may only be in X's archive. Verify on Paolo's own account before saying it on camera.
- Trend context: Karpathy posted Apr 2026 about LLM "wiki" personal knowledge bases from plain text (per IIT blog). Delphi, Personal.ai sell clones. Paolo's angle: you own it, it's free, it's on GitHub.

## Visual system (Dec 6 2026)
- Paolo: "cinematic animated awesome forever sauce." 22s per video. Outro: "Everything I just showed you, I used to build my game. BOHEMIA. Demo's in my bio." Get Bohemian tagline is DEAD.
- Grok Imagine Video 1.5 (xAI docs): up to 15s clips, image-to-video 1080p, up to 14 reference images, pins first/last/mid frames. App features may lag the API; check in app.
- Chain trick: end frame of clip A = start frame of clip B = one continuous camera move.
- Show flyers were made by the BOHEMIA game chat (marketing role via master coordinator), not in vault.
- Game art refs: slices/wrongness/*.png (flyer_the_face_slid, host_poster_the_smile, poster_someone_else), reference/art_bank_index/sheets/Banners_and_posters.jpg.

## Researched topics bank (verified Dec 6 2026)
- Google Labs Pillowfort (Dec 3 2026): browser canvas, build 2D/3D games from text, sketch or remix; pause the game and draw on it to change it; share/remix; export ZIP. Gemini 4 family. blog.google/innovation-and-ai/models-and-research/google-labs/try-pillowfort/
- Metricool official Claude + ChatGPT connectors (Sep 10 2026), work on Metricool FREE plan (Free caps 20 scheduled posts). Claude Free = 1 custom connector at a time. help.metricool.com
- Buffer MCP on every plan incl Free, mcp.buffer.com/mcp, posts land in the Buffer queue for review. buffer.com/mcp
- Hootsuite Social OS + Wisdom agent + MCP connectors for Claude/ChatGPT (June 2026, vendor-reported).
- Grok Imagine Video 1.5: 15s clips, 1080p, first/last frame pinning, 14 reference images.

## EP2: the iPhone voice capture shortcut (Dec 6 2026)
Paolo's real pipeline: tap, talk, it lands in his GitHub repo inbox/ as YYYY-MM-DD_HH-MM-SS.md, commit message "catch". (Exact Paolo build not documented in the vault; the guide below is the verified way to build one.)
Verified build: Dictate Text > Text (wrap) > Base64 Encode (line breaks OFF, Apple forum: default wraps at 76 chars) > Dictionary {message: catch, content: <base64>} > Get Contents of URL, method PUT, https://api.github.com/repos/USER/REPO/contents/inbox/<date>.md, headers Authorization: Bearer <fine-grained token, contents write, that repo only>, Content-Type application/json. Trigger: Back Tap (Settings > Accessibility > Touch > Back Tap) or Action Button (iPhone 15 Pro+).
Sources: docs.github.com/en/rest/repos/contents ; support.apple.com/guide/shortcuts/apd58d46713f/ios ; support.apple.com/guide/shortcuts/apd897693606/ios ; dev.to/chatgptnexus/2025011023-28-50-article-3734

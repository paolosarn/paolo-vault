# Post-mortem: why the ArthriCare Grok prompts got worse (Dec 17 2026)
Paolo: "endless slop." He had one prompt he loved ("Gravity Drop" 15s, Dec 16). Then 12 rewrites (v2 to v12) never beat it, and he burned about 10+ renders. This file records why, so it never happens again.

## What actually went wrong (Claude's fault, not Grok's)
1. **I changed many things at once, every round.** Each piece of feedback (Ebony: no canal, no prototype looks; Oscar: hair; Jess: thick device + grip; Paolo: arthritis hands) became 3 to 6 edits at once. When a render broke, nobody could tell which edit broke it. No controlled variables.
2. **I made the winning prompt LONGER.** I added a giant device paragraph, a "HER HANDS" block, and repeated rules in every beat. Grok has a limited attention budget; extra text dilutes the parts that made v1 work and adds conflicting instructions. Longer = messier.
3. **I switched the generation mode mid-stream.** I pushed reference-image mode (v2, v12). It caps at 720p and behaves differently from plain text-to-video. That is a different engine, not a tweak.
4. **I asked for the thing AI is worst at: hands.** Arthritic knuckles, side clamps, palm scoops, fingers in fixed curls. Hand anatomy is the #1 failure point of video models. Every extra finger instruction gave Grok more chances to mangle hands. The struggle should be sold by ACTION and REACTION (tremble, slip, drop, sigh), not anatomy.
5. **I ignored my own saved rule: max 3 beats per clip.** The prompt had 7+ beats in 15s (ear, drop, crane, gaze, wings, pickup, macro, rim, smile). v1 probably worked partly by luck. One good render is not proof; I should have rerolled the winner 2 to 3 times before touching it.
6. **I stacked conflicting constraints:** ear close-up + hair tucked + hand above the ear + swab angled down + never near the canal + thick device + palm grip. Grok tries to satisfy all of them and produces weird compositions and fades.
7. **I rewrote blind.** I only saw ONE frame of his renders. I guessed at fixes instead of asking for the clip and diagnosing the exact failure.
8. **I never offered an edit fix.** Several notes could have been solved in the edit instead of the prompt: trim the frames where the swab nears the canal, crop the opening, cut early, put the real device cutout on the end card. Not every note needs a reroll.
9. **I presented every version with confidence** even though none was tested.

## Rules from now on (all Grok work, all clients)
1. **Freeze the winner.** Save Paolo's favorite prompt as the master. Every revision starts from it, word for word.
2. **One change per round.** Make the single most important fix, label it, and test it. Next fix only after that one renders clean.
3. **Net length never grows.** If I add a phrase, I cut one. A working prompt never gets new paragraphs or rule blocks.
4. **Never switch modes** (reference image, image-to-video, length) on a working prompt without saying plainly that it resets everything.
5. **No anatomy homework.** Describe what the person DOES and FEELS, not finger positions. Keep hands simple and few.
6. **Reroll before rewrite.** If the winner fails once, reroll it 2 to 3 times before changing words.
7. **Ask to see the render** (or a screenshot of the bad moment) before writing a fix. One question, then fix exactly that.
8. **Edit fixes first.** Before rewriting, check whether a trim, crop, cut, or overlay solves the note.
9. **3 beats max per clip.** Long stories get split into separate one-paste clips and cut together.
10. **Say what's untested.** Never present a rewrite as a sure thing.

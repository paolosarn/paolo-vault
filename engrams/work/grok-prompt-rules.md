
## Statics: Grok renders the text (Dec 14 2026, Paolo)
- Paolo will NOT finish statics in Canva. Grok static prompts must include the exact on-image text in quotes, font style, placement, and color, plus the signature. Keep text short (Grok garbles long copy). Videos still get no rendered text.
- Client photo (e.g., Mimi): upload it and say "keep her face, hair, and outfit exactly as in the uploaded photo, do not alter her features."
- Grok Imagine aspect options (Dec 14 2026): Auto, 2:3, 3:2, 4:3, 1:1, 9:16, 16:9, 21:9, 5:2. NO 4:5. Instagram statics = 2:3, keep text away from top/bottom edges (IG feed crops to 4:5).
- Paolo (Dec 14 2026): videos are ONE 15-second continuous prompt, never multi-shot.
- Paolo (Dec 14 2026): Grok videos also get the on-screen text IN the prompt (he adds nothing in edit). Client photo in video = Step 1 Grok image of client in the scene, Step 2 animate that image.
- Dec 14 2026: Grok MERGED the KW logo into 'DiscoverWhyAaron.com' when both sat on the same card. Rule: logo goes ALONE in the top-left corner of the whole image on its own pill, far from any text; say 'nothing else inside or touching its pill, never merge the logo with text'.

## ADS vs content (Paolo, Dec 15 2026)
- Peptide ads and ANY ads: text goes on in Canva. Grok ad prompts get NO text, end on a clean empty frame for Canva.
- Content posts (statics/reels for content clients) still get text rendered by Grok.
- ALWAYS give hook options before any Grok prompt, then build the picks. Never hand over a single prompt with no hook choices.
- Combo videos (Grok clip + existing second half): only about 5 to 7 sec survives the transition, so pack ALL action into seconds 0 to 7 (first 2 kick ass), then seconds 7 to 15 a slow calm hold to cut from (Paolo, Dec 15 2026).
- Paolo now writes 10-SECOND Grok video prompts for combo ads (was 6, switched Dec 15 2026). All action, first 2 kick ass, last beat matches the second half of the existing video.
- Brand mascot = upload the logo as the character reference AND describe the character in detail. Middleman's mascot: deliverables/middleman-ads/middleman-mascot-logo.jpg.
- Characters/mascots: keep them SMALL in frame, start tiny and grow, never a giant close-up (looks fake). Props stay in hand if they'd clip gear (no cowboy hat over a space helmet). Buildings = real labs/real stations, not sci-fi bunkers (Paolo, Dec 15 2026).
- 10-sec Grok can't handle many beats: it jumps around (moon, asteroids, moon again) and drops the key subject. Give ONE locked target from frame one, one zoom direction, max 3 beats, and give the most important thing (e.g. the lab) the most seconds (Paolo, Dec 15 2026).
- Never write "the telescope view shows the moon" with any moon in the sky: Grok draws TWO moons. Describe the lunar SURFACE already zoomed in, Earth in the sky, and say "only one moon, never two" (Dec 15 2026).
- If the ending must be inside a place, say "the video ENDS INSIDE" and give it 5+ seconds with named people doing named actions, or Grok stops at the window (Dec 15 2026).
- Telescope openings: name the PLANET and ground ("on EARTH, grassy backyard, trees, house lights, telescope pointed UP at the moon in the night sky") or Grok puts the telescope on the moon itself (Dec 15 2026).
- Chain technique (Paolo, Dec 15 2026): when a gen is perfect up to a point, screenshot that frame and write a short image-to-video "continue this exact shot" prompt from it. Restate the locked character details so they don't drift.
- Paolo wants the money shot to get the most seconds. Cut any filler beat (landings, hops) before cutting the payoff (Dec 15 2026).
- Microscope entries: camera takes a seated person's spot, head-on, tilts down into the two eyepieces first-person, blur then focus. Never a sideways angle (Dec 15 2026).
- Grok runs long when the path has travel (aisles, glides). Put the target right next to the entry point and keep the prompt short (Dec 15 2026).

## QUALITY BAR (Dec 15 2026)
Minimum quality for ALL content and ads = engrams/work/templates/grok-video-gold-standard.md (Middleman 2027 Ad 4). Before giving Paolo any Grok prompt, check it against that checklist: real grounded opening, one forward direction, real-world objects, centered/symmetrical key shots, clean color story, small readable character, payoff gets the most seconds, clean end frame. Give hook options first.
- Ads for any product: the PRODUCT is the hero in every frame, the hook is the product interaction itself. No props stealing focus (Paolo, Dec 16 2026).

## Dec 16 2026: WHY GROK FADES/MORPHS + the fix (big brain research)
Paolo killed the Shorties "Christmas Eve Call" (macro > through window > basement > living room): AI fades, missed transitions, not one complete scene, "Home Alone." Never again.
Research (third-party guides, not official xAI docs: meetkuro.com Grok Imagine 1.5 prompting guide, morphic.com Grok Imagine 1.5 guide, techpresso, mindstudio/cdance transition guides):
- Shot changes are decided by CONTENT, not the prompt. Changing shot DISTANCE (macro to wide) or LOCATION (outside to basement) makes Grok cut or cross-fade on its own. Banning "dissolve/fade" in text does nothing (Kuro: a brief banning them got a cross-fade at every shot change).
- Negatives are mostly ignored. Say what HAPPENS. "Framing at 10 seconds is identical to framing at 0 seconds" beats "no camera movement." Hide unwanted text by making it "too small and far to read."
- One subject, one action, one camera idea. Spend the ending on ONE event. Prompt order = timeline order. Use strong motion words ("slams", "cracks").
- Pin the shot size and location for a one-take look. Need another location? Render separate clips and hard-cut on motion in the edit, or chain last frame > image-to-video.
- Biggest lever: make the START FRAME as a Grok image first, then animate it (image-to-video). Frame one = the opening shot.
- Ask for an end state, not an amount ("ends framed on X"), when the camera moves.
- Dec 16 2026 (Paolo, furious): NEVER give a two-step (start-frame image + image-to-video). ONE text-to-video paste, always. He hates friction.
- Dec 16 2026: Grok water/rain/storm physics looked absurd ("like Shamu landed next to it"). Avoid big water and weather effects in realistic content.

## Product reference images (Dec 17 2026, verified on xAI's Jul 31 2026 announcement + reference-to-video docs)
- Grok Imagine 1.5 "image references" lock a product/face/location WITHOUT making it the first frame (unlike image-to-video). In the app on grok.com/imagine and iOS (US paid tiers first, then all tiers). One attach + one paste, not a two-step.
- API syntax is <IMAGE_0>, <IMAGE_1>; in the app just say "the device in the attached reference image." Reference-to-video renders max 720p.
- xAI tip: give each reference one role, keep the cast small, keep props static. So: product stands still when introduced, simple hand moves.
- Still describe the product part by part in words (shape, finish, bands, tip, size) and say "exactly one device, identical every frame." Ebony (TAL, Dec 17): no AI "multiple prototypes" of an unlaunched product.
- Dec 17 2026: ArthriCare v2 (reference image + long part-by-part device paragraph + extra rules) came out messy, "way worse" than v1. When a prompt works, change ONLY what feedback asks for; keep device description to 1 to 2 tight sentences. Reference mode caps at 720p, so treat it as a last resort, not the default.
- ArthriCare (Dec 17 2026, Oscar + Jess): device must be THICK/chunky ("as thick as a bicycle handlebar grip"), held in a loose open C-shaped palm grip (arthritis grip), never pinched like a pen. Ear shots: hair tucked behind the ear, ear fully uncovered, or it reads as "cleaning her hair."
- ArthriCare (Dec 17 2026, Paolo, loud): she has ARTHRITIS HANDS THE WHOLE TIME. Swollen knobby knuckles, fingers stuck in a bent curl drifting toward the pinky, can't straighten, CAN'T PINCH. Thin swab = awkward side clamp (thumb vs side of bent index). Device = scooped into the palm. Define the hands once up top as its own block, then repeat in every beat and the hard rules.
- ArthriCare opening (Dec 17 2026): show the swab clearly HELD (whole stick visible, thumb pad vs side of bent index). Hand ABOVE the ear, swab angled DOWN onto the top rim, so the tip can't drift to the ear opening.
- Dec 17 2026 (Paolo, furious): every rewrite after a winning prompt got sloppier. When a prompt works, SWAP PHRASES ONLY for the exact feedback. No new paragraphs, no new rule blocks, no beat rewrites. Show the swap list.
- Dec 17 2026: ArthriCare 15s single clip failed 7 times (too many beats + hands + device). Split long stories into 2 one-paste clips (max 3 beats each), hard cut on a sound hit. Each clip is still one paste; that is NOT a two-step.

## READ FIRST: post-mortem Dec 17 2026 (ArthriCare, 12 rewrites, all worse than the original)
See engrams/work/grok-postmortem-arthricare-dec17.md. Short version: freeze the winner, one change per round, net length never grows, no mode switches, no anatomy homework, reroll before rewrite, look at the render before fixing, edit fixes first, 3 beats max, say what's untested.

## Dec 17 2026: Shorties cinematic WIN = "Main Character" (deliverables/shorties-content/cinematic-hooks-dec17.md)
Only one of three cinematic prompts worked. Winner: NIGHT, haze, headlights snap on, silhouette reveal, ONE person walks out of the light, slow push-in, ends on a look into the lens. Losers: bright golden-hour daylight with 3 walking people + dolly (Hero Walk), bright daylight object physics (Mic Drop). Rule: cinematic Grok = dark + haze + backlight + one subject. Build new cinematic ideas on the Main Character skeleton.
- Dec 17 2026 (Dead Phone): when a phone/screen sits BETWEEN the camera and a person, Grok draws a screen on both sides ("double screens"). Always pin which side the camera sees: e.g. "the camera only ever sees the plain black back of the phone; the screen faces him and its light falls on his face." Check every prop's facing direction vs the camera before sending.
- Dec 18 2026 LESSON: when Paolo/Oscar bring a prompt they like, FREEZE it and only swap words. I rewrote Oscar's paper-stars into a static door shot and killed the best part (moving camera following the stars).
- Dec 18 2026: Before sending ANY prompt, run a logic check: why is this person here, who/what are they pointing or reacting to (it must be IN the scene), does every prop make real-world sense, what does the camera see at the end. Paolo: 'write physically possible and logical shit.'
- Dec 18 2026 checklist add: wind/gravity DIRECTION (things blow away from the source), why one object moves and others don't, slow-mo scope, 'in every frame' vs late entrances, hands holding props during handshakes.
- Dec 18 2026: Grok scrambles room geometry. Pin layouts with LEFT/RIGHT, say 'the only door', and say what is BEHIND the main person.

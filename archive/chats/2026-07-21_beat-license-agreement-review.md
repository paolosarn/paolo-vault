# Beat license agreement review

- created: 2026-07-21T16:01:19.865021Z
- updated: 2026-07-21T16:13:48.456644Z
- uuid: 44c593fd-29b7-4350-93d8-d6f562d485ed

## Summary

**Conversation Overview**

The person, who goes by the artist name Talksick (Anthony Aguirre), sought help reviewing and understanding music licensing agreements related to their independent music career. The conversation covered two distinct licensing situations. First, Claude analyzed a beat lease contract for a track called "MY NAME IS DARK" produced by orheezyx (Fedor Katushkin), identifying key terms including the non-exclusive $45 Basic License structure, contradictory term language ("ten (5) years"), a producer termination clause allowing buyout at 200% within 3 years, distribution caps (100,000 monetized audio streams, 20,000 monetized video streams, 1,000 downloads), Content ID prohibitions, and a 50% publishing/songwriting ownership split. Claude clarified an important distinction the person had about the publishing split: the producer takes 50% of songwriting/publishing ownership collected through a PRO, not 50% of streaming revenue payouts.

A significant portion of the conversation focused on explaining the Content ID restriction in practical terms — clarifying that standard distribution through platforms like DistroKid to Spotify and Apple Music is permitted, but that the Content ID enrollment feature specifically (such as DistroKid's YouTube Content ID add-on) is prohibited. Claude suggested the person confirm this in writing with the producer since the contract's broad language could be misread.

The second situation involved a separate song ("Fuck Fentanyl") built on a beat titled "Estacy" (spelled E-S-T-A-C-Y), attributed only to a producer identified by the initials "TK," downloaded years ago as a free tagged beat from Beatstars with no purchase receipt or email confirmation. The producer's Beatstars profile and original download link now return a 404 error, and the producer cannot be located. Claude walked through the legal reality that copyright persists regardless of the owner's availability, discussed the practical enforcement risk being low but not zero, and suggested several identification strategies: Beatstars and Google searches (already attempted without success), uploading the audio as a private/unlisted YouTube video to trigger any active Content ID registration and identify the claimant, and using tools like MusicBrainz Picard for acoustic fingerprinting. The person confirmed no purchase receipt exists due to the free download method and is planning to try the YouTube upload approach. The conversation ended with the person stepping away to investigate further.

### **Paolo** — 2026-07-21T16:01

Can you read this license agreement contract from the producer of the HEARTWRECKER beat, what details should I not in this agreement ? And is he asking me for 50% split on all streams of my song ?

> [file: BASIC LEASE MY NAME IS DARK BEATSTARS CONTRACT 2026.pdf]

### **Claude** — 2026-07-21T16:01

A couple of quick notes before the details: this contract is for a beat titled **MY NAME IS DARK**, not HEARTWRECKER — double-check you're looking at the right agreement for the beat you actually bought. The producer is **orheezyx** (Fedor Katushkin) and you're listed as the licensee, **Talksick** (Anthony Aguirre).

**Key details to note:**

- **It's a $45 non-exclusive Basic License.** Non-exclusive means the producer keeps selling this same beat to other people. You're not buying it outright.
- **Term is contradictory.** It says "ten (5) years" — the words and the number disagree. Get clarification on whether it's 5 or 10 years. Either way, the license *expires*, after which your rights end.
- **Producer can kill the license.** Within 3 years he can terminate at his sole discretion by paying you 200% ($90) back. If he does, you must pull the song from everywhere immediately.
- **Distribution caps:** 1,000 downloads/physical units, 100,000 monetized audio streams, 20,000 monetized video streams, 50,000 free downloads. Once you hit these, you're out of compliance and technically need to upgrade.
- **Content ID prohibited.** You cannot register the beat/song with any content ID system, distributor, or aggregator (TuneCore, CD Baby, DistroKid, etc.). This is a real limitation on how you distribute.
- **No copyright registration.** You can't register the song or beat with the US Copyright Office — only the producer can.
- **You don't own the master/sound recording.** You only own your lyrics and any original components you added.
- **Credit required:** "Produced by orheezyx" on all releases.
- **Governing law:** New York.

**On your actual question — the 50% split:**

He is **not** taking 50% of your streaming revenue. Those are two different things:

- **Streaming/sales money:** The contract says you owe him **no royalties, fees, or monies** from exploiting the song (mechanical royalties excluded). So the money from Spotify/Apple streams stays with you.
- **The 50% is publishing/songwriting ownership.** He takes 50% of the writer's share and 50% of the publisher's share of the *underlying composition*. That's ownership of the song's composition, collected through a PRO (ASCAP/BMI) and publishing — not a cut of your streaming payouts. He wrote the beat, so he claims half the songwriting credit.

So: half the *songwriting/publishing ownership*, yes. Half your *stream revenue*, no.

One more thing worth flagging: a $45 basic lease that demands 50% publishing is on the aggressive side — many lease agreements at this price give the producer a smaller publishing share or none. That's normal to negotiate, and the contract itself advises you to have an attorney review it. I'm not a lawyer, so treat this as a plain-language read rather than legal advice.

Want me to pull the caps, term, and publishing terms into a short reference sheet you can keep?

### **Paolo** — 2026-07-21T16:04

Can you explain the content ID thing? Does that mean I can’t upload my song to distrokid and streaming platforms ?

### **Claude** — 2026-07-21T16:04

Good question, because this is one of the more confusing (and honestly, one of the sketchier) parts of these lease contracts. Let me break it down.

**What Content ID actually is**

Content ID is an automated fingerprinting system (YouTube's is the most famous, but distributors and services like Audible Magic use their own) that scans uploads and matches them against a database of registered audio. If someone registers a track, the system flags every other upload containing that audio and can claim or take down the "infringing" one.

**Why the producer is restricting it**

Since this is a *non-exclusive* beat, he's selling MY NAME IS DARK to potentially dozens of artists. If you registered your song with Content ID, the system would start flagging *every other artist's* song that uses the same beat as a copyright match — including the producer's own copy and everyone else's. It'd be chaos. So the clause exists to stop any one licensee from "claiming" the shared beat.

**Now, your actual question — can you still use DistroKid?**

This is where the contract's wording is genuinely murky, and you need to be careful, because the clause lumps two different things together:

1. **Distributing to streaming platforms (Spotify, Apple, etc.) — yes, this is allowed.** The contract explicitly grants you the right to make the song available for sale and monetized streaming, up to those caps (100,000 audio streams, etc.). You can't exercise that right without a distributor, so basic distribution through a service like DistroKid is contemplated by the agreement.

2. **Enrolling in Content ID / monetization-matching programs — this is what's prohibited.** DistroKid offers an add-on feature (it's called "YouTube Content ID" in their dashboard) that registers your track's fingerprint for automated claiming. *That* specific feature is what the clause forbids. Same with similar features on other distributors.

**So in practice:**

- Uploading/distributing your song through DistroKid to Spotify, Apple Music, etc. → fine.
- Turning ON the "YouTube Content ID" toggle or any fingerprint-registration/monetization-ID feature → **do not do this.** It violates the clause and could get your license revoked.

The safe move is to distribute normally but leave every Content ID / fingerprinting / "monetize on YouTube" option **unchecked** during upload.

One caveat: the contract's language is broad enough ("any content identification system, service provider, music distributor, record label or digital aggregator") that a nervous reading could be interpreted as banning distributors entirely — which would contradict the rights it grants you elsewhere. It doesn't actually mean that, but if you want zero ambiguity, message the producer and confirm in writing (email counts as a valid amendment under this contract) that standard distribution without Content ID is fine. That protects you.

Want me to draft a short message to the producer asking him to confirm that?

### **Paolo** — 2026-07-21T16:05

What if

### **Claude** — 2026-07-21T16:05

Looks like that got cut off — what were you about to ask?

### **Paolo** — 2026-07-21T16:06

What if the beat for fuck fentanyl is from a producer who has gone completely AWOL, like MIA, haven't seen him? And when I click the link from the original beat, I get a four zero four page doesn't exist thing that pops up. So what happens? Am I able to use this beat on my album? It's a beat from, say, five plus years ago a known producer. I had originally downloaded off Beatstars, and I believe the producer was active at the time and returning to the link from the original download. There is a nonexistent profile. There is no... basically, there's no... this producer is nowhere to be found. Am I still able to use this Beat?

### **Claude** — 2026-07-21T16:07

Yeah this is a genuinely tricky situation, and honestly pretty common in the independent music world. Here's the reality:

The short answer is that the copyright still exists even if the producer has vanished. Copyright doesn't disappear just because someone goes offline. So technically, using the beat without a valid license is still infringement, regardless of whether you can find the owner.

Now, the more practical reality is this: if the producer is truly gone, their Beatstars profile is dead, and there's no way to contact them, your actual *risk* of getting a takedown or lawsuit is very low. A ghost can't sue you. But "low risk" is not the same as "no risk," because the producer could resurface, or their estate or a label could own the rights.

The bigger practical problem is actually Content ID. If that producer ever registered the beat's fingerprint anywhere before going AWOL, that registration is still active in the system. So even with no human chasing you, an automated Content ID claim could still flag your song and pull your monetization or trigger a takedown on YouTube or through your distributor.

A few things I'd suggest: First, try to find any original download receipt or email from Beatstars, because that at least documents good faith. Second, do a quick search for the producer's name across social media, SoundCloud, and YouTube to confirm they're truly gone. Third, consider whether this song is important enough to risk it, and if so, talk to an entertainment attorney about a so-called "orphan works" situation.

Want me to help you search for the producer online right now?

### **Paolo** — 2026-07-21T16:10

See, no. That's the problem is I can't even remember the producer's name. And when... so what I did to find the actual link to where I downloaded the beat is I opened the properties in my Apple Mac. I opened the properties of that file. I went to information, and I found that I had downloaded that beat from Beatstars. I attempted to copy that link and search. I even typed in the file name to different places like YouTube, um, but I can't seem to find the name of the producer and even using the name of the original beat, which is ecstasy, but it's spelled e s t a c y. And the producer shows the letters capital t k. So I searched around for the name of that the title of that file, and I searched the name of TK, and I used the link to go back to Beatstars, and I got a four zero four nonexistent page that popped up. So I've been searching for this producer, but, sadly, I can't even remember who it is.

### **Claude** — 2026-07-21T16:10

Okay so you actually have more to work with than you think. Let me suggest a few angles.

First, try searching Beatstars directly for the beat title "Estacy" spelled E S T A C Y, and also try searching for producer "TK" on Beatstars. Even if the original link is dead, the producer's profile might still exist under a different URL.

Second, try Googling something like "TK producer Beatstars Estacy beat" and see what comes up. Sometimes old beat listings get cached by Google even after the page goes down.

Third, and this is actually really powerful — try uploading a snippet of the audio file to a song recognition service. Not Shazam necessarily, but a site called Audius or even just dropping it into YouTube as a private unlisted video and seeing if Content ID actually recognizes and flags it. If it gets flagged, that tells you who registered it and gives you a name to track down.

Fourth, check your email inbox and search for "Beatstars" or "Estacy" because if you downloaded it legitimately, there's likely an old receipt or confirmation email sitting in there with the producer's name on it.

The email search is honestly your best bet for a quick answer. Do any of those options sound doable right now?

### **Paolo** — 2026-07-21T16:12

So I did do the first option, and I did do the second option, and nothing was found. But I do like your third and fourth idea. I have not attempted that yet. I did look through my email, and I did type s to c, and I did look through beat stars. But, unfortunately, when I downloaded the beat from beat stars, it was a free download. So there was no email confirming my download, if that makes sense. It more so was just, like, It was the down arrow button on the page. You just clicked it, and then it just directly downloaded the file. So there is no receipt because at the time, it was a free download with the producer tag on the beat. Whereas if you purchase the beat, it would have the beat without the producer tags, if that makes sense.

### **Claude** — 2026-07-21T16:13

Yeah that makes total sense, free downloads on Beatstars back then were just a direct download button with no paper trail. So the email route is probably a dead end.

The YouTube private upload idea is actually your most promising move right now. Just upload the audio as a private or unlisted video and wait a day or two. If Content ID flags it, YouTube will tell you exactly who claimed it and under what name, which gives you a direct lead to track the producer down.

The other thing worth trying is a service called Shazam or even Google's hum search, but more powerfully, a site called Tunebat or a tool called Musicbrainz. You can upload or identify audio fingerprints there and sometimes pull metadata that way.

But honestly, given everything you've described, here's the real talk: you downloaded a free tagged beat years ago from a producer who has since vanished with no traceable profile. The risk of enforcement is extremely low. The bigger question is whether you want this song on a commercial album, because that's where exposure increases. If it's a mixtape or free release, the risk is even lower.

If you do want to put it on a commercial album, the YouTube Content ID test first is the smartest move, because it tells you whether anyone is even actively monitoring that beat. Does that sound like a plan?

### **Paolo** — 2026-07-21T16:13

increase brains.

### **Claude** — 2026-07-21T16:13

Ha, yeah,

> [tool: web_search] {"_tool_call_id": "toolu_01EQGbHpjShS3Y6LPcmS7E6j", "query": "MusicBrainz beat identification tool upload audio"}

> [tool result] [{"type": "knowledge", "title": "MusicBrainz Identifier - MusicBrainz", "url": "https://musicbrainz.org/doc/MusicBrainz_Identifier", "metadata": {"type": "webpage_metadata", "site_domain": "musicbrainz.org", "favicon_url": null, "site_name": null}, "is_missing": false, "text": "Multiple MBIDs may be written to a file by a MusicBrainz enabled tagger application. They are commonly used to identify: ... For more information, see the tag documentation and the tag mappings of the MusicBrainz Picard tagger. Music player applications can take advantage of a file that has been tagged with MBIDs to do things such as: query the MusicBrainz Database for further information about the file or related entities · reliably search for related files based on a unique string, instead of by potentially ambigu

### **Claude** — 2026-07-21T16:13

Ha, yeah MusicBrainz Picard — sorry about that! So it's a free app you can download called
MusicBrainz Picard
. You drag your beat file into it and it uses acoustic fingerprinting to try and identify the track from a massive database. It's worth a shot, but...

### **Paolo** — 2026-07-21T16:13

I did not mean to say that I don't know where increased brains came from. Disregard that message. Um, for now, give me some time, and I'm gonna look into it a little more, and I'll get back to you.

### **Claude** — 2026-07-21T16:13

Ha, no worries at all! Take your time, and when you're ready just come back and we'll pick up where we left off. Good luck tracking that producer down!

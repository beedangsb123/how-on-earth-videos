# How On Earth — Channel Playbook

## BIDHAN 2027-01-02 (live): ROUTES IN REAL 3-D + FIND GEMS YOURSELF. READ FIRST
He sent the Nepal Yasto page (roads over 3-D land) and said: learn from it, the next video is that kind, look up trending formats (3-D, Blender), and find gems like these on your own.
1. **New series ROUTES, max 2 a week, 3 videos first, then decide on numbers.** One real road between two places Americans know, with a twist no one expects. Frame 1: both names or both numbers, map already moving. Real land in 3-D (pipeline/example_route3d_047.py; flat places: pipeline/routemap.py).
2. **Two towns with the same old line is not enough.** Each one needs its own story and its own HOW: YouTube does not pay for template videos with the names swapped.
3. **library/GEMS.md is the gem hunt:** every Monday and Thursday run, 20 minutes, rules inside. Log in LOG.md: "Gem hunt: <found or nothing>".
4. Place names people are from get shared: name states and towns on screen and ask about the viewer's own place.
5. Never copy Nepal Yasto's titles, routes, text layout or sound.

## 2027-01-02 (from the 046 run) — SMALL RULES THAT CHANGED
1. **YouTube is always scheduled at 19:30 Sydney**, TikTok, Instagram and Facebook stay at 10:00. Metricool's shared YouTube quota failed twice in four days (041, 044) at 10:00.
2. **Words:** with the calm voices, 45-50 s = at most 115 words including the ending.
3. **Caption timing:** compare word times with a small.en transcript before the final render; fix every word more than 0.25 s off (LEARNINGS 2 Jan).
4. **3-D land:** height exaggeration about 6, never above 9 for a close view; give flat water moving ripples; name the place in big letters within 5 seconds.

## BIDHAN 2027-01-01 (live, on 044) — NO FAKE EXCITEMENT, NO WORN-OUT DATING JOKES. READ FIRST. Overrides the 2026-12-11 "spicier" quota, "WATCH-TO-THE-END" rule 5 ("voices excited") and the [excited] advice in LEARNINGS 28-31 Dec
"The voice sounds overly, fakely excited. It should follow the situation instead. And bringing dating into everything is getting worn out. Fix that too." Plus: research the Omni / cinematic skills on GitHub and Blender; Claude credits are plenty, ElevenLabs is scarce.
**Cause (measured):** [excited] was on 0-1 lines a video in 030-041, 4 of 14 in 042, 9 of 15 in 043, 12 of 15 in 044. It was added to make check_energy pass. Our best Instagram video in weeks (040) has none.
1. **The situation sets the voice.** Write script "energy": one number per line: 1 calm / wry / low, 2 lively talk, 3 big. Normally five or more lines at 1, one or two at 3 (hook or the one real reveal). Facts are told, not sold: like a friend who knows something good.
2. **Tags:** most lines have NO tag. At most 2 loud tags ([excited], [surprised], [dramatic] ...) in a script, never two in a row, at most 3 "!". Prefer plain wording, "..." and a real pause. Reactions may be quiet: a dry "Oh." beats a shout.
3. **"Same energy" (27 Dec) still holds, but it means the same conversation, not the same loudness.** Calm answers calm. Never fix a check_energy FAIL by adding [excited]; lower the loud side, or set the energy numbers honestly and re-record that exchange.
4. **Dating jokes:** at most one line in every 5 videos, and only if it grows out of the fact. The "at least 2 spicy lines" quota is gone. 11 of the 15 videos from 030 to 044 had one.
5. **Joke worlds rotate:** script "joke_world" = work, family, money, food, school, home, phone, travel, body, pets, sport, weather ... never one used in the last 3 videos. The joke must still come from the fact (2026-12-14).
6. **NEW GATE pipeline/check_script.py**: run it on the script BEFORE spending voice credits. It must PASS. Listen test before rendering: would a real person say this line like this?
8. **Voice settings:** ElevenLabs "stability" 0.5 instead of 0.0. 044 v2 measured: narrator 129 Hz instead of 219 Hz, still 11-20 semitones of movement, so calm but not flat.
9. **Energy gate (changed today):** with "energy" labels, ordinary lines (1-2) are compared on brightness and pitch lift only, limit 2.7; lines under 3 words are not judged. It now catches one person shouting at a calm one, not normal speech.
10. **Cinematic + Blender:** read library/CINEMATIC.md before every shot list. Blender 5.3 runs here with a denoiser (pip bpy==5.3.1): pipeline/blender_flood.py is the example, a street corner under water that looks like a photo. One 2-3 s shot a video, only where nobody could film it.
7. **Note for the 1 Jan daily run:** a live session is re-voicing 044 on Bidhan's feedback. A commit called "044 re-voiced" is NOT a second run of the channel: carry on with 045 as normal, and do not touch 044.

## BIDHAN 2027-01-01 evening (live, on 045) — "HOW ON EARTH?" ONLY WHEN IT FITS. READ FIRST. Overrides every older "every video ends with How on Earth?" rule
"How on Earth as an exclamation doesn't make sense for that ending. Only for those that need it, that are unbelievable."
1. Say "How on Earth?" only when the line right before it is an unbelievable fact a viewer would answer with those exact words. Test: read the last story line, then "How on Earth?" aloud. Not a natural reaction = leave it out.
2. Never after a quiet, sad, warm or funny ending. Those end on their own last line, about 1 second of picture and sound, then the follow line and the teaser. Silence is the ending.
3. It may also sit elsewhere, right after the most unbelievable fact. Once a video at most. Write in LOG.md: "How on Earth?: yes, after <fact>" or "no".

## BIDHAN 2027-01-01 (live, on 045) — PHOTOREALISTIC, NO GLITCHES. READ FIRST
He asked what was missing and glitchy in 045 v1, and how to make it photorealistic with free tools and no extra voice credits; he approved the rebuild (v2).
1. **Review it as a neutral third party** before scheduling (Bidhan clarified: an outside reviewer's view, not a rival's). Fair, say what works and what doesn't. Best done by a fresh agent that gets only the finished video, not the notes: would a stranger stop, is the story clear in one viewing, visible faults, anything misleading, top 3 fixes. Plus 8 full-size frames from every moving or edited shot. Straight lines stay straight, nothing doubles, nothing looks like a toy. check_all does not see these faults.
2. **Show the point of view the script claims** ("you are the river" = river-level shots), and show the climax.
3. **Old photos stay still.** Overrides the "live photos" note of 1 Jan: camera move only, no moving water or smoke.
4. **Order for every shot:** real footage -> real photo -> Blender only for what nobody could film, at blender_river_pov quality. No toy models or cutaways.
5. Water in Blender: render every frame. Splashing water: use real footage and say on screen that it is not the event.
6. The last 10 seconds must move as much as the first.
7. Fix pictures without touching the voice: 0 credits.

## FREE APPS WITHOUT ASKING + EARNING (READ FIRST)
Bidhan 2026-12-30: "use the free apps yourself; ask me only if you need my permission, otherwise do it. I need to earn money soon."
1. **Free tools:** use any free tool that works from the workspace without asking (3-D tools, Pixabay, NASA, Commons, kokoro), after opening its licence page and confirming commercial use. Log tool + licence.
   Ask him only for: a login or new account, accepting terms, or money. Google Flow needs his login in Chrome, so daily runs do not use it; if he sends clips, AI label ON.
2. **Money facts (checked 2026-12-30, support.google.com/youtube/answer/12843009):** YouTube fan funding = 500 subscribers + 3M Shorts views in 90 days or 3,000 long-video hours in a year. Ads from 1 Feb 2027 =
   1,000 subscribers + 20M Shorts views in 90 days or 8,000 hours. Facebook Content Monetization = invite-only, no published follower number. Facebook Stars = 500 followers held 30 days (third-party guides).
3. **Every run, log followers vs 500** on Facebook and YouTube and which video brought new ones. Followers are the target now, not only views: one clear reason to follow (the next episode) in every ending.
4. Affiliate links: only after he has signed up himself and given the link; always disclosed. Never buy followers, never like/follow-for-follow, never promise him income.
5. **Start 29 Dec:** Facebook 132 followers (75 on 1 Dec), YouTube 17. Facebook is the closest to earning: give its caption, first frame and photo cards the most care.
6. **BLENDER, no login needed (Bidhan 2026-12-30: "an option you can run yourself, without asking me").** `apt-get update && apt-get install -y --no-install-recommends blender` (4.0.2, Cycles on CPU, no denoiser).
Example: pipeline/blender_ocean.py (realistic sea at low sun). Stills tested; a full clip is NOT tested yet. Slow: ~33 s a frame at 540x960, ~85 s at 720x1280, so at most one 3-4 s shot a video, rendered at 540x960 or
at 15 fps in the background, stills first. Keep the ocean resolution at 17 or lower (22 ran out of memory). What we render ourselves in Blender may be used commercially. If it could pass for real footage, tag it "3D illustration" on screen.
**Hugging Face free AI video: does NOT work here (tested 30 Dec).** The connector is connected but refuses to run Spaces ("gradio=none"), and LTX-Video and Wan 2.2 both failed without an account. Do not spend time on it. Never use its Jobs, Sandboxes or paid GPUs: they cost money. Never create repos or upload there.

## FREE 3-D TOOLS, LESS ELEVENLABS (Bidhan 2026-12-30: "don't use too much elevenlabs... use as many Claude credits as possible... research free apps to make the videos more captivating")
1. **Effort goes into the picture, not into paid voices.** Longer time on stills, camera moves, real data, checks and re-renders is welcome. ElevenLabs: aim ~700 credits a video, hard stop 1,000, one take, regenerate single lines only, no AI shots.
2. `pipeline/terrain3d.py` = fly over any real place in 3-D, raise or drain its water. Use it for one hero shot (4-8 s) whenever the topic is a place, lake, river, sea level or mountain. Read its header first: licences, credit lines, and lakes whose floor is missing in the data.
3. `pipeline/depth3d.py` = one real photo becomes a moving 3-D shot. Use it instead of flat zooms for 2-4 photos a video, strength 0.6-0.9. Not for photos with branches or fences in front of something (they smear), nor pictures with black borders. Watch every clip.
4. 044 (Lake Superior): `pipeline/example_terrain_044.py` renders the lake draining over NOAA's measured floor. Tested stills are good; make it the hero shot and tag it "height exaggerated x48". Floor colour is ours: never say it is what the bed looks like.
5. **Allowed:** Depth Anything V2 Small only; EOX Sentinel-2 cloudless 2016/2017 only; NASA; NOAA; Pixabay; Wikimedia PD/CC BY. **Not allowed:** Google Earth Studio (its FAQ rules out commercial use), EOX 2018+ and Depth Anything Base/Large (non-commercial), free tiers of Kling/Hailuo/Pika (watermark or non-commercial).
7. **Added 1 Jan 2027 (045):** `pipeline/mapfly.py` = fly over one satellite picture with light flowing along a river or route, either way (fast, no Blender). YouTube's altered-content label goes ON for realistic 3-D. For topics from 1880-1925 search archive.org and the Library of Congress first (how: LEARNINGS 1 Jan 2027).
6. Measure: log which videos have a 3-D hero shot, compare IG skip rate and average watch after 6 of them. It is untested; do not claim it works before that.

## LIBRARY + THE TASK MOVED (Bidhan 2026-12-30) — every run
1. The daily run now lives in Bidhan's other Claude account (the one that also runs Orbit Gossip). The old account's task is off.
2. **Library, same as Orbit Gossip's:** after LOG.md, save the exact scheduled captions as `videos/NNN-captions.json`, copy the test stills to `library/renders/NNN/` (half size),
   update `library/concepts/CONCEPTS.md` (never delete a row, change its status), run `python tools/build_library.py`, commit. Details: library/README.md.
3. Read past facts and decisions from library/ and the .md files, never from chat memory.
4. ElevenLabs is shared by THREE channels (also Aang Ko Bhaisi): Bidhan wants it used sparingly. The credit limits in the daily task's prompt apply.

## BIDHAN 2026-12-29 (live) — NEW LOGO: EXCITED EARTH
He first took a deadpan Earth, then the same day: "this looks snarky, How On Earth! vibe is being excited and surprised".
The logo is now the EXCITED, amazed Earth (wide sparkling eyes, big open smile). Files: brand/ (profile, YouTube banner,
Facebook cover, mascot cut-out, panorama background); pipeline/logo.png = profile picture (end card), logo_earth.png =
cut-out drawn by engine.mini_globe(), so badge(), end_card_logo() and extras use it. Videos made before 2026-12-29 (040, 041)
keep the old badge; never re-render them for this. It is the logo, not a speaker: NO FACES for hosts still applies.
Brand mood = excited and amazed; whether the narrator's closing "How on Earth?" also changes from deadpan is NOT decided:
keep the 2026-12-14 deadpan rule until he says otherwise. He uploads profile pictures and banners himself.

## BIDHAN 2026-12-27 (live) — SOLO "YOU ARE THE ..." VIDEOS: ONE NARRATOR, NO CONVERSATION, REAL DEPTH. READ FIRST
"Even without the two-person conversation, the quality and the depth of the content in the video was really great... in some of
them, you can experiment without the two-person conversation using the kind of format that has been used in the sample video."
**Measured 2026-12-27 (reference vs our 037-039):** 99 words/min vs 146-155 · 3.7 words a sentence vs 6.5-6.8 · 23 s of silence in
60 s vs 1.5-3 s · picture with almost nothing on it vs title + badge + cards + stamps + source tag · one world vs ~7 unrelated scenes ·
YOU in nearly every beat vs almost never. Fewer words, MORE content: ours spends about half its lines on reactions.
**Why it feels deep:** facts are never announced, they HAPPEN to you. "Every twenty minutes" = the doubling rate, and the counter
really is 2^30 = 1,073,741,824 after 10 h. "Water you can handle. Soap you can't. It rips you open" = how soap destroys a cell membrane.
"Something has already smelled you" = how white cells hunt by chemical trail. The viewer learns the HOW without a single term.
1. **Schedule:** of the two weekly one-minute videos, ONE is SOLO and ONE keeps the two voices, same length and look, so the test is fair.
   040 (you are the cup) = the first SOLO. All other videos keep the conversation.
2. **Script, 61-65 s, 95-110 words total incl. the ending:** second person, present tense, sentences of 1-6 words. Six beats:
   danger or wonder already happening (no title question) -> where you are -> what you want -> it grows -> it all goes wrong ->
   one survives / the twist. Then "How on Earth?", one short follow line, the next episode as a cliffhanger.
3. **DEPTH TEST (log it):** list the real mechanism or number hidden under every beat, with its source. At least 5 beats must carry one, and at least 2
   must explain HOW, not just how big. Delete any line that only decorates. A beat may be sad or tense; no dating jokes here, max 1-2 dry smiles.
4. **Sound carries it:** 15-20 s of the minute without voice. Do NOT squeeze pauses: trim_words --max-gap 0.7 --silence 0.6, no tempo. A sound for
   every place (room, wind, soil, brushes), silence before the turn, one big hit on the collapse. Music low and slow.
5. **Picture:** one place, one light, one slowly moving camera; 8-10 shots of 5-8 s; one small live counter (here the YEAR) and small clean
   white captions. No title ribbon, stamps, cards, name tags or stickers; badge small; source tag small and brief.
6. **Voice:** close, calm, slightly dangerous, never a presenter. Audition 2 voices on the first two lines.
7. **Ours, not theirs:** never copy their title wording, script, topics or shots.
8. **Measure:** solo vs two voices on IG skip and avg watch, FB / TikTok views, saves, shares. Report to Bidhan after 3 of each.

## BIDHAN 2026-12-27 (live) — THE TWO VOICES MUST HAVE THE SAME ENERGY + AI SHOTS / LABELS. READ FIRST. Energy rule applies to Orbit Gossip too
"In both Orbit and How On Earth the energy of the 2 people talking doesn't match sometimes. Can you make sure they do, keeping
the model of the conversation intact."
1. Keep the two-person conversation exactly as a format (narrator + reactor, one eleven_v4 dialogue call). Only the delivery changes.
2. **Direct exchanges, not lines.** Write an energy (low / medium / high) next to each EXCHANGE in the script; both speakers get it.
   The answer starts where the last line left off. Matching tags: [excited] answers [excited], [laughs] answers a laugh. Never
   [dramatic] or [excited] followed by [deadpan] / [sarcastic] / [sighs], except ONE planned deadpan joke (script "energy_ok": [i]).
   The calm facts need the narrator awake too: a flat explainer next to a lively reactor is the same fault.
3. **Audition the two voices TOGETHER** (hook + first reaction in one call) and pick the PAIR that sounds like one conversation,
   not the best single voice each.
4. **NEW GATE pipeline/check_energy.py** (in check_all.sh; run it right after realign_asr, before rendering). FAIL = re-record that
   whole exchange (both lines, one dialogue call), never one line alone: separate takes are a main cause of mismatch. Also act on its WARN
   (a speaker sinking through the video). 039 measured: 5 mismatches; Sarah fell from 267-285 Hz to 186 Hz by the end.
   Loudness matching (check_levels) does not fix this.
5. **AI-GENERATED SHOTS: APPROVED, ALWAYS WITH THE AI LABEL (Bidhan 2026-12-27: "Ok use ai label then").** Overrides "only real photos"
   and "labels OFF" everywhere below, for these videos only:
   - **Where:** 3-4 "hero" shots in each of the two weekly one-minute videos, only for what nobody could film (a lost wonder, deep
     time, the inside of a thing). Real footage wherever it exists. All other videos: real footage only, labels stay OFF.
   - **Label every post that contains one:** TikTok isAigc=true, Instagram isAiGenerated=true, YouTube isAiGeneratedContent=true. Facebook has
     no such field in Metricool -> the caption says it. ALL captions carry "Some scenes are AI-generated reconstructions." and each AI shot has
     a small on-screen "AI reconstruction" source tag. Same for extras that use an AI image; none in TikTok photo carousels (no label there).
     If a label can't be set, don't use the AI shot.
   - **Never:** real or recognisable people, faked news or disasters, a real place today shown as something it isn't, sacred-site close-ups.
     Check every still against sources BEFORE animating it.
   - **How:** ElevenLabs connector creative_generate_image (gpt-image-2.5-sunburst, aspect_ratio 9:16) -> look at it -> creative_generate_video
     (ltx-v2-fast, same flow_id, connect_from = the still's node) -> poll creative_get_flow_run_status -> download. Reuse clips in pipeline/ai_shots/ first.
   - **Budget:** check the balance first (shared with Orbit Gossip; was ~25,250 on 27 Dec after 040, resets 21 Jan). Max ~4,000 credits a video incl. voice, and always
     keep >= 900 x the days left to the reset for voices; below that, no AI shots. Plan credits only, never buy more. Only ltx-v2-fast unless he OKs a dearer model.
     If the connector is missing or fails: finish with real footage, labels off, and say so.

## BIDHAN 2026-12-27 (live) — "MY VIDEO SHOULD BE OF THIS QUALITY": CINEMATIC DETAIL + LONGER VIDEOS. READ FIRST. OVERRIDES ALL OLDER LENGTH RULES
He shared a 60 s reference reel ("One minute as a bacterium"): "My video should be of this quality. This format, check if it
fits. But the level of detail should be of this level. And experiment with some 1 minute videos as well. I have noticed that
the 39 second videos finish a little too early."
1. **LENGTH (replaces 30-45 s; still ONE cut on all four platforms).** Normal videos **45-60 s**. **One-minute experiments
   61-65 s, at least 2 a week, starting with 040** (> 60 s also meets TikTok's Creator Rewards length). WHAT IF may still run to
   110 s. Never pad: the extra time goes to a further story stage and to breathing room, not to more facts.
   **The ending must not feel cut off:** the story resolves BEFORE "How on Earth?", with a beat (0.4-0.6 s) either side of it,
   and the closing card holds >= 3 s. check_all.sh now gates 44-66 s. Compare IG avg watch / skip, TikTok and FB views of the
   ~60 s videos against the ~44 s ones in LEARNINGS after 4-6 videos and tell Bidhan which wins.
2. **WHAT THE REFERENCE DOES (watched frame by frame, transcribed):** (a) second person: YOU are the bacterium; (b) one
   continuous journey, one camera flying through ONE coherent world, only ~3 hard cuts in 60 s, never a slideshow; (c) opens
   mid-action on a colossal thing coming at you, the explanation after ("The sky is falling. It's a finger."); (d) ~95 words in
   60 s, sentences of 1-6 words, silence between them; (e) one small live counter + clock (1 -> 1,073,741,824 -> 1) carries the
   science; (f) rise, collapse, second danger, cliffhanger that IS the next episode ("Run!" -> NEXT: WHITE BLOOD CELL);
   (g) detail: real texture, haze, shallow focus, drifting particles, one light source, a colour mood per act;
   (h) small clean white captions, no stickers, stamps, ribbons or cards over the picture.
3. **FIT: YES, for the format.** Ours = "YOU ARE THE <thing>", a journey through how a wonder forms or was built, told by the
   thing it happened to: a raindrop carving the Grand Canyon, a snowflake becoming glacier ice, a stone hauled up the Great
   Pyramid, a grain of sand on its way to a dune. Never copy theirs: no bacterium, body or cell topics, not their title wording,
   script or shots. Must still pass the premise, relatable and recognition tests. Use it for the one-minute experiments.
   Humour stays, drier and rarer (3-4 laughs, from the situation). In this format ONE narrator may carry the whole video, the
   reactor is optional. Deadpan "How on Earth?" + follow + teaser stay.
4. **DETAIL BAR for EVERY video:** the picture is the star. Full-frame real footage or photos with depth (foreground /
   mid / background moving separately), light, haze and particles. At most ONE graphic on screen besides the captions and the
   badge. Flat drawn cards, fake chats and dials: at most 1-2 per video, only for a joke that needs one. Hold and MOVE a strong shot 3-5 s
   instead of cutting every 1.5 s to a weaker one. 039's brown cross-section and card scenes are below this bar.
5. **HOW FAR WE CAN GET TODAY:** the reference is fully computer-generated 3D-style imagery. Our cairo pipeline + stock cannot
   match it for things nobody filmed. Generated (AI) shots could; that needs Bidhan's OK first (it reverses "only real
   photos", needs the platforms' AI labels on, and uses credits). He said yes the same day, with labels: see the section above for the rules and budget. Prices checked 2026-12-27 (ElevenLabs estimates): LTX 2 Fast 1,454 credits / 6 s clip,
   Seedance 2.5 Flash 6,615 / 5 s, GPT Image 2.5 ~190 / still. Plan = 37,371 credits a month, shared with Orbit Gossip.
   **Test shot made 2026-12-27 with Bidhan's OK (wider use approved later the same day, see above):** GPT Image 2.5 still (9:16) -> LTX 2 Fast
   with the still wired as start frame = 1080x1920, 6.1 s. Really charged 95 per still and 727 per clip (half the estimate; may
   change). Detail is at the reference's level and the shot is steady; camera movement came out very small, so prompt for a stronger move.
   ALWAYS check the still against sources before animating: the first "Zeus" came out as Athena with an owl.

## BIDHAN 2026-12-17 (live) — MAKE IT RELATABLE ("it's funny coz it's true"). READ FIRST. Applies to Orbit Gossip too
"Make it relatable. So people see that and smile, laugh or go 'I can relate with that', 'it's funny coz it's true' etc. Because
those kinds of videos get good response. Add it to the memory both here and Orbit." (Applies from video 031; 030 was already
scheduled and is built this way: the army that leaves its gear behind = the ex who leaves a hoodie.)
1. **Find the everyday situation FIRST.** Before writing, finish this sentence: "This wonder is basically that moment when
   you/your friend/your ex/your boss/your mum ...". The situation must be one most viewers have personally lived (someone
   leaves their stuff at your place, one person does the whole group project, the gym membership you never use, "on my way"
   when you're still in bed, the landlord who won't fix it). No such sentence = look for another angle on the topic.
2. **That ONE situation is the running gag of the whole video**: set up in the first ~10 s, called back in the middle, and it
   gets the last laugh before "How on Earth?". Not five unrelated jokes.
3. **The recognition test (log PASS/FAIL in LOG.md, next to the premise test), per joke:** would a viewer say "that's so me",
   "that's literally my ex/boss/flatmate" or tag a friend? Specific beats general ("I got four dollars" beats "I got nothing").
   It must be TRUE to life, not only clever wordplay. If it needs explaining, cut it.
4. Spice (2026-12-11) stays, but it must be the relatable kind: real dating life, not just a pop-culture reference.
5. Captions and the first comment ask for the viewer's own version ("What's the most you ever got for something an ex left
   behind?") so they can answer with their story. Memes / Stories follow the same rule.
6. Measure in LEARNINGS: shares, comments and saves (people pass on what they recognise themselves in), not only skip rate.

## BIDHAN 2026-12-17 (live) — TRIAL REELS APPROVED, BUT NOT POSSIBLE YET (needs 200 followers, we have 15)
He said yes to Instagram Trial Reels (same video, different opening, up to 3x a week, as a second Reel on those days).
Metricool's help page: the account must be public, recommendable and have at least 200 followers. @thehowonearth had 15 on
2026-12-15 -> do NOT schedule TRIAL_REEL until IGEV01 (followers) >= 200; then start without asking again.
Until then test openings with the normal daily video: alternate a RELATABLE opening (the lived situation first) and a
FACT-FIRST opening, log "opening: relatable / fact" in LOG.md, and compare IG skip rate after ~6 videos of each. Alternative
openings from the same recording, no credits: pipeline/reorder.py + env ORDER (render_030.py). Never post two normal Reels
of the same video without Bidhan's OK. Meta One: advised against on 2026-12-17 (a badge and tools, no promised reach).

## BIDHAN 2026-12-14 (live, on 027 WHAT IF #1 Burj Khalifa stairs) — THE PREMISE MUST MAKE SENSE. READ FIRST
"The Burj Khalifa can be posted. Taking stairs up doesn't make sense. The jokes are flat. And because the taking stairs up
makes zero sense, all the excitement and the jokes and the spicy context sound so unnecessary, fake, and it has all the
qualities of a video that people will just ignore." (027 stays as it is and posts 16 Dec; applies to every NEXT video.)
1. **Premise test before any script (log PASS/FAIL in LOG.md).** A what-if (or any framing) must be a question a real
   person genuinely wonders about, whose answer is surprising real science/engineering — "what would actually HAPPEN?"
   (the Tundikhel reference: dig through the Earth -> heat, pressure, the ocean on the other side, steam). A chore with an
   obvious answer ("take the stairs" = you get tired, the lift is faster) is NOT a premise: nothing is at stake, nothing
   is revealed, so the hype and jokes on top of it feel fake. Ask: (a) would someone type this question into Google or
   argue about it with a friend? (b) is the answer something they could NOT guess? (c) does each stage escalate (bigger
   numbers, stranger physics) toward a consequence nobody expected? All three must be YES, otherwise pick another premise.
2. **Retired from the WHAT IF candidate list** (same flaw — effort/chore premises with obvious answers): "stairs up the
   Burj Khalifa" (done), "ride an elevator to the top of Everest", "swim the Panama Canal". Keep consequence-driven ones:
   "drain the Pacific", "Hoover Dam disappeared", "fall through the Grand Canyon's rock layers", plus new ones only if they
   pass rule 1 (e.g. "what if the Burj Khalifa had no damper/wind design?", "what if you dropped a ball from the top of
   the Burj Khalifa?" — check physics + sources first).
3. **Jokes and spice must come OUT of the premise, not be stuck on top of it.** A joke works when it reacts to the
   surprising fact the viewer just learned; dating/fashion lines bolted onto a weak premise read as filler ("flat").
   Fewer, sharper jokes beat a quota: if a joke doesn't react to a real surprise, cut it. Excitement must be earned by
   the fact on screen — no hyped delivery over a mundane line.
4. Read-aloud test adds one question: "would a viewer think 'why would anyone do that?' at second 2?" If yes, the
   premise fails rule 1.

## BIDHAN 2026-12-12 (live) — NEW SERIES "WHAT IF...?" (learn from a fast-growing what-if channel). READ FIRST
Bidhan shared a Nepali short (110 s, big views, channel growing fast): "What if we dug a hole through the Earth from Tundikhel
and jumped in?" — "videos like these can be good; doesn't need to be Nepali; a similar what-if concept can be used; doesn't
have to be the same content, but learn from it." His answers the same evening: **What-if videos may run up to ~110 s**
(exception to ONE VIDEO EVERYWHERE's 30–45 s — still ONE cut on all four platforms) and **voices = one narrator + 3–4 short
funny reactions from a second voice** (exception to the man+woman conversation rule, for this series only).
**Why that video works (watched frame by frame, 2026-12-12):**
1. **Premise = "what if YOU did X at a place everyone knows"**, in the title text on frame 1 (two lines, big, the question
   in yellow). A REAL familiar spot (Tundikhel = Kathmandu's central field), not an abstract "someone".
2. **Hook = a satellite zoom from space straight down to that exact spot** (globe -> country -> city -> the field), then a
   countdown "1... 2... 3... jump!" — the action starts by 7 s. The LAST frame is the same globe + title -> seamless loop.
3. **ONE character = the viewer's avatar**: a simple cartoon person (local dress, arms up, faceless-style) who stays on screen
   the whole time and goes through the journey. Viewers follow a person, not a diagram. (Ours: a cartoon of our own design,
   no real person, no famous character — our NO-FACES rule is about the SPEAKERS; a flat.py-style traveller is allowed.)
4. **A journey in stages with a running counter at the top**: depth (6 km -> 12 km), speed (481 -> 35,710 km/h), time
   (19 min -> 38 min). Every 3–6 s a new stage = a new colour/scene; the counter always says "where are we now". The
   numbers ARE the content (deepest hole ever dug 12 km; 150 °C; 40x faster than a plane; core as hot as the Sun's surface).
5. **One relatable comparison per stage, drawn**: a plane next to the speed, an elephant pyramid on a fingernail for the
   pressure, the Sun beside the core temperature. Simple, instantly readable.
6. **Deadpan humour inside the narration**: "but we're wearing a Shaktimaan suit, so nothing happens" (a pop-culture
   superhero suit solves the impossible bit in one line), "the nearest land is 1,000 km away... a tiny island".
7. **Twist after the 'end'**: you arrive... at the bottom of the Pacific (3.5 km of water above you) -> then the CONSEQUENCE:
   the ocean pours into the hole, the core boils it, steam blasts out of Tundikhel and steams all of Nepal -> cheeky moral:
   "so to protect our beloved country, don't dig a hole in Tundikhel — just warm yourself in the winter sun."
8. **Look**: very clean — one big keyword caption at the bottom per beat, the counter at the top, a cut-away globe,
   satellite views, flat colours, a visual change every ~1 s; no clutter.
**How we use it (from the next free slot after the 7 Wonders finale, ~1–2 per week, alternating with the normal videos):**
- Title on frame 1: "WHAT IF YOU <action> <famous place>?" + series bug "WHAT IF #n". Our own topics, never theirs (no
  dig-through-the-Earth). Candidate list — each must pass the topic filter and have sourced numbers per stage:
  "What if you drained the Pacific?" (sea level falling counter: wrecks, ridges, Mariana Trench, how long to refill) ·
  "What if you took the stairs up the Burj Khalifa?" (floor / time / calories counter, temperature and wind at the top) ·
  "What if you rode an elevator to the top of Everest?" (altitude / oxygen % / temperature / boiling point counter) ·
  "What if you fell down through the Grand Canyon's rock layers?" (depth / age of rock counter, 2 billion years) ·
  "What if you stood at the bottom of Niagara Falls' plunge pool?" (pressure / tonnes per second) · "What if Hoover Dam
  disappeared?" (water released, how far it reaches) · "What if you swam the Panama Canal?" (locks, height, days).
  Avoid any what-if that is about people dying or a real disaster (brand-safe; the consequence must be absurd, not tragic).
- Structure (60–110 s, 9–14 stages): satellite zoom to the place (0–5 s) -> countdown/start -> stages with a counter and a
  drawn comparison each -> the "arrival" twist -> the funny consequence -> cheeky moral -> follow + next teaser -> loop frame.
- Narrator (one lively premade voice, audition as usual) carries 80 %; a second voice drops in 3–4 short reactions (2–6 words:
  "Love that for me.", "My ears just popped.") — the spice (dating/fashion) goes in those reactions and the moral.
- Pipeline: globe.py zoom (NASA Blue Marble + Landsat/ESRI-free imagery we may use; NOT Google Earth footage unless its
  attribution terms are met — prefer NASA/USGS), flat.py traveller character + counter widget, check_all with a 30–110 s
  length gate for this series. Credits: a 110 s script is ~1,400–1,700 characters -> make the first one only when the
  allowance allows (it is ~950/day until the 21 Dec reset), otherwise right after the reset.
- Measure separately in LEARNINGS (series = "what if"): IG skip, avg watch, TikTok views/full-watch, FB views vs the
  30–45 s videos. If What-ifs win, make them more often and tell Bidhan.

## BIDHAN 2026-12-11 (live) — "MAKE IT EXCITING AND FUNNY SO PEOPLE WATCH". THE WATCH-TO-THE-END CHECKLIST. READ FIRST
Why: Instagram skip rate climbed 46.7 % -> 71.4 % over 016–020 and TikTok cuts sit at ~200–400 views — people leave in the
first 3 s and never reach the jokes. Every script and edit from 024 must pass ALL of these before rendering (log PASS per item):
1. **0–1 s: the most exciting thing first.** Open on the wildest real image + motion already happening (zoom, bolt, crash,
   splash) and a spoken line that is the payoff, not the setup. No greeting, no format intro, no "today we...".
2. **1–3 s: a reason to stay.** A curiosity gap or stakes in the 2nd line ("...and the fix is even weirder", "it's been doing
   this for 400 years"). The first joke lands by 3 s.
3. **Something changes every 1.5–2 s** (cut, zoom punch, pop-up word, sound hit). No shot longer than 2.5 s without motion.
4. **A laugh every 5–6 s** (7+ in 40 s), escalating — the best joke is NOT first; save the biggest laugh + the biggest
   reveal for the last 10 s, right before the follow line, so people stay for it. At least 2 spicy jokes (dating/fashion).
5. **Energy:** voices excited and quick (2.8–3.4 words/s, no pauses > 0.3 s except one comic beat), reactor genuinely
   shocked at least twice, music with a beat drop on the main reveal. Cut every line that only explains.
6. **Read-aloud test:** read the script as a viewer scrolling at 1 a.m. — mark any 3-second stretch where you'd swipe and
   rewrite it. Ask "would someone send this to a friend?" for the hook and the last joke.
7. **Measure:** log IG skip rate, avg watch and TikTok full-watch rate per video in LEARNINGS; the target is IG skip < 40 %.

## BIDHAN 2026-12-11 (live) — ONE VIDEO EVERYWHERE (30–45 s). OVERRIDES "TWO LENGTHS" AND THE DAILY TASK PROMPT. READ FIRST
"Use the same video everywhere." (asked after he saw the 59.5 s TikTok cut of 023 and was told a 50–60 s TikTok cut earns
no extra: Creator Rewards needs > 60 s, and our 50–60 s TikTok cuts got only ~200–400 views.)
1. Every video is ONE cut of **30–45 s** and the SAME file goes to TikTok, Instagram, Facebook and YouTube. This replaces the
   2026-12-03 "TWO LENGTHS" section AND the daily task prompt's "TWO LENGTHS", step 4 (50–60 s script), step 5/6 (both cuts,
   full + short files) and step 7 (TikTok with the FULL cut). Where the task prompt says FULL/SHORT, make one video instead:
   write a 30–45 s script (~10–11 lines, ~550–650 characters), render it once as videos/NNN-slug.mp4, run check_all.sh with
   the same work dir and file passed as both cuts, and schedule that one file on all four networks.
2. 023 Christ the Redeemer (posts 12 Dec): its TikTok post was switched to the 44.9 s short file on 2026-12-11 (post id
   now 463331590), so all four platforms carry the same video. The 59.5 s full file stays in the repo unused.
3. Track in LEARNINGS: TikTok views / avg watch / full-watch rate of the 30–45 s videos vs the earlier 50–60 s TikTok cuts.

## BIDHAN 2026-12-11 (live) — MAKE IT SPICIER: DATING, FASHION, POP-CULTURE PARODY ("50 SHADES OF..."). READ FIRST
"Can you make the videos spicier, with dating, fashion etc references. No need to update ones already produced. Like 50
shades of....." Applies from video 024 (Taj Mahal); 023 and earlier stay exactly as they are.
1. **Spice = cheeky, flirty, gossipy — never sexual.** Think a friend roasting a wonder like it's a date or a red-carpet look:
   innuendo-lite and double meanings a 13-year-old wouldn't blush at, but an adult smirks at. Platform + PLAYBOOK limits still
   apply (no sexual content, nudity, body-shaming, real people, monetisation-unfriendly words). Test: "would this line be
   fine as a TV ad at 7 pm?" If not, tone it down.
2. **Joke banks to draw on every script (at least 3 of the ~5 joke slots):**
   - **Dating:** dating-app profiles and bios ("6 ft... of marble", "looking for something long-term — like 400 years"),
     swiping, red/green flags, situationships, ghosting, "it's not you, it's the fault line", exes, first-date nerves,
     "he leans away when I get close", "commitment issues", "high maintenance", "love-bombing", "we're on a break".
   - **Fashion:** outfit checks, "fit check", "the look", red carpet, runway, OOTD, glow-up, skincare routine (for
     erosion/restoration), "she's wearing nothing but limestone", wardrobe malfunction (for collapses/repairs), contour,
     "it's giving...", accessorising, matching sets.
   - **Pop-culture title parodies (titles, captions, on-screen text, the odd line):** "Fifty Shades of Grey(stone)",
     "Fifty Shades of Pink" (a lake), "Sex and the City" -> "Sand and the City", "Love Island" -> "Lava Island", "Say Yes to
     the Dress" -> "Say Yes to the Dam", "The Bachelor(ette)", "Bridgerton"-style gossip voice. Parody the TITLE/phrase only:
     no quoting lines, no logos, fonts, characters, clips or look-alike art; never imply the real show endorses us.
3. **Where the spice goes:** on the wonder (personified: its dating profile, its outfit, its drama) and on the reactor's own
   life — NOT on real people, cultures or faith. Sacred, religious or burial sites (Taj Mahal, Christ the Redeemer, temples,
   Uluṟu): the spice stays on the reactor's dating life and on the engineering ("those minarets lean away from the tomb —
   same energy as my ex at a party"), never on the deceased, the faith or the figure. Keep "love story" facts respectful.
4. **Formats that carry it (add to the 2d rotation):** dating-app profile / "swipe left or right" on a wonder, blind date
   between two wonders, red-carpet "who are you wearing?" interview, fashion-week runway commentary, "fit check" review,
   reality-show confessional, gossip column. The format test (2026-12-06 rule 3) still applies.
5. **Process:** each joke slot still gets 3 options (sarcastic / relatable / deadpan) and now ALSO one "spicy" option
   (dating / fashion / parody); log which won. Aim: at least 2 spicy lines per video + a spicy title or caption line on at
   least one platform (TikTok/IG first). Track in LEARNINGS whether spicy-titled posts beat the plain ones on IG skip rate,
   shares and comments; drop it if the numbers say so and tell Bidhan.

## BIDHAN 2026-12-08 (live) — "PRETTY MUNDANE", SOME VOICES SOUND AI + BORING AFTER THE FIRST SENTENCE. READ FIRST
"How On Earth videos have been pretty mundane. I know you're using all different kinds of people, but some of them really
do sound like AI and really boring and you don't wanna see it after the first sentence. No need to change the ones that
have already gone. From now on if I give a suggestion don't change ones that have already gone but add to memory."
1. **STANDING RULE:** never re-edit, re-render or re-post a video that has already been posted. Every suggestion from
   Bidhan goes (a) into this PLAYBOOK as a dated top section, (b) into LEARNINGS.md, and (c) into Bidhan's user memory
   (/areas/how-on-earth.md) — and is applied to the NEXT videos. Queued (not yet posted) videos: ask him before changing.
2. **The first sentence decides.** The hook line must sound like a real person who just saw something wild — not a
   presenter, not a calm read. Before the full dialogue call, AUDITION the hook + the first reaction line with 2 voice
   pairs (one call each, ~150 credits total, the only allowed "sample" spend) and keep the pair whose lines have the
   widest pitch movement and most natural pace (measure F0 range per line; a line with < ~3 semitones of movement =
   flat = reject). Never open on a [deadpan] line, a slow line, or a line with a voice that hasn't been heard before
   in our videos without the audition.
3. **Voices that read as AI / boring — don't use:** shared-library Stephen Davis + Jade (015, "robotic"), Drew + Hazel
   (deadpan pair, "flat"), any voice slowed (speed < 1.0) or squeezed hard (tempo > 1.04 — cut a line instead of
   speeding everyone up). Prefer the premade voices that have carried our best-watched videos and re-test the rest
   through the audition; log the audition result per voice in LEARNINGS.md (keep a small "proven voices" list there).
4. **Mundane = too much information, too little surprise.** Each line either reveals something the viewer didn't expect
   or gets a laugh — no line that only sets up the next one. Shorter turns (2–10 words for reactions), real overlap,
   interruptions, one genuinely surprising visual every 2 s, and a bigger reaction on the main reveal. Read the script
   aloud: if any 5-second stretch would let you scroll away, rewrite it.


## BIDHAN 2026-12-06 night (on 017, posted today) — WORDS COMPLETE, NO FACES, THE FORMAT MUST SOUND LIKE ITSELF. READ FIRST
"The videos show more and more signs of incompleteness with words — really off-putting. You may not need the small faces.
It doesn't make sense that one character gets a face. You say it's an interview and it sounds nothing like an interview."
Causes found in 017: the TTS said "A crepe lowers me" (not "crane") and check_final only WARNed; the SHORT cut dropped lines
so answers lost their questions and punchlines lost their setups ("Finally, a career" -> "Cut down, craned..." with the
interviewer's question gone; "That's a piercing" -> "Dress code" with the "four cables hold my waist" setup gone) and the
lines ran together — it sounds like words are missing even when every word is there.
1. **NO FACES. Default and rule from now on:** no host tiles, avatar cards, speaker icons or drawn faces for the speakers in
   any video (supersedes 2c, 2f "cut-out" and "faces = a tool"). Speakers = colour-coded captions + a name tag on each
   speaker's first line (flat.use_speaker_colours / flat.name_tag). The WONDER may get simple eyes as its own personality
   (no mouth) only when it is not one of the two speakers. 018 was re-rendered without its call tiles (v3) before posting.
2. **Every word complete — three gates, all must PASS on BOTH cuts before scheduling:**
   - `check_final.py` (now FAILs any single missing content word, e.g. 017's "crane") -> regenerate that line alone with
     add_line.py (~60 credits) and re-check; never post a WARN you haven't resolved.
   - `check_cuts.py` in each work dir (line starts/ends not chopped; short-cut joins have >= 0.22 s of pause).
   - **Short cut drops only WHOLE, SELF-CONTAINED exchanges:** never a question while keeping its answer, never a setup while
     keeping its payoff (or the reverse), never a line the next line refers to. make_short.py prints every JOIN and pads it
     to >= 0.3 s — read each join aloud as one sentence pair; if it doesn't make sense on its own, choose other drops.
     Better: write the script with 2–3 optional "bonus exchanges" (a joke + its reaction) that the short can lose cleanly.
3. **A named format must SOUND like that format** in the first 5 s and throughout: an interview has real interview beats
   ("Tell me about yourself", "Why do you want this job?", "Any weaknesses?", "Where do you see yourself in five years?",
   "Any questions for us?", "We'll be in touch"), a podcast has an intro + guest banter, a news show has a lead + cross to a
   reporter, an open home has "kitchen... bathroom... offers by Friday". Test: remove the topic words — would a stranger
   still recognise the format? If not, don't name the format on screen or in the title; just do a plain two-friends chat.

## BIDHAN 2026-12-06 evening (on 019 Denali) — SARCASTIC, RELATABLE JOKES; NO BLUNT COMPARISONS. READ FIRST
"Can you do better jokes. 'That's a pet' is not relatable. Please be funny and sarcastic, not blunt comparisons. It didn't ring
a bell." (019 itself stays as it is — never re-edit a made video.) Rules for every NEW script:
1. **BANNED joke shape: "That's not a X. That's a Y." / "So it's basically a Y" / "A Y... for Z"** — a label swap or blunt
   metaphor is not a joke unless the viewer has lived it. 019's "That's not a road. That's a pet." and similar label gags
   ("a bathtub with a mold problem", "a fridge for dirt") are retired as the default punchline type (max ONE per video,
   and only if it is genuinely relatable).
2. **Sarcasm first.** The reactor answers the absurd fact with dry, eye-rolling irony the way a friend would in a group
   chat: fake praise ("Oh good. Love that for the road."), mock-reasonable ("Totally normal. My driveway does that too."),
   exaggerated patience ("Sure. Let's just keep feeding it gravel. That'll work."), understatement ("Slightly
   inconvenient."), or a deadpan question that exposes the absurdity ("And nobody thought to... not build it there?").
3. **Relatable = from the viewer's own life**: rent, landlords, Monday mornings, traffic, group chats, the gym, diets,
   online deliveries, roommates, bosses, phone storage, "5 more minutes". Tie the fact to THAT, not to an animal or
   object comparison. Ask of every joke: "Would someone tag a friend with this line?" If not, rewrite.
4. **Process (write it into the LOG):** for each joke slot write 3 options — one sarcastic, one relatable-life, one
   deadpan — and keep the best; say in LOG.md which option type won. No joke line may be a plain metaphor.
5. Examples of the target tone (what 019's beats could have been): gravel line -> "A hundred truckloads a week? My
   landlord won't even fix the sink." · speed-up -> "Oh good, it's getting faster. Love that for the road." · bridge ->
   "So instead of fixing the problem... they built over it. Very relatable." · thermosiphons -> "Twenty-three pipes keeping
   the ground cold. Meanwhile my fridge can't keep milk cold."

## BIDHAN 2026-12-06 (live) — FACES ALL-OR-NOTHING + GROWTH TO 1,000 YOUTUBE SUBS. READ FIRST
1. **FACES: BOTH OR NEITHER, EVERY LINE.** 017 (posted 6 Dec): Jess's card showed on 7 of her 8 lines but the tree's
   drawn face only on 3 of its 7 -> "when the girl spoke the face came up, when the boy spoke nothing — looks
   unprofessional, puts people off. Don't do it again." Rule: if any speaker is shown, EVERY speaker is shown on EVERY
   line they speak, the same way (same position/size style). Default is still NO faces (2f). Before rendering: render one
   still at the middle of EVERY line (both cuts) and check the speaker is visible on each, then write "presence check:
   PASS (n/n lines)" in LOG.md. If it can't be done consistently, show nobody.
2. **WHY YOUTUBE IS STUCK AT ~14–20 SUBS (data 19 Nov – 5 Dec, Metricool):** ~11,000 views -> 14 subs = 0.13 %, which is
   normal for Shorts (benchmark 0.05–0.5 %; long-form under 8 min 1–2 %, series 3–5 %, creatortribune). 8,588 of the
   views came from the Shorts feed, only 37 from the channel page -> viewers swipe on and never see the channel. Views
   per Short also fell: the first 5 got 1,150–1,270 each, the last 8 got 87–616. At 0.13 % we'd need ~750,000 views for
   1,000 subs, so both numbers must move. Weekly compilations got 15 views -> stop them; replace with ORIGINAL long-form.
   Actions (every run):
   - **Series, numbered, with a promise:** the 7 Wonders (#n/7) and 7 Ancient Wonders series start next; title + on-screen
     "7 WONDERS · 3/7"; spoken ending "Follow so you don't miss number 4: <teaser>". One playlist per series.
   - **Original long-form every week instead of the compilation** (flat story style 2g, 4–6 min): long-form converts
     ~10x better than Shorts and counts toward the 4,000 watch hours. Budget the voice credits for it first.
   - **Win back views per Short:** hook = payoff image + 3–6 words in frame 1, short cut 30–45 s, real footage first,
     no explainer openings (LEARNINGS: skip < 35 % = passes the seed batch).
   - **Comment replies + pinned comment** pointing to the series playlist on YouTube and Facebook (already in the comment
     task; make the pin the series link).
   - **Needs Bidhan (YouTube Studio, can't be done via Metricool):** channel banner + description saying what we post and
     how often, a channel trailer (the best Short), playlists per series, and on each Short the "Related video" link to
     the series playlist/long-form. Done once, it turns Shorts viewers into channel visitors.
3. **WHY FACEBOOK FOLLOWERS ARE MOSTLY FRIENDS:** followers 2 -> 36 on 22 Nov (+30) and +20 on 24 Nov = friend invites;
   the three viral reels (4,924 / 5,066 / 4,355 views on 24 Nov, 3 Dec, 4 Dec) brought 0–5 new followers each. Reels are
   shown to strangers who watch for fun and swipe on (no reason to follow). Fixes: the same numbered series with a
   "Follow for part 4" ending + caption first line "Follow How On Earth for a new wonder every day 🌍"; reply to every
   comment within 24 h; daily posting at the same time; share-worthy photo/meme posts (shares reach friends-of-viewers
   who follow more than reel viewers do). Friend invites inflate the count but rarely watch — fine to keep, but the
   growth has to come from the series + follow ending.

## BIDHAN 2026-12-05 (live, on 015 Kariba — "it got traction, but only the guy had the face, it was robotic, and the girl missed one word") — READ FIRST
1. **FACES = A TOOL, NOT A RULE (Bidhan, same evening: "face in every video not necessary — do what gives more views").**
   Use on-screen faces (avatar cards, a drawn face on the wonder) only when they help the video; leave them out when the
   real footage is stronger. The one thing to avoid is 015's lopsided version (one host with a face, the other talking
   faceless for 30 s): if hosts appear as characters, show both consistently. Log "faces: yes/no" per video in LOG.md and
   compare IG skip rate / FB views / avg watch in LEARNINGS.md; go with what the numbers favour.
   **ElevenLabs faces (Bidhan: "the face also from ElevenLabs, use API"):** ElevenLabs Avatars (talking face from an
   image + voice, lip-synced) exist in the web app, but its docs say API access is "not available at launch; planned for
   future release" (checked 2026-12-05, elevenlabs.io/docs/overview/capabilities/image-video/avatars). Every run: re-check
   that page; once an API endpoint exists, test ONE short clip (a stylised/cartoon character of our own, never a real
   person's likeness), note its credit cost against the shared 40k pool, and use it only if it fits the budget. Avatars
   that look like real people need the platforms' AI labels (Bidhan's labels-off decision covers cartoons only) -> ask him
   before posting the first one.
2. **NO MISSING WORDS — check the FINISHED files.** 015's short cut cropped the last line too late and the posted short
   lost "Follow How On Earth". New mandatory step after muxing each cut:
   `python check_final.py videos/NNN-slug.mp4 script_NNN.json` and `... NNN-slug-short.mp4 script_NNN.json --short`
   (faster-whisper on the final mix; FAIL = 2+ consecutive script words not heard). FAIL -> fix and re-render before
   posting. Never crop inside a line by hand for the short: drop whole lines only (make_short.py), or record
   "short_start" in the script and run check_final. WARN single words: listen to that spot.
2b. **NO CLIPPED "S" (Bidhan same night: "sideway or sideways? crab or crabs?").** Line-end crops must keep the final
   hiss: trim_words/realign_asr use tails.py (sibilant-aware ends); check_final.py FAILs a final s/z missing before a
   pause. Never crop a line end by hand at whisper's word end — add >= 0.15 s or use tails.sib_end().
2c. **[SUPERSEDED by 2f the same night — call tiles read as AI-made; use only if a test shows they win] VIDEO-CALL CAMERA TILES + SPEAKER ICON (Bidhan same night: "better emoji for the voice: 1 and 2 — make it seem
   like a Teams call, rectangle camera video").** When hosts appear, draw them with avatar.call_tile() (4:3 webcam tile,
   home-office backdrop, name pill with mic, glowing border + audio bars on the active speaker) instead of the old
   avatar_card; and pass captions(..., icon=...) with avatar.speaker_icon() (round mini-face + 🎙️ of whoever is talking)
   so the subtitles always show the speaker. Generic call look only — never the Teams/Zoom name, logo, colours or UI.
   Reference: render_018.py (_tile, cap_icon). Faces stay optional (rule 1): no hosts on screen -> no tiles, icon only.
2d. **TWO-PERSON SETTINGS TO ROTATE (Bidhan same night; NEW videos only — never change a video that is already
   rendered).** Every new video picks a setting not used in the last ~5 (log it in LOG.md as "format:" so views can be
   compared per format). Pool — each with its own look, music and comic engine:
   - **Podcast** — two hosts at mics, foam windscreens, waveform bar, "EP. 019" bug; one host is the know-it-all, the other derails.
   - **Sports commentary** — play-by-play + colour commentator, score bug, telestrator (used 016; keep for races, records, "who's bigger").
   - **Morning show** — sunny couch, coffee mugs, chipper co-hosts, "WEATHER / TRAFFIC" ticker, a cooking-segment style demo.
   - **Debate** — two lecterns, timer, moderator cards; the two sides are WONDERS or ideas (e.g. "Great Wall vs Petra: who's
     the better build?"), never real politicians, parties, flags, election words or real debate branding.
   - **Corporate meeting** — slide deck on a screen, bar charts, a manager presenting the wonder's "quarterly results".
   - **Video call** — the call-tile look (rule 2c): "you're on mute", frozen-frame gag, someone's cat (drawn).
   - **Corporate jargon** — the wonder explained in buzzwords ("we're leveraging erosion synergies") + a plain-English translator.
   - **Earnings call** — CEO + analyst Q&A about the wonder's "numbers" (tons, years, visitors) with a stock-ticker gag; no
     real companies, logos or share prices.
   - **Toolbox talk** — site safety briefing in hard hats and hi-vis (great for mega-builds): "today's hazards", PPE, a
     clipboard checklist, the safety officer and the cocky new guy.
   - Also: news desk, weather, job interview, open-home tour, makeover show, nature-doc parody, game show, courtroom, cooking
     show, tour guide, stand-up set, "press the button" — and invent more.
   All original designs (no real show/app/company names, logos, sets or real people). The real imagery stays the star;
   the setting is the frame and the joke engine. Keep both speakers' presence consistent (rule 1) and the voices lively (rule 3).
2e. **SHARE WITH ORBIT GOSSIP (Bidhan same night: "any suggestion except earth-specific, add to Orbit too").** Every
   lesson, rule, tool or format that isn't about Earth's places goes into ORBIT_GOSSIP_NOTES.md the same run (dated,
   short, with the tool path), so Orbit Gossip's runs pick it up from the raw URL.
2f. **HOW TO PRESENT THE PEOPLE (Bidhan same night: "the call tiles look gimmicky, the lips don't match, it looks
   AI-made — research what successful channels do"). Research 2026-12-05 + our own numbers -> new default for NEW videos
   (018, already rendered, stays as is):**
   - **Our data:** the 5 best Instagram videos (002b 2,569 · 007 2,522 · 011 2,215 · 005 1,939 · 012 1,532 views) had NO
     on-screen hosts; the avatar/face videos 014–017 sit at 219–354 on Instagram. Not a clean test (topics differ), but
     nothing says the hosts help.
   - **What successful faceless channels do:** no presenter on screen — the real footage/motion graphics fill the frame,
     voices carry the conversation, bold high-contrast captions are the main layer, and with 2+ speakers the captions
     are COLOUR-CODED per speaker (easyviral analysis of 500 viral faceless Shorts). Channels that do show characters
     use fully animated scenes (The Infographics Show, Kurzgesagt-style) or static cut-out characters that only pop/bounce
     when they speak — never a talking mouth that has to match the audio. Our flapping mouths are what reads "AI-made".
   - **DEFAULT now:** (1) no host tiles/cards; the wonder fills the frame. (2) Each speaker gets their own caption colour
     + a small name tag the first time they speak (e.g. "SARAH (realtor)" in her colour) — that is how viewers follow two
     voices. (3) Personality goes to the WONDER or the setting (a reaction sticker, expressive eyes on a punchline,
     a prop) — no lip-sync, no moving mouths anywhere (speaker_icon too: static, or leave it out).
   - **Allowed when a format truly needs a person:** a static illustrated cut-out of the ACTIVE speaker only, popping in
     with a small bounce on their line (no mouth animation). Realistic AI people: never without Bidhan's OK + AI labels.
   - **Test it:** log "presentation: none / caption-colour / cut-out" per video and compare IG skip + views in LEARNINGS.md.
2g. **FLAT ILLUSTRATED STORY STYLE (Bidhan 2026-12-06, reference video "The Ten Pound Poms", 8 min: "take this format
   for reference — the characters, the sounds, the engaging story — but it's too long; we can also do one like this on
   YouTube; don't follow it exactly").** New look v16, pipeline/flat.py (+ sample: render of 019 Denali in LOG).
   - **Look:** flat 2-D scenes in calm muted colours, small faceless characters (dot eyes, NO mouths -> no lip-sync),
     simple props/maps, keyword labels that pop on the spoken word, a dark year tag, a persistent 2-line title under the
     badge, gentle camera moves; real photos still cut in as rounded "proof" frames. Render at 1080x1920.
   - **Sound:** a sound effect on nearly every visual beat (pops, whooshes, stamps, crowd, ship horn…) from pipeline/sfx/
     + soft music bed; voices clear and on top.
   - **Story:** the mystery structure — surprising hook that lists unexpected things ("Two prime ministers, the Bee Gees
     and Kylie Minogue's mum all moved the same way"), then the question ("So why…? And why not…?"), "to answer that we
     go back to <year>", cause -> twist/catch -> answer -> payoff line. Ours stays two voices: a storyteller + a curious
     listener who voices the "So why…?" questions and the jokes (fun rules still apply).
   - **Length:** Shorts as usual (TikTok 50–60 s, IG/FB/YT 30–45 s). **YouTube long-form in this style:** one original
     4–6 min story video (not a compilation), e.g. "The 7 Ancient Wonders" or a deep-dive of a strong Short — budget
     ~3,500–4,500 ElevenLabs characters, so make it after the credit reset (21 Dec) unless credits allow earlier.
   - Rotate it with the other formats/looks (never two videos in a row in the same look); log "look: flat story".
3. **VOICES: energy, clarity, volume and flow beat accent.** The accent of the place is optional — use it only if the
   voice is as lively, clear and natural as our best premade pairs. 015's shared-library pair (Stephen Davis
   F7n0VEnrij6y8mtpFPfu + Jade 13SMxgZX6Y3GVlBXWTE8) sounded robotic, and "Wonder review" came out as "wonder of you".
   Default: proven premade eleven_v3 voices (Jessica, Laura, Sarah, Chris, Liam, Eric, Brian, Charlie). A shared or
   accented voice is allowed only if its sample lines are as expressive as those (no flat reads, no slurred key words,
   level within 1.5 dB after audio2) — otherwise drop the accent. This overrides AUTOPILOT rule 5 and the News accent
   rule.
4. **Keep monitoring everything** each run: publish status of every post (main + extras), per-platform numbers, and the
   checks above on both cuts; push-notify Bidhan on any failure.

## BIDHAN 2026-12-03 (live) — TWO LENGTHS: TikTok 50–60 s, Instagram/Facebook/YouTube 30–45 s. READ FIRST
"For TikTok you can keep it at that but for others don't. You will have to do separately." Reason: every platform first
tests a post on ~200–300 strangers and only widens it when they watch to the end (LEARNINGS 2026-12-03); our 55–75 s
videos are watched 15–40 % through. TikTok keeps 50–60 s (Creator Rewards needs > 60 s later).
1. Every video run makes TWO renders from ONE ElevenLabs dialogue (no extra credits): the FULL cut (50–60 s) -> TikTok,
   and a SHORT cut (30–45 s) -> Instagram Reel, Facebook Reel, YouTube Short.
2. Write the script so the short cut is just the full cut minus 2–4 lines: mark them in script_NNN.json
   "short_drop": [i, ...] (side jokes / extra reactions, never the hook, the HOW, the verdict or the follow + teaser);
   the last line may be cropped to start at "Follow…" (drop the sign-off). Hook, follow line, teaser and END card stay.
3. Build: a second work dir with the kept l*.wav renumbered and "orig" in meta.json (see render_015.py: scenes keep their
   full-script numbers, dropped lines get no time) -> render, audio2, mux -> videos/NNN-slug-short.mp4. Same checks
   (edge band, words-vs-voice, voice levels, 30.0 ≤ duration ≤ 45.0).
4. Schedule TikTok with the full file and IG/FB/YT with the short file at the same time (still four single-network posts).
   Log both files and all four ids in LOG.md; compare skip rate / views of short vs full in LEARNINGS.md.


Faceless short-video channel: **natural wonders and mega-builds, and how they came to be.**
Owner: Bidhan. Goal: **US$500/month combined** across TikTok, Instagram, Facebook, YouTube.

## BIDHAN 2026-11-28 (live, evening) — 50–60 s + MAKE PEOPLE LOL (length now = TikTok only, see 2026-12-03 above)
"Videos should be between 50-60 seconds from now on. Learn from Orbit Gossip too. It should be funny, really fun, nice,
cool, makes you lol or giggle." — "except ones already made" (queued 010 v5, 011 v3, 012 v2 stay as they are).
1. **LENGTH 50–60 s total, including the follow line + closing card.** Script ≤ ~800 characters / ≤ 14 lines; END card
   2.5 s; retime --max-pause 0.3, tempo ≤ 1.05. Check: 50.0 ≤ duration ≤ 60.0 before posting. This replaces "61–75 s",
   "62–67 s" and "must exceed 60 s" everywhere below (trade-off accepted by Bidhan: TikTok Creator Rewards only pays on
   videos over 1 minute).
2. **The laugh is the point.** Target: a giggle every ~6–8 s (7+ laugh beats per video), built on a real sourced fact.
   Write the jokes FIRST, then fit the facts into them. Read each line and ask "would a friend snort at this?" — if
   not, rewrite or cut.
3. **Lessons from Orbit Gossip (adapt, never copy its formats, titles or lines):**
   - Personify the wonder: it has a dating profile, a hotel review, a bad attitude, a job interview, a complaint to
     the manager. Our own recurring bits: "Wonder Reviews" (star rating at the end), "the wonder's job interview",
     "customer complaints", "red flags / green flags" of a place.
   - Hooks the viewer answers in their head in 1 s: "Would you…?", "Real or fake:", a ridiculous true number.
   - Short personified titles for TikTok/Facebook ("Niagara Falls has trust issues"); searchable titles stay on YouTube.
   - First comment = would-you-rather with two concrete funny options.
   - Deadpan verdict / punchline as the final line ("One star. Would not visit.") → then the spoken follow line.
4. **Comedy toolkit (rotate):** rule of three with a twist in the third; understatement ("slightly damp"); the wonder
   answering back; mock-outrage reactor; a callback to the opening joke at the end; a meme beat on screen (own
   format) with a sound gag (record scratch, sad trombone, crowd "ooh"). Family-friendly, jokes about places and
   physics only.
6. **ENDING = FOLLOW + NEXT-VIDEO TEASER (Bidhan 2026-11-29; new videos only, never re-edit made ones).** The last
   spoken lines (~4–5 s, inside the 50–60 s) are, in the reactor's voice and in the joke's tone:
   "Follow How On Earth for more…" (or a close variant that names the channel) + a one-line tease of the NEXT video,
   e.g. "…next: the dam that has to be cooled with ice. You'll see." The closing card shows "FOLLOW HOW ON EARTH" +
   "NEXT: <3–5 word teaser>" (+ logo). To keep the promise true: each run picks the next topic (verified facts, passes
   the topic filter) and writes it in NEXT_TOPIC.md (topic, teaser line, date it will post). The next video run MUST
   make that topic (a big trend goes the day after instead, never instead of a teased topic). If plans change anyway,
   the teaser must have been generic enough to still be true.
5. **Cool + nice to look at:** fast cuts (new visual every 1.5–2.5 s), punchline words popping on screen, a reaction
   face of the wonder (simple drawn eyes/mouth on the real photo are fine — cartoon, not a real person).

## BIDHAN'S REVIEW 2026-11-28 (of 006 Empire State, posted 28 Nov) — overrides older rules where they clash (length: see section above)
"Ends abruptly — add 'Follow for…' to the end", "felt like it went on forever", "not funny / not fun to watch",
"comparisons were not relatable — don't compare unnecessarily", "I didn't want to follow it", "learn from Orbit Gossip but
don't copy it", "don't make videos for the entire week — every video comes with its lessons", "don't be boring".
1. **ONE VIDEO AT A TIME.** Never schedule a main video more than 2 days ahead. If the next free 10:00 slot is more than
   2 days away, the daily run does NOT make a new video: it re-checks the queued, unpublished videos against the newest
   lessons/feedback, fixes them (re-cut, outro, caption) and reports. Never edit a video that is already posted.
2. **ENDING:** the last spoken line is a follow line from the funny character ("…follow for more…"), then a 2.5–3 s
   closing card "FOLLOW FOR MORE" + logo; music fades over ≥2.5 s and an "outro" chord rings out (audio2 events
   "outro", events.json "music_fade"; render END ≥ 2.8). Check: no loud sound in the last 0.5 s. Old renders: outro.py.
3. **PACE:** total 50–60 s (changed the same evening, see section above), ≤ 14 lines, retime --max-pause 0.3, tempo up to 1.05. Every line must either
   move the HOW forward or get a laugh — cut the rest. Fewer facts, told better.
4. **COMPARISONS:** at most ONE per video, and only an instantly relatable everyday one (your fingernails, a kettle, a
   bathtub). No landmark-vs-landmark or area/height chains (Lake Michigan, Statue of Liberty, football fields, "taller
   than 3 X stacked"). Prefer a joke or a reaction to a comparison.
5. **FUN:** the reactor owns the punchlines (5+), a running gag that pays off at the end, and give the subject a
   personality (it misbehaves, has moods, "books" storms). Learn from Orbit Gossip's personification (Planet Reviews)
   but never copy its formats, titles or lines.

## SHARED ELEVENLABS CREDITS (Bidhan 2026-12-03: "Orbit is also working off the same credits")
How On Earth and Orbit Gossip share ONE 40,000/month pool (reset ~21st). Every video run, before tts_el.py: read
/v1/user/subscription; allowance = (character_limit − character_count − 1,500) / (2 × days to reset); write the script
to fit (≈ 650 chars incl. tags at 3 Dec). If even a trimmed script can't fit, use tts2.py (kokoro) and say so. Keep
ORBIT_GOSSIP_NOTES.md (shared lessons for the sister channel) up to date when a lesson applies to both channels.

## REAL SOUND EFFECTS (Bidhan 2026-12-03: "doesn't ElevenLabs give you access to real sounds?")
pipeline/sfx_el.py generates a reusable library of realistic sound effects ONCE with ElevenLabs Sound Effects (no human
voices/laughter) into pipeline/sfx/<kind>.wav; audio2.py plays those files instead of its synth when they exist, so
videos and extras reuse them with no per-video credits. Status 2026-12-03: DONE — Bidhan enabled Sound Effects + Music + History (read) on the key; 18 sounds made and
committed in pipeline/sfx/. Run `python sfx_el.py <kind>` only for a NEW kind a video needs. Add new kinds to LIB only when a video needs them.

## AUTOPILOT MODE — Bidhan 2026-11-23, valid until 2027 (READ FIRST; overrides older rules where they clash)
Bidhan will not review or add anything until 2027: no drafts, no approval, the channel runs itself. ElevenLabs credits
(Starter, 40,000 chars/month, resets ~21st) are reserved for the videos — keep each script ≤ ~1,200 characters incl.
tags; never generate samples or extra tests. Only push-notify him when something is broken or needs his account.
Theme stays: natural wonders and man-made wonders — the HOW.
**SEND THE FILES (Bidhan 2026-11-25, live — overrides "no files" in the task's opening line and the older rules
below):** every run, after scheduling, send Bidhan the finished main video with SendUserFile (status "proactive",
display "render", one-line caption: topic + posting time). Still never WAIT for his approval: schedule first, then
send. Extras (Stories, cards, carousels, long-form) are not sent unless he asks. Where the task still says "10:00 am"
(step 7), use the country-based posting time in rule 7 below (10:00 am stays the default for US and small-population
topics).

1. **Funny + relatable is now part of every video** ("everyone would love a good smile or a laugh"). At least two
   genuine laughs or relatable comparisons per video (dry understatement, absurd-but-true framing, everyday
   comparisons), always built on a REAL, sourced fact. Family-friendly; joke about the place/structure/physics, never
   about people, cultures, religions or accents; no stereotypes; no real public figures.
2. **Research the day first** (every run, before picking the topic): what is trending yesterday/today (news, Google
   Trends-style searches, YouTube/TikTok trending in the niche), and which occasions/festivals are coming in the next
   1-10 days. Tie the topic to them when it fits naturally, e.g. Christmas → Christmas Island's red crab migration /
   Rockefeller tree; New Year → Sydney Harbour Bridge fireworks engineering; Thanksgiving → Plymouth Rock?; Diwali →
   Golden Temple/Jaipur; Chinese New Year (6 Feb 2027) → Great Wall; Australia Day / India Republic Day (26 Jan);
   Ramadan/Eid → Sheikh Zayed Mosque/Petra; Valentine's → Taj Mahal; Holi; Easter → Easter Island. Avoid tragedies
   and political news even if trending. Note in LOG.md which trend/occasion (if any) the topic used.
2a. **TREND RADAR — be proactive (Bidhan 2026-11-24: "No GTA reference videos yet???? be more proactive with finding out
   what's trendy")**. EVERY run, before anything else, scan pop culture, not just news/holidays: big game launches
   (GTA 6 launched 19 Nov 2026 with a record $3.79B day one), movies/trailers, streaming shows, sports finals, viral
   searches, space launches, and what Shorts/TikTok creators in the niche are posting this week (search e.g. "trending
   this week", "biggest launch this week", "<month> releases"). Ask: is there a REAL wonder/structure/place behind it?
   (game/movie locations -> the real place; e.g. GTA 6 Leonida = Florida: Bahia Honda/Seven Mile Bridge, Everglades,
   Miami's man-made islands, Florida Keys reef.) **48-hour rule:** when a big trend fits, make it NOW: it bumps the
   planned topic (even an already-scheduled post; move that one to the next free day and log it). Never use game/movie
   footage, logos, fonts, characters or look-alike art; only real imagery of the real place + our own graphics; the
   title may name the game/show (nominative, e.g. "the real bridge from GTA 6"). Keep the video about the HOW. Note the
   trend in LOG.md and how the post did in LEARNINGS.md so we learn whether trend videos beat evergreen ones.
3. **Watch what works on big channels**: once a week skim what popular Shorts channels in the niche post (format,
   hook, length, humour, posting cadence) and what stalls; write 3 bullets in LEARNINGS.md. Research 2026-11-23
   (vidIQ, Metricool 2026 study of 799,718 videos): the Shorts feed gives >61% of views; the "viewed vs swiped away"
   ratio on the seed audience decides promotion; average Shorts view duration fell to ~16 s, so the payoff must be
   promised in frame 1 (3-7 word on-screen hook + 5-10 word spoken hook, one promise); 13 s and ~60 s Shorts
   performed best; curiosity / "did you know" / comparison / revelation hooks; 1-5 relevant hashtags.
4. **Formats rotate (see "No formula scripts")**, plus two WEEKLY shows:
   - **Fridays: "How On Earth News"** — deadpan British newsreader (ElevenLabs Daniel onwK4e9ZLuTAKqWW03F9) + British
     field reporter (Alice Xb7hH8MSUJpSbSDYk0k2, or George / Lily), slightly QUIRKIER and SLOWER: tts_el.py
     "model": "per_line" (keeps the accent) + "speed": 0.9. News ident at start and end (audio2 events news_open /
     news_close, voice_offset 1.4 s), music_style "news", broadcast graphics (bug, LIVE, fact ticker with sources,
     BREAKING lower thirds, name straps), sign-off "This is <reporter>, for How On Earth News, <place>". Reference:
     pipeline/sample_newsdesk_v3.py (Bidhan approved this sample). Our own invented brand — no BBC name/logo/look.
   - **Tuesdays: "How On Earth Weather"** — American weather presenter (e.g. Eric / Roger / Brian) giving an absurd-but-
     true "forecast" for a wonder (e.g. "Antarctica: 100% chance of ice, for the next 30 million years").
   - Other days: the rotating structures, voices per the daily rotation.
4a. **Creative freedom (Bidhan 2026-11-23: "countless opportunities and room for creativity… you're the manager
   now")**: keep inventing formats and test them against the analytics. Ideas in the pool: **stand-up comedy set**
   (a comedian character on a small stage with a mic and spotlight, doing a tight bit about a wonder — real facts as
   the punchlines, light "audience" reactions synthesised in audio2, no canned laugh-track recordings), nature-doc
   parody narrator, tour guide who keeps getting the scale wrong, "the wonder reviews itself" (first person), game
   show / quiz, courtroom ("the case of the shrinking glacier"), cooking-show recipe for a canyon, sports commentary of
   a slow geological race. Also **"Press the button"** (from a reference video Bidhan liked, 2026-11-23): a big red button
   "Press to run the world without <the Panama Canal / the Suez Canal / Hoover Dam / bees / the Gulf Stream>" and a
   quick-fire chain of real consequences, shown with real footage + our graphics (never realistic AI people). Same rules apply: real sourced facts, brand-safe, jokes about places and physics only, and
   log the format in LOG.md so its numbers can be compared.
4b. **Avatars (Bidhan 2026-11-23: "keep the avatars if they are free … you're the manager now")**: our own cartoon
   hosts from pipeline/avatar.py are free and may be used whenever they help — the manager (each run) decides. Never
   paid or realistic AI avatars. Give them a setting that fits the format: a news desk for the News anchor, a
   reporter with a microphone on location, a weather map for the Weather presenter, hard hats on a construction site
   for mega-builds, field gear at a natural wonder. Keep them small (corner or lower third) so the real footage stays
   the star; vary their look and the cast every video (new CAST entries are fine), matching the day's voices.
5. **Accent follows the country of the topic — OPTIONAL since 2026-12-05 (see top: energy/clarity/flow beat accent)** (real native-accent voices, never a put-on accent): Australia/NZ →
   Australian (premade Charlie IKne3meq5aSn9XLyUdCD; shared library e.g. Emma 56bWURjYFHyYyVf490Dp / Arabella
   aEO01A4wXwd1O8GPgGlF), India → Indian (shared e.g. Ruhaan siw1N9V8LmYeEWKyWBxv, Monika Sogam 2zRM7PkgwBPiau2jvVXc,
   Ranbir 2iAXJEMO2o0PqUHzvZwQ), UK → British (Daniel, George, Alice, Lily), USA → American. Shared voices must be
   added first (POST /v1/voices/add/{public_owner_id}/{voice_id}, free; 10 slots, 1 used on 2026-11-23); find them
   with GET /v1/shared-voices?accent=<x>&language=en. Use "model": "per_line" for accented voices.
6. **Music follows the place** (audio2.py events.json "music_style", all original synthesis): India / Taj Mahal /
   Central Asia → "sufi" (drone + raga-style phrases + tabla-like drums); Egypt / Middle East / North Africa →
   "arabic" (maqam Hijaz phrases + darbuka); news → "news"; Christmas/holidays → "festive"; Latin America → "latin";
   China/Japan/Korea → "eastasia"; otherwise "default" with a new key/tempo.
7. **Posting time follows the country's evening** (main post; Stories 1-2 min later; still ONE main post per day,
   never in the past, never two in the same day — check getScheduledPosts):
   USA/Canada, and any place with a small population or no big home audience → 10:00 Sydney (6 pm ET / 3 pm PT);
   Australia/NZ → 19:00 Sydney; India/South Asia → 00:30 Sydney (7 pm IST); UK/Europe → 06:00 Sydney (7 pm GMT);
   Middle East/Egypt → 04:00 Sydney (7 pm Cairo); East Asia → 21:00 Sydney (7 pm Tokyo); Latin America → 09:00 Sydney.
   (Summer-time shifts: re-check offsets in March/April and October.)

## Standing rules from Bidhan, 2026-11-24 (live)
- **Never wait for Bidhan's go-ahead** on any video: make it, schedule it, log it. Then **send him the finished video**
  with SendUserFile (changed 2026-11-25: he wants to see each video; see AUTOPILOT MODE). Push-notify only on problems.
- **Hashtags per platform** (whatever works on each, but never unrelated to the video). So the 10:00 "main post" is now
  FOUR single-network posts at the same time (Metricool has one shared text per post), each with its own caption and tags:
  - TikTok: short punchy caption + 5–6 tags: 3–4 topic tags + #fyp + #howonearth (add a trend tag like #gta6 when relevant).
  - Instagram: full caption + credits + 5–6 tags: topic tags + #reels + #howonearth; first comment = engagement question.
  - Facebook: full caption + credits + 5–6 tags: topic tags + #facebookreels + #howonearth; first comment as IG.
  - YouTube: #shorts first + 3–4 topic tags + #howonearth in the text; "#shorts" in the title; searchable tags list.
  The "is a main post already scheduled at 10:00?" check now means: any non-draft Reel/short/TikTok post at that time.
  Log all four post ids in LOG.md. Stories (IG+FB) stay one post each at 10:01/10:02.
- **CROSS-LINKS in every post (Bidhan 2026-11-27: "add icons and links of other accounts in each account")** — every
  main post (and the weekly long-form) ends with the OTHER three accounts, emoji as icons (🎵 TikTok, 📸 Instagram,
  ▶️ YouTube, 📘 Facebook):
  - Facebook + YouTube (links are clickable): "🌍 Follow How On Earth everywhere:" + one line per other account with
    its full URL (TikTok https://www.tiktok.com/@the.how.on.earth · Instagram https://www.instagram.com/thehowonearth/ ·
    YouTube https://www.youtube.com/@thehowonearth · Facebook https://www.facebook.com/1474038465792135).
  - Instagram (caption links are not clickable): "🌍 Also on 🎵 TikTok @the.how.on.earth · ▶️ YouTube @thehowonearth ·
    📘 Facebook: How On Earth (links in bio)".
  - TikTok (short caption): append " | 📸 Instagram + ▶️ YouTube: @thehowonearth".
  Profile bios/links can't be edited through Metricool: Bidhan adds them in each app (see LOG 2026-11-27 note).

## SISTER CHANNEL + FOLLOWER GROWTH (Bidhan 2026-11-26/27 — live, every run)
**Cross-promotion with Orbit Gossip** (Bidhan's new space-comedy channel; Metricool brand 8377975 — NEVER post How On
Earth content to it, and never post Orbit Gossip content to How On Earth's brand 8221611):
- Occasionally — about twice a week, never daily — How On Earth promotes Orbit Gossip and Orbit Gossip promotes How On
  Earth. **Same platform only:** Facebook → Orbit Gossip Facebook Page (facebook.com/profile.php?id=61597052756928),
  Instagram → @orbit.gossip, TikTok → @orbit.gossip, YouTube → @orbitgossip. Never send a Facebook viewer to TikTok, etc.
- Form: ONE caption line or the Instagram/Facebook first comment, e.g. "Love wild space facts too? 🪐 Follow
  @orbit.gossip". Never a whole video, never inside the voiceover. Pick a space-adjacent video when possible.
- Log the date and platforms in LOG.md ("cross-promo: …") so it stays ~2x/week.

**Why so few followers (12 YouTube subscribers at 2026-11-26 despite good views) — fix, from the next video:**
- SERIES: give every video a recurring series name on screen and in the title/caption ("Impossible Builds #7",
  "Earth's Weirdest Places #3", "How On Earth News" Fridays). Shorts in a named series convert to followers far better
  than one-offs. Keep the series list in LOG.md and rotate them.
- END PROMISE: last 3–5 s = a concrete reason to follow, e.g. "Tomorrow: the dam that holds back an ocean — follow so
  you don't miss it." Never ask to follow/subscribe in the first 3 s.
- RECURRING CAST: voices still change, but keep ONE recurring character/role per series (e.g. the same sceptical
  "reactor" persona name) so viewers recognise the show.
- PINNED COMMENT: on YouTube and Facebook, the first/pinned comment points to the series playlist or the weekly
  long-form compilation (long videos convert ~10x better and count toward watch hours).
- Track follower gain per video (Metricool) in LEARNINGS.md and say in the run message which series converts best.

## Channel mission (Bidhan's own words, 2026-11-20)
Bidhan is a civil engineer who has always been fascinated by how things work — big designs, big buildings — and equally by geography and geology: how natural landscapes came about. He believes people are more interested in the **HOW** than the what/why. The channel should become a platform for like-minded, curious people. "Nothing fancy" — daily, educational, accurate. Every video must answer a clear "how did this come about / how does this work" question, about either a natural landscape or a great human-made structure. Entertainment hooks serve the education, never replace it.
**Topic filter (Bidhan, 2026-11-20): a topic is used ONLY if it passes all three:**
1. **Viral-friendly** — a famous or visually stunning subject most people recognise, with a surprising "wait, what?" fact that works as a 1.5 s hook and makes people share or comment.
2. **Good for monetisation** — appeals to high-value audiences (US/UK/AU/CA adults), fits the 61–75 s format, and links naturally to sponsors/affiliates (travel and tours, learning apps, STEM kits, tools, documentaries).
3. **Ad-friendly** — brand-safe: no disasters with deaths as the focus, no war, politics, religion disputes, tragedy, gore or controversy; family-friendly wording.
If a topic fails any one of these, pick another. Note in LOG.md for each video one line on why it passed.

## Accounts
- Metricool brand: blogId `8221611`, timezone Australia/Sydney. **Plan: Starter 5 (up to 5 brands, unlimited publishing under fair use), annual, bought by Bidhan 2026-11-26 (~AUD 360/yr).** The free plan (20 published network-posts/month) is gone, so daily video + extras are fine; up to 4 more channels fit as extra brands. Connected: facebook (How On Earth Page), instagram (@thehowonearth), tiktok (@the.how.on.earth — handle changed from @how.on.earth7, confirmed by Bidhan's screenshot 2026-11-23; display name How On Earth 🌍, personal account — keep personal for Creator Rewards), youtube.
- Public profile links: TikTok https://www.tiktok.com/@the.how.on.earth · Instagram https://www.instagram.com/thehowonearth/ · Facebook https://www.facebook.com/1474038465792135 · YouTube https://www.youtube.com/@thehowonearth (handle @thehowonearth)
- Video hosting: this repo. Public raw URL pattern:
  `https://raw.githubusercontent.com/beedangsb123/how-on-earth-videos/main/videos/<file>.mp4`
- Log of every video: `LOG.md`. Lessons from analytics: `LEARNINGS.md`.

## Video spec
- 1080×1920, 30 fps, H.264 CRF 18, AAC. **50–60 s** (Bidhan 2026-11-28; was 61–75 s).
- Voiceover: kokoro-onnx (models from github.com/thewh1teagle/kokoro-onnx releases `model-files-v1.0`), voice `am_michael`. Spell tricky names phonetically for TTS, correct spelling in captions.
- Background music: original synth (pipeline/music.py), ducked under voice. Never use copyrighted music.
- Burnt-in captions in the safe zone: y≈1300–1500, max width 860 px. Keep anything important out of: top 180 px, bottom 400 px, right 160 px (platform UI).
- Brand: night-to-dawn palette — navy #0B1026, #1B2B5C, blue #3E5C9A, orange #F28C38, gold #FFC857. Poppins Bold (Montserrat for ṉ ṟ ṯ). Small "HOW ON EARTH?" badge top. End card with logo + "FOLLOW".

## Bidhan's feedback on video 002 (2026-11-20, clarified the same day)
Video 002 (pure animation) "doesn't sound interesting and doesn't have any stock images or real-world videos". Do better.
1. **Real photos/footage are the PREFERENCE (not mandatory).** Where good free-licence material exists, make it the main visual (Ken Burns motion) with our animated labels, arrows, counters, cross-sections and x-rays on top; use animation for what no photo can show (inside a structure, deep time, processes). Find media with `pipeline/fetch_media.py` (Wikimedia Commons PD/CC0/CC BY/CC BY-SA + NASA). US-government archives (NARA, USBR, NPS, NASA) are public domain and full of construction photos. Avoid close-up faces, logos and Indigenous sacred-site close-ups. Credit CC BY/BY-SA authors in the caption.
2. **Globe zoom = a suggestion, not a rule.** Use `pipeline/globe.py` (spin + zoom from space, `handoff()` iris into a real aerial photo, `project()`-style lat/lon overlays for routes/comparisons) when it looks cool and helps show WHERE or HOW BIG — skip it when it doesn't.
3. **Voices: a MAN and a WOMAN in every video, as a conversation** (Bidhan 2026-11-21; replaces "one voice, alternating"). Two hosts trading lines: one asks/reacts ("Wait — a hundred and twenty-five years?"), the other explains; quick back-and-forth in the hook and at the reveals, longer explaining lines in between. Natural, lively, friendly — like two curious friends, not a lecture. Alternate who opens the video each day. Use `tts2.py` two-voice mode ("voices": {"M": …, "F": …} + speaker per line + an emotion preset per line). Defaults: man am_michael (or am_fenrir/am_puck if livelier), woman af_heart (or af_bella). Captions: tint or tag per speaker (e.g. woman's lines with a small gold dot, man's with a blue dot) so viewers can follow. Keep gaps between speakers short (0.1–0.2 s) so it feels like a real conversation.
4. **Sound interesting**: script as a story — shock-number hook → the PROBLEM (stakes) → why it seemed impossible → the clever HOW → payoff twist → loop line. Short punchy sentences, "you" framing, vivid comparisons, a "wait, what?" every ~15 s. Cut flat linking lines.
5. Hook shot = the most striking image of the subject (real photo if available) + ≤6-word claim.
6. ~~Send Bidhan the finished video file every run~~ — SUPERSEDED 2026-11-23 by AUTOPILOT MODE: no drafts or files needed until 2027; notify only on problems.
7. **Channel badge v2** (Bidhan: "make the How On Earth icon more attractive"): use `badge(c, t)` from engine.py (glossy navy pill, gold rim, spinning mini-globe with orbit, HOW ON white + EARTH? gold, light sweep every 4 s; pass the global time so it animates) and `end_card_logo()` for the end card (pulsing halo + rotating gold arcs). Keep improving it if it still looks plain.
Reference builds: `pipeline/render_003.py` (Old Faithful: real footage via `clips.py`, photos via `photo.py`, animated cross-section, two-host speaker captions, `source_tag`, audio2 args `pad transpose bpm`); `pipeline/render_002b.py` (Hoover Dam remake: real aerials + NARA/USBR archival photos with sepia/grain, globe zoom, thermal-camera tint on photos, globe route SF→NY).

## Bidhan's feedback on video 003 (2026-11-21) — EMOTION + a stronger HOOK (mandatory from video 004)
Video 003 (Old Faithful) was "fine", but the voices sounded neutral and the hook didn't land.
1. **Voices must show emotion — never a flat read.** Give EVERY script line an emotion preset as its 4th element in
   script_NNN.json (tts2.py v3): `urgent` (the hook), `surprised` ("Wait — WHAT?!"), `excited`, `curious` (questions),
   `awe` (slow, low: the big reveal), `playful`, `serious`; or a dict {"speed", "pitch", "gain"}. Never more than 2
   `neutral` lines in a row. Write for emotion too: real reactions and interjections ("No way.", "Hold on —",
   "That's insane!", "Okay, that's actually terrifying"), exclamation marks, a laugh-line or banter once per video, the
   asker genuinely stunned at each reveal, the explainer clearly loving the topic. Try livelier voices (am_puck,
   am_fenrir, af_bella, af_nicole) and pick by listening-proxy: the one whose test lines differ most in pace and pitch.
2. **Hook = the most shocking concrete thing, instantly visual, no context needed.** A myth/negation ("X has never
   done Y") needs the viewer to already care, so it is weak. Instead lead with a surprising physical fact, number or
   danger the first frame can SHOW, with stakes or a "you" angle, e.g. "There's a car-sized cave under this geyser."
   / "This bridge grows 18 cm every summer." / "You could stand inside this pipe — it carries a whole river."
   Process every run: write 5 candidate hooks, score each 1–5 on (surprise, visual on frame 1, curiosity gap, ≤9
   words), use the best, and note the runner-up in LOG.md. Line 2 = the other host's emotional reaction
   ("Wait — a CAVE?!"), line 3 opens the loop. The hook frame shows the shocking thing itself (photo + drawn overlay,
   e.g. an x-ray cut-away revealing the cave), with ≤6 words of on-screen text.

## NARRATOR + ACCENTS (Bidhan 2026-12-14 — overrides every older voice rule where they differ). READ FIRST
1. Bidhan loves a DRY BRITISH DEADPAN narrator; his pick was "Jacob L. - Refined British RP Narrator"
   (7ahkIZrXQjsr8oMmF6z2, eleven_v4) for the 2026-12-15 run only. **On 2026-12-15 the API answered 403 "Voice has been
   disabled by the owner" for both eleven_v4 and eleven_v3**, so 028 uses the closest working voice: premade Daniel
   (British, onwK4e9ZLuTAKqWW03F9, hook audition 11.4 st vs George 9.1 st). Try Jacob again only occasionally.
2. From the 2026-12-16 run: VARY the narrator between videos, choosing a voice that suits the topic (never the previous one).
3. Do NOT make the voices sound Indian in every video: mix accents (British, American, Australian, others); an
   Indian-accented voice only now and then.
4. (Replaced 2027-01-01) "How on Earth?" only after an unbelievable fact, see the top section. It used to close every video.
5. The second voice = short funny reactions only.
6. eleven_v4 works in Text-to-Dialogue: script "model_id": "eleven_v4" (tts_el.py falls back to eleven_v3 if rejected).
   Useful inline tags: [dramatic], [deadpan], [beat], [laughs softly].
   Narrators so far: 028 Daniel (British) · 029 Charlie (Australian) · 030 Roger (American) · 031 Alice (British woman,
   premade Xb7hH8MSUJpSbSDYk0k2, hook audition 14.1 st vs Joseph 10.4) · 032 Hugh (Scottish storyteller, shared
   y6p0SvBlfEe2MH4XN7BP, 20.2 st vs Peter (Irish) 9.3) · 033 Eric (American, premade cjVigY5qzO86Huf0OWal, 9.4 st vs
   Brian 9.3; reactor Sarah 12.3 vs Jessica 9.7) · 034 Jess (Australian woman, shared ys3XeJJA4ArWMhRpcX1D, 10.4 st vs
   Emma 6.9; reactor Liam) · 035 Bill (American, premade pqHfZKP75CvOlQylNhV4, 23.7 st vs George 10.9; reactor Jessica
   12.4 st) · 036 Brian (American, premade nPczCjzI2devNBz1zQrb, 19.9 st vs George 11.6; reactor Lily (British, pFZP5JQG7iQjIQuC4Bku) 14.0 st)
   · 037 George (British, premade JBFqnCBsd6RMkjVDRZzb, 11.5 st vs Flynn (Irish, shared 2WvAXMgrakBkapSmnlv7) 8.9; reactor
   Laura (American, FGY2WhTYpPnrIDTdsKH5) 12.0 st) · 038 Patrick (Irish, shared qwaVDEGNsBllYcZO1ZOJ, 20.4 st vs Sekou (South African,
   shared ddNwxTGW1Qc7ZuSevaHF) 13.4; reactor Jessica) · 039 Sekou (South African, shared
   ddNwxTGW1Qc7ZuSevaHF, 13.4 st on 038's audition; reactor Sarah (American, EXAVITQu4vr4xnSDxMaL)) · 040 Callum (premade N2lVS1w4EtoT3dr4eOWO, solo) · 041 Charlie (Australian, premade IKne3meq5aSn9XLyUdCD; reactor Laura) · 042 George (British, 18.1 st; reactor Jessica; narrator
   also says the follow line) · 043 Brian (American, premade nPczCjzI2devNBz1zQrb; reactor Sarah EXAVITQu4vr4xnSDxMaL; pair audition 13.4/22.9 st vs Bill+Laura) · 044 Charlie (Australian, IKne3meq5aSn9XLyUdCD; reactor Laura; proven pair, no audition) · 045 Bill (American, pqHfZKP75CvOlQylNhV4; solo, stability 0.5) · 046 Eric (American, cjVigY5qzO86Huf0OWal; reactor Jessica, stability 0.5) -> 047: not Eric, Bill or Charlie, reactor not Jessica or Laura (e.g. Roger or Brian + Sarah or Lily).
7. Visuals stay real photos and footage — never Blender/CGI landscapes (Bidhan 2026-12-14: they looked fake). Real old
   engravings/museum pieces count as real imagery and can carry a whole video (render_028.py eng()). Real measured
   maps do too: pipeline/seamap.py (029) = NASA satellite colour + real sea-floor heights with a movable sea level.
   pipeline/icemap.py (031) = NASA Blue Marble (polar, GIBS EPSG:3031) peeled off the REAL Bedmap3 bed (rock under the ice).
   pipeline/mesomap.py (032) = NASA GIBS Blue Marble satellite map of ANY region (EPSG:3857) with pins/routes in lon/lat.
   pipeline/profile.py (039) = a REAL measured cross-section along any line (AWS Terrain Tiles: SRTM / ETOPO1 / GMRT) — drop one
   real place into another to scale (Everest into the Challenger Deep); label official numbers + the vertical exaggeration.
   pipeline/pacmap.py (033) = seamap generalised: any zoom, any box (also across the date line), ONE drainable basin from a
   lon/lat outline — the whole Pacific at Z5 + Z8 close-ups (Hawaii, Mariana Trench). Sacred mountains (Mauna Kea): map data
   only, never personified; the joke goes on the reactor's own life.
   DVIDS (dvidshub.net, US military incl. the Army Corps of Engineers) = public-domain archive photos that still download
   when Wikimedia answers 429 (035: the real 1969 dry American Falls). Check every stock photo for brand logos before use.

## VOICES = ElevenLabs (Bidhan 2026-11-21, Starter plan, 40,000 characters/month ≈ 1 video/day)
- Default engine: `pipeline/tts_el.py` (ElevenLabs Text-to-Dialogue, model eleven_v3) — the whole conversation in ONE call,
  so turn-taking and question intonation sound natural. **M = Bidhan's own voice "Bidhan"** (LERny3t2s1OQcjLCatHn since 2026-11-22; tts_el.py picks the newest
  personal voice named "Bidhan…" automatically, so retrained versions are used without code changes; Chris
  iP95p4xoKVk53GoZ742B is the backup) and **F = Jessica** (cgSgspJ2msm6clMCkdW9, playful, bright, warm). Same script JSON as tts2;
  the emotion preset becomes a v3 audio tag ([excited], [curious], [surprised], [amazed], [playful]); you may also
  put tags inside the text ("[laughs]", "[whispers]") — sparingly, max ~4 per video.
- tts_el.py cuts the dialogue into l{i}.wav WITH a short natural pause after each line (long v3 pauses are tightened),
  so render with PAD = 0 and run `audio2.py 0 <transpose> <bpm>`. It also saves dialogue.json (re-cut free with --reuse)
  and per-word timestamps in meta.json → ALWAYS pass `words=meta[i]["words"]` to captions() so subtitles appear exactly
  when each word is spoken (Bidhan 2026-11-21: delayed subtitles look unprofessional). Write captions with the same
  number of words as the spoken line ("fifteen-storey" ↔ "15-STOREY").
- Bidhan's clone speaks a bit slower: aim for ≤ ~1,000 characters of script so the video stays ≤ 75 s without
  speeding up the audio.
- Keep each script ≤ ~1,100 characters (credits). tts_el.py checks credits first; if the API fails or credits are
  low (exit code 2), fall back to tts2.py (kokoro) and tell Bidhan.
- The API key is in the daily task's private instructions → write it to /home/claude/.elevenlabs_key (chmod 600).
  NEVER commit it, print it, or put it in any file in this repo (the repo is public).
- api.elevenlabs.io is on the network allowlist (added by Bidhan 2026-11-21).

## NEW VOICES EVERY DAY + a fresh look (Bidhan 2026-11-23 — overrides "M = Bidhan's own voice" above)
Bidhan reviewed 005 v1: "the animations don't look great and look the same as the last one", and asked for different
ElevenLabs characters — the FEMALE is excited and curious (she asks), the MALE answers the questions — and
"different characters every day".
- Voices: use a DIFFERENT male + female pair every video (set "voices": {"M": {"el": id}, "F": {"el": id}} in
  script_NNN.json — tts_el.py uses them). Never repeat the previous video's pair. Rotation (premade, American unless
  noted), go down the list and log the pair in LOG.md:
  005 Brian nPczCjzI2devNBz1zQrb + Laura FGY2WhTYpPnrIDTdsKH5 · 006 Eric cjVigY5qzO86Huf0OWal + Jessica cgSgspJ2msm6clMCkdW9 ·
  007 Liam TX3LPaxmHKxFdv7VOQHJ + Sarah EXAVITQu4vr4xnSDxMaL · 008 Roger CwhRBWXzGAHq8TQ4Fs17 + Matilda XrExE9yKIg1WjnnlVkGX ·
  009 Will bIHbv24MWmeRgasZH58o + Bella hpp4J3VqNfWAUOO0d1Us · 010 Chris iP95p4xoKVk53GoZ742B + Laura · 011 Bill
  pqHfZKP75CvOlQylNhV4 + Jessica · 012 Charlie (Australian) IKne3meq5aSn9XLyUdCD + Sarah — then start again. (Bidhan's own
  cloned voice is no longer the default; use it only if he asks.)
- Emotion: female lines mostly `excited` / `curious` (genuine, not shouty); male lines `warm`, `matter_of_fact`,
  `intrigued`, one `playful`. The man usually delivers the hook; she reacts.
- Look: never reuse the previous video's visual language. Rotate per video: headline style (engine.ribbon vs pop_text
  vs others), accent colour (engine.CAP_ACCENT), transition (engine.whip vs wipe vs others), and the explainer style.
  Prefer REAL imagery with annotations on top (satellite/astronaut photos via a Sat-style view + neon_path,
  ring_marker, leader-line tags) and photo-textured 3-D block diagrams over flat cartoon fills. Reference:
  pipeline/render_005.py (look v3: NASA globe -> ASTER -> ISS continuous zoom, cyan ribbons, whip-pans).

## LESS ROBOTIC, DELIBERATELY FUNNY VOICES (Bidhan 2026-11-25 — "some expressions sound so robotic"; loved the news anchor's humour)
Causes found in our pipeline and the fixes (apply from the next video):
- **per_line + speed 0.9 (news) = robotic.** Each line was generated alone with eleven_multilingual_v2 (no context,
  no tags) and slowed down. Use eleven_v3 text-to-dialogue for ALL formats incl. the news, never "speed" < 1.0.
- **A tag on every line = forced.** Only real v3 tags, only where they fit, max ~1 per line and many lines with none:
  [deadpan] [sarcastic] [sighs] [laughs] [whispers] [mischievously] [curious] [excited] [surprised]. Avoid invented
  ones ([matter-of-fact], [warmly], [intrigued]) — they are read literally or ignored.
- **Pass "settings": {"stability": 0.0} (v3 "Creative")** in the dialogue call for more expressive delivery.
- **Don't squash timing.** tighten() max_gap 0.25 s kills comic pauses; keep up to ~0.6 s inside lines that have an
  ellipsis or a [sighs]/[pause] beat. Punctuation is direction: "..." = beat, "—" = cut-off, short sentences.
- **Write ironic comedy, not facts read aloud:** over-polite understatement, a fake-serious build-up then a flat
  punchline, the reporter visibly unimpressed, rhetorical questions, the anchor's dry one-word replies ("And?",
  "Riveting."). Real sourced facts stay the punchlines. Original jokes only (never copy a creator's bits).
- **Voices:** shared-library voices work directly by voice_id with our key (no need to add them; the key lacks
  voices_write anyway). Candidates tested 2026-11-25 (samples sent to Bidhan): A British — Stephen Davis
  F7n0VEnrij6y8mtpFPfu (upbeat, subtly sarcastic) + Beth zH7TN9vEZAsEway9xWev (playful); B American — Drew
  lCfIptVKzlPoj4vLmTLz (deadpan, sarcasm) + Hazel YyqkX0AHv8W5D1vxG9lR (warm, natural humour); C Riley
  99Hm6N8psCBzc1JwEVR2 (polished anchor) + Drew. Use Bidhan's pick for the News; rotate the rest in daily videos.

## FUN FIRST + CLEAN AUDIO (Bidhan 2026-11-25 on 010 v1: "missing words", "not excited at all, boring", "subtitles do not
sync", "there is no fun in this video, not in the content, not in expression")
- **Fun is the content, not decoration.** Every video needs a running comic engine: one character who reacts BIG (laughs,
  disbelief, sarcasm) and gets the punchlines, roughly one laugh line every ~8-10 s, and a callback at the end (010 v3:
  "spare noses?", "Dynamited out of the group photo. That's cold.", "Gold? Please say gold.", "So the treasure... is
  homework."). Give the reactor at least 5 lines; don't let one host explain for 4 lines in a row. Facts can be delivered
  INSIDE a joke or a shocked reaction ("You blasted ninety percent of a face... with dynamite?!").
- **Voices with energy:** pick lively voices (Laura, Jessica, Chris, Liam…), avoid deadpan-only pairs (Drew + Hazel sounded
  flat to Bidhan). Use real v3 tags where they fit: [laughs] [excited] [surprised] [sarcastic] [whispers] [sighs]
  [mischievously]; exclamation marks on genuinely fun lines. stability 0.0 (Creative).
- **Audio cutting (tts_el.py rewritten 2026-11-25):** words are assigned to lines by character index; no edits inside a
  line; boundaries move to the first real silence after v3's (early) segment end — this fixed clipped line endings
  ("missing words") and caption drift. A throwaway last input absorbs v3's habit of truncating the final line. If the
  run prints "line N ends while the voice is still loud", regenerate that line alone (TTS eleven_v3) before rendering.
  Use "tempo" (≤ 1.08, atempo) only to land under 75 s.
- **Visual beats follow the voice:** in renders use wt(line, "word") (render_010.py) for every reveal, stamp, blast and
  counter instead of hard-coded seconds.
- **ASR LINE CUT + VERIFY (added 2026-11-30, video 013):** after tts_el.py ALWAYS run `cut_asr.py script.json` (local
  faster-whisper re-cuts the lines from what is actually spoken — tts_el's cut drifted on 013 and lost the teaser's last
  words), then retime.py, then `trim_words.py --asr [--drop i] [--safe i]` if still over 60 s, then check_words.py AND
  `cut_asr.py --verify` (every line's recognised text must contain all its words; accented names like "Taudaha" may be
  heard differently — that's fine). Shared voices speak slower than premade ones: budget ~12 chars/s before retime.
- **trim_words.py upgrades (2026-12-02, video 015):** `--silence s` (shortens only truly silent runs) and `--tempo k`
  (ASR-safe speed-up) — use them instead of retime's pause cut/tempo when retime clips soft line endings; whisper words
  < 0.06 s long are treated as unsure (gaps beside them are never cut). Then `retime.py --max-pause 99` only re-aligns
  the caption words; always finish with `cut_asr.py --verify` + check_words.py.
- **016 chain (2026-12-03):** tts_el -> cut_asr (now cuts at the longest true silence) -> [add_line.py if under 50 s: one
  extra line, ~60 credits] -> trim_words --asr --max-gap 0.3 --silence 0.3 -> realign_asr.py --gap 0.22 (word times from
  whisper on each final line + per-line lead-silence trim; replaces retime --max-pause 99) -> check_words PASS + cut_asr --verify.
- **EQUAL VOICE LEVELS (Bidhan 2026-12-03: "the boy's sound is lesser than the girl's"):** audio2.py levels every line to
  the same perceived loudness; after mixing, check male vs female active-speech level in mix.wav differs by < 1.5 dB.
- **Check before posting:** words-vs-energy check (every caption word has voice under it), no line ending loud, then
  send Bidhan the video. Since 2026-11-26: after tts_el.py ALWAYS run `retime.py --max-pause 0.38 [--tempo k]` (re-aligns
  v3 word times to the real voice — they were up to 0.8 s early — and trims long pauses), then `check_words.py` must PASS.

## No formula scripts (Bidhan 2026-11-23: "why does she have to say wait every time", "same script in every file")
- BANNED as a reaction opener: "Wait", "Hang on", "Hold on", "No way", "Okay, tell me", "Wait, what?". Never reuse a
  reaction phrase used in the last 3 videos (check script_NNN.json files before writing).
- Change the STRUCTURE every video, not just the topic. Rotate: two-host Q&A · one narrator + one interrupting
  sceptic · news-desk parody (British anchor + field reporter) · "walk-through" told as a tour on location ·
  countdown/list · myth-vs-fact quiz where the viewer guesses · first-person story of the place/structure. Never two
  videos in a row with the same structure, the same hook pattern, or the woman always asking / man always answering.
- Try a different option every video (voices, structure, look, music) and log which one was used in LOG.md so the
  analytics can compare them.

## Emotion must FIT the line (Bidhan 2026-11-22)
Bidhan likes the dramatic ElevenLabs v3 tone (his reference: the "new Bidhan voice test" clip) but NOT drama
pasted onto ordinary facts — e.g. "a cave the size of a car" was delivered like a shocking/trolling reveal, which it
isn't. Rules:
- Choose each line's emotion from what it actually says. Plain information → `neutral`, `matter_of_fact`, `warm` or
  `intrigued` (a hint of wonder). Questions → `curious`. Save `excited` / `surprised` / `awe` for 2–3 genuinely
  surprising beats per video (the biggest reveal, the twist, the payoff) — never on every line, never on the hook by
  default.
- The hook should sound intriguing and confident ("here's something you didn't know"), not shouted.
- Reactions from the other host carry most of the surprise; the explainer stays relaxed and sure of himself.
- Avoid exclamation marks on lines that aren't truly exciting (v3 exaggerates them).
- Keep the v3 conversation mode and default settings (Bidhan liked them); no speed-up of his voice.

## Bidhan's review of the 003 remake (2026-11-21) — mandatory
1. **Questions must SOUND like questions.** kokoro reads "A cave?" flat, like a statement. Until a better voice engine
   is in place: keep questions very short, start them with a question word or "wait/so/really", and in tts2.py raise
   the pitch over the last ~0.4 s of every line ending in "?" (+2 to +3 semitones, smooth ramp). Check by ear-proxy:
   compare pitch of the last 0.4 s vs the rest (should be clearly higher).
2. **No speaker dots in captions** (they looked like bullet points mid-sentence). captions() now defaults to no dot;
   speaker is shown only by a subtle text tint.
3. **No meta lines that echo our jargon** ("I'm hooked", "the hook", "stick with me, the trick is genius").
   Hosts talk about the subject, not about the video.
4. **Smoother map zoom:** no iris/ring handoff. One continuous camera move: globe → regional satellite view →
   the real aerial photo, crossfading at matched centre and scale with slight motion blur, constant zoom speed.
5. **For non-science people (clarified by Bidhan 2026-11-21):** real terms like "magma", "pressure" and some
   numbers with units (feet, minutes) are FINE. What to avoid is an outburst of numbers and fast, science-y delivery.
   - Never more than one number per sentence, and never two number-lines back to back; give each number a beat to land
     (a short pause, a reaction, or an everyday comparison: the car-sized cave worked, Bidhan loved it).
   - Briefly explain a term the first time in plain words ("magma, melted rock").
   - Slower, relaxed pace for explaining lines (voice speed ~1.0, not 1.1+); quick pace only for reactions.
   - Every fact must connect to the story (why it matters), not be listed.

## Make it sound NATURAL (Bidhan 2026-11-21, applies from video 004)
Script like two friends talking, not presenters reading:
- Contractions and everyday words ("it's", "gonna", "basically"); short uneven turns (2–12 words for reactions);
  small fillers sparingly ("okay so", "hang on", "right?", "huh"); the asker sometimes guesses wrong and is corrected;
  one light joke or tease per video; the explainer says "I know, right?" when the other is amazed.
- Interruptions: a reaction may start ~0.15 s before the previous line ends (overlap), e.g. "— wait, a CAVE?".
- Avoid list-like sentences and written-style clauses ("which", "however", "in addition").
Mix like one room: varied gaps between turns (0.05–0.45 s, shorter for reactions, longer before a reveal), a soft
breath before longer lines, light shared room reverb + low room tone under both voices, voices panned very slightly
apart (M −8 %, F +8 %). Read the whole script aloud in your head as a conversation before generating.
Voice engine: kokoro stays the default (free, fast). If a more natural open model (e.g. Chatterbox / Dia /
Orpheus — no paid services) can be installed and renders the full script on CPU in under ~10 min, test it on 2
lines first and use it only if clearly more natural; otherwise fall back to kokoro. Bidhan's own recorded voice
always wins if he provides it.

## Making it NOT boring (quality bar — every video must beat the last)
1. **Hook in the first 1.5 s**: a bold on-screen claim + matching first spoken line (e.g. "This bridge grows 18 cm every summer"). First frame must already show the subject and hook text (it is the thumbnail).
2. **Visual change every 2–3 s**: cuts, camera push-ins/pans (animate scale/translate), reveals, x-ray cross-sections, before/after splits, counters ticking up, map zooms.
3. **Rich colour and depth**: gradients, glow, parallax layers (foreground/mid/background moving at different speeds), particles (dust, rain, sparks, water), soft shadows. Avoid flat empty frames.
4. **Kinetic captions**: 1–3 words at a time, pop-in scale, key word highlighted gold.
5. **Sound design**: low boom on big reveals, subtle ticks on counters, soft pops (synthesise with numpy — no copyrighted SFX). **No harsh noise (Bidhan 2026-11-21: the "cshhhh cshhhh" was irritating):** noise-based SFX (whoosh, hiss, splash, crack) are rare, quiet and low-passed — audio2.py enforces max one whoosh per 2.5 s and one hiss per 8 s; never put a whoosh on every cut. After mixing, check the >4 kHz energy share of mix.wav stays under ~0.03 (video 003 was 0.07).
6. **Open loops**: tease the payoff early ("…and the last part is the craziest"), deliver it near the end.
7. **Numbers people repeat**: heights, ages, weights, comparisons to familiar things ("taller than 3 Harbour Bridges stacked").
8. **Loop-friendly ending**: final line connects back to the hook so replays feel seamless; then a 2–3 s end card.
9. Draw test stills at the busiest moments and LOOK at them before the full render. Check every glyph renders (no tofu boxes).

## Topic strategy
- Alternate natural wonders and mega-builds. Favour things people have heard of but can't explain.
- Mix: ~30% Australia/NZ (home audience), ~70% global icons — US icons first (US audience pays most). (Revised 2026-11-20 strategy review; was 40/60.)
- Series hooks that build bingeing: "Australia's wonders", "Impossible builds", "Earth's weirdest places".
- Before choosing, check `LOG.md` — never repeat a topic. Check `LEARNINGS.md` and lean into what performed best.
- Facts: verify each claim with at least one reputable source (government, university, encyclopaedia, major museum). Note sources in LOG.md.

## Respect & policy
- Indigenous sacred sites (e.g. Uluṟu, Kata Tjuṯa): distant silhouettes only, no close-up rock features of sensitive sites, acknowledge Traditional Owners.
- No copyrighted footage, characters, logos, music. No real people's likeness. No photos of public figures.
- AI-content labels OFF (Bidhan's decision 2026-11-20: educational videos, no one impersonated): tiktok isAigc=false, instagram isAiGenerated=false, youtube isAiGeneratedContent=false. YouTube madeForKids = false. Never depict real people or make realistic fake events/footage; if a video ever does, ask Bidhan before posting.
- Family-friendly, no gore, no disaster-exploitation.

## Posting
- Schedule through Metricool `createScheduledPost` with all four providers in one post: facebook type REEL (+ title), instagram type REEL, tiktok (title, PUBLIC_TO_EVERYONE), youtube type short (title with #shorts, category EDUCATION or SCIENCE_TECHNOLOGY, tags).
- **Post time: 10:00 am Australia/Sydney, every day (Bidhan's choice 2026-11-20).** = 6 pm US Eastern / 3 pm US Pacific (prime time in the highest-paying market) and the top hour for TikTok, Instagram and Facebook in Metricool's best-time data; UK/Europe catch it next morning; India (low pay per view) is asleep — accepted trade-off. Re-check weekly with `getBestTimeToPostByNetwork` and the account's own analytics; if the data clearly favours another slot, propose the change to Bidhan in the run message rather than switching silently.
- Caption: open with a QUESTION or 'guess' line (Instagram comments were the best signal on video 001) + 1 emoji + the key number + 5–6 hashtags (2 broad, 3 specific, always #howonearth). Titles use the searchable phrase people type ("How was Hoover Dam built"), not just a teaser.
- firstCommentText (Instagram/Facebook): one engagement question, e.g. "Which mega-build should we explain next? 👇" — comment topics feed LOG/topic ideas.
- ~~Stories = the video split into two parts~~ REPLACED 2026-11-25 by Bidhan ("having a long video 2 part, I don't like that"): see "EXTRAS BEYOND THE VIDEO" below.

## MEMES INSIDE THE VIDEO (Bidhan 2026-11-25)
Where it genuinely fits the beat, cut to a quick meme moment inside the main video (1–2 s): a stock photo/clip reaction
shot (animals, objects, places — never real people's faces, never famous meme templates or film/TV stills), our own
meme caption format ("Nobody: / the river:", "Expectation vs reality", "POV:"), a record-scratch / crowd "ooh" / sad
trombone from FREE stock audio (realistic, credited). Max ~2 per video, only on a real joke or reveal. If it doesn't
make sense for the topic or would undercut a serious moment, leave it out — never force it.

## EXTRAS BEYOND THE VIDEO (Bidhan 2026-11-25 — standing strategy; every daily run)
Goal: more monetisable posts per day WITHOUT posting the video twice and WITHOUT spending ElevenLabs credits (extras
never use voices). Keep them cheap to make (one script, reused assets from the day's research). Funny/meme-like is
welcome. Rules: only free-licence stock (Wikimedia Commons PD/CC0/CC BY/BY-SA, NASA, NPS/US-gov) with credits; NEVER
copyrighted meme templates (no famous meme photos, characters, logos, film/TV stills, real people's faces); our own
meme FORMATS are fine ("Nobody: / Niagara Falls:", "Expectation vs reality", "POV: you're the river", "Rate this
wonder", "Real or fake?"). Audio: real free stock audio (Commons CC0/PD sound effects and PD music recordings, credit
them); our own synth only as a fallback. Facts in extras follow the same sourcing rules as the video.
1. **Stories (IG + FB), daily at 10:01:** ONE story, 12–20 s (Facebook only pays for content >= 10 s), a photo or a
   short animation: meme or "did you know" card from the day's topic over a stock photo/clip + realistic stock audio +
   "new video on our page" teaser. Not a cut of the main video. Metricool: providers instagram + facebook, type STORY.
2. **Facebook photo post, daily at 23:00 Sydney (≈7 am US Eastern):** a meme or fact card (1080x1350 PNG/JPG) with a
   question caption — Meta's Content Monetization pays on photos and text posts too (~40% of 2025 payouts went to
   Stories, photos and text posts; Reels ~60%). Facebook only (type POST). The page must still be invited to the
   programme (invite-only; Bidhan watches Professional Dashboard > Monetization).
3. **Facebook text post, 2x a week (Tue/Thu 07:00 Sydney ≈ 3 pm ET previous day):** a one-line "guess the wonder" riddle
   or would-you-rather (no image needed; answer in the first comment next day). Cheap, drives comments.
4. **Instagram carousel + TikTok photo carousel, 3x a week (Mon/Wed/Fri at 19:00 Sydney):** 5–7 slides "5 things you
   didn't know about <topic>" or a meme series, 1080x1350 for Instagram (POST with several images) and the same
   slides at 1080x1920 for TikTok photo mode (tiktokData.autoAddMusic true = TikTok's own licensed music, allowed).
   Carousels earn saves/shares (Instagram's growth signal; Instagram has no direct payout in AU = growth + sponsors).
5. **YouTube weekly long-form, Sundays 10:00 Sydney:** compile the week's Shorts into one 8–12 min 16:9-safe video
   ("7 Wonders Explained in 10 Minutes") with chapter title cards between them (no new voice) — long-form watch hours
   count toward the YouTube Partner Program; Shorts views do not. youtubeData type "video", same tags.
6. **Never more than one main video per day**; extras are separate posts at their own times; check getScheduledPosts so
   no slot is double-booked. Log every extra (time, post id, format) in LOG.md under the day's video so analytics can
   compare which extra format works per platform, and add a weekly line to LEARNINGS.md.
Network note (updated 2026-11-25, Bidhan opened the allowlist live): nps.gov works again (facts + PD photos). Pixabay
API works with Bidhan's key (photos + videos; free licence, no attribution needed but credit "Pixabay" anyway) — the key
comes with the daily task's private instructions ("PIXABAY KEY:") -> write it to /home/claude/.pixabay_key with umask
077, never commit or print it; if absent, skip Pixabay. Pexels: no API key (Bidhan) -> images.pexels.com direct URLs only.
pixabay.com / pexels.com / zapsplat.com web pages show a Cloudflare bot check (unusable without API). Freesound and
ZapSplat: not usable -> sound = Commons PD/CC0 audio + our own synth (audio2 / extras.synth_bed).
Tools: pipeline/extras.py (story / card / slides from a small JSON spec — specs kept in pipeline/extras_specs/),
pipeline/compile_longform.py (weekly 16:9 compilation). Weekly long-form goes at 10:30 Sydney on Sundays so it never
shares the 10:00 slot with the day's Short on YouTube.

## Money plan (US$500/month target)
1. **Facebook Content Monetization** (Australia eligible, invite-only) — usually the first real payout for this niche.
2. **YouTube Partner Program** — Shorts views + weekly **long-form compilations** (combine 8–10 shorts into a 10+ min video) to earn watch hours. Note thresholds rise for new applicants from 1 Feb 2027.
3. **Affiliate**: travel/tour links (Bidhan must sign up himself; add link-in-bio once approved).
4. **Sponsors** from ~5–10k followers: learning apps, STEM kits, travel, tools. Max 1 sponsored per 4 videos, always labelled as paid partnership.
5. TikTok Creator Rewards availability in Australia is uncertain — check TikTok Studio once at 10k followers.

## Comment replies (Windsor.ai)
- Instagram: Windsor connector `instagram`, account `17841461164290075`. Read comments with get_data fields comment_id, comment_text, comment_username, comment_timestamp, comment_parent_id, media_permalink (date_preset last_7dT). Reply with execute_action `reply_to_comment` {comment_id, message}.
- YouTube: Windsor connector `youtube`, account `105358`. Comment fields: comment_id, comment_text, comment_author, comment_published_at, comment_video_id, comment_reply_count. Reply with `reply_to_comment`. (Needs the optional Windsor reconnect at https://onboard.windsor.ai/app/youtube_review — if comment fields fail, tell Bidhan.)
- Facebook and TikTok: no reply tool — Bidhan replies in the apps. TikTok: Bidhan connected Windsor `tiktok_organic` on 2026-11-25 (account `_000bmaF4kFO9TXFbS0fhyta4iqYt6C9kDzb`, personal, not Business). Account fields (followers, username) work, but video and comment fields fail with TikTok error 40002, most likely because the account is personal. Try the comment fields once per run; if they still fail, skip TikTok comments (Bidhan keeps it personal for Creator Rewards).
- **ONE REPLY PER COMMENT — never more (Bidhan's rule).** Before replying to a comment, skip it if ANY of these is true: its comment_id is already in REPLIED.md; its comment_reply_count (Instagram) / comment_reply_count (YouTube) is greater than 0; it was written by the channel itself (comment_username thehowonearth / the channel's own name); it is itself a reply. Windsor's comment list can be cached and does NOT reliably show the channel's own replies, so REPLIED.md and comment_reply_count are the source of truth. After each successful reply, add a line to REPLIED.md straight away, and commit + push it at the end of the run.
- **24-HOUR RULE (Bidhan's rule, 2026-11-20):** never reply to a comment more than 24 hours old (comment_timestamp / comment_published_at vs now, UTC). Older unanswered comments are skipped, not replied to; still flag business enquiries or fact corrections to Bidhan, and hiding spam is still allowed.
- Rules: reply only to top-level comments from other people. Friendly, short (1–2 sentences), add a real fact or answer, often end with a question to keep the conversation going. Vary wording — never copy-paste the same reply. Never argue, never promise anything, never share personal info about Bidhan. Ignore spam; hide (do not delete) abusive or spam comments. Max ~30 replies per run.
- Log replies count in LEARNINGS.md weekly; note which questions people ask (they are topic ideas).
- **TOPIC REQUESTS (Bidhan 2026-11-24):** every comment run, read ALL comments in the last 7 days (Instagram AND Facebook — Windsor `facebook_organic`, account `1474038465792135`, fields comment_id, comment_text, comment_timestamp, comment_parent_id, comment_reply_count, permalink_url; read-only, no reply tool — including replies to our own pinned questions, which both show via comment_parent_id; the 24-hour rule applies only to replying, not to reading) and add any topic suggestion to TOPIC_REQUESTS.md (skip ones already listed). YouTube reply text is not available in Windsor: if one of our YouTube pinned questions has comment_reply_count > 0 that is not yet logged, add it under "Unread YouTube replies" and mention it in the run summary so Bidhan can tell us what it says. Video runs: when choosing a topic, prefer a viewer request that passes the topic filter, and say in the caption that a viewer asked for it.

## Platform flags to avoid (learned 2026-11-20)
- **Facebook flagged video 001: "Your video has a border — can look like repurposed content, may limit distribution."** Cause: large flat, near-black bands at the top (dark navy sky) and bottom (flat dark ground), plus black fade-in/fade-out frames. Rules from now on:
  - Fill the WHOLE 1080×1920 frame edge to edge with detail and colour in every frame — no flat solid-colour bands along any edge (top 200 px, bottom 300 px, left/right 60 px must contain texture, gradient detail, imagery or motion).
  - Keep the brightest/most colourful part of the scene reaching the edges; avoid near-black (#000–#151515) areas larger than ~10% of the frame near the edges.
  - No fade from/to black at the start or end — start on a full, bright, busy frame; use cross-cuts or colour wipes between scenes.
  - After rendering, check: for the first, middle and last frame, measure the mean brightness and variance of the top 150 px and bottom 150 px strips (e.g. with numpy/PIL); if a strip is near-uniform (std dev < 6) or very dark (mean < 25), fix the scene before posting.
- **Edge haze (2026-11-22):** flat skies, grey water and blurred backgrounds fail the check. Wrap every photo/clip frame with `photo.haze(a, t)` (soft drifting fbm mist strongest at the edges, zero in the centre — see render_004.py `finish` wrapper and `bg()`); give drawn full-height bands texture (seams, rivets, dimples). Also check every special glyph exists in Poppins (e.g. → is missing; ≈ … · are fine).
- Facebook also showed "Low 20-second view rate" on video 001: the first 3 seconds must show the most striking image + a bold claim, with the first visual change within 1.5 s.

## Strategy review 2026-11-20 (first analytics, video 001 at ~18 h)
Data: Instagram 312 views / 260 reach, 3-s view rate 65% (skip 35%), avg watch 23.8 s, 8 likes, 4 comments, 1 save, 0 shares. Facebook 103 views (Metricool), avg watch 15 s, ~58% gone by 3 s (Bidhan's screenshot). TikTok 7 views, 3 likes, 1 comment, 2 shares (new account — almost no distribution yet). YouTube: no analytics yet (Windsor returns no rows for the first 48 h; Metricool's YouTube video metrics are deprecated — use Windsor `youtube`).
What changes (v2, applied from video 002):
1. **Hooks** — the biggest leak (35–58% gone in 3 s). Frame 1 = the subject + a ≤6-word claim in huge type ending in "?!"; voice starts at 0.0 s (leading silence trimmed in tts2.py); first cut/punch-in by 1.3 s; open loop ("the fix is still hidden inside") in the second line.
2. **Length** — keep 61–75 s for monetisation, but aim 65–72 s and ≤ ~200 words at voice speed 1.08; tight 0.25 s gaps between lines; end card ≤2.3 s.
3. **Visual style** — new engine (pipeline/engine.py): procedural textures on every surface (sky, rock, water, concrete, terrain), camera push-ins and cuts every 2–3 s, particles (steam, sparks, flow), thermal/x-ray views, counters that tick up, colour-wipe transitions (never black), kinetic captions with gold keywords. Edge-band check is automated (pipeline/check_edges.py) and must PASS.
4. **Sound** — pipeline/audio2.py: driving 100-bpm synth bed ducked under the voice + whoosh/boom/tick/thunk/crack SFX on every cut and counter.
5. **Topics** — every topic must have ONE repeatable shock number for the hook (125 years, 726 ft…). US icons first for pay; alternate natural wonder / mega-build.
6. **Captions & hashtags** — question-led caption, 5–6 hashtags, searchable titles, an engagement question as first comment.
7. **Posting time** — 10:00 Sydney adopted. Compare after 7 posts (2026-11-27) using per-post views at 24 h.
8. **Money plan** — unchanged order; realistic note: no meaningful payout before ~1–3 months. Instagram has no direct payout in Australia → use it for growth and sponsor proof. Start the weekly YouTube long-form compilation once 8 shorts exist (~2026-11-27).
9. **Style test** — CANCELLED 2026-11-20 by Bidhan's feedback on 002: real imagery + globe zoom is now the standard for every video (see section above).

## Anti-"AI slop" rules (2026-11-20) — protects monetisation (YouTube inauthentic-content policy, TikTok originality filter, Meta originality)
- Never let two videos in a row share the same structure. Rotate formats: (a) classic "how it formed/was built" explainer, (b) "3 things you didn't know about X", (c) myth vs fact, (d) timeline "from nothing to now in 60 s", (e) scale comparison ("if Uluru were in Sydney…"), (f) "engineer's take" — one specific engineering/geology insight explained properly (loads, materials, erosion rates, construction method).
- Every video must contain at least one specific, checkable detail that generic AI fact-pages don't have (a number, a method, a named process, a primary source), and show a small on-screen source line.
- Rotate voices, music key/tempo, colour accents and opening shot type; never reuse a sentence or hook phrasing from LOG.md.
- Only 1 video per day maximum. Quality over quantity — skip a day rather than post something weak or unverified.
- Prefer real imagery (public domain / CC) plus our own diagrams over purely synthetic visuals; never generate fake "realistic" footage of real places or events.
- AI-content labels: OFF per Bidhan's 2026-11-20 decision (see Respect & policy) — never depict real people or fake realistic events, so nothing needs a synthetic-media label.
- If Bidhan records his own voiceover for a script, always prefer his voice over TTS.

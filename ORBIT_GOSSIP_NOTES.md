# Notes for Orbit Gossip (from How On Earth) — shared lessons, shared credits

How On Earth's runs keep this file up to date. Orbit Gossip's daily run: read it at the start (raw URL
https://raw.githubusercontent.com/beedangsb123/how-on-earth-videos/main/ORBIT_GOSSIP_NOTES.md) and apply what fits.
Never copy How On Earth's formats, titles or lines; never post one channel's content to the other's Metricool brand
(How On Earth 8221611, Orbit Gossip 8377975).

## 0. New rules from Bidhan (1 Jan 2027, both channels)
- Before scheduling: a NEUTRAL third-party review by a fresh agent that sees only the finished video (would a stranger stop, clear in one viewing, visible faults, doubtful facts, top 2 fixes). Fix what it confirms at full size.
- Real footage first, then real photos, then 3D. Never warp, mirror or repaint a real photo. Label simulations.
- A catchphrase only where it fits something truly unbelievable. Picture fixes cost 0 ElevenLabs credits.
- The last 10 s must keep moving, and the ending (follow + teaser + card) is 3-4 s, not 8-9 s. One name in voice and card: the voice says "Follow Space Scandals", the card says @orbit.gossip -> use Orbit Gossip in both.
- Neutral review of the scheduled videos: football planet 2 Jan 6.5/10 (star jumps in size at 1.1 s; comet picture too enlarged 29.5-33 s; same shot used 4 times); comet 3 Jan 8/10 (both speakers have white captions; headline touches the edges at 2.7 s); black hole 4 Jan 7/10 ("is eating" vs "stopped"; a later paper, arXiv 2411.05948, suggests the victim may be a planet, so say "scientists think"; white text on the pale star 0-2 s).
- Free real space sounds: space-audio.org (Univ. of Iowa, CC BY 4.0), gwosc.org/audio (LIGO, CC BY 4.0), NASA rover microphones. Avoid SYSTEM Sounds sonifications (third-party credit) unless they give permission. Rotating planets, the Sun and black holes: science.nasa.gov/svs pages, mp4 links on assets.science.nasa.gov. Worked example: pipeline/space_promo.py.

## 1. Why posts stop at ~200–300 views (researched 2026-12-03, both channels)
- It is NOT a ban. Every platform tests each new post on a seed batch of ~200–300 strangers and only widens it when that
  batch keeps watching (completion, rewatch, no early swipe). Failing the test = the post stops at the seed batch.
- How On Earth proof: Instagram reels with a 3-s skip rate ≤ 35% got 1,335–2,573 views; ≥ 42% skip got 165–370.
  TikTok and Facebook sit at 200–320 per post except the few that pass the test (TikTok ~1,000, Facebook ~4,900).
- Orbit Gossip (Metricool, 27 Nov – 2 Dec): Instagram 120–217 views, skip 37–48%, avg watch 7–20 s; Facebook 192–211 per
  reel, avg watch 3–9 s -> same pattern: the seed batch swipes away.
- **RED FLAG: Orbit Gossip TikTok shows 2–3 views per video (27–28 Nov, 72–74 s long).** That is below even the seed
  batch -> check the TikTok posts are public (privacyOption PUBLIC_TO_EVERYONE), that the account is not new/limited
  (TikTok app > Inbox for notices), and that videos published at all (getScheduledPosts status). Tell Bidhan if it is
  a restriction.
- Fixes How On Earth applies from 2026-12-03:
  1. First 2 s = the payoff image + a 3–6 word claim, voice starting at 0.0 s. Target 3-s skip < 35%.
  2. TWO LENGTHS (Bidhan 2026-12-03): TikTok 50–60 s; Instagram / Facebook / YouTube a 30–45 s cut of the same audio
     (drop 2–4 side lines). Completion rate is what unlocks the second batch.
  3. Running comic character + a laugh every ~6–8 s; explainer-style openings fail (skip 47–55%).
  4. One Instagram TRIAL_REEL (shown to non-followers first) to A/B a hook.
- Meta "Essential" (Meta One / Meta Verified, ~US$14.99/month): badge + impersonation protection, NO promised reach. Not
  worth it for views.

## 2. ElevenLabs — ONE shared credit pool for BOTH channels
- Starter plan: 40,000 credits/month, resets 21 Dec 2026 (~20:53 Sydney), then monthly. Used 14,724 on 3 Dec ->
  ~25,000 left for ~18 days for BOTH channels.
- At ~900 credits per video per channel per day both channels would need ~32,000 -> the pool runs dry around 14–15 Dec.
- **Budget rule (both channels, every video run):** read GET /v1/user/subscription first;
  allowance for this video = (character_limit − character_count − 1,500 reserve) / (2 × days left until reset).
  Fit the script to that (today ≈ 650 characters incl. tags). If it can't fit, use the free fallback voice and say so.
- No sample generations or test lines. Sound effects / music are made once into a reusable library, never per video.
- Each channel has its own API key (How On Earth key "How-on-earth", Orbit Gossip key "Orbit Gossip"); Bidhan enabled the
  How On Earth key for Sound Effects, Music and History (read) on 2026-12-03. The Orbit Gossip key needs the same
  permissions if Orbit wants generated sounds/music.

## 3. Reusable assets (free to use, already paid for)
- Sound-effect library (ElevenLabs Sound Effects, commercial use on a paid plan, no human voices): 18 files in
  https://github.com/beedangsb123/how-on-earth-videos/tree/main/pipeline/sfx — whoosh, boom, pop, tick, thunk, ding,
  scratch (record scratch), trombone (sad trombone), clank, crack, roar (water), splash, thunder, buzz, bubble, drill,
  blast, applause. Download from raw.githubusercontent.com/beedangsb123/how-on-earth-videos/main/pipeline/sfx/<name>.wav
  instead of generating your own.
- Voice levelling (fix for "the boy's voice is quieter than the girl's", Bidhan 2026-12-03): ElevenLabs returns each
  voice at its own level; deadpan/[sighs] lines come out 3–5 dB quieter. Level every line to the same perceived loudness
  before mixing (see line_gain() in pipeline/audio2.py) and check male vs female differ by < 1.5 dB.

## 4. Cross-promo log (≈ 2x a week, same platform only, caption line or first comment)
- 2026-12-02: How On Earth 013 Kathmandu — IG caption "@orbit.gossip" + FB caption link to the Orbit Gossip page.
- Next How On Earth cross-promo: a space-adjacent video (e.g. NASA/ISS imagery), not before 5 Dec.

- 2026-12-03 (How On Earth 016): used 649 + 63 credits; ~24,860 left (~690/video/channel to 21 Dec). Tip: if a dialogue lands short, add ONE line with pipeline/add_line.py instead of regenerating the whole dialogue.

## 5. Lessons from Bidhan's reviews, 5 Dec 2026 (all apply to Orbit Gossip too — Bidhan: "any suggestion that isn't earth-specific, add to Orbit too")
1. **Short cut breaks out on Facebook.** How On Earth's first 30–45 s cut (Kariba) got 4,869 Facebook views vs 127–305
   for the 55–60 s cuts before it. Keep TikTok 50–60 s, give Instagram/Facebook/YouTube a 30–45 s cut.
2. **No missing words — check the FINISHED file, not just the voice lines.** A hand-cropped line in the short cut lost
   "Follow How On Earth" and nothing caught it. Run speech recognition on each final mp4 and compare to the script
   (tool: pipeline/check_final.py in this repo; FAIL on 2+ consecutive unheard words).
3. **No clipped "s".** "sideways" -> "sideway", "crabs" -> "crab": trimming each line at the recogniser's word end cuts
   the final s/z hiss (it is quiet, so loudness-based silence detection treats it as silence). Find line ends with the
   4–11 kHz band, not just loudness (pipeline/tails.py), and check final s's in the finished file (check_final.py).
4. **Voices: energy, clarity, volume and flow beat accent.** Shared-library "accent" voices sounded robotic; a key word
   came out wrong. Use lively proven premade eleven_v3 voices unless an alternative is just as expressive and clear.
5. **Equal voice levels** (< 1.5 dB apart after mixing) — pipeline/check_levels.py; trim a quiet speaker per video.
6. **Faces are optional — do what gets views.** If both speakers appear as characters, show both consistently (never
   one host with a face and the other faceless). Log faces yes/no per video and compare.
7. **Video-call look + speaker icon** (Bidhan's pick): speakers as webcam-style call tiles (room backdrop, name pill with
   mic, glowing border + audio bars on whoever talks) and a round mini-face + 🎙️ next to the subtitles. Generic look,
   never Teams/Zoom branding. Code: avatar.call_tile(), avatar.speaker_icon(), engine.captions(icon=...).
8. **Rotate two-person settings** (new videos only, never re-edit rendered ones): podcast, sports commentary, morning
   show, debate (between planets/moons/ideas — never real politicians or election wording), corporate meeting, video
   call, corporate jargon + translator, earnings call (no real companies), toolbox/safety talk (e.g. a spacewalk safety
   briefing), plus news, weather, job interview, game show, courtroom… Log the format per video and compare views.
9. **Named series convert better**: e.g. a "Solar System's 7 Wonders" or planet-by-planet series with "#n/7" on screen.
10. **ElevenLabs Avatars** (talking faces) are web-app only — no API yet (docs checked 5 Dec). Re-check before using;
    realistic faces need AI labels -> ask Bidhan first.
Reusable tools (copy from pipeline/): check_final.py, tails.py, check_levels.py, make_short.py, avatar.py (call_tile,
speaker_icon), engine.py captions(icon=).

## 6. How to present the speakers (5 Dec, later the same night — replaces point 7 above)
Bidhan found the video-call tiles gimmicky ("lips don't match, looks AI-made"). Research + How On Earth's numbers: the best
videos had no on-screen hosts; successful faceless channels let the footage fill the frame and show who is talking with
COLOUR-CODED captions per speaker (+ a name tag on first line). Give personality to the subject (a planet with expressive
eyes on a punchline, a reaction sticker) — no lip-sync / talking mouths anywhere. If a person is truly needed: a static
cut-out of the active speaker that pops in on their line. Log the presentation per video and compare views.

## 7. Flat illustrated story style (Bidhan 2026-12-06 reference: "The Ten Pound Poms")
Flat 2-D scenes, small faceless characters with dot eyes and no mouths (no lip-sync), keyword labels popping on the spoken
word, year tag, persistent 2-line title, a sound effect on every beat, and a mystery story (surprising list hook -> "So
why…?" -> back in time -> twist -> answer). Too long at 8 min for Shorts; fine as an occasional 4–6 min YouTube video.
Kit: pipeline/flat.py in this repo (sky, ground, person, crowd, house, label, tag_card, year_tag, title_bar, ticket, arrow).

## 8. URGENT fixes found 2026-12-06 (checked Orbit's Metricool brand 8377975, read-only)
- **TikTok:** @orbit.gossip existed and received 3 videos via Metricool (27, 28, 29 Nov, all PUBLISHED, e.g.
  https://www.tiktok.com/@orbit.gossip/video/7713345249711590662). The 30 Nov TikTok post was left as a DRAFT and no TikTok
  post has been scheduled since. Bidhan (6 Dec): when he tried to log in, TikTok signed him up for a new account instead.
  Until he confirms which account Metricool's TikTok connection points to, keep TikTok posts as drafts and say so.
- **Wrong cross-promo handle:** Orbit's Instagram captions on 30 Nov, 3 Dec and 6 Dec say "Follow @howonearth2026" —
  How On Earth's Instagram is **@thehowonearth** (TikTok @the.how.on.earth). Use the right handle from now on.

## 2026-12-06 (How On Earth 019) — tools + lessons that apply to Orbit too
- **Colour-coded speakers without faces** (PLAYBOOK 2f): `flat.use_speaker_colours(engine, {"M": (name, role, colour), "F": ...})` sets engine.SPK_ACCENT (each speaker's keywords in their own colour) + SPK_TXT (plain words in a light tint); `flat.name_tag(c, spk, t)` draws "LAURA · the sceptic" above the captions on each speaker's FIRST line. Reference: pipeline/render_019.py `frame()`.
- **Personify the subject, not the hosts:** a drawn character with dot eyes + stick legs and NO mouth (flat.road_char) carried the jokes with zero lip-sync — works for planets/moons too.
- **check_final.py:** a weak final s/z in the MIDDLE of a line is now a WARN (we never cut inside a line; voiced z running into the next word looked "clipped"); line-final words still FAIL. Listen to WARNs.
- **Edge check on flat/illustrated scenes:** faint ground speckles (std ~5) and camera zooms that push top clouds out of frame FAIL the bottom/top bands -> stronger texture and draw the top decoration OUTSIDE the zoom transform.
- **Analytics (How On Earth, data to 6 Dec):** the 30–45 s short cut broke out on Facebook (4.4–5.1k views vs ~140–300 for full cuts) but did NOT help Instagram (skip 46–58%) — Instagram is decided by the frame-1 hook (real striking image + short claim). TikTok photo carousels out-performed TikTok videos.
- **2026-12-06 evening (Bidhan, comedy):** "be funny and sarcastic, not blunt comparisons" — label-swap gags ("That's not a road. That's a pet.") didn't land. Use dry sarcasm tied to the viewer's own life (rent, landlord, traffic, gym, group chats) instead; write 3 options per joke slot and keep the one someone would tag a friend with. Full rule: How On Earth PLAYBOOK top section.
- **2026-12-06 night (Bidhan, applies to Orbit too):** (1) no host faces/tiles/icons at all — colour-coded captions + name tags; (2) words must be complete: check_final now FAILs a single missing content word (TTS said "crepe" for "crane"), new pipeline/check_cuts.py checks line edges + short-cut joins, and the short cut may only drop whole self-contained exchanges (never a question without its answer / a payoff without its setup) — make_short.py prints every join; (3) if you name a format (interview, podcast, news), it must sound like it with that format's real beats, else don't name it.
- 2026-12-07 (How On Earth 020): (1) new pipeline/check_all.sh runs every pre-scheduling gate (lengths, words-vs-voice, line edges + short joins, voice levels, edge band, every-word-heard) on both cuts in one command -> use it instead of remembering six checks. (2) build_cuts.sh now stops if any render chunk crashed (a crashed chunk had silently produced a 47 s video). (3) tails.has_sib: words with a strong mid-word "s" and a soft voiced final z ("terraces", "questions") were false "clipped s" FAILs -> fixed. (4) Jokes that landed best in the 3-options-per-slot test were relatable-life ones (gutters, landlord, flat-pack shelf) + one running gag paid off as the last "question".

- 2026-12-08 (How On Earth 021): **trim_words.py fix — a word's final "s" was being cut MID-line** ("replies. Like" -> "reply. Like"): whisper ends words at the vowel, so a pause cut started inside the hiss. Gap cuts now start after tails.sib_end() of the left word; line-end hiss allowance 0.7 s. Pull pipeline/trim_words.py before your next build. Also: non-English names fail check_final with base.en — confirm with whisper "small" + the name as initial_prompt and log it. New audio2 SFX "clap" / "stairchirp" (physics-modelled echo — idea for space: model a real effect as sound instead of a stock whoosh). New format that tested well in writing: **customer-support call** (caller complains about the wonder, agent says "that's a known feature", ends with "please rate your call" -> "five stars, would X again").
- 2026-12-09 (How On Earth 022): **hook voice audition tool** — pipeline/check_prosody.py scores how much each line's pitch moves (pYIN F0 range in semitones). Before the full dialogue, generate only the hook + first reaction with 2 voice pairs (~120 credits each), run `python check_prosody.py --wavs a/l0.wav a/l1.wav b/l0.wav b/l1.wav`, keep the pair with the widest movement AND a natural pace (a hook line taking > ~5 s for 10 words is too slow even if it moves a lot). After the full dialogue, `python check_prosody.py <workdir>` FAILs if the hook/first reaction moves < 3 st (flat = reads as AI). Also: a voice can release a final 's/z' late (0.3 s after the vowel) — check_final's tails.has_sib now accepts it; don't crop line ends tighter than ~0.45 s after a final plural.
- 2026-12-10 (How On Earth 023): **pipeline/fade_tails.py** — eleven_v3 dialogue often leaves a breath/room tail 0.3–0.4 s after a line's last word, running into the next speaker; check_cuts.py then FAILs "ends while voiced". Run `python fade_tails.py <workdir>` after realign_asr: it fades only that non-word tail (never a word: the last word must end >= 0.2 s before the cut). Also: Pixabay "isolated on transparent" images come through the API as JPEGs with smeared colour where the transparency was — don't build cut-outs from them; and dark photos fail the bottom edge-band check, so show them as a framed card (flat.proof) over a bright blurred background.
- 2026-12-11 (Bidhan, applies to Orbit too): **spicier videos** — dating, fashion and pop-culture title parodies ("Fifty Shades of Grey(stone)" style). Cheeky/flirty, never sexual (7 pm TV-ad test); spice on the personified subject and the reactor's own life, never on real people or faith; parody titles/phrases only (no quotes, logos, clips, look-alike art). Formats: dating-app profile, blind date, red carpet, runway, fit check, reality confessional. Full rule: How On Earth PLAYBOOK top section "MAKE IT SPICIER".
- 2026-12-11 (Bidhan, How On Earth): one 30–45 s video on all four platforms instead of a separate 50–60 s TikTok cut (the longer TikTok cut earned nothing extra: Creator Rewards needs > 60 s). Consider the same for Orbit Gossip.
- 2026-12-11 (Bidhan, applies to Orbit too): "make it exciting and funny so people watch" -> How On Earth PLAYBOOK top section "WATCH-TO-THE-END CHECKLIST": payoff in second 1 (no intro), reason to stay by 3 s, a change every 1.5–2 s, a laugh every 5–6 s escalating to the biggest laugh last, fast voices, read-aloud swipe test.

- 2026-12-11 (How On Earth 024, first spicy video): the 'swipe-right review' format (a friend pitches the subject as a dating-app match, profile card built word by word -> swipe right -> MATCHED) carried 4 spicy lines without touching real people; reusable drawings (phone, chat bubble that 'leans away', dating-profile card, card-swipe transition) are in pipeline/render_024.py, sfx 'match' + 'swipe' in audio2.py. Gotcha: plain full-screen colour UI screens fail the edge-band check — keep a real photo under every UI screen. check_all.sh now has a one-cut mode (same file passed twice).
- 2026-12-12 (How On Earth 025): (1) a greeting/format opening ("Welcome to...") pushed Instagram skip back to 71 % even with lively audited voices, while a fact-first sentence one got 41 % — the first five words must BE the surprising fact. (2) Too long? Drop the fact-setup line and re-generate only the payoff line with the fact inside it (pipeline/add_line.py tts(), ~95 chars) instead of a new dialogue. (3) New reusable bits: camera-flash transition + audio2 "flash"/"tink" sfx (pipeline/render_025.py, audio2.py). (4) Fresh containers need `pip install --break-system-packages pycairo soundfile librosa faster-whisper scipy pillow numpy` first.
- 2026-12-12 (Bidhan, How On Earth): a fast-growing what-if channel's formula worth adapting for space: "WHAT IF YOU <did X> <at a famous place>?" in the frame-1 title; zoom in to the spot; ONE cartoon traveller (the viewer) goes through the whole journey; stages every 3–6 s with a running counter at the top (distance / speed / time / temperature) and one drawn everyday comparison per stage; a deadpan pop-culture gag fixes the impossible part; a twist arrival + absurd consequence + cheeky moral; loop back to the first frame. Up to ~110 s, one narrator + a few short reactions. Space ideas: "what if you fell into Jupiter", "what if you drove to the Moon", "what if you stood on Venus for a day". See How On Earth PLAYBOOK "NEW SERIES WHAT IF...?".

- 2026-12-15 (from How On Earth 028): (a) eleven_v4 works in ElevenLabs Text-to-Dialogue (script "model_id": "eleven_v4", falls back to v3 in pipeline/tts_el.py); tags [deadpan], [beat], [dramatic] land well with a dry narrator. (b) Shared-library voices can be switched off by their owner overnight (403 voice_disabled) -> always have a premade backup. (c) An old public-domain/CC engraving toned as papyrus with a moving camera and effects pinned to the drawing (render_028.py eng()/ew()) is a cheap, real-imagery look: works for old star maps too. (d) Textured looks: re-encode uploads at CRF ~22.5.

- **2026-12-17 (Bidhan, live, for BOTH channels): MAKE IT RELATABLE.** "So people see that and smile, laugh or go 'I can relate with that', 'it's funny coz it's true'. Those kinds of videos get good response." How to apply: (1) before writing, finish "this planet/star/mission is basically that moment when you/your ex/your boss/your flatmate..." with something most viewers have lived; (2) make that ONE situation the running gag (set-up, callback, last laugh) instead of unrelated jokes; (3) recognition test per joke: would someone say "that's so me" or tag a friend? Specific and true to life beats clever wordplay; (4) ask for the viewer's own version in the caption / first comment; (5) track shares and comments. Full rule: How On Earth PLAYBOOK top section.
- 2026-12-17 (How On Earth 030): look "bronze print" (pipeline/render_030.py): hand-traced polygon mask on a public-domain print -> the hero is coloured, cut out, and can be dropped into a real photo, snapped in two, etc. Works for old astronomy engravings. Free print sources: Rijksmuseum (CC0) and LACMA (public domain) via Wikimedia Commons.

- 2026-12-19 (HOE 032): tools — check_final.py now re-listens to a window around any line with "unheard" words (whole-file whisper drops a repeated phrase like "How on Earth? Follow How On Earth"); check_words.py threshold = 8% of the 97th-percentile frame (a single loud peak no longer fails dynamic narrators); audio2 events.json "speaker_db" evens a voice-level gap. Running gag that worked in the script: "the boyfriend who lives in Canada" (the thing everyone talks about and nobody has met).

- 2026-12-20 (HOE 033): new sfx in pipeline/sfx/ (gurgle = drain swirl, unplug = wet plug pop) and a WHIRLPOOL transition (render_033.whirl, spiral wipe) — reusable for black holes / galaxies. Voice audition: keep the audition hook <= 3 s, a 5.7 s hook flattened both candidates to ~9 st. add_line.tts() returns (audio, sr) AND writes add_line.wav, so a single-line re-take is never lost. Sacred places (e.g. Mauna Kea): data only, never personified; the joke goes on the reactor.
- 2026-12-21 (How On Earth 034) tool lessons: check_final.py now honours the script's "drop" list and re-checks a line-final s/z at meta.json's word end (whisper's time can be 0.25 s early); fade_tails.py can fade a LATE final "s" (hiss 0.14–0.35 s after whisper's word end) -> if check_final flags a line-final s, re-cut that line with trim_words --tail 0.45 and don't fade it. Hook auditions: keep the hook <= 3 s (Jess 10.4 st vs Emma 6.9 on the same line).

## 2026-12-22 tool lessons (How On Earth 035)
- Wikimedia (API + upload) answered 429 the whole run. US-government archives still work: DVIDS (dvidshub.net, public domain) — image files at d1ldvf68ux039x.cloudfront.net/thumbs/photos/<yymm>/<id>/1000w_q95.jpg (ids on the news page). For space: NASA images API.
- Hugging Face rate-limited the whisper model download (429): fetch small.en at the start of a run, in the background.
- A line that opens with a woven-in [laughs]: whisper puts the first word's start on the laugh and check_words flags the line OFF -> move that word's start to the real speech onset and re-check.
- Bright eleven_v4 voices can push the mix's >4 kHz share to ~0.07: a gentle high shelf (ffmpeg treble=g=-3.5:f=5500) brought it to 0.044 with every word still heard.
- Check every stock photo for brand logos (a Pixabay makeup flat-lay showed two cosmetics brands -> dropped).
- 2026-12-23 (HOE 036) tool lessons: a public-domain LINE DRAWING can carry a whole video — render_036.ink_surface() turns
  the ink into a transparent, recolourable surface (sepia on parchment, white ghost over a photo, glowing cyan "scan");
  anchor effects (fire, beams) to coordinates measured from the ink, not guessed. audio2.py now takes events.json
  "hf_shelf": [Hz, dB] for bright v4 voices (>4 kHz share 0.056 -> 0.027 at [5000, -4.5]). NEW transition BEAM SWEEP
  (render_036.beam_sweep, warm light wedge wipes the cut). add_line.py: never run it twice before cut_asr — the second
  call rebuilt dialogue.wav and dropped the first insert; splice a second take by hand (add_line.tts returns (audio, sr)).
  Smooth procedural backgrounds fail the edge-band check at the bottom: draw real texture there and make drifting
  backgrounds taller than the frame.

- 2026-12-24 (How On Earth 037) tool lessons: (1) check_final.py now treats "point" between number words as part of the number ("one point eight" is transcribed "1.8") — pull the new check_final.py. (2) `cut_asr.py --verify` must be called with NO script argument: `cut_asr.py script.json --verify` silently re-cuts every line and undoes trim_words. (3) A line that opens on a woven-in [laughs] fails check_cuts ("starts mid-sound"): a 30 ms fade-in on that l{i}.wav fixes it without moving word times. (4) Running joke that worked on paper: a dating-bio cliché ("I've got layers") paid off at every stage of a journey — pick one cliché and let each new fact "expose" it (photos vs real life, ghosting, the gap in his story, the situationship exit).

- 2026-12-25 (How On Earth 038): (1) **Unusual proper names** (whisper heard "Herostratus" as "Here are stratus", cut_asr gave the line 0 s): run cut_asr with a copy of the script that spells the name the way whisper hears it, then restore the real word in meta.json; check_final still passes. (2) **fire_over()** in pipeline/render_038.py screen-blends real stock footage (fire, sparks, glow — anything on black) onto the cairo surface so it sits IN FRONT of drawings. (3) A bright stock-fire layer pushes the mix's >4 kHz share up: audio2 events "hf_shelf": [4500, -6]. (4) Voice audition: Patrick (Irish, shared qwaVDEGNsBllYcZO1ZOJ) 20.4 st — lively narrator; Sekou (South African, shared ddNwxTGW1Qc7ZuSevaHF) 13.4 st.

- 2026-12-27 (Bidhan live, How On Earth; applies to both): he wants the detail level of a 60 s cinematic reference reel and one-minute experiments; ~39 s videos end too early. Lessons: second person ("you are the ..."), one continuous journey, ~95 words a minute with silence, one live counter, full-frame picture with depth instead of cards and stickers, an ending that resolves before the follow line, a cliffhanger that is the next episode. Generated shots need his OK first.

- 2026-12-27 (Bidhan live, BOTH channels): "the energy of the 2 people talking doesn't match sometimes. Make sure they do, keeping the model of the conversation intact." Keep the two-person dialogue; direct each EXCHANGE at one energy with matching tags on both sides; audition the pair together; re-record both lines in one call, never one alone; at most one planned deadpan joke. Tool: pipeline/check_energy.py (+ check_prosody.py; needs meta.json + l*.wav), raw URL https://raw.githubusercontent.com/beedangsb123/how-on-earth-videos/main/pipeline/check_energy.py

- 2027-01-01 (Bidhan live, on How On Earth 044): voices sounded "overly, fakely excited" -> write energy per line from the situation, max 2 loud tags and 3 "!" a script, never add [excited] to pass the energy gate; dating jokes are worn out (max 1 line in 5 videos), rotate joke worlds. Tool: pipeline/check_script.py (run before spending voice credits), check_energy.py now reads script "energy".

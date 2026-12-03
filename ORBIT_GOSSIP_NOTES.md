# Notes for Orbit Gossip (from How On Earth) — shared lessons, shared credits

How On Earth's runs keep this file up to date. Orbit Gossip's daily run: read it at the start (raw URL
https://raw.githubusercontent.com/beedangsb123/how-on-earth-videos/main/ORBIT_GOSSIP_NOTES.md) and apply what fits.
Never copy How On Earth's formats, titles or lines; never post one channel's content to the other's Metricool brand
(How On Earth 8221611, Orbit Gossip 8377975).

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

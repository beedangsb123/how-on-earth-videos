# Cinematic shot rules (added 2027-01-01)

Bidhan asked for the "Omni" and "cinematic" skills from GitHub, and for Blender. These are the parts that help How On Earth, in our own words.
Nothing from these repositories is installed or run here: a skill is a stranger's instructions and scripts, so we read them and keep the useful rules.

## Before rendering: the shot list
For each script line write: shot job · size (wide / middle / close) · ONE camera move or none · what changes in the shot · one sound.
1. Every shot has one job: show the place, show the scale, reveal, detail, reaction or aftermath. No job = cut it.
2. Every camera move answers "what changed?". Nothing changed = the camera stays still. One move per shot, never "dynamic".
3. Neighbouring shots differ clearly: two sizes apart, or one size and a new angle. Two near-identical views in a row look like a mistake.
4. Rhythm is a staircase: long, shorter, shorter, a short pause, then the hit. The pause before the reveal matters more than fast cutting.
5. When a cut is hard to choose, pick what keeps the feeling first, the story second, the rhythm third.
6. Vertical frame: stack things in depth (something near, the subject, something far) and make the subject big.
7. Comedy wants a wider frame and a longer hold. Do not cut on the joke; hold the calm picture half a second after it.
8. Three physical details per hero shot: weather or light, a small movement, a sound.
9. Put the thing everyone knows the size of in the picture (a stop sign, a hoop, a person). It explains scale faster than a number.

## Blender: what works here
- `pip install --break-system-packages bpy==5.3.1` (Blender 5.3 as a Python module). It has the denoiser that the apt version 4.0.2 lacks: 16 samples look like 48.
- CPU only, 2 cores. Measured 1 Jan 2027: simple sea 540x960 about 10 s a frame; `blender_flood.py` 720x1280 about 50 s a frame. So ONE shot of 2-3 s a video: render every second frame (frame_step 2), then make the in-between frames with ffmpeg minterpolate.
- Give Blender the whole machine. Running it next to depth3d or a video render ran out of memory and killed it.
- Real light = a Poly Haven sky (HDRI, CC0, api.polyhaven.com). Real size = metres everywhere. Real surfaces = noise in colour and roughness, never one flat colour.
- Make stills first, look at them, fix the worst thing, repeat. Use it only for what nobody could film. Tag it "3D illustration" on screen.
- The 14 Dec 2026 rule against Blender landscapes was about fake-looking ones: if the still could not pass as a photo at phone size, use real footage instead.

## "Omni": what it is and why the daily run does not use it
"Gemini Omni" is Google's AI video model. The GitHub Omni skills only write prompts for it or call it with a key. The API has no free tier (about $0.07 a second at 720p, reported by LinkModel, 12 Nov 2026).
Google Flow is reported to give 50 free credits a day, but needs Bidhan's own login, and every clip carries Google's hidden AI mark, so our AI label goes ON. Commercial use of free clips: not confirmed.
If Bidhan makes clips there and sends them, use them with the label. Never open accounts, add keys or spend money for it.

## Read on 1 Jan 2027
| Source | Licence | What we took |
|---|---|---|
| [smixs/visual-skills](https://cdn.jsdelivr.net/gh/smixs/visual-skills@main/README.md) by Serge Shima | CC BY 4.0 | rules 2, 4, 5, 8 (reworded) |
| [wuwangzhang1216/DirectorSKILL](https://raw.githubusercontent.com/wuwangzhang1216/DirectorSKILL/HEAD/SKILL.md) | MIT | rules 1, 3, 6, 7 (reworded) |
| [promptbyprompt/claude-blender-skill](https://github.com/promptbyprompt/claude-blender-skill) | MIT | look at every version, fix one thing, repeat |
| [YatharthJorwal/Blender101](https://github.com/YatharthJorwal/Blender101) | MIT | read only, no numbers to take |
| [google-gemini gemini-omni-flash-api](https://github.com/google-gemini/gemini-skills/blob/main/skills/gemini-omni-flash-api/SKILL.md) | not stated on the page | needs a Google API key, not used |
| [Omni price](https://www.linkmodel.ai/blog/gemini-omni-1-2-flash-pricing/) · [Flow free credits](https://dev.to/theglitchfixer/gemini-omni-12-flash-make-15-second-ai-videos-free-3241) | | third-party articles, not Google's own price page |

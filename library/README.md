# How On Earth library: how it works (Bidhan 2026-12-30)

Everything made for the channel, sorted the same way as Orbit Gossip's library:

| Folder | What is in it | Made by |
|---|---|---|
| `stories/` | one file per video: the script and its full LOG.md entry (topic, facts, sources, voices, post ids, credits) | `tools/build_library.py`, copied word for word |
| `prompts/` | one file per video: what was sent to ElevenLabs, the on-screen captions and each platform's caption | `tools/build_library.py` |
| `renders/NNN/` | `contact.jpg` (4 frames of the finished video) and test stills from the daily run | the builder and the daily run |
| `concepts/CONCEPTS.md` | ideas and formats, each with a status | by hand, never generated |
| `INDEX.md` | one row per video, linking to all of the above | `tools/build_library.py` |

Rules in force, results, research and reusable prompts are in the private master doc: https://claude.ai/artifact/KpAPjiAnswHfUo4XYocM5o

## Rules against made-up facts
1. `stories/`, `prompts/` and `INDEX.md` are built from the real files. To fix something, fix the source and run the builder again.
2. Read past facts and decisions from these files, never from chat memory.
3. Every fact keeps its source in the log entry. No source, no use.
4. Never delete an idea or a rule. Mark it `dropped` or replaced, with the date.
5. Videos, scripts and code stay where they were; the library links to them, so the daily routine keeps working.

## Every daily run, after LOG.md
1. Save the exact scheduled captions as `videos/NNN-captions.json`. Keys are tiktok, instagram, facebook and youtube. Fields are post_id, time, title, text, first_comment and tags.
2. Copy the test stills to `library/renders/NNN/` at half size.
3. Add new ideas to `concepts/CONCEPTS.md`, or change a status.
4. Run `python tools/build_library.py`, then commit.

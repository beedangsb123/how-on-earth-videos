"""sfx_el.py (added 2026-12-03, Bidhan: "doesn't ElevenLabs give you access to real sounds?") — builds a REUSABLE library of
realistic sound effects with ElevenLabs Sound Effects (/v1/sound-generation) ONCE, saved as pipeline/sfx/<kind>.wav and
committed, so every later video and extra reuses them for free (no credits per video). audio2.py plays the library file
for an event kind when it exists, and falls back to its numpy synth otherwise.
Needs the API key permission "Sound Effects" (sound_generation) — Bidhan enables it on the key in ElevenLabs
(Developers > API keys > edit key). Credits: billed per second of generated audio; the library below is ~25 s total,
generated once. Licence: paid ElevenLabs plans allow commercial use of generated sound effects. No human voices/laughs.
usage: python sfx_el.py [kind ...]      (no args = every missing kind; existing files are never regenerated)"""
import json, os, subprocess, sys, tempfile
API = "https://api.elevenlabs.io/v1/sound-generation"
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "sfx")
LIB = {   # kind: (prompt, seconds)
    "whoosh":   ("Fast clean air whoosh swish transition, short, no hiss tail", 0.8),
    "boom":     ("Deep cinematic sub boom impact, short, clean", 1.6),
    "pop":      ("Single soft cartoon bubble pop, clean, dry", 0.5),
    "tick":     ("Single crisp mechanical clock tick, dry", 0.5),
    "thunk":    ("Heavy wooden block thunk hit, dry, short", 0.6),
    "ding":     ("Small bright service bell ding, clean ring", 1.2),
    "scratch":  ("Vinyl record scratch comedic stop, short", 0.9),
    "trombone": ("Sad trombone wah wah wah waaah comedic fail, solo brass", 2.4),
    "clank":    ("Metal steel beam clank hit on construction site, single hit", 0.8),
    "crack":    ("Rock cracking and splitting, short sharp crack", 1.0),
    "roar":     ("Powerful dam spillway water roar rumble, steady, no birds", 3.0),
    "splash":   ("Big water splash into a pool, single", 1.2),
    "thunder":  ("Distant rolling thunder rumble, soft", 3.0),
    "buzz":     ("Single cartoon fly buzzing past, short", 1.0),
    "bubble":   ("Rising underwater bubbles, light, short", 1.2),
    "drill":    ("Pneumatic rock drill burst, short", 1.2),
    "blast":    ("Distant quarry dynamite blast with rumble, outdoor", 2.0),
    "applause": ("Small polite clapping from a few hands, no voices, no cheering", 2.0),
    "gurgle":   ("Bathtub drain gurgle, water swirling down a plughole, close, clean, no voices", 2.0),   # 2026-12-20, 033
    "chisel":   ("Hammer and chisel tapping on marble in a large echoing stone hall, unhurried", 4.0),          # 2026-12-27, 040
    "wind":     ("Low lonely wind moaning through a ruined stone hall, steady, no voices", 6.0),                  # 2026-12-27, 040
    "soilfall": ("Heavy mud and earth thudding down and settling, then silence, muffled, close", 3.0),            # 2026-12-27, 040
    "brush":    ("Soft bristle brush sweeping dry soil off pottery, slow gentle strokes, close", 3.0),            # 2026-12-27, 040
    "sea":      ("Cold Arctic sea waves lapping on a rocky shore, steady, gentle wind, no birds, no voices", 6.0),          # 2026-12-28, 041
    "icecreak": ("Sea ice floes creaking and groaning slowly, cold and quiet, no voices", 4.0),                       # 2026-12-28, 041
    "fireworks": ("Distant New Year fireworks bursting over water, crackles and booms, no crowd, no voices", 5.0),    # 2026-12-28, 041
    "unplug":   ("Rubber bath plug pulled out of a drain, wet suction pop, single, dry", 0.6),              # 2026-12-20, 033
}


def key():
    return os.environ.get("ELEVENLABS_API_KEY") or open("/home/claude/.elevenlabs_key").read().strip()


def gen(kind):
    prompt, sec = LIB[kind]; out = os.path.join(OUT, kind + ".wav")
    if os.path.exists(out): print("exists", kind); return True
    with tempfile.TemporaryDirectory() as td:
        mp3 = os.path.join(td, "a.mp3")
        body = json.dumps({"text": prompt, "duration_seconds": sec, "prompt_influence": 0.6})
        code = subprocess.run(["curl", "-s", "-m", "120", "-X", "POST", API, "-H", "xi-api-key: " + key(), "-H", "Content-Type: application/json",
                               "-d", body, "-o", mp3, "-w", "%{http_code}"], capture_output=True, text=True).stdout
        if code != "200":
            print("FAILED", kind, code, open(mp3, errors="ignore").read()[:300]); return False
        subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-i", mp3, "-ac", "1", "-ar", "44100",
                               "-af", "silenceremove=start_periods=1:start_threshold=-50dB,loudnorm=I=-18:TP=-2", out])
    print("made", kind); return True


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    kinds = sys.argv[1:] or list(LIB)
    ok = all([gen(k) for k in kinds])
    sys.exit(0 if ok else 2)

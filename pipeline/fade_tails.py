"""fade_tails.py (added 2026-12-10, video 023) — fixes check_cuts "ends while voiced" when the voice is NOT a word.
Why: in 023 four of Sarah's lines (eleven_v3 dialogue) kept ~10-16 % of peak energy to the very last sample: a breath /
room tail that runs into the next speaker's turn, 0.3-0.4 s AFTER the last word had finished (whisper + check_final heard
every word). A hard edit there clicks and fails check_cuts. This fades ONLY that non-word tail: for each l{i}.wav whose
last 40 ms are > 5 % of the line's peak and whose last word (meta.json words) ended >= 0.2 s before the end, apply a
raised-cosine fade from (last word end + 0.15 s, never earlier than end - 0.25 s) to the end. Never touches a word —
if the last word ends < 0.2 s before the end the line is reported and left alone (regenerate / re-cut that line instead).
usage: python fade_tails.py [workdir]      then re-run check_cuts.py (+ make_short.py for the short dir)"""
import sys, os, json, numpy as np, soundfile as sf

wd = sys.argv[1] if len(sys.argv) > 1 else "."
meta = json.load(open(os.path.join(wd, "meta.json")))
for i, m in enumerate(meta):
    p = os.path.join(wd, f"l{i}.wav"); a, sr = sf.read(p); mono = a.mean(1) if a.ndim > 1 else a
    w = int(0.005 * sr); n = len(mono) // w; r = np.sqrt((mono[:n * w].reshape(n, w) ** 2).mean(1)); pk = np.percentile(r, 99)
    end_e = r[-8:].max() / (pk + 1e-9); dur = len(mono) / sr   # same measure as check_cuts.py
    if end_e <= 0.05: continue
    last = m["words"][-1][2] if m.get("words") else dur
    if dur - last < 0.2:
        print(f"line {i}: ends voiced {end_e:.0%} but the last word ends {dur - last:.2f}s before the end -> NOT faded (re-cut it)"); continue
    f0 = max(last + 0.15, dur - 0.25); k0 = int(f0 * sr); L = len(mono) - k0
    env = 0.5 * (1 + np.cos(np.linspace(0, np.pi, L)))
    a[k0:] = a[k0:] * (env[:, None] if a.ndim > 1 else env)
    sf.write(p, a, sr); print(f"line {i}: faded non-word tail {f0:.2f}-{dur:.2f}s (end was {end_e:.0%} of peak, last word ended {last:.2f}s)")

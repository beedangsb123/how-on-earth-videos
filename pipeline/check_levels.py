"""check_levels.py (added 2026-12-05, video 018) — the PLAYBOOK "EQUAL VOICE LEVELS" + audio checks in one command.
Run in a cut's work dir after audio2.py (needs mix.wav, meta.json, events.json voice_offset):
  - male vs female active-speech level in mix.wav (dB, loudest 50 % of 50 ms frames inside each line) -> must differ < 1.5 dB
  - >4 kHz energy share of mix.wav (PLAYBOOK: keep under ~0.03)
  - level of the last 0.5 s (no loud sound at the very end)"""
import json, numpy as np, soundfile as sf
a, sr = sf.read("mix.wav"); a = a.mean(1) if a.ndim > 1 else a
meta = json.load(open("meta.json")); off = json.load(open("events.json")).get("voice_offset", 0.0)
lv = {"M": [], "F": []}; t = off; fr = int(0.05 * sr)
for m in meta:
    seg = a[int(t * sr):int((t + m["dur"]) * sr)]; t += m["dur"]
    e = [np.mean(seg[i:i + fr] ** 2) for i in range(0, len(seg) - fr, fr)]
    if e: e = sorted(e)[len(e) // 2:]; lv[m["speaker"]] += e
d = {k: 10 * np.log10(np.mean(v) + 1e-12) for k, v in lv.items() if v}
S = np.abs(np.fft.rfft(a)) ** 2; f = np.fft.rfftfreq(len(a), 1 / sr)
tail = 20 * np.log10(np.sqrt(np.mean(a[-int(0.5 * sr):] ** 2)) + 1e-9)
diff = abs(d["M"] - d["F"]) if len(d) == 2 else 0.0   # 2026-12-27: solo-narrator videos have one voice, nothing to match
print(f"voice M {d.get('M', 0):.1f} dB  F {d.get('F', 0):.1f} dB  diff {diff:.1f} dB  >4kHz share {S[f > 4000].sum() / S.sum():.3f}  last 0.5 s {tail:.0f} dB")
print("RESULT:", "PASS" if diff < 1.5 else "FAIL")

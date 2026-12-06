"""check_cuts.py (added 2026-12-06 after Bidhan: "the videos show more and more signs of incompleteness with words") —
checks every line EDGE, where our edits can chop a word, in a cut's work dir (l*.wav + meta.json):
  - START: the first 15 ms must be quiet (< 8 % of the line's peak RMS) -> otherwise the line begins mid-sound (a clipped
    first consonant: "ollow" instead of "follow")
  - END: the last 40 ms must be quiet (< 5 % of peak) -> otherwise the line is cut while the voice still sounds
  - JOINS (--short): the pause between consecutive kept lines must be >= 0.22 s so two lines don't run into each other
    ("That's a piercing dress code" on the 017 short, where the line in between had been dropped)
usage: python check_cuts.py [--short]    exit 1 on any FAIL"""
import json, sys, numpy as np, soundfile as sf
meta = json.load(open("meta.json")); bad = 0; tails = []
for i, m in enumerate(meta):
    a, sr = sf.read(f"l{i}.wav"); a = a.mean(1) if a.ndim > 1 else a
    w = int(0.005 * sr); n = len(a) // w; r = np.sqrt((a[:n * w].reshape(n, w) ** 2).mean(1)); pk = np.percentile(r, 99)
    st = r[:3].max() / pk; en = r[-8:].max() / pk
    lead = np.argmax(r > 0.08 * pk) * 0.005; tail = (n - 1 - np.max(np.nonzero(r > 0.05 * pk))) * 0.005
    tails.append((lead, tail))
    flag = []
    if st > 0.08: flag.append(f"starts mid-sound ({st:.0%} of peak)")
    if en > 0.05: flag.append(f"ends while voiced ({en:.0%} of peak)")
    if flag: bad += 1
    print(f"line {i:2d} {m.get('orig', i):>2} lead {lead:.2f}s tail {tail:.2f}s {'FAIL ' + '; '.join(flag) if flag else 'ok'}  | {m['cap'][:60]}")
if "--short" in sys.argv or any("orig" in m for m in meta):
    for i in range(len(meta) - 1):
        gap = tails[i][1] + tails[i + 1][0]; o0, o1 = meta[i].get("orig", i), meta[i + 1].get("orig", i + 1)
        if o1 != o0 + 1:
            ok = gap >= 0.22; bad += 0 if ok else 1
            print(f"JOIN {o0}->{o1}: pause {gap:.2f}s {'ok' if ok else 'FAIL (lines run together)'} | ...{meta[i]['cap'][-40:]} || {meta[i + 1]['cap'][:40]}...")
print("RESULT:", "FAIL" if bad else "PASS"); sys.exit(1 if bad else 0)

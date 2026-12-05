"""realign_asr.py (added 2026-12-03, video 016) — set every caption word's time from what the recogniser hears in the
FINAL l{i}.wav (after trim_words.py), without touching the audio.
Why: on 016, trim_words --silence left meta.json word times 0.3-0.7 s late (check_words FAIL on 13 of 15 lines), and
retime.py --max-pause 99 (the 015 way to re-align) also cropped 6 s and clipped "next". Per line: faster-whisper word
timestamps on l{i}.wav, matched to the script words (difflib on normalised tokens; number words like "hundred thousand"
vs "100,000" and unmatched words are interpolated between matched neighbours). Then run check_words.py.
--gap g [--gap-at i:g,j:g]: also crop each line's leading silence (before the first frame > 4 % of the line's peak)
to g seconds (016: every line carried ~0.5 s of lead silence = a slow 7 s in total), with longer beats where given.
Word starts that fall in silence are snapped to the next voiced frame (whisper stretches first words back to 0 s).
usage (work dir with l*.wav + meta.json):  python realign_asr.py [--gap 0.25 --gap-at 3:0.35,11:0.4]"""
import json, os, sys, re, difflib
import numpy as np, soundfile as sf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cut_asr import model, norm

args = sys.argv[1:]
GAP = float(args[args.index("--gap") + 1]) if "--gap" in args else None
GAPAT = {int(k): float(v) for k, v in (x.split(":") for x in args[args.index("--gap-at") + 1].split(","))} if "--gap-at" in args else {}
meta = json.load(open("meta.json")); M = model()
for i, m in enumerate(meta):
    a, sr = sf.read(f"l{i}.wav"); a = a if a.ndim == 1 else a.mean(1)
    w10 = int(0.01 * sr); nf = len(a) // w10
    rr = np.sqrt((a[:nf * w10].reshape(nf, w10) ** 2).mean(1))
    if GAP is not None and i > 0:
        on = int(np.where(rr > 0.04 * rr.max())[0][0]); keep = int(GAPAT.get(i, GAP) * 100)
        from tails import hf_env   # 2026-12-05: a leading "s"/"sh" hiss counts as voice onset (never crop into "So...")
        hf = hf_env(a, sr); hs = np.where(hf > np.percentile(hf, 10) + 12)[0]
        if len(hs): on = min(on, int(hs[0]))
        if on > keep:
            a = a[(on - keep) * w10:]; sf.write(f"l{i}.wav", a, sr)
            nf = len(a) // w10; rr = np.sqrt((a[:nf * w10].reshape(nf, w10) ** 2).mean(1))
    voiced = rr > 0.08 * rr.max()
    a16 = np.interp(np.arange(int(len(a) * 16000 / sr)) * sr / 16000, np.arange(len(a)), a).astype(np.float32)
    segs, _ = M.transcribe(a16, word_timestamps=True)
    asr = [(norm(w.word), w.start, w.end) for s in segs for w in s.words]
    words = [w[0] for w in m["words"]]; B = [norm(w) for w in words]; A = [x[0] for x in asr]
    st = [None] * len(words); en = [None] * len(words)
    for blk in difflib.SequenceMatcher(None, B, A, autojunk=False).get_matching_blocks():
        for k in range(blk.size):
            s_, e_ = asr[blk.b + k][1], asr[blk.b + k][2]
            if e_ - s_ >= 0.06: st[blk.a + k] = s_; en[blk.a + k] = e_
    known = [k for k in range(len(words)) if st[k] is not None]
    dur = len(a) / sr
    for k in range(len(words)):
        if st[k] is None:
            p = max([j for j in known if j < k], default=None); n = min([j for j in known if j > k], default=None)
            t0 = en[p] if p is not None else (asr[0][1] if asr else 0.0)
            t1 = st[n] if n is not None else (asr[-1][2] if asr else dur)
            kp = p if p is not None else -1; kn = n if n is not None else len(words)
            st[k] = t0 + (t1 - t0) * (k - kp - 1) / (kn - kp - 1); en[k] = t0 + (t1 - t0) * (k - kp) / (kn - kp - 1)
    for k in range(len(words)):   # snap starts that sit in silence to the next voiced frame
        f = int(st[k] * 100)
        while f < min(len(voiced), int(en[k] * 100) - 5) and not voiced[f]: f += 1
        st[k] = max(st[k], f / 100)
    m["words"] = [[w, round(max(0, s), 3), round(min(dur, max(e, s + 0.05)), 3)] for w, s, e in zip(words, st, en)]
    m["dur"] = dur
    print(f"line {i:2d}: matched {len(known)}/{len(words)}")
json.dump(meta, open("meta.json", "w"), indent=1)

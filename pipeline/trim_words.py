"""trim_words.py (added 2026-11-30, video 013) — last squeeze to land inside 50–60 s WITHOUT speeding the voice up.
After retime.py some lines still carried >1 s of breath / exhale before the first word or after the last one, and v3
"[whispers]"/"[deadpan]" lines kept long breathy gaps between words (retime only cuts true silence).
Per line (l{i}.wav + meta.json words, run AFTER retime.py and check_words.py PASS):
  - crop to [first word start - LEAD, last word end + TAIL];
  - any gap between two words longer than --max-gap is shortened to --max-gap (middle removed, 15 ms crossfade),
    word times shifted;
  - --drop i,j removes whole lines (renumbers l*.wav, meta.json).
  - --silence s (added 2026-12-02, video 015): whisper stretches word edges over pauses (a 0.9 s "Live", a 1.1 s
    "Decades"), so word gaps miss them. This also shortens every truly silent run (RMS < 4 % of the line's peak,
    10 ms frames) to s seconds, wherever it is -> only silence is removed, never voice; word times remapped.
  - --tempo k (added 2026-12-02, video 015): ffmpeg atempo on every kept line AFTER the cut, word times scaled by 1/k.
    Use it instead of retime.py --tempo when retime's energy islands clip soft word endings (015: retime cut "same
    spot." to "same sp-" even with --tail 0.3; ASR-timed trim + tempo kept every word).
usage: python trim_words.py [--asr] [--max-gap 0.3] [--lead 0.08] [--tail 0.18] [--drop 3] [--safe 2,11] [--silence 0.2] [--tempo 1.05]
then re-run check_words.py and cut_asr.py --verify"""
import sys, json, os, numpy as np, soundfile as sf

args = sys.argv[1:]
def opt(name, default, cast=float):
    return cast(args[args.index(name) + 1]) if name in args else default
MAXG = opt("--max-gap", 0.3); LEAD = opt("--lead", 0.08); TAIL = opt("--tail", 0.18)
DROP = [int(x) for x in opt("--drop", "", str).split(",") if x != ""]
SAFE = [int(x) for x in opt("--safe", "", str).split(",") if x != ""]   # lines (old numbering) where only the tail is cut

meta = json.load(open("meta.json")); out = []
if "--asr" in args:   # re-time every word from what the recogniser actually hears (retime's island guesses can be off
    import re, difflib  # on breathy/whispered lines -> a gap cut would remove real words, seen on 013 v1)
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from cut_asr import model, load16, norm
    M_ = model()
    for i, m in enumerate(meta):
        _, _, a16 = load16(f"l{i}.wav")
        segs, _ = M_.transcribe(a16, word_timestamps=True)
        asr = [(x.word.strip(), x.start, x.end) for s_ in segs for x in s_.words]
        w = m["words"]; st = [None] * len(w); en = [None] * len(w)
        for b in difflib.SequenceMatcher(None, [norm(x[0]) for x in w], [norm(x[0]) for x in asr], autojunk=False).get_matching_blocks():
            for k in range(b.size): st[b.a + k] = asr[b.b + k][1]; en[b.a + k] = asr[b.b + k][2]
        # whisper's first/last word edges are loose: never let them start later / end earlier than retime said
        # a word whisper gives ~0 s is NOT sure (015: "Please", "next" came back 0 s long; its real audio sat in the
        # neighbouring gap, and cutting that gap deleted the word) -> gaps next to it are never cut
        m["sure"] = [st[k] is not None and en[k] - st[k] >= 0.06 for k in range(len(w))]
        for k in range(len(w)):   # unmatched words keep retime's guess
            if st[k] is None: st[k], en[k] = w[k][1], w[k][2]
        m["words"] = [[w[k][0], round(st[k], 3), round(en[k], 3)] for k in range(len(w))]
        m["words"][0][1] = min(m["words"][0][1], w[0][1]); m["words"][-1][2] = max(m["words"][-1][2], w[-1][2])
for i, m in enumerate(meta):
    a, sr = sf.read(f"l{i}.wav")
    if i in DROP: continue
    w = m["words"]; xf = int(0.015 * sr)
    s0 = 0.0 if i in SAFE else max(0.0, w[0][1] - LEAD); s1 = min(len(a) / sr, w[-1][2] + TAIL)
    from tails import sib_end   # 2026-12-05: keep a final "s"/"z" hiss (016 lost the s in "crabs", "sideways", "claws")
    s1 = max(s1, sib_end(a if a.ndim == 1 else a.mean(1), sr, w[-1][2], max_ext=0.7))   # 021: "sailors!" hissed 0.5 s
    if i in SAFE: m.pop("sure", None); m["sure"] = [False] * len(w)
    cuts = []   # (start, end) in seconds to remove
    for k in range(len(w) - 1):
        g0, g1 = w[k][2], w[k + 1][1]
        # 2026-12-08 (021): whisper ends a word at its vowel, so a gap cut could remove the word's own final hiss
        # ("replies. Like" lost its s mid-line). Start the gap after any "s"/"z" hiss of the left word.
        g0 = min(max(g0, sib_end(a if a.ndim == 1 else a.mean(1), sr, g0) - 0.03), g1)
        sure = m.get("sure", [True] * len(w))
        if g1 - g0 > MAXG and sure[k] and sure[k + 1]:   # only between two words the recogniser really heard
            mid = (g0 + g1) / 2; cuts.append((mid - (g1 - g0 - MAXG) / 2, mid + (g1 - g0 - MAXG) / 2))
    pieces = []; pos = s0
    for c0, c1 in cuts: pieces.append((pos, c0)); pos = c1
    pieces.append((pos, s1))
    y = np.zeros(0) if a.ndim == 1 else np.zeros((0, a.shape[1]))
    for p0, p1 in pieces:
        seg = a[int(p0 * sr):int(p1 * sr)].copy()
        if len(y) and len(seg) > xf and len(y) > xf:
            r = np.linspace(0, 1, xf); r = r if a.ndim == 1 else r[:, None]
            y[-xf:] = y[-xf:] * (1 - r) + seg[:xf] * r; seg = seg[xf:]
        y = np.concatenate([y, seg])

    def mp(t):   # old time -> new time
        t = max(s0, min(s1, t)); shift = s0
        for c0, c1 in cuts:
            if t >= c1: shift += (c1 - c0) + xf / sr
            elif t > c0: return c0 - shift
        return t - shift
    m["words"] = [[x[0], round(max(0, mp(x[1])), 3), round(mp(x[2]), 3)] for x in w]
    m["dur"] = len(y) / sr; m.pop("sure", None)
    out.append((m, y, sr))

SIL = opt("--silence", 0.0)
if SIL > 0:
    for k, (m, y, sr) in enumerate(out):
        mono = y if y.ndim == 1 else y.mean(1); fr = int(0.01 * sr); n = len(mono) // fr
        r = np.sqrt((mono[:n * fr].reshape(n, fr) ** 2).mean(1)); quiet = r < 0.04 * r.max()
        from tails import hf_env   # a hiss ("s", "sh", "f") is quiet in RMS but is voice: never treat it as silence
        hf = hf_env(mono, sr)[:n]; quiet[:len(hf)] &= ~(hf > np.percentile(hf, 10) + 12)
        cuts = []; j = 0
        while j < n:
            if quiet[j]:
                e = j
                while e < n and quiet[e]: e += 1
                if j > 0 and e < n and (e - j) * 0.01 > SIL:   # inner silences only (lead/tail handled above)
                    mid = (j + e) / 2 * 0.01; half = ((e - j) * 0.01 - SIL) / 2; cuts.append((mid - half, mid + half))
                j = e
            else: j += 1
        if not cuts: continue
        keep = []; pos = 0.0
        for c0, c1 in cuts: keep.append((pos, c0)); pos = c1
        keep.append((pos, len(mono) / sr))
        y2 = np.concatenate([y[int(a_ * sr):int(b_ * sr)] for a_, b_ in keep])
        def mp2(t):
            sh = 0.0
            for c0, c1 in cuts:
                if t >= c1: sh += c1 - c0
                elif t > c0: return c0 - sh
            return t - sh
        m["words"] = [[x[0], round(mp2(x[1]), 3), round(mp2(x[2]), 3)] for x in m["words"]]
        m["dur"] = len(y2) / sr; out[k] = (m, y2, sr)
TEMPO = opt("--tempo", 1.0)
if abs(TEMPO - 1.0) > 1e-3:
    import subprocess, tempfile
    for k, (m, y, sr) in enumerate(out):
        with tempfile.TemporaryDirectory() as td:
            sf.write(f"{td}/a.wav", y, sr)
            subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-i", f"{td}/a.wav", "-filter:a", f"atempo={TEMPO}", f"{td}/b.wav"])
            y2, _ = sf.read(f"{td}/b.wav")
        m["words"] = [[x[0], round(x[1] / TEMPO, 3), round(x[2] / TEMPO, 3)] for x in m["words"]]
        m["dur"] = len(y2) / sr; out[k] = (m, y2, sr)
for f in [f for f in os.listdir(".") if f.startswith("l") and f.endswith(".wav") and f[1:-4].isdigit()]: os.remove(f)
for j, (m, y, sr) in enumerate(out): sf.write(f"l{j}.wav", y, sr)
json.dump([m for m, _, _ in out], open("meta.json", "w"), indent=1)
print("total", round(sum(m["dur"] for m, _, _ in out), 2), [round(m["dur"], 2) for m, _, _ in out])

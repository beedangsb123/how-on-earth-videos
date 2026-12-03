"""cut_asr.py (added 2026-11-30, video 013) — re-cut an eleven_v3 dialogue into lines using a local speech recogniser.
Why: on 013 tts_el.py's character-index cut drifted from line 5 on ("Pull the plug" landed in the next line's file, the
last line lost "painted like a bumblebee") although dialogue.wav itself was complete. ElevenLabs' alignment can drift on
long dialogues with shared-library voices, so the cut is now checked against what is ACTUALLY spoken.
Method: faster-whisper (base.en, CPU, free; pip install faster-whisper) transcribes dialogue.wav with word times; the
script's spoken words (audio tags removed) are aligned to the recognised words (difflib on normalised tokens, numbers
like "twelve thousand" vs "12,000" are bridged by interpolation); each line boundary is placed at the quietest 10 ms
frame between the last word of line i and the first word of line i+1. Writes l{i}.wav + meta.json (same format as
tts_el.py: cap, speaker, dur, words) -> then run retime.py and check_words.py as usual, and `cut_asr.py --verify` to
print what the recogniser hears in every final l{i}.wav (catches missing / spilled words before rendering).
usage (work dir with dialogue.wav + script json):  python cut_asr.py script_NNN.json   |   python cut_asr.py --verify"""
import sys, re, json, difflib, numpy as np, soundfile as sf


def load16(path):
    a, sr = sf.read(path); a = a if a.ndim == 1 else a.mean(1)
    return a, sr, np.interp(np.arange(int(len(a) * 16000 / sr)) * sr / 16000, np.arange(len(a)), a).astype(np.float32)


def model():
    from faster_whisper import WhisperModel
    return WhisperModel("base.en", device="cpu", compute_type="int8")


def norm(w): return re.sub(r"[^a-z0-9]", "", w.lower())


def verify():
    m = model(); meta = json.load(open("meta.json"))
    for i, x in enumerate(meta):
        _, _, a16 = load16(f"l{i}.wav")
        segs, _ = m.transcribe(a16)
        heard = " ".join(s.text.strip() for s in segs)
        print(f"{i:2d} script: {' '.join(w[0] for w in x['words'])}\n   heard:  {heard}")


def cut(script):
    S = json.load(open(script)); lines = S["lines"]
    a, sr, a16 = load16("dialogue.wav")
    segs, _ = model().transcribe(a16, word_timestamps=True)
    asr = [(w.word.strip(), w.start, w.end) for s in segs for w in s.words]
    sw = []   # (line, word)
    for i, l in enumerate(lines):
        for w in re.sub(r"\[[^\]]*\]", "", l[0]).split(): sw.append((i, w))
    A = [norm(w) for w, _, _ in asr]; B = [norm(w) for _, w in sw]
    st = [None] * len(sw); en = [None] * len(sw)
    for blk in difflib.SequenceMatcher(None, B, A, autojunk=False).get_matching_blocks():
        for k in range(blk.size): st[blk.a + k] = asr[blk.b + k][1]; en[blk.a + k] = asr[blk.b + k][2]
    known = [k for k in range(len(sw)) if st[k] is not None]
    print(f"matched {len(known)}/{len(sw)} script words")
    for k in range(len(sw)):   # interpolate unmatched words between matched neighbours
        if st[k] is None:
            p = max([j for j in known if j < k], default=None); n = min([j for j in known if j > k], default=None)
            t0 = en[p] if p is not None else 0.0; t1 = st[n] if n is not None else len(a) / sr
            kp = p if p is not None else -1; kn = n if n is not None else len(sw)
            f0 = (k - kp - 1 + 0.0) / (kn - kp - 1); f1 = (k - kp + 0.0) / (kn - kp - 1)
            st[k] = t0 + (t1 - t0) * f0; en[k] = t0 + (t1 - t0) * f1
    win = int(0.01 * sr); n = len(a) // win
    rms = np.sqrt((a[:n * win].reshape(n, win) ** 2).mean(1))
    first = {}; last = {}
    for k, (i, _) in enumerate(sw): first.setdefault(i, k); last[i] = k
    bounds = [0.0]
    for i in range(len(lines) - 1):
        g0, g1 = en[last[i]], st[first[i + 1]]
        if g1 <= g0: g0, g1 = g1 - 0.05, g1 + 0.05
        f0, f1 = int(g0 * 100), max(int(g0 * 100) + 1, int(g1 * 100))
        cut_at = (f0 + int(np.argmin(rms[f0:f1]))) / 100
        # 2026-12-03 (video 016): whisper returned "sideways" as a 0-s word, the gap window collapsed and the cut landed
        # inside "side|ways". Now: search from the start of line i's last word to the end of line i+1's first word and
        # cut in the middle of the LONGEST truly quiet run (< 4 % of peak) if it is >= 0.12 s; argmin only as fallback.
        w0 = int(st[last[i]] * 100); w1 = int(en[first[i + 1]] * 100)
        if w1 - w0 > 2:
            q = rms[w0:w1] < 0.04 * rms.max(); best = (0, 0); run = 0
            for j, v in enumerate(q):
                run = run + 1 if v else 0
                if run > best[0]: best = (run, j)
            if best[0] >= 12: cut_at = (w0 + best[1] - best[0] / 2) / 100
        bounds.append(cut_at)
    bounds.append(len(a) / sr)
    meta = []
    for i, l in enumerate(lines):
        s0, s1 = bounds[i], bounds[i + 1]
        sf.write(f"l{i}.wav", a[int(s0 * sr):int(s1 * sr)], sr)
        ws = [[w, round(max(0, st[k] - s0), 3), round(min(s1, en[k]) - s0, 3)] for k, (j, w) in enumerate(sw) if j == i]
        meta.append({"text": l[0], "cap": l[1], "dur": s1 - s0, "sr": sr, "speaker": l[2], "emotion": l[3] if len(l) > 3 else "neutral", "words": ws})
        nc = len(l[1].split())
        if nc != len(ws): print(f"  line {i}: caption has {nc} words, spoken {len(ws)} — make them match")
    json.dump(meta, open("meta.json", "w"), indent=1)
    print("total", round(bounds[-1], 2), [round(m["dur"], 2) for m in meta])


if __name__ == "__main__":
    verify() if sys.argv[1] == "--verify" else cut(sys.argv[1])

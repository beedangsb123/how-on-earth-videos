"""check_energy.py (added 2026-12-27) — Bidhan: "the energy of the 2 people talking doesn't match sometimes. Can you make sure
they do, keeping the model of the conversation intact." check_levels only matches LOUDNESS (audio2 evens it out anyway); a
voice can be equally loud and still sound half asleep. This measures how hard each line is DELIVERED, on the raw l*.wav:
  effort = spectral tilt, 1-5 kHz against < 1 kHz (dB): a pushed, lively voice is brighter than a relaxed one
  lift   = the line's median pitch against that speaker's own median over the video (semitones)
  pace   = words per second of voiced time
Each is compared with the speaker's OWN norm, so a deep man and a bright woman are comparable:
  energy = effort/2.5 + lift/3 + pace/1.2   (each as a difference from the speaker's norm; ~ +-1 = a clear change)
FAIL when two neighbouring lines by different speakers differ by more than --max (default 1.8): one is up, the other is not.
WARN when a speaker's energy sinks through the video (last third vs first third < -1.2).
Run once per dialogue, right after cut_asr/realign and BEFORE rendering. It can't judge acting;
it finds the exchange to re-record. Speaker-relative: it cannot see one voice that is low-key from start to finish, so audition the two voices TOGETHER.
A planned deadpan line is allowed: script "energy_ok": [i] (max 1 joke per video; "How on Earth?" may be a second).
usage: python check_energy.py [workdir] [--max 1.8] [--script script_NNN.json]"""
import json, os, sys
import numpy as np, soundfile as sf, librosa
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from check_prosody import f0_range


def feats(path, nwords):
    a, sr = sf.read(path); a = a.mean(1) if a.ndim > 1 else a
    y = librosa.resample(a.astype(np.float32), orig_sr=sr, target_sr=16000)
    S = np.abs(librosa.stft(y, n_fft=512, hop_length=160)) ** 2; f = librosa.fft_frequencies(sr=16000, n_fft=512)
    e = S.sum(0); v = e > np.percentile(e, 95) * 0.03
    eff = 10 * np.log10(S[(f >= 1000) & (f < 5000)][:, v].sum() / (S[(f >= 50) & (f < 1000)][:, v].sum() + 1e-12) + 1e-12)
    return eff, f0_range(path)[1], nwords / max(0.2, v.sum() * 0.01)


def main():
    args = sys.argv[1:]; wd = args[0] if args and not args[0].startswith("--") else "."
    mx = float(args[args.index("--max") + 1]) if "--max" in args else 1.8
    SC = json.load(open(args[args.index("--script") + 1])) if "--script" in args else {}; ok = SC.get("energy_ok", [])
    meta = json.load(open(os.path.join(wd, "meta.json"))); n = len(meta)
    X = np.array([feats(os.path.join(wd, f"l{i}.wav"), len(m["words"])) for i, m in enumerate(meta)])
    spk = [m["speaker"] for m in meta]; E = np.zeros(n)
    for s in set(spk):
        k = [i for i in range(n) if spk[i] == s]; md = np.median(X[k], 0)
        for i in k:
            lift = 12 * np.log2(max(X[i, 1], 1) / max(md[1], 1))
            E[i] = np.clip((X[i, 0] - md[0]) / 2.5, -2, 2) + np.clip(lift / 3, -2, 2) + np.clip((X[i, 2] - md[2]) / 1.2, -1.5, 1.5)
    lab = SC.get('energy', []); lab = lab if len(lab) == n else []
    bad = []
    for i in range(n):
        gap = E[i] - E[i - 1] if i and spk[i] != spk[i - 1] else 0.0
        # 2027-01-01 (Bidhan: 044 sounds "overly fake excited"): the lines need not be equally LOUD, they must fit what was written.
        # script "energy": [1 calm / 2 lively / 3 big] per line -> a planned step between neighbours widens the limit; never fix a FAIL by adding [excited].
        lim = mx + .9 * abs(lab[i] - lab[i - 1]) if i and lab else mx
        # Two calm/normal lines (labels 1-2): pace and the small ups and downs of ordinary speech are not a mismatch. What sounds wrong is one person shouting
        # at a calm one, so there compare only brightness + pitch lift and allow one step more; a line under 3 words has no measurable pitch -> not judged.
        if i and lab and lab[i] < 3 and lab[i - 1] < 3 and spk[i] != spk[i - 1]:
            z = lambda j: E[j] - np.clip((X[j, 2] - np.median([X[q, 2] for q in range(n) if spk[q] == spk[j]])) / 1.2, -1.5, 1.5)
            gap = z(i) - z(i - 1); lim = max(lim, 2.7)
            if min(len(meta[i]["words"]), len(meta[i - 1]["words"])) < 3: gap = 0.0
        if abs(gap) > lim and i not in ok and i - 1 not in ok: bad.append(i)
        print(f"l{i:<2} {spk[i]} effort {X[i,0]:6.1f} dB  pitch {X[i,1]:4.0f} Hz  {X[i,2]:3.1f} w/s  energy {E[i]:+4.1f}  gap {gap:+4.1f} {'MISMATCH' if i in bad else ''}")
    for s in sorted(set(spk)):
        k = [i for i in range(n) if spk[i] == s]
        if len(k) >= 3:
            t = max(1, len(k) // 3); d = E[k[-t:]].mean() - E[k[:t]].mean()
            if d < -1.2: print(f"WARN speaker {s} sinks through the video ({d:+.1f})")
    print("RESULT:", f"FAIL (re-record exchanges at lines {bad})" if bad else "PASS"); sys.exit(1 if bad else 0)


if __name__ == "__main__": main()

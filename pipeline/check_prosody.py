"""check_prosody.py (added 2026-12-09, video 022) — PLAYBOOK "BIDHAN 2026-12-08": the first sentence decides; flat voices
read as AI. Measures how much each line's pitch MOVES, so a flat read is caught before rendering / before choosing voices.
Per line: pYIN F0 (librosa, 60-500 Hz) on the voiced frames; range = 90th - 10th percentile in semitones; also the
speaking rate (voiced frames per second is not reliable -> uses meta.json words when present).
FAIL if any of the --must lines (default: 0,1 = hook + first reaction) moves less than --min semitones (default 3.0).
usage: python check_prosody.py [workdir] [--must 0,1] [--min 3.0]        (workdir with l0.wav, l1.wav, ... [+ meta.json])
       python check_prosody.py --wavs a.wav b.wav ...                    (audition: score loose files, no FAIL)"""
import sys, os, glob, json
import numpy as np, soundfile as sf, librosa


def f0_range(path):
    a, sr = sf.read(path); a = a.mean(1) if a.ndim > 1 else a
    y = librosa.resample(a.astype(np.float32), orig_sr=sr, target_sr=16000)
    f0, vflag, _ = librosa.pyin(y, fmin=60, fmax=500, sr=16000, frame_length=1024)
    f = f0[vflag & ~np.isnan(f0)]
    if len(f) < 8: return 0.0, 0.0, len(y) / 16000
    st = 12 * np.log2(f / np.median(f))
    return float(np.percentile(st, 90) - np.percentile(st, 10)), float(np.median(f)), len(y) / 16000


def main():
    args = sys.argv[1:]
    if args and args[0] == "--wavs":
        for p in args[1:]:
            r, med, d = f0_range(p); print(f"{os.path.basename(p):28s} range {r:4.1f} st  median {med:5.0f} Hz  {d:4.1f} s")
        return
    wd = args[0] if args and not args[0].startswith("--") else "."
    must = [0, 1]; mn = 3.0
    if "--must" in args: must = [int(x) for x in args[args.index("--must") + 1].split(",")]
    if "--min" in args: mn = float(args[args.index("--min") + 1])
    meta = json.load(open(os.path.join(wd, "meta.json"))) if os.path.exists(os.path.join(wd, "meta.json")) else None
    n = len(glob.glob(os.path.join(wd, "l[0-9]*.wav"))); bad = []
    for i in range(n):
        r, med, d = f0_range(os.path.join(wd, f"l{i}.wav"))
        spk = meta[i]["speaker"] if meta else "?"
        nw = len(meta[i]["words"]) if meta and meta[i].get("words") else 0
        flag = "FLAT" if r < mn else ""
        if r < mn and i in must: bad.append(i)
        print(f"l{i:<2} {spk} range {r:4.1f} st  median {med:4.0f} Hz  {nw / max(d, 0.1):3.1f} w/s  {flag}")
    print("RESULT:", "FAIL (flat: " + ",".join(map(str, bad)) + ")" if bad else "PASS")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()

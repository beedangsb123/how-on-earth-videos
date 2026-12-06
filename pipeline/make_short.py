"""make_short.py (added 2026-12-05, video 018) — build the SHORT-cut work dir from the full one in one step.
Before: the short dir (PLAYBOOK "TWO LENGTHS" step 3) was assembled by hand every run. Now:
  python make_short.py <full_workdir> <short_workdir> <script.json>
copies the kept l{i}.wav renumbered 0..n-1, writes meta.json with "orig" = the line's full-script index (renders keep
their scene numbers; dropped lines get no time), links media*/ and clip_* so the render finds the same assets.
Drops = script "short_drop" (0-based line indices; never the hook, the HOW, the verdict or the follow + teaser)."""
import json, os, shutil, sys, glob
full, short, script = sys.argv[1:4]
S = json.load(open(script)); drop = set(S.get("short_drop", []))
os.makedirs(short, exist_ok=True)
for f in glob.glob(os.path.join(short, "l*.wav")): os.remove(f)
meta = json.load(open(os.path.join(full, "meta.json"))); out = []
for i, m in enumerate(meta):
    if i in drop: continue
    shutil.copy(os.path.join(full, f"l{i}.wav"), os.path.join(short, f"l{len(out)}.wav"))
    out.append({**m, "orig": i})
# 2026-12-06 (Bidhan: "signs of incompleteness with words"): on the 017 short two lines whose neighbour had been dropped
# ran together ("That's a piercing dress code"). At every JOIN (a dropped line between two kept ones) make sure the
# pause is >= 0.3 s by padding the earlier line with silence, and print the join so the script can be read across it.
import numpy as np, soundfile as sf
def _edges(p):
    a, sr = sf.read(p); m = a.mean(1) if a.ndim > 1 else a; w = int(0.005 * sr); n = len(m) // w
    r = np.sqrt((m[:n * w].reshape(n, w) ** 2).mean(1)); pk = np.percentile(r, 99)
    return a, sr, np.argmax(r > 0.08 * pk) * 0.005, (n - 1 - np.max(np.nonzero(r > 0.05 * pk))) * 0.005
for k in range(len(out) - 1):
    if out[k + 1]["orig"] == out[k]["orig"] + 1: continue
    pa, pb = os.path.join(short, f"l{k}.wav"), os.path.join(short, f"l{k + 1}.wav")
    a, sr, _, tail = _edges(pa); _, _, lead, _ = _edges(pb); gap = tail + lead
    if gap < 0.3:
        pad = np.zeros((int((0.3 - gap) * sr),) + a.shape[1:]); sf.write(pa, np.concatenate([a, pad]), sr); out[k]["dur"] = (len(a) + len(pad)) / sr
    print(f"JOIN {out[k]['orig']}->{out[k + 1]['orig']} pause {max(gap, 0.3):.2f}s: ...{out[k]['cap'][-45:]} || {out[k + 1]['cap'][:45]}...")
json.dump(out, open(os.path.join(short, "meta.json"), "w"))
for p in glob.glob(os.path.join(full, "media*")) + glob.glob(os.path.join(full, "clip_*")):
    d = os.path.join(short, os.path.basename(p))
    if not os.path.exists(d): os.symlink(os.path.abspath(p), d)
print(f"short: kept {len(out)}/{len(meta)} lines, voice {sum(m['dur'] for m in out):.2f} s (dropped {sorted(drop)})")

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
json.dump(out, open(os.path.join(short, "meta.json"), "w"))
for p in glob.glob(os.path.join(full, "media*")) + glob.glob(os.path.join(full, "clip_*")):
    d = os.path.join(short, os.path.basename(p))
    if not os.path.exists(d): os.symlink(os.path.abspath(p), d)
print(f"short: kept {len(out)}/{len(meta)} lines, voice {sum(m['dur'] for m in out):.2f} s (dropped {sorted(drop)})")

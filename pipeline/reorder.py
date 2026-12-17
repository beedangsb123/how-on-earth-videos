"""reorder.py (added 2026-12-17) — make an alternative OPENING from the same recording, for an Instagram Trial Reel.
usage: python reorder.py <src_workdir> <dst_workdir> 2,0,1,3,4,...     (line order to play; every line exactly once)
Writes dst: l*.wav + meta.json in play order (audio2, checks), meta_orig.json in script order (the render, with env ORDER),
script.json in play order (check_final), media -> symlink. Then: ORDER=2,0,1,... build_cuts.sh <dst> out.mp4 render_NNN.py"""
import sys, os, json, shutil
src, dst, order = sys.argv[1], os.path.abspath(sys.argv[2]), [int(v) for v in sys.argv[3].split(",")]
m = json.load(open(f"{src}/meta.json")); assert sorted(order) == list(range(len(m)))
os.makedirs(dst, exist_ok=True); json.dump(m, open(f"{dst}/meta_orig.json", "w"))
json.dump([m[i] for i in order], open(f"{dst}/meta.json", "w"), indent=1)
for k, i in enumerate(order): shutil.copy(f"{src}/l{i}.wav", f"{dst}/l{k}.wav")
sc = [f for f in os.listdir(src) if f.startswith("script_") and f.endswith(".json")][0]
S = json.load(open(f"{src}/{sc}")); S["lines"] = [S["lines"][i] for i in order]; json.dump(S, open(f"{dst}/script.json", "w"))
if not os.path.exists(f"{dst}/media"): os.symlink(os.path.abspath(f"{src}/media"), f"{dst}/media")

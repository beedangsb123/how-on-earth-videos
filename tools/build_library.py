"""build_library.py (2026-12-30, Bidhan: "learn from Orbit Gossip, the categorisation"). Same idea as Orbit Gossip's builder, adapted to this repo's LOG.md layout.
Rebuilds library/ from the real source files. NOTHING is retyped or summarised: every file is copied verbatim from LOG.md, pipeline/script_NNN.json and videos/NNN-captions.json.
  library/INDEX.md              one row per video: number, post date, series, links to every file
  library/stories/NNN-slug.md   spoken lines + the video's LOG.md entry, verbatim
  library/prompts/NNN-slug.md   what was sent to ElevenLabs (voices, model, settings, every line with its emotion tag) + on-screen captions + platform captions
  library/renders/NNN/          contact.jpg (frames at 0, 25, 50, 75 % of the video) + any test stills copied in by the daily run
  library/concepts/CONCEPTS.md  hand-kept list of ideas (idea / planned / testing / used / dropped): NOT generated, never overwritten
usage: python tools/build_library.py [--no-frames]   (safe to run every day)"""
import ast, glob, json, os, re, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT)
LIB = "library"; NOFR = "--no-frames" in sys.argv
for d in ("stories", "prompts", "renders", "concepts"): os.makedirs(f"{LIB}/{d}", exist_ok=True)

# The emotion -> tag table is read from tts_el.py itself, so it can never drift from what is really sent.
src = open("pipeline/tts_el.py", encoding="utf-8").read()
TAGS = next(ast.literal_eval(n.value) for n in ast.parse(src).body if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "TAGS")

# LOG.md has two row styles: "| 012 | date | ..." (to 036) and "| date | **037 ...** ..." (from 037). An entry runs until the next video's row.
A = re.compile(r"^\| (\d{3}[a-z]?) \| (.*)$"); B = re.compile(r"^\| (\d{4}-\d\d-\d\d[^|]*)\| \*\*(\d{3}[a-z]?)\b")
entries, cur = {}, None
for line in open("LOG.md", encoding="utf-8").read().split("\n"):
    a, b = A.match(line), B.match(line)
    if a: cur = a[1]; entries[cur] = [a[2].split("|")[0].strip(), [line]]
    elif b: cur = b[2]; entries[cur] = [b[1].strip(), [line]]
    elif cur: entries[cur][1].append(line)


def final_video(n, body):
    """The file that was really posted: 'FINAL = videos/...' in the log, else the first main cut the log names, else the newest version on disk."""
    m = re.search(r"FINAL = (videos/\S+?\.mp4)", body)
    if m and os.path.exists(m[1]): return m[1]
    on_disk = [f for f in sorted(glob.glob(f"videos/{n}-*.mp4")) if not re.search(r"-story-part|-bonus-|-v\d-story", f)]
    ver = lambda f: int((re.search(r"-v(\d+)\.mp4$", f) or [0, 1])[1])
    full = [f for f in on_disk if "-short" not in f] or on_disk
    return max(full, key=ver) if full else None


def script_for(n):
    base = n if os.path.exists(f"pipeline/script_{n}.json") else None
    later = sorted(p for p in glob.glob(f"pipeline/script_{n}[b-z].json")) if n not in ("002",) else []
    return later[-1] if later else (f"pipeline/script_{base}.json" if base else None)


def contact(video, out):
    if NOFR or os.path.exists(out): return
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", video])); tmp = []
    for k, f in enumerate((0.0, .25, .5, .75)):
        p = f"{out}.{k}.jpg"; tmp.append(p)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{dur * f:.2f}", "-i", video, "-frames:v", "1", "-vf", "scale=270:480", p], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y"] + sum([["-i", p] for p in tmp], []) + ["-filter_complex", "hstack=inputs=4", "-q:v", "4", out], check=True)
    for p in tmp: os.remove(p)


def series(body, title=""):
    m = re.search(r"/ (?:(WHAT IF) (#\d+)|(Ancient 7|7 Wonders)(?: Wonders)? (#?\d/7))", title)  # the published title names the series; the log row may only tease the next one
    if m: return f"What if {m[2]}" if m[1] else ("Ancient 7 Wonders " if m[3] == "Ancient 7" else "7 Wonders ") + "#" + m[4].lstrip("#")
    row = body.split("\n", 1)[0]
    for pat, name in ((r"WHAT IF", "What if"), (r"ANCIENT 7", "Ancient 7 Wonders"), (r"7 WONDERS", "7 Wonders"), (r"HOW ON EARTH NEWS", "How On Earth News"),
                      (r"HOW ON EARTH WEATHER", "How On Earth Weather"), (r"TREND \(", "Trend")):
        m = re.search(pat + r"\"? ?(#\d+(?:/\d)?)?", row)
        if m: return (name + " " + (m[1] or "")).strip()
    return ""


rows, gaps = [], []
for n in sorted(entries):
    when, body = entries[n][0], "\n".join(entries[n][1]).rstrip(); vid, scr = final_video(n, body), script_for(n)
    slug = os.path.basename(vid)[len(n) + 1:-4] if vid else "no-video"
    slug = re.sub(r"-v\d+$", "", slug); title = slug.replace("-", " ").capitalize()
    S = json.load(open(scr, encoding="utf-8")) if scr else {}; lines = S.get("lines", [])
    rend = next((p for p in (f"pipeline/render_{os.path.basename(scr)[7:-5]}.py" if scr else "", f"pipeline/render_{n}.py") if p and os.path.exists(p)), None)
    cred = f"pipeline/credits_{n}.txt"; cap = f"videos/{n}-captions.json"
    if os.path.exists(cap):  # the real published YouTube title beats a title made from the file name
        yt = json.load(open(cap, encoding="utf-8")).get("youtube", {}).get("title")
        if yt: title = yt.replace("#shorts", "").replace("|", "/").strip()
    link = lambda p, none: f"[{p}](../../{p})" if p and os.path.exists(p) else none
    who = lambda l: l[2] if len(l) > 2 else "narrator"
    st = [f"# {n}: {title}", "", f"- Post date in the log: {when}", f"- Video: {link(vid, '(none in repo)')}", *([f"- Shorter cut also made: {link(sh, '')}" for sh in sorted(glob.glob(f"videos/{n}-*-short*.mp4"))[-1:]]), f"- Script: {link(scr, '(none kept)')}", f"- Render code: {link(rend, '(none kept)')}",
          f"- Image credits: {link(cred, '(see the log entry)')}", f"- Prompts: [prompts/{n}-{slug}.md](../prompts/{n}-{slug}.md) · Renders: [renders/{n}/](../renders/{n}/)", "",
          "> Generated by tools/build_library.py. Do not edit here: fix LOG.md or the script JSON and run it again.", ""]
    if lines:
        st += ["## Script (as written; the log says which lines were cut)", ""] + [f"{i}. **{who(l)}**: {l[0]}" for i, l in enumerate(lines)] + [""]
        for k in ("drop", "cut_lines"):
            if S.get(k): st += [f"`{k}` in the script JSON (line numbers from 0): {json.dumps(S[k], ensure_ascii=False)}", ""]
    st += ["## LOG.md entry (verbatim)", "", body, ""]
    open(f"{LIB}/stories/{n}-{slug}.md", "w", encoding="utf-8").write("\n".join(st))

    pr = [f"# {n}: prompts and captions", "", "> Generated from the script JSON and the captions JSON. Nothing is retyped.", ""]
    if S:
        v = S.get("voices") or {}
        pr += ["## Voice settings", "", f"- Model: {S.get('model_id') or S.get('model') or '(not set in the JSON: the engine default of that day)'}",
               f"- Settings: {json.dumps(S['settings']) if S.get('settings') else '(not set in the JSON)'}",
               "- Voices: " + (json.dumps(v) if v else json.dumps(S.get("voice")) if S.get("voice") else "(see the log entry)"), "", "## Lines as sent", ""]
        for i, l in enumerate(lines):
            emo = l[3] if len(l) > 3 else ""; tag = TAGS.get(emo, "") if isinstance(emo, str) else ""
            if l[0].startswith("["): tag = ""
            pr.append(f"{i}. {who(l)}: `{(tag + ' ' if tag else '') + l[0]}`")
        pr += ["", "## On-screen captions", ""] + [f"{i}. {l[1]}" for i, l in enumerate(lines) if len(l) > 1]
        extra = {k: S[k] for k in S if k not in ("voices", "voice", "model_id", "model", "settings", "lines")}
        if extra: pr += ["", "## Other fields", "", "```json", json.dumps(extra, indent=1, ensure_ascii=False), "```"]
    else: pr += ["(no script JSON kept for this video; see the story file)"]
    if os.path.exists(cap):
        pr += ["", f"## Platform captions (verbatim, {cap})", ""]
        for k, x in json.load(open(cap, encoding="utf-8")).items():
            pr += [f"### {k}: {x.get('time', '')}, post {x.get('post_id', '')}", ""] + ([f"Title: {x['title']}", ""] if x.get("title") else []) + ["```", x.get("text", ""), "```"]
            if x.get("first_comment"): pr += [f"First comment: {x['first_comment']}"]
            if x.get("tags"): pr += [f"Tags: {', '.join(x['tags'])}"]
            pr += [""]
    open(f"{LIB}/prompts/{n}-{slug}.md", "w", encoding="utf-8").write("\n".join(pr) + "\n")

    os.makedirs(f"{LIB}/renders/{n}", exist_ok=True)
    if vid: contact(vid, f"{LIB}/renders/{n}/contact.jpg")
    miss = [w for w, p in (("video", vid), ("script", scr), ("captions", cap if os.path.exists(cap) else None)) if not p]
    if miss: gaps.append(f"{n} ({', '.join(miss)})")
    rows.append(f"| {n} | {when[:10]} | {title} | {series(body, title)} | [story](stories/{n}-{slug}.md) · [prompts](prompts/{n}-{slug}.md) · [renders](renders/{n}/) |")

open(f"{LIB}/INDEX.md", "w", encoding="utf-8").write("\n".join([
    "# How On Earth library: index", "", "The files linked here are the source of truth (generated by `python tools/build_library.py`). Find the video in this table, open its story file,",
    "then follow its links. Ideas for later: [concepts/CONCEPTS.md](concepts/CONCEPTS.md). Rules: [README.md](README.md).", "",
    f"Not kept for: {'; '.join(gaps) if gaps else 'nothing missing'}.", "", "| # | Post date | Video | Series | Files |", "|---|---|---|---|---|"] + rows) + "\n")
print("library rebuilt:", len(rows), "videos; missing:", gaps)

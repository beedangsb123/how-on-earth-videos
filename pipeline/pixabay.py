"""pixabay.py (added 2026-12-01, video 014) — search + download Pixabay photos/videos with the credit line captured.
Before: each render searched Pixabay by hand with curl. Now one helper, same spirit as fetch_media.py.
Key: env PIXABAY_KEY or /home/claude/.pixabay_key (NEVER commit or print it: the repo is public).
usage:
  python pixabay.py photo "golden gate fog" [n]          -> lists id, size, user, tags, page
  python pixabay.py video "ship fog" [n]                 -> lists id, duration, size, user, tags
  python pixabay.py get photo|video <id> outdir [name]   -> downloads largest image / 1080p-ish video, appends credits.txt
Licence: Pixabay Content License (free, no attribution needed) — we still credit "<user> / Pixabay" in captions."""
import time, json, os, subprocess, sys, urllib.parse


def key():
    k = os.environ.get("PIXABAY_KEY")
    if not k:
        k = open("/home/claude/.pixabay_key").read().strip()
    return k


def api(kind, **q):
    base = "https://pixabay.com/api/" + ("videos/" if kind == "video" else "")
    q["key"] = key()
    for i in range(5):   # 2026-12-02: the API intermittently returns an empty/non-JSON body (rate limit) -> back off + retry
        out = subprocess.run(["curl", "-s", "-m", "60", base + "?" + urllib.parse.urlencode(q)], capture_output=True).stdout
        try: return json.loads(out)
        except ValueError: time.sleep(2 + 3 * i)
    raise RuntimeError("Pixabay API: no JSON after 5 tries")


def search(kind, query, n=10):
    q = dict(q=query, per_page=max(3, n), safesearch="true")
    if kind == "photo": q["image_type"] = "photo"
    for h in api(kind, **q).get("hits", [])[:n]:
        if kind == "photo":
            print(h["id"], f'{h["imageWidth"]}x{h["imageHeight"]}', h["user"], "|", h["tags"])
        else:
            v = h["videos"].get("large") or h["videos"]["medium"]
            print(h["id"], f'{h["duration"]}s', f'{v["width"]}x{v["height"]}', h["user"], "|", h["tags"])


def get(kind, pid, outdir, name=None):
    os.makedirs(outdir, exist_ok=True)
    h = api(kind, id=pid)["hits"][0]
    if kind == "photo":
        url = h.get("largeImageURL") or h["webformatURL"]; ext = ".jpg"
    else:
        vs = h["videos"]; v = vs.get("large") if vs.get("large", {}).get("url") else vs["medium"]; url = v["url"]; ext = ".mp4"
    fn = os.path.join(outdir, (name or f"pixabay_{kind}_{pid}") + ext)
    subprocess.check_call(["curl", "-s", "-m", "300", "-o", fn, url])
    with open(os.path.join(outdir, "credits.txt"), "a") as f:
        f.write(f"{os.path.basename(fn)}: {h['user']} / Pixabay ({kind} {pid}, Pixabay Content License)\n")
    print(fn, h["user"])


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] in ("photo", "video"): search(a[0], a[1], int(a[2]) if len(a) > 2 else 10)
    elif a[0] == "get": get(a[1], a[2], a[3], a[4] if len(a) > 4 else None)

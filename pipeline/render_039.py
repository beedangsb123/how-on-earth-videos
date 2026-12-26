"""Video 039 — WHAT IF #7: what if you dropped Mount Everest into the deepest ocean? (teased in 038). Posts Mon 28 Dec 2026
10:00 Sydney. ONE cut. Narrator SEKOU (South African, eleven_v4) + SARAH (American, reactions).
RELATABLE running gag: MY SINGLE LIFE — the dating-app height filter -> "it's not short, the ocean's just tall" -> deeper than
any conversation I've had on a date -> the pressure = my mom asking when I'm getting married.
Facts: see script_039.json note (NOAA NCEI, Royal Museums Greenwich, UCL Culture Online, 2020 Everest survey).
NEW LOOK v36 "sink test": REAL measured cross-sections (pipeline/profile.py: AWS Terrain Tiles = SRTM on land, ETOPO1/GMRT
under the sea) — Everest's real east-west ridge line filled with a real Everest photo, dropped TO SCALE (vertical x6) into the
real north-south section through the Challenger Deep; the water line closes over it, a SUMMIT DEPTH counter rolls to -2,086 m,
a real GoPro "going under" clip for the hook, a dating-app height filter, a date chat with a depth gauge, a pressure dial,
mum's notification stack.
NEW transition: SEA DRAIN (a deep-water overlay with a wavy surface line and bubbles drains down out of the frame).
Everest is sacred (Chomolungma / Sagarmatha): never personified, no faith jokes — spice only on the reactor's dating life.
usage (work dir with meta.json, media/, everest.json, trench.json):  python render_039.py stills <prefix> t1 t2 ... | beats | full [a b out]"""
import cairo, json, math, os, sys, glob, subprocess
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine
from engine import *
from photo import Photo, to_ctx, blur, haze
from photo import finish as _finish
from clips import extract, Clip
from profile import load as pload
import flat

Image.MAX_IMAGE_PIXELS = None
INK = hexc("0B1A2E"); SEA = hexc("1E6FD8"); DEEP = hexc("06213F"); CYAN = hexc("4FD8FF"); GOLDY = hexc("FFC94A")
CREAM = hexc("F6F1E7"); PINK = hexc("FF6FA8"); GREY = hexc("7D8794"); ROCK = hexc("5A4636"); RED = hexc("E8443A")
SNOW = hexc("EEF4FA"); MINT = hexc("2EC4B6")
engine.CAP_ACCENT = GOLDY


def finish(a, t, **kw): return _finish(haze(a, t), t, **kw)


meta = json.load(open("meta.json")); NL = len(meta); assert NL == 9
PRE, END = 0.2, 2.5
STARTS, DURS = [], []; _t = PRE
for m in meta: STARTS.append(_t); DURS.append(m["dur"]); _t += m["dur"]
STARTS.append(_t); DURS.append(END); TOTAL = _t + END
STARTS[0] = 0.0; DURS[0] += PRE


def wt(i, key, nth=0):
    k = 0
    for w in meta[i]["words"]:
        x = w[0].lower().strip(".,!?'\":")
        if x == key.lower() or (len(key) > 2 and x.startswith(key.lower())):
            if k == nth: return w[1]
            k += 1
    raise KeyError(f"wt: line {i} has no word {key!r} (nth {nth})")


def M(p): return [f for f in sorted(glob.glob(f"media/{p}*")) if os.path.isfile(f) and os.path.getsize(f) > 100][0]


SPLIT = Clip(extract(M("split_v"), 0.0, 6.0, "clip_split"))                                   # BINGIL 203660 / Pixabay (real, NOT Everest)
BLUE = Clip(extract(M("blue_v"), 1.0, 8.0, "clip_blue", crop=(1312, 0, 1215, 2160)))          # ChristianBodhi 48596 / Pixabay
GLOW = Clip(extract(M("glow_v"), 0.0, 6.0, "clip_glow", crop=(1312, 0, 1215, 2160)))          # RoyBuri 26818 / Pixabay (aquarium)
EVK = Photo(M("evsimon"), maxz=1.25)    # Simon 413 — Everest from the Nepal side (Nuptse in front)
EVN = Photo(M("everest."), maxz=1.25)   # 10500861 4025999 — Everest north face
EVS = Photo(M("evsun"), maxz=1.25)      # peteranta 3297562 — Everest at sunset
ELE = Photo(M("eleph"), maxz=1.2)       # Jürgen_Bierlein 7463340 — elephants
OLY = Photo(M("olympia"), maxz=1.2)     # Parasit 2721244 — Olympia (teaser)
pill, stamp = flat.pill, flat.stamp
SURF = None

flat.use_speaker_colours(engine, {"M": ("SEKOU", "narrator", GOLDY), "F": ("SARAH", "single, has filters", PINK)})
FIRST = {}
for _o, m in enumerate(meta): FIRST.setdefault(m["speaker"], _o)

# ---------------- the measured profiles ----------------
dE, hE = pload("everest.json"); dT, hT = pload("trench.json")
iE = int(np.argmax(hE)); dE = dE - dE[iE]          # summit at x = 0
iT = int(np.argmin(hT)); dT = dT - dT[iT]          # deepest point at x = 0
EV_TOP, DEEP_M = 8849, 10935                       # labels: official survey numbers (tiles smooth the extremes)
PXKM = 7.7; PXM = 0.046                            # 7.7 px per km across, 46 px per km down -> vertical x6
YSEA = 744


def yof(h, ysea=YSEA): return ysea - h * PXM


_im = EVK.im; SKY = np.asarray(_im.crop((0, 0, _im.width, int(_im.height * 0.17))).resize((W, H)), np.float32)   # real blue sky only


def bgwater(c, t, ysea=YSEA, dim=0.55):
    """real underwater footage below the sea line, Everest sunset sky above it"""
    a = BLUE.at(t % 7.0).astype(np.float32) * dim
    a[: max(0, int(ysea))] = 0
    sky = SKY
    a[: max(0, int(ysea))] = sky[: max(0, int(ysea))]
    to_ctx(c, finish(a, t, vign=0.2))


def seabed(c, ysea=YSEA, xc=W / 2):
    pts = [(xc + d * PXKM, yof(h, ysea)) for d, h in zip(dT, hT)]
    c.move_to(-20, H + 20)
    for p in pts: c.line_to(*p)
    c.line_to(W + 20, H + 20); c.close_path()
    g = cairo.LinearGradient(0, ysea + 120, 0, H); g.add_color_stop_rgb(0, *hexc("7A5C44")); g.add_color_stop_rgb(1, *hexc("4A382A"))
    c.set_source(g); c.fill_preserve(); c.save(); c.clip()
    rng = np.random.default_rng(4)
    for k in range(70):   # strata lines (texture: the edge band must never be flat)
        y = ysea + 150 + k * 18 + rng.normal() * 4
        c.set_source_rgba(0, 0, 0, 0.12 + 0.1 * rng.random()); c.set_line_width(3 + 3 * rng.random())
        c.move_to(-10, y)
        for x in range(0, W + 60, 60): c.line_to(x, y + 8 * math.sin(x * 0.01 + k))
        c.stroke()
    for k in range(40):   # bottom-edge band: coarse light/dark strata + pebbles (edge check needs std > 6)
        y = H - 320 + k * 8
        c.set_source_rgba(*((1, 0.92, 0.8) if k % 2 else (0, 0, 0)), 0.10 + 0.12 * rng.random()); c.set_line_width(3)
        c.move_to(-10, y)
        for x in range(0, W + 40, 40): c.line_to(x, y + 6 * math.sin(x * 0.02 + k * 1.7))
        c.stroke()
    for k in range(180):
        c.set_source_rgba(*((0.85, 0.72, 0.58) if k % 3 else (0.15, 0.1, 0.07)), 0.6); c.arc(rng.random() * W, H - 300 + rng.random() * 300, 3 + 7 * rng.random(), 0, 6.3); c.fill()
    for k in range(260):
        c.set_source_rgba(1, 0.9, 0.75, 0.05 + 0.08 * rng.random()); c.arc(rng.random() * W, ysea + 200 + rng.random() * (H - ysea), 2 + 3 * rng.random(), 0, 6.3); c.fill()
    c.restore()
    c.set_source_rgba(*hexc("C9A27E"), 0.9); c.set_line_width(5); c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    c.stroke()


def everest(c, xc, drop, ysea=YSEA, alpha=1.0, t=0.0):
    """Everest's real ridge line, lowered by `drop` metres, filled with the real photo"""
    pts = [(xc + d * PXKM, yof(h - drop, ysea)) for d, h in zip(dE, hE)]
    lo = yof(-drop - 250, ysea) if drop > 0 else ysea + 2; sl = 0.3
    c.save(); c.move_to(pts[0][0] - (lo - pts[0][1]) * sl, lo)
    for p in pts: c.line_to(*p)
    c.line_to(pts[-1][0] + (lo - pts[-1][1]) * sl, lo); c.close_path(); c.clip_preserve()
    a = EVN.kb(0.5, 1.0, 1.0, (0.5, 0.35), (0.5, 0.35)).astype(np.float32)
    sh = int(np.clip(yof(EV_TOP - drop, ysea) - 260, -1500, 1500))    # slide the photo with the mountain
    a = np.roll(a, sh, axis=0)
    to_ctx(c, a * alpha + (1 - alpha) * 40)
    g = cairo.LinearGradient(0, yof(6000 - drop, ysea), 0, yof(-3000 - drop, ysea)); g.add_color_stop_rgba(0, 0.3, 0.25, 0.2, 0); g.add_color_stop_rgba(1, 0.25, 0.2, 0.16, 0.95)
    c.set_source(g); c.fill(); c.restore()
    c.set_source_rgba(*SNOW, 0.9); c.set_line_width(4); c.move_to(pts[0][0] - (lo - pts[0][1]) * sl, lo)
    for p in pts: c.line_to(*p)
    c.line_to(pts[-1][0] + (lo - pts[-1][1]) * sl, lo)
    c.stroke()
    return pts[iE]


def water(c, t, ysea=YSEA, a=0.42):
    if ysea >= H: return
    c.set_source_rgba(*SEA, a); c.rectangle(0, ysea, W, H - ysea); c.fill()
    c.set_source_rgba(1, 1, 1, 0.85); c.set_line_width(5); c.move_to(0, ysea)
    for x in range(0, W + 30, 30): c.line_to(x, ysea + 7 * math.sin(x * 0.03 + t * 4))
    c.stroke()
    text(c, "SEA LEVEL", W - 60, ysea - 16, 26, col=WHITE, align="right", alpha=0.9)


def marker(c, x, y, s, t, col=GOLDY, left=False, size=34):
    if t <= 0: return
    a = ease(t / 0.25); c.set_source_rgba(*col, a); c.arc(x, y, 10, 0, 6.3); c.fill()
    c.set_line_width(4); dx = -60 if left else 60; c.move_to(x, y); c.line_to(x + dx, y - 50); c.stroke()
    w = text_w(c, s, size) + 36; bx = x + dx - (w if left else 0)
    c.set_source_rgba(*INK, 0.85 * a); rrect(c, bx, y - 50 - size * 0.9, w, size * 1.4, 14); c.fill()
    text(c, s, bx + w / 2, y - 50 + size * 0.25, size, col=col, alpha=a)


def counter(c, label, val, t, y=440, sub=None, col=GOLDY, x=W / 2, w=860):
    if not card(c, x, y, w, 200 if sub else 170, t, col=INK): return
    hw = w / 2 - 35
    text(c, label, -hw, -40, 30, col=CREAM, align="left")
    if sub: text(c, sub, -hw, 82, 24, col=CYAN, align="left")
    text(c, val, -hw, 40, min(80, 80 * 2 * hw / max(1, text_w(c, val, 80))), col=col, align="left")
    c.restore()


def card(c, x, y, w, h, t, ang=0.0, col=WHITE, r=34):
    if t <= 0: return False
    k = back(min(1, t / 0.3)); c.save(); c.translate(x, y); c.rotate(ang); c.scale(k, k)
    c.set_source_rgba(0, 0, 0, 0.35); rrect(c, -w / 2 + 10, -h / 2 + 14, w, h, r); c.fill()
    c.set_source_rgb(*col); rrect(c, -w / 2, -h / 2, w, h, r); c.fill(); return True


def series_bug(c, x=56, y=284):
    c.save(); c.translate(x, y); c.set_source_rgba(*INK, 0.9); rrect(c, 0, 0, 330, 60, 30); c.fill()
    c.set_source_rgb(*CYAN); rrect(c, 6, 6, 200, 48, 24); c.fill()
    text(c, "WHAT IF", 106, 41, 32, col=INK); text(c, "#7", 268, 42, 34, col=WHITE); c.restore()


def src(c, s): source_tag(c, s, 1, y=1268, size=20)


def ph(c, photo, t, d, z0=1.0, z1=1.12, f0=(0.5, 0.5), f1=(0.5, 0.5), vign=0.25, dim=1.0, soft=0):
    k = min(1, max(0, t) / max(d, 0.1)); a = photo.kb(k, z0, z1, f0, f1)
    if soft: a = blur(np.clip(a, 0, 255).astype(np.uint8), soft, dim=1.0).astype(np.float32)
    if dim != 1.0: a = a * dim
    to_ctx(c, finish(a, t, vign=vign))


YY = np.linspace(1, 0, H)[:, None, None]; XX = np.linspace(1, 0, W)[None, :, None]
EDGE_LIFT = (np.clip(YY * 3.2 - 2.0, 0, 1) * 70 + np.clip(XX * 9 - 8, 0, 1) * 40) * np.array([0.55, 0.85, 1.0])


def clipbg(c, cl, t, dim=0.6, speed=1.0, loop=5.5):
    """real dark underwater footage: lift the top/left edges with a soft surface glow (edge-band check: never near-black)"""
    a = cl.at(t % loop, speed).astype(np.float32) * dim + EDGE_LIFT
    to_ctx(c, _finish(haze(np.clip(a, 0, 255), t, amt=40), t, vign=0.15))


def title(c, t):
    ribbon(c, "WHAT IF YOU DROPPED EVEREST", W / 2, 430, 70, t, bg=INK, fg=WHITE)
    ribbon(c, "IN THE DEEPEST OCEAN?", W / 2, 555, 88, t, bg=CYAN, fg=INK)


def roll(a, b, k): return lerp(a, b, ease(max(0, min(1, k))))


DROP_END = hE[iE] + (DEEP_M - EV_TOP)   # data summit -> 2,086 m below sea level


def profile_scene(c, t, drop, xc_e, ysea=YSEA, labels=True):
    bgwater(c, t, ysea)
    everest(c, xc_e, drop, ysea, t=t)
    water(c, t, ysea, a=0.3)
    seabed(c, ysea)


# ---------------- scenes ----------------
def s0(c, t, d):   # M "Drop Mount Everest into the deepest ocean on Earth... and it disappears."
    TO = PRE + wt(0, "deepest") - 0.1; TD = PRE + wt(0, "disappears") - 0.1
    ph(c, EVK, t, d, 1.0, 1.18, (0.5, 0.35), (0.45, 0.3), vign=0.2)
    if t > TD:   # the real water line rises over the frame
        k = ease((t - TD) / 0.9); yl = H - k * (H + 60)
        a = np.clip(SPLIT.at(1.0 + (t - TD) * 1.2).astype(np.float32) * 1.35 + 12, 0, 255)
        SURF.flush(); arr = np.ndarray((H, W, 4), np.uint8, SURF.get_data())
        y0 = max(0, int(yl)); arr[y0:, :, :3] = np.clip(a[y0:, :, ::-1], 0, 255).astype(np.uint8); SURF.mark_dirty()
        c.set_source_rgba(1, 1, 1, 0.9); c.set_line_width(6); c.move_to(0, yl)
        for x in range(0, W + 30, 30): c.line_to(x, yl + 12 * math.sin(x * 0.025 + t * 7))
        c.stroke()
    if t < TD + 0.5: title(c, 1 + t)
    if TO < t < TD: pill(c, "CHALLENGER DEEP · 10,935 m", W / 2, 700, 50, t - TO, bgc=INK, fg=CYAN)
    if t > TD + 0.2: stamp(c, "GONE.", W / 2, 1150, t - TD - 0.2, col=SEA, size=140, ang=-0.05)
    series_bug(c); src(c, "Everest: Simon / Pixabay · going under (not Everest): BINGIL / Pixabay")


def s1(c, t, d):   # F "Tallest thing on Earth, still not tall enough? Welcome to my dating apps."
    TS = wt(1, "still") - 0.1; TE = wt(1, "enough") - 0.1; TW = wt(1, "welcome") - 0.1
    ph(c, EVS, t, d, 1.1, 1.2, (0.5, 0.4), (0.5, 0.35), vign=0.4, dim=0.55, soft=6)
    if card(c, W / 2, 790, 820, 700, t + 0.15, ang=-0.012, col=CREAM):
        c.set_source_rgb(*PINK); rrect(c, -410, -350, 820, 110, 34); c.fill(); c.rectangle(-410, -290, 820, 50); c.fill()
        text(c, "MY FILTERS", 0, -278, 50, col=WHITE)
        text(c, "Height", -350, -150, 42, col=INK, align="left")
        k = 0 if t < TS else ease((t - TS) / 0.6)
        val = "6 ft +" if k < 0.5 else "8,849 m +"
        text(c, val, 350, -150, 42, col=PINK, align="right")
        c.set_source_rgba(*GREY, 0.4); rrect(c, -350, -100, 700, 16, 8); c.fill()
        c.set_source_rgb(*PINK); rrect(c, -350, -100, 200 + 500 * k, 16, 8); c.fill()
        c.arc(-150 + 500 * k, -92, 26, 0, 6.3); c.fill()
        text(c, "Distance", -350, 0, 42, col=INK, align="left"); text(c, "anywhere", 350, 0, 42, col=GREY, align="right")
        if t > TW:
            c.set_source_rgb(*INK); rrect(c, -330, 90, 660, 200, 30); c.fill()
            text(c, "0 MATCHES", 0, 185, 72, col=WHITE); text(c, "try widening your filters", 0, 245, 30, col=CYAN)
        c.restore()
    if t > TE: stamp(c, "NOT TALL ENOUGH", W / 2, 1180, t - TE, col=PINK, size=86, ang=-0.05)
    series_bug(c); src(c, "App = a joke · Everest at sunset: peteranta / Pixabay")


def s2(c, t, d):   # M "Everest is almost nine kilometres tall. This spot? Nearly eleven deep."
    TN = wt(2, "nine") - 0.1; TS = wt(2, "spot") - 0.1; TE = wt(2, "eleven") - 0.1
    xe = W / 2 - 220
    profile_scene(c, t, 0, xe)
    pk = (xe, yof(hE[iE]))
    if t > TN:
        k = ease((t - TN) / 0.7); c.set_source_rgba(*GOLDY, 0.95); c.set_line_width(8)
        c.move_to(pk[0] - 210, YSEA); c.line_to(pk[0] - 210, YSEA - (YSEA - pk[1]) * k); c.stroke()
        text(c, f"{int(roll(0, 8849, (t - TN) / 0.7)):,} m", pk[0] - 190, YSEA - (YSEA - pk[1]) * k / 2, 44, col=GOLDY, align="left", stroke=8)
    if t > TS:
        yb = yof(hT[iT]); k = ease((t - TS) / 0.8); x = W / 2 + 70
        c.set_source_rgba(*CYAN, 0.95); c.set_line_width(8); c.move_to(x, YSEA); c.line_to(x, YSEA + (yb - YSEA) * k); c.stroke()
        text(c, f"{int(roll(0, 10935, (t - TS) / 0.8)):,} m", x + 22, YSEA + (yb - YSEA) * k * 0.6, 48, col=CYAN, align="left", stroke=8)
        marker(c, W / 2, yb, "CHALLENGER DEEP", t - TS, col=CYAN, size=30)
    counter(c, "MOUNT EVEREST" if t < TS else "MARIANA TRENCH", "8,849 m TALL" if t < TS else "10,935 m DEEP", t + 0.4,
            y=520, sub="REAL PROFILES, TO SCALE", x=W - 270, w=480)
    series_bug(c); src(c, "Profiles: AWS Terrain Tiles (SRTM / ETOPO1 / GMRT), vertical x6 · NOAA NCEI, RMG")


def s3(c, t, d):   # F "Right. It's not short. The ocean's just tall."
    TS = wt(3, "short") - 0.1; TO = wt(3, "ocean's") - 0.1
    k = ease((t - 0.4) / 2.2) if t > 0.4 else 0
    xe = lerp(W / 2 - 220, W / 2, k)
    profile_scene(c, t, 0, xe)
    if t > TS: stamp(c, "IT'S NOT SHORT.", W / 2, 560, t - TS, col=PINK, size=84, ang=-0.04)
    if t > TO: stamp(c, "THE OCEAN'S JUST TALL", W / 2, 1180, t - TO, col=SEA, size=78, ang=0.03)
    series_bug(c); src(c, "Profiles: AWS Terrain Tiles · Everest photo: 10500861 / Pixabay")


def s4(c, t, d):   # M "Base camp goes under. Then the summit. And there's still over a mile of water on top."
    TB = wt(4, "base") - 0.1; TU = wt(4, "under") - 0.1; TS = wt(4, "summit") - 0.1; TM = wt(4, "mile") - 0.1
    T_END = wt(4, "summit") + 0.4
    drop = DROP_END * ease(t / T_END) if t < T_END else DROP_END
    profile_scene(c, t, drop, W / 2)
    sy = yof(hE[iE] - drop)
    jb = int(np.argmin(np.abs(hE[:iE] - 5364)))   # the camp's height on the ridge's west flank
    by = yof(hE[jb] - drop); bx = W / 2 + dE[jb] * PXKM
    marker(c, bx, by, "BASE CAMP", t - TB, col=CYAN if by > YSEA else GOLDY, left=True, size=30)
    marker(c, W / 2, sy, "SUMMIT", t - TS + 0.6, col=CYAN if sy > YSEA else GOLDY, size=32)
    depth = hE[iE] - drop
    val = f"{int(round(lerp(EV_TOP, EV_TOP - DEEP_M, drop / DROP_END))):+,} m"
    counter(c, "SUMMIT", val, t + 0.4, y=520, sub="VS SEA LEVEL", col=GOLDY if depth > 0 else CYAN, x=W - 250, w=440)
    if t > TM:
        k = ease((t - TM) / 0.4); c.set_source_rgba(*WHITE, 0.95); c.set_line_width(6); x = W / 2 + 230
        c.move_to(x, YSEA + 6); c.line_to(x, YSEA + (sy - YSEA) * k); c.stroke()
        for yy in (YSEA + 6, YSEA + (sy - YSEA) * k): c.move_to(x - 22, yy); c.line_to(x + 22, yy); c.stroke()
        pill(c, "OVER A MILE OF WATER ON TOP", W / 2, 1180, 50, t - TM, bgc=SEA, fg=WHITE)
    if TU < t < TM: pill(c, "UNDER", bx - 40, by + 70, 40, t - TU, bgc=SEA, fg=WHITE)
    series_bug(c); src(c, "NOAA NCEI: 'over a mile of water over the top' · profiles: AWS Terrain Tiles, vertical x6")


def s5(c, t, d):   # F "A mile?! Deeper than any conversation I've had on a date."
    TD = wt(5, "deeper") - 0.1; TC = wt(5, "conversation") - 0.1; TE = wt(5, "date") - 0.1
    clipbg(c, BLUE, 2 + t, dim=0.7)
    if card(c, W / 2, 780, 820, 720, t + 0.15, ang=0.012, col=CREAM):
        text(c, "FIRST DATE, 8:14 pm", 0, -290, 40, col=INK)
        rows = (("so... u like food?", 0.05, True), ("yeah", 0.4, False), ("cool", TC, True), ("same", TC + 0.35, False))
        for j, (s_, st, me) in enumerate(rows):
            if t < st: continue
            k = back(min(1, (t - st) / 0.2)); w = min(700, text_w(c, s_, 40) + 70); x = 370 - w if me else -370
            c.save(); c.translate(x + w / 2, -180 + j * 100); c.scale(k, k); c.set_source_rgb(*(PINK if me else WHITE)); rrect(c, -w / 2, -38, w, 76, 34); c.fill()
            text(c, s_, 0, 14, 40, col=WHITE if me else INK); c.restore()
        if t > TD:   # depth gauge: the conversation vs the water over Everest
            c.set_source_rgb(*INK); rrect(c, -360, 220, 720, 110, 24); c.fill()
            text(c, "CONVERSATION DEPTH:", -330, 290, 34, col=WHITE, align="left"); text(c, "2 cm", 330, 292, 42, col=PINK, align="right")
        c.restore()
    if t > TE: stamp(c, "THE OCEAN WINS", W / 2, 1180, t - TE, col=SEA, size=96, ang=-0.05)
    series_bug(c); src(c, "Chat = a joke · real underwater footage: ChristianBodhi / Pixabay")


def dial(c, x, y, r, k, label):
    c.save(); c.translate(x, y)
    c.set_source_rgba(*INK, 0.9); c.arc(0, 0, r + 24, 0, 6.3); c.fill()
    c.set_source_rgb(*CREAM); c.arc(0, 0, r, 0, 6.3); c.fill()
    for j in range(11):
        a = math.pi * (0.75 + 1.5 * j / 10); c.set_source_rgb(*(RED if j > 7 else INK)); c.set_line_width(6)
        c.move_to(math.cos(a) * r * 0.78, math.sin(a) * r * 0.78); c.line_to(math.cos(a) * r * 0.95, math.sin(a) * r * 0.95); c.stroke()
    c.set_source_rgb(*RED); c.arc(0, 0, r * 0.8, math.pi * (0.75 + 1.5 * 0.75), math.pi * 2.25); c.set_line_width(10); c.stroke()
    a = math.pi * (0.75 + 1.5 * min(1.0, k)) + (0.04 * math.sin(time_wobble[0] * 40) if k >= 1 else 0)
    c.set_source_rgb(*INK); c.set_line_width(12); c.move_to(0, 0); c.line_to(math.cos(a) * r * 0.85, math.sin(a) * r * 0.85); c.stroke()
    c.arc(0, 0, 22, 0, 6.3); c.fill()
    text(c, label, 0, r * 0.55, 46, col=RED if k > 0.7 else INK)
    c.restore()


time_wobble = [0.0]


def s6(c, t, d):   # M "Down there, the pressure's a thousand times stronger. Like a hundred elephants on your head."
    TP = wt(6, "pressure's") - 0.1; TT = wt(6, "thousand") - 0.1; TH = wt(6, "hundred") - 0.1; TE = wt(6, "elephants") - 0.1
    time_wobble[0] = t
    if t < TH:
        clipbg(c, GLOW, t, dim=0.75)
        k = 0 if t < TP else min(1, (t - TP) / max(0.3, TT - TP + 0.4))
        dial(c, W / 2, 800, 290, k, f"x{int(1 + 999 * ease(k)):,}")
        pill(c, "THE BOTTOM: 1 - 4 °C, PITCH DARK", W / 2, 400, 44, t + 1, bgc=INK, fg=CYAN)
    else:
        ph(c, ELE, t - TH, d - TH, 1.0, 1.1, (0.5, 0.5), (0.45, 0.5), vign=0.3, dim=0.85)
        if t > TE: stamp(c, "x100", W / 2, 620, t - TE, col=RED, size=170, ang=-0.06)
        if t > TE + 0.4: pill(c, "...ON YOUR HEAD", W / 2, 1180, 56, t - TE - 0.4, bgc=INK, fg=WHITE)
    series_bug(c); src(c, "RMG: over 1,000x sea-level pressure · UCL: '100 elephants' · jellyfish (aquarium): RoyBuri / Pixabay · elephants: Jürgen_Bierlein / Pixabay")


def s7(c, t, d):   # F "So... my mom asking when I'm getting married."
    TM = wt(7, "mom") - 0.1; TA = wt(7, "asking") - 0.1; TR = wt(7, "married") - 0.1
    time_wobble[0] = t
    clipbg(c, BLUE, 4 + t, dim=0.6)
    if t < TM:
        dial(c, W / 2, 800, 260, 1.0, "x1,000")
    else:
        msgs = ["so when are you getting married?", "your cousin is engaged", "I'm not getting any younger", "??"]
        for j, s_ in enumerate(msgs):
            st = TM + j * 0.32
            if t < st: continue
            k = back(min(1, (t - st) / 0.2)); y = 520 + j * 170
            c.save(); c.translate(W / 2, y); c.scale(k, k)
            c.set_source_rgba(0, 0, 0, 0.3); rrect(c, -400, -66, 820, 144, 30); c.fill()
            c.set_source_rgba(*CREAM, 0.97); rrect(c, -410, -76, 820, 144, 30); c.fill()
            c.set_source_rgb(*MINT); c.arc(-340, -6, 38, 0, 6.3); c.fill(); text(c, "M", -340, 10, 40, col=WHITE)
            text(c, f"MOM ({j * 9 + 3})", -280, -22, 30, col=GREY, align="left")
            text(c, s_, -280, 28, min(38, 38 * 640 / text_w(c, s_, 38)), col=INK, align="left")
            c.restore()
    if t > TR: stamp(c, "SAME PRESSURE", W / 2, 1180, t - TR, col=RED, size=92, ang=-0.05)
    series_bug(c); src(c, "Messages = a joke · underwater: ChristianBodhi / Pixabay")


def follow_card(c, y, t, sub):
    if card(c, W / 2, y, 940, 250, t, col=INK):
        c.set_source_rgb(*CYAN); rrect(c, -470, 105, 940, 20, 10); c.fill()
        text(c, "FOLLOW HOW ON EARTH", 0, -20, 66, col=WHITE); text(c, sub, 0, 64, min(42, 42 * 880 / text_w(c, sub, 42)), col=GOLDY); c.restore()


def s8(c, t, d):   # M "How on Earth? Follow How On Earth. Next: the wonder that vanished... but its sculptor's mug didn't."
    TF = wt(8, "follow") - 0.12; TN = wt(8, "next") - 0.12; TV = wt(8, "vanished") - 0.12; TM = wt(8, "mug") - 0.2
    if t < TN:
        profile_scene(c, t, DROP_END, W / 2)
        if t < TF:
            for s_, yy, key, col in (("HOW", 520, "how", WHITE), ("ON", 670, "on", WHITE), ("EARTH?", 850, "earth", GOLDY)):
                if t > wt(8, key) - 0.06: text(c, s_, W / 2, yy, 170 if s_ != "ON" else 130, col=col, stroke=24)
            pill(c, "SUMMIT: 2 KM UNDER WATER", W / 2, 1180, 50, t, bgc=SEA, fg=WHITE)
        else: follow_card(c, 760, t - TF, "A NEW WHAT-IF EVERY WEEK")
        src(c, "Profiles: AWS Terrain Tiles (SRTM / ETOPO1 / GMRT), vertical x6"); series_bug(c)
    else:
        tt = t - TN; ph(c, OLY, tt, d - TN, 1.0, 1.1, (0.5, 0.5), (0.5, 0.4), vign=0.2)
        ribbon(c, "NEXT · ANCIENT 7 #6", W / 2, 430, 62, tt, bg=GOLDY, fg=INK)
        if t > TV - 0.4: pill(c, "THE WONDER THAT VANISHED...", W / 2, 560, 54, t - TV + 0.4, bgc=INK, fg=WHITE)
        if t > TM: stamp(c, "...BUT HIS MUG DIDN'T", W / 2 - 10, 1150, t - TM, col=RED, size=84, ang=-0.04)
        src(c, "Olympia, Greece: Parasit / Pixabay")


def s_end(c, t, d):   # same framing as frame 0 -> loops
    ph(c, EVK, 0, 1, 1.0, 1.18, (0.5, 0.35), (0.45, 0.3), vign=0.2); title(c, 2)
    follow_card(c, 1120, t + 0.1, "NEXT: THE WONDER THAT LOST TO A MUG"); series_bug(c)
    src(c, "Everest: Simon / Pixabay")


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s_end]
SD = 0.42


def sea_drain(c, t):
    """look v36 transition: a deep-water overlay with a wavy surface line drains down out of the frame, bubbles rising"""
    q = ease(t / SD); top = H * q
    if top >= H: return
    pts = [(x, top + 24 * math.sin(x * 0.02 + t * 10) + 10 * math.sin(x * 0.06 - t * 15)) for x in range(0, W + 40, 40)]
    c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    c.line_to(W, H); c.line_to(0, H); c.close_path()
    g = cairo.LinearGradient(0, top, 0, H); g.add_color_stop_rgb(0, *hexc("2F86E0")); g.add_color_stop_rgb(1, *hexc("0E3E78"))
    c.set_source(g); c.fill()
    rng = np.random.default_rng(int(t * 100) % 9)
    for j in range(int((H - top) // 13)):   # light caustic lines: no flat band at the bottom edge
        y = top + 30 + j * 13
        c.set_source_rgba(1, 1, 1, 0.05 + 0.07 * ((j * 31) % 5) / 5); c.rectangle(0, y, W, 3); c.fill()
    for k in range(160):
        x = rng.random() * W; y = top + 20 + rng.random() * (H - top)
        c.set_source_rgba(1, 1, 1, 0.25 + 0.4 * rng.random()); c.set_line_width(2); c.arc(x, y, 3 + 7 * rng.random(), 0, 6.3); c.stroke()
    for wdt, a in ((14, 0.35), (5, 0.95)):
        c.set_source_rgba(1, 1, 1, a); c.set_line_width(wdt); c.move_to(*pts[0])
        for p in pts[1:]: c.line_to(*p)
        c.stroke()


def frame(c, gt, surf):
    global SURF
    SURF = surf
    i = max((j for j in range(len(STARTS)) if STARTS[j] <= gt + 1e-9), key=lambda j: STARTS[j]); t = gt - STARTS[i]; d = DURS[i]
    c.set_source_rgb(*INK); c.paint(); SCENES[i](c, t, d)
    if i > 0 and t < SD and i not in (3, 4): sea_drain(c, t)
    badge(c, gt)
    if i < NL:
        lt = t - (PRE if i == 0 else 0)
        if lt >= 0:
            spk = meta[i]["speaker"]
            if FIRST.get(spk) == i: flat.name_tag(c, spk, lt + 0.2)
            captions(c, meta[i]["cap"], meta[i]["dur"], lt, speaker=spk, words=meta[i].get("words"))


def events():
    s = STARTS; p = PRE; ev = [("whoosh", s[k] + 0.05) for k in (1, 2, 5, 6, 7, 8, 9)]
    ev += [("pop", p + wt(0, "deepest")), ("splash", p + wt(0, "disappears")), ("gurgle", p + wt(0, "disappears") + .5)]
    ev += [("pop", s[1] + .1)] + [("tick", s[1] + wt(1, "still") + 0.1 * j) for j in range(6)] + [("ding", s[1] + wt(1, "welcome")), ("trombone", s[1] + wt(1, "apps"))]
    ev += [("tick", s[2] + wt(2, "nine") + 0.1 * j) for j in range(7)] + [("bubble", s[2] + wt(2, "spot"))] + [("tick", s[2] + wt(2, "eleven") + 0.1 * j) for j in range(7)]
    ev += [("thunk", s[3] + wt(3, "short")), ("pop", s[3] + wt(3, "ocean's"))]
    ev += [("splash", s[4] + wt(4, "base") + .2), ("bubble", s[4] + wt(4, "under")), ("gurgle", s[4] + wt(4, "summit")), ("boom", s[4] + wt(4, "mile"))]
    ev += [("pop", s[5] + .1), ("pop", s[5] + .45), ("pop", s[5] + wt(5, "conversation")), ("pop", s[5] + wt(5, "conversation") + .35), ("scratch", s[5] + wt(5, "date"))]
    ev += [("tick", s[6] + wt(6, "pressure's") + 0.1 * j) for j in range(8)] + [("crack", s[6] + wt(6, "stronger")), ("boom", s[6] + wt(6, "elephants"))]
    ev += [("pop", s[7] + wt(7, "mom") + 0.32 * j) for j in range(4)] + [("buzz", s[7] + wt(7, "married"))]
    ev += [("pop", s[8] + wt(8, "follow") - .1), ("whoosh", s[8] + wt(8, "next") - .1), ("ding", s[8] + wt(8, "mug")), ("outro", s[9] + .15)]
    return ev


if __name__ == "__main__":
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    if sys.argv[1] == "stills":
        for x in sys.argv[3:]: frame(c, float(x), surf); surf.write_to_png(f"{sys.argv[2]}_{x}.png")
    elif sys.argv[1] == "beats":
        for i in range(NL): print(i, round(STARTS[i], 2), round(DURS[i], 2), meta[i]["cap"])
        print("TOTAL", round(TOTAL, 2))
    else:
        json.dump({"total": TOTAL, "events": sorted([e for e in events() if 0 <= e[1] < TOTAL], key=lambda e: e[1]), "voice_offset": PRE,
                   "music_style": "default", "music_fade": 2.4, "hf_shelf": [5000, -4.0]}, open("events.json", "w"))
        a, b = (int(v) for v in sys.argv[2:4]) if len(sys.argv) > 3 else (0, int(math.ceil(TOTAL * FPS)))
        out = sys.argv[4] if len(sys.argv) > 4 else "video.mp4"
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for f in range(a, b): frame(c, f / FPS, surf); p.stdin.write(surf.get_data())
        p.stdin.close(); p.wait(); print("frames", a, b, "total", TOTAL)

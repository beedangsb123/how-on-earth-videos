"""Video 016 — Christmas Island red crab migration + the crab bridge (teased in 015; trending: the 2026 migration has been
in US/AU news since 16 Nov). Posts Sat 5 Dec 2026 10:00 Sydney. "Why did a hundred million crabs cross the road?"
Facts: Parks Australia / Christmas Island National Park "Red crab migration" (each female up to 100,000 eggs; release on
the receding high tide, before dawn, last quarter of the moon; roads close; crab bridges; babies ~5 mm, march back ~9
days), Wikipedia "Annual migration of red crabs in Australia" citing Parks Australia (50-100 million; first heavy
wet-season rain is the trigger; 12+ h a day walking; 5 m crab bridge built 2015 near Drumsite; grid underpasses; larvae
about a month at sea), WSMV/Gray 2026-11-18 (~100 million this year).
Structure NEW: live sports commentary "THE GREAT CRAB RUN" — Charlie (M, Australian, play-by-play + the HOW) and Arabella
(F, Australian, colour commentator with the punchlines).
NEW LOOK v13 "sports broadcast": score bug with race clock, commentary box (cartoon commentators with headsets),
telestrator (yellow freehand circles + arrows on the real photos, like match analysis), race-tracker map, replay stinger
transition (striped swipe with a running crab), stadium full of drawn crabs, tide gauge + moon phase, pea comparison.
usage (work dir with meta.json, media/, clip_*/):  python render_016.py stills <prefix> t1 t2 ... | beats | full"""
import cairo, json, math, os, sys, glob, subprocess
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine
from engine import *
from photo import Photo, to_ctx, blur, haze
from photo import finish as _finish
from clips import Clip, extract
import avatar
from avatar import Talk, avatar_card

Image.MAX_IMAGE_PIXELS = None
CRAB = hexc("E0321E"); CRABD = hexc("8E1A10"); TURF = hexc("1E7A3C"); YEL = hexc("FFD21F"); INK = hexc("101418")
CREAM = hexc("FFF7E8"); SEA = hexc("1F6FB2"); NIGHT = hexc("0B1A3A")
engine.CAP_ACCENT = YEL


def finish(a, t, **kw): return _finish(haze(a, t), t, **kw)


meta = json.load(open("meta.json"))
ORIG = [m.get("orig", i) for i, m in enumerate(meta)]   # short cut: lines keep their full-script numbers
MO = {o: m for o, m in zip(ORIG, meta)}
NLINES = 15
PRE, END = 0.6, 2.8
STARTS = [-100.0] * (NLINES + 1); DURS = [0.0] * (NLINES + 1); _t = PRE
for o in ORIG: STARTS[o] = _t; DURS[o] = MO[o]["dur"]; _t += MO[o]["dur"]
STARTS[NLINES] = _t; DURS[NLINES] = END
TOTAL = _t + END
STARTS[ORIG[0]] = 0.0; DURS[ORIG[0]] += PRE
ORDER = ORIG + [NLINES]
TALK = Talk(meta)


def wt(i, key, default):
    if i not in MO: return default
    for w in MO[i]["words"]:
        if w[0].lower().strip(".,!?'\":").startswith(key.lower()): return w[1]
    return default


LOGO = cairo.ImageSurface.create_from_png(os.path.join(os.path.dirname(os.path.abspath(__file__)), "logo.png"))


def M(prefix):
    fs = [f for f in sorted(glob.glob(f"media*/{prefix}*")) if os.path.getsize(f) > 0]
    return fs[0] if fs else None


ROAD = Photo(M("Crab_migration_extra"), maxz=1.3)                 # ChrisBrayPhotography, CC BY-SA 4.0 (crabs on a road)
WIDE = Photo(M("Christmas_Island_Crabs_on_annual"), maxz=1.35)    # Ian Usher, CC BY-SA 3.0
HERO = Photo(M("Christmas_Island_Red_Crab"), maxz=1.35)           # ChrisBrayPhotography, CC BY-SA 4.0
EGGS = Photo(M("Christmas_island_red_crabs_-_female"), maxz=1.2)  # Christopher Andrew Bray, CC BY-SA 4.0
BABY = Photo(M("Christmas_Island_Red_Crab_Megalopae"), maxz=1.3)  # Chook keeper, CC BY-SA 4.0
GRID = Photo(M("Open-ended_Grid"), maxz=1.3)                      # David Stanley, CC BY 2.0
SIGN = Photo(M("Red_Crab_Migration__"), maxz=1.3)                 # David Stanley, CC BY 2.0 (road-closure board)
SLOW = Photo(M("Slow_Down_Drive_Around"), maxz=1.3)               # David Stanley, CC BY 2.0
PEAS = Photo(M("pixabay_photo_1205673"), maxz=1.3)                # ha11ok / Pixabay
TOLL = Photo(M("pixabay_photo_179971"), maxz=1.3)                 # tomwieden / Pixabay
STAD = Photo(M("pixabay_photo_2921657"), maxz=1.3)                # Tama66 / Pixabay
extract(M("pixabay_video_174773"), 2, 6, "clip_rain", crop=(656, 0, 608, 1080))    # _tahasultan / Pixabay
extract(M("pixabay_video_385302"), 6, 7, "clip_waves", crop=(500, 0, 608, 1080))   # Mario_Krimer / Pixabay
RAIN, WAVES = Clip("clip_rain"), Clip("clip_waves")

avatar.CAST["charlie"] = {"skin": (0.93, 0.74, 0.6), "hair": (0.55, 0.38, 0.2), "shirt": (0.12, 0.45, 0.3), "style": "quiff",
                          "bg": (0.1, 0.32, 0.2), "seed": 11, "headset": True}
avatar.CAST["arabella"] = {"skin": (0.97, 0.83, 0.72), "hair": (0.2, 0.12, 0.08), "shirt": (0.88, 0.3, 0.18), "style": "bob",
                           "bg": (0.5, 0.16, 0.1), "seed": 12, "headset": True, "long": True}
CH, AR = avatar.CAST["charlie"], avatar.CAST["arabella"]
_BL = {}


def blurred(key, photo, f=(0.5, 0.5), dim=0.55, z=1.0):
    if key not in _BL: _BL[key] = blur(_finish(photo.kb(0, z, z, f, f), 0), 16, dim)
    return _BL[key]


def bg(c, key, photo, t, f=(0.5, 0.5), dim=0.55, z=1.0):
    to_ctx(c, haze(blurred(key, photo, f, dim, z), t, amt=30).astype(np.uint8))


def ph(c, photo, t, d, z0=1.0, z1=1.12, f0=(0.5, 0.5), f1=(0.5, 0.5), vign=0.35):
    to_ctx(c, finish(photo.kb(min(1, max(0, t) / max(d, 0.1)), z0, z1, f0, f1), t, vign=vign))


def clip(c, cl, t, vign=0.3, speed=1.0, dim=0.0):
    a = cl.at(t, speed).astype(np.float32)
    if dim: a = a * (1 - dim)
    to_ctx(c, finish(a, t, vign=vign))


# ---------------- sports graphics ----------------
def crab_icon(c, x, y, s, t=0.0, col=CRAB, walk=True):
    """our own little drawn crab (body, eye stalks, 6 legs, 2 claws); legs wiggle when walking"""
    c.save(); c.translate(x, y); c.scale(s, s)
    ph_ = math.sin(t * 18) if walk else 0
    c.set_source_rgb(*CRABD); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for sx in (-1, 1):
        for j in range(3):
            a = 0.35 + j * 0.35 + 0.15 * ph_ * (1 if j % 2 else -1)
            c.move_to(sx * 30, 8); c.line_to(sx * (52 + 6 * j), 8 + 18 * math.sin(a)); c.line_to(sx * (64 + 8 * j), 34 + 4 * j); c.stroke()
    for sx in (-1, 1):   # claws
        c.move_to(sx * 26, -10); c.line_to(sx * 50, -34); c.stroke()
        c.set_source_rgb(*col); c.save(); c.translate(sx * 56, -44); c.rotate(sx * 0.5); c.scale(1, 0.75); c.arc(0, 0, 17, 0, 2 * math.pi); c.restore(); c.fill()
        c.set_source_rgb(*CRABD)
    c.set_source_rgb(*col); c.save(); c.scale(1, 0.62); c.arc(0, 0, 40, 0, 2 * math.pi); c.restore(); c.fill()
    c.set_source_rgba(1, 1, 1, 0.25); c.save(); c.scale(1, 0.4); c.arc(-10, -30, 16, 0, 2 * math.pi); c.restore(); c.fill()
    for sx in (-1, 1):   # eye stalks
        c.set_source_rgb(*CRABD); c.set_line_width(5); c.move_to(sx * 12, -20); c.line_to(sx * 14, -36); c.stroke()
        c.set_source_rgb(1, 1, 1); c.arc(sx * 14, -40, 8, 0, 2 * math.pi); c.fill()
        c.set_source_rgb(*INK); c.arc(sx * 14 + 2, -40, 4, 0, 2 * math.pi); c.fill()
    c.set_line_cap(cairo.LINE_CAP_BUTT); c.restore()


def scorebug(c, gt, sub="LIVE"):
    c.save(); c.translate(56, 262)
    c.set_source_rgba(*INK, 0.9); rrect(c, 0, 0, 640, 66, 14); c.fill()
    c.set_source_rgb(*CRAB); rrect(c, 0, 0, 86, 66, 14); c.fill(); c.rectangle(60, 0, 26, 66); c.fill()
    crab_icon(c, 43, 36, 0.42, gt)
    text(c, "GREAT CRAB RUN", 104, 46, 34, col=WHITE, align="left")
    c.set_source_rgb(*YEL); c.rectangle(392, 0, 248, 66); c.fill()
    s = int(gt * 7 * 60)   # race clock runs fast (1 s = 7 race minutes)
    text(c, f"DAY 1 {s // 3600:02d}:{(s // 60) % 60:02d}", 516, 45, 32, col=INK)
    if sub:
        c.set_source_rgb(*CRAB); rrect(c, 0, 72, 120, 40, 10); c.fill()
        c.set_source_rgba(1, 1, 1, 0.55 + 0.45 * math.sin(gt * 6)); c.arc(20, 92, 7, 0, 2 * math.pi); c.fill()
        text(c, sub, 34, 103, 26, col=WHITE, align="left")
    c.restore()


def strap(c, t, head, tab="LIVE", y=1110, sub=None, col=CRAB):
    if t <= 0: return
    k = eout(t / 0.4)
    c.save(); c.rectangle(0, y - 10, W * k + 2, 200); c.clip()
    c.set_source_rgb(*col); c.set_line_width(0); c.move_to(40, y); c.line_to(290, y); c.line_to(270, y + 68); c.line_to(40, y + 68); c.close_path(); c.fill()
    text(c, tab, 155, y + 47, 34 if len(tab) < 9 else 26, col=WHITE)
    c.set_source_rgba(1, 1, 1, 0.97); c.move_to(290, y); c.line_to(1040, y); c.line_to(1040, y + 68); c.line_to(270, y + 68); c.close_path(); c.fill()
    w = text_w(c, head, 40); sz = 40 * min(1, 730 / w)
    text(c, head, 296, y + 48, sz, col=INK, align="left")
    if sub:
        c.set_source_rgba(*INK, 0.92); c.rectangle(40, y + 68, 1000, 50); c.fill()
        text(c, sub, 60, y + 104, 28, col=YEL, align="left")
    c.restore()


def stamp(c, s, x, y, t, col=CRAB, size=100, ang=-0.06, fg=WHITE):
    if t <= 0: return
    k = min(1, t / 0.16); sc = lerp(1.6, 1.0, eout(k))
    w = text_w(c, s, size) + 70
    if w > 980: size *= 980 / w; w = 980
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(sc, sc)
    h = size * 1.3
    c.set_source_rgba(*col, 0.95 * k); rrect(c, -w / 2, -h / 2, w, h, 16); c.fill()
    c.set_source_rgba(1, 1, 1, k); c.set_line_width(6); rrect(c, -w / 2 + 10, -h / 2 + 10, w - 20, h - 20, 10); c.stroke()
    text(c, s, 0, size * 0.36, size, col=fg, alpha=k); c.restore()


def pill(c, s, x, y, size, t, bgc=INK, fg=YEL, alpha=0.92):
    if t <= 0: return
    a = ease(t / 0.25); w = text_w(c, s, size) + 50
    if w > 1000: size *= 1000 / w; w = 1000
    c.set_source_rgba(*bgc, alpha * a); rrect(c, x - w / 2, y - size * 0.85, w, size * 1.4, size * 0.7); c.fill()
    text(c, s, x, y + size * 0.3, size, col=fg, alpha=a)


def tele_circle(c, x, y, rx, ry, t, dur=0.35, col=YEL, seed=0):
    """telestrator: a hand-drawn ellipse that draws itself (slightly overshooting, wobbly)"""
    if t <= 0: return
    k = min(1, t / dur); n = 60; end = int(n * 1.12 * k)
    c.save(); c.set_source_rgba(*col, 0.95); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for j in range(end + 1):
        a = -1.9 + 2 * math.pi * j / n; wob = 1 + 0.05 * math.sin(j * 0.7 + seed)
        px, py = x + rx * wob * math.cos(a), y + ry * wob * math.sin(a)
        (c.move_to if j == 0 else c.line_to)(px, py)
    c.stroke(); c.restore()


def tele_arrow(c, x0, y0, x1, y1, t, dur=0.3, col=YEL, bend=60):
    if t <= 0: return
    k = eout(min(1, t / dur)); mx, my = (x0 + x1) / 2 + bend, (y0 + y1) / 2 - bend
    c.save(); c.set_source_rgba(*col, 0.95); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(x0, y0); pts = []
    for j in range(1, 31):
        u = k * j / 30; px = (1 - u) ** 2 * x0 + 2 * (1 - u) * u * mx + u * u * x1; py = (1 - u) ** 2 * y0 + 2 * (1 - u) * u * my + u * u * y1
        c.line_to(px, py); pts.append((px, py))
    c.stroke()
    if k > 0.9 and len(pts) > 2:
        (ax, ay), (bx, by) = pts[-3], pts[-1]; a = math.atan2(by - ay, bx - ax)
        for s_ in (-1, 1):
            c.move_to(bx, by); c.line_to(bx - 34 * math.cos(a + s_ * 0.5), by - 34 * math.sin(a + s_ * 0.5))
        c.stroke()
    c.restore()


def booth(c, gt, x, y, s=0.5, moodM="neutral", moodF="neutral"):
    """commentary box: both commentators side by side, the speaker highlighted"""
    i = TALK.line(max(0, gt - PRE)); spk = meta[i]["speaker"] if gt >= PRE else None
    mM = TALK.mouth(gt - PRE, "M") if gt >= PRE else 0; mF = TALK.mouth(gt - PRE, "F") if gt >= PRE else 0
    avatar_card(c, CH, x - 165 * s * 1.9, y, s, gt, mouth=mM, active=spk == "M", mood=moodM, name="CHARLIE", col=YEL)
    avatar_card(c, AR, x + 165 * s * 1.9, y, s, gt, mouth=mF, active=spk == "F", mood=moodF, name="ARABELLA", col=YEL)


def one(c, gt, who, x, y, s=0.5, mood="neutral"):
    ch = CH if who == "M" else AR
    i = TALK.line(max(0, gt - PRE)); spk = meta[i]["speaker"] if gt >= PRE else None
    m = TALK.mouth(gt - PRE, who) if gt >= PRE else 0
    avatar_card(c, ch, x, y, s, gt, mouth=m, active=spk == who, mood=mood, name="CHARLIE" if who == "M" else "ARABELLA", col=YEL)


_MC = {}


def card(c, photo, t, x, y, w, ang=-0.02, col=WHITE):
    """the whole photo in a framed card (no 9:16 crop)"""
    if t <= 0: return
    key = (id(photo), int(w))
    if key not in _MC:
        im = photo.im.convert("RGB"); h = int(im.height * w / im.width)
        a = np.asarray(im.resize((int(w), h), Image.LANCZOS))
        buf = np.zeros((h, int(w), 4), np.uint8); buf[..., 0] = a[..., 2]; buf[..., 1] = a[..., 1]; buf[..., 2] = a[..., 0]; buf[..., 3] = 255
        buf = np.ascontiguousarray(buf); _MC[key] = (buf, cairo.ImageSurface.create_for_data(memoryview(buf), cairo.FORMAT_ARGB32, int(w), h), h)
    _, surf, h = _MC[key]
    k = back(min(1, t / 0.3)); z = 1 + 0.04 * min(1, t / 3)
    c.save(); c.translate(x, y); c.scale(k * z, k * z); c.rotate(ang)
    c.set_source_rgba(0, 0, 0, 0.45); rrect(c, -w / 2 + 12, -h / 2 + 16, w, h, 26); c.fill()
    c.save(); rrect(c, -w / 2, -h / 2, w, h, 26); c.clip(); c.set_source_surface(surf, -w / 2, -h / 2); c.paint(); c.restore()
    c.set_source_rgb(*col); c.set_line_width(10); rrect(c, -w / 2, -h / 2, w, h, 26); c.stroke()
    c.restore()


def star(c, x, y, r, fill=1.0, col=YEL, alpha=1):
    c.save(); c.translate(x, y); c.move_to(0, -r)
    for k in range(1, 10):
        rr = r if k % 2 == 0 else r * 0.45; a = -math.pi / 2 + k * math.pi / 5
        c.line_to(rr * math.cos(a), rr * math.sin(a))
    c.close_path(); c.set_source_rgba(*col, alpha * fill); c.fill_preserve()
    c.set_source_rgba(*INK, alpha); c.set_line_width(4); c.stroke(); c.restore()


def moon_icon(c, x, y, r, t):
    """last-quarter moon: left half lit (seen from the southern hemisphere it is mirrored; we keep it simple: half lit)"""
    c.set_source_rgb(0.12, 0.14, 0.22); c.arc(x, y, r, 0, 2 * math.pi); c.fill()
    c.set_source_rgb(0.97, 0.95, 0.85); c.arc(x, y, r, math.pi / 2, 3 * math.pi / 2); c.close_path(); c.fill()
    c.set_source_rgba(1, 1, 1, 0.25 + 0.1 * math.sin(t * 3)); c.set_line_width(4); c.arc(x, y, r + 8, 0, 2 * math.pi); c.stroke()


# ---------------- scenes ----------------
def s0(c, t, d):   # M "Why did a hundred million crabs cross the road?"  (scene from 0, line at PRE)
    lt = t - PRE
    ph(c, ROAD, t, d, 1.0, 1.16, (0.42, 0.66), (0.4, 0.72), vign=0.25)
    s_ = back(min(1, (t + 0.4) / 0.3))   # hook on frame 1 (thumbnail)
    c.save(); c.translate(W / 2, 470); c.scale(s_, s_); c.rotate(-0.03)
    text(c, "100 MILLION CRABS", 0, -40, 92, col=WHITE, stroke=16)
    text(c, "CROSSING THE ROAD?!", 0, 76, 88, col=YEL, stroke=16); c.restore()
    tele_circle(c, 330, 1330, 230, 150, t - 0.3)
    tele_arrow(c, 880, 760, 560, 1080, t - 0.7)
    tele_circle(c, 720, 1010, 120, 70, t - 1.0, seed=2)
    if lt > wt(0, "why", 0.0) - 0.05: pill(c, "WHY?", 860, 650, 70, lt - wt(0, "why", 0.0), bgc=CRAB, fg=WHITE)
    scorebug(c, t)
    source_tag(c, "Photo: Chris Bray / CC BY-SA 4.0 — Christmas Island red crabs on the road", t - 0.6, y=1340, size=20)


def s1(c, t, d):   # F "[laughs] To reach the beach! Welcome to the Great Crab Run!"
    gt = STARTS[1] + t
    TW = wt(1, "welcome", 1.8) - 0.15
    if t < TW:
        ph(c, WIDE, t, TW, 1.2, 1.32, (0.55, 0.6), (0.62, 0.6))
        stamp(c, "TO REACH THE BEACH!", W / 2, 520, t - 0.3, col=SEA, size=74, ang=0.04)
        one(c, gt, "F", 860, 1020, 0.5, mood="excited")
        src = "Photo: Ian Usher / CC BY-SA 3.0"
    else:
        tt = t - TW
        bg(c, "wide", WIDE, tt, dim=0.5)
        # title card: THE GREAT CRAB RUN with stripes + a crab running across
        k = back(min(1, tt / 0.35))
        c.save(); c.translate(W / 2, 560); c.scale(k, k); c.rotate(-0.04)
        c.set_source_rgb(*INK); rrect(c, -470, -150, 940, 300, 30); c.fill()
        for j in range(6):
            c.set_source_rgba(*(CRAB if j % 2 == 0 else YEL), 1); c.rectangle(-470 + j * 157, 110, 157, 40); c.fill()
        text(c, "THE GREAT", 0, -50, 70, col=YEL); text(c, "CRAB RUN", 0, 60, 120, col=WHITE)
        c.restore()
        crab_icon(c, lerp(-100, W + 100, (tt / 1.6) % 1), 760, 0.9, gt)
        booth(c, gt, W / 2, 1010, 0.55, moodF="excited")
        strap(c, tt - 0.4, "LIVE FROM CHRISTMAS ISLAND", tab="LIVE", sub="CHARLIE + ARABELLA  •  COMMENTARY")
        src = "Photo: Ian Usher / CC BY-SA 3.0"
    scorebug(c, gt)
    source_tag(c, src, t - 0.3, y=1340, size=20)


def s2(c, t, d):   # M "The starting gun? The first big rain of the wet season."
    gt = STARTS[2] + t
    TR = wt(2, "rain", 2.2) - 0.1
    clip(c, RAIN, t, vign=0.3)
    pill(c, "THE STARTING GUN?", W / 2, 420, 64, t, fg=YEL)
    if t > TR:
        f = max(0, 1 - (t - TR) / 0.25); c.set_source_rgba(1, 1, 1, 0.45 * f); c.paint()
        stamp(c, "BANG! = 1st BIG RAIN", W / 2, 600, t - TR, col=SEA, size=76)
        pill(c, "OF THE WET SEASON", W / 2, 760, 46, t - TR - 0.5, fg=CREAM)
    one(c, gt, "M", 860, 1040, 0.48)
    scorebug(c, gt)
    source_tag(c, "Video: _tahasultan / Pixabay · trigger: Parks Australia", t - 0.3, y=1340, size=20)


def s3(c, t, d):   # F "And they're off... sideways!"
    gt = STARTS[3] + t
    TS = wt(3, "sideways", 1.2) - 0.1
    a = HERO.kb(0 if t < TS else (t - TS) / 0.7, 1.3, 1.3, (0.4, 0.5), (0.75, 0.5))
    to_ctx(c, finish(a, t, vign=0.3))
    pill(c, "AND THEY'RE OFF...", W / 2, 420, 64, t, fg=YEL)
    if t > TS:
        stamp(c, "SIDEWAYS!", W / 2, 600, t - TS, size=110, ang=0.05)
        tele_arrow(c, 760, 1080, 300, 1080, t - TS - 0.1, bend=-30)
    scorebug(c, gt)
    source_tag(c, "Photo: Chris Bray / CC BY-SA 4.0", t - 0.3, y=1340, size=20)


def island_map(c, t, prog):
    """race-tracker map: rainforest plateau -> coast, crabs as dots moving along three routes"""
    c.set_source_rgba(*INK, 0.82); rrect(c, 60, 430, W - 120, 700, 30); c.fill()
    c.set_source_rgb(*SEA); rrect(c, 80, 450, W - 160, 660, 24); c.fill()
    for j in range(8):
        y = 470 + j * 82 + 6 * math.sin(t * 2 + j); c.set_source_rgba(1, 1, 1, 0.12); c.rectangle(100, y, W - 200, 4); c.fill()
    c.save(); c.translate(W / 2, 790)
    c.move_to(-330, -170); c.curve_to(-250, -300, 120, -300, 300, -190); c.curve_to(400, -60, 350, 180, 200, 250)
    c.curve_to(40, 300, -230, 260, -340, 130); c.curve_to(-420, 20, -400, -90, -330, -170); c.close_path()
    c.set_source_rgb(0.93, 0.86, 0.66); c.fill_preserve(); c.set_source_rgb(1, 1, 1); c.set_line_width(5); c.stroke()
    c.move_to(-270, -140); c.curve_to(-200, -240, 100, -240, 240, -150); c.curve_to(320, -40, 280, 150, 160, 200)
    c.curve_to(20, 240, -200, 210, -280, 100); c.curve_to(-340, 10, -330, -80, -270, -140); c.close_path()
    c.set_source_rgb(*TURF); c.fill()
    rng = np.random.default_rng(5)
    for j in range(40):
        c.set_source_rgba(0.08, 0.35, 0.15, 0.9); c.arc(rng.uniform(-220, 220), rng.uniform(-170, 170), rng.uniform(10, 22), 0, 2 * math.pi); c.fill()
    text(c, "RAINFOREST", 0, -10, 40, col=WHITE, stroke=6)
    routes = [((-40, 40), (-380, 60)), ((60, 20), (330, 240)), ((0, -60), (240, -230))]
    for (x0, y0), (x1, y1) in routes:
        c.set_source_rgba(*YEL, 0.9); c.set_line_width(5); c.set_dash([14, 10]); c.move_to(x0, y0); c.line_to(x1, y1); c.stroke(); c.set_dash([])
        for q in range(5):
            u = min(1, max(0, prog * 1.1 - q * 0.06)); crab_icon(c, lerp(x0, x1, u), lerp(y0, y1, u), 0.22, t + q)
    c.restore()
    text(c, "SEA", 150, 520, 40, col=WHITE); text(c, "SEA", W - 150, 1080, 40, col=WHITE)


def s4(c, t, d):   # M "Twelve-plus hours a day, forest to sea."
    gt = STARTS[4] + t
    bg(c, "road", ROAD, t, dim=0.5)
    island_map(c, t, min(1, t / max(1, d)))
    TF = wt(4, "forest", 1.8) - 0.1
    stamp(c, "12+ HOURS A DAY", W / 2, 400, t - 0.1, col=CRAB, size=76, ang=-0.03)
    if t > TF: pill(c, "FOREST  >>>  SEA", W / 2, 1180, 50, t - TF, fg=YEL)
    scorebug(c, gt)
    source_tag(c, "Map: illustration (not to scale) · Parks Australia, Wikipedia", t - 0.3, y=1340, size=20)


def s5(c, t, d):   # F "[sarcastic] The island even closes roads. For crabs."
    gt = STARTS[5] + t
    TC = wt(5, "crabs", 2.4) - 0.1
    if t < TC + 0.1:
        ph(c, SIGN, t, d, 1.2, 1.35, (0.3, 0.5), (0.3, 0.45))
        tele_circle(c, 330, 1000, 220, 90, t - 0.6)
        pill(c, "ROAD CLOSURES", W / 2, 420, 64, t, bgc=CRAB, fg=WHITE)
        src = "Photo: David Stanley / CC BY 2.0 — the island's road-closure board"
    else:
        tt = t - TC - 0.1
        ph(c, SLOW, tt, d - TC, 1.2, 1.3, (0.75, 0.4), (0.78, 0.42))
        stamp(c, "CLOSED. FOR CRABS.", W / 2, 470, tt, col=INK, fg=YEL, size=80)
        src = "Photo: David Stanley / CC BY 2.0"
    one(c, gt, "F", 860, 1040, 0.48, mood="neutral")
    scorebug(c, gt)
    source_tag(c, src, t - 0.3, y=1340, size=20)


def crab_bridge(c, t, k, crabs=True):
    """illustration: a mesh crab bridge arching over a road (simplified, not to scale)"""
    gy = 1060
    c.set_source_rgba(0.18, 0.18, 0.2, 0.95); c.move_to(0, gy); c.line_to(W, gy); c.line_to(W, gy + 160); c.line_to(0, gy + 160); c.close_path(); c.fill()
    c.set_source_rgb(1, 1, 1); c.set_line_width(8); c.set_dash([50, 40])
    c.move_to(0, gy + 80); c.line_to(W, gy + 80); c.stroke(); c.set_dash([])
    if k <= 0: return
    hh = 520 * back(min(1, k))
    for x in (230, 850):   # towers
        c.set_source_rgb(0.75, 0.72, 0.66); c.rectangle(x - 26, gy - hh, 52, hh); c.fill()
        c.set_source_rgb(*INK); c.set_line_width(4); c.rectangle(x - 26, gy - hh, 52, hh); c.stroke()
    # mesh deck: ramps up from both sides + span
    def deck():
        c.move_to(30, gy); c.line_to(230, gy - hh); c.line_to(850, gy - hh); c.line_to(1050, gy)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.set_source_rgba(0.62, 0.66, 0.68, 1); c.set_line_width(46); deck(); c.stroke()
    c.set_source_rgba(0.25, 0.27, 0.3, 1); c.set_line_width(30); c.set_dash([4, 10]); deck(); c.stroke(); c.set_dash([])
    c.set_source_rgb(*YEL); c.set_line_width(5)
    for off in (-23, 23):
        c.save(); c.translate(0, off); deck(); c.restore(); c.stroke()
    if crabs:
        for q in range(9):
            u = ((t * 0.18 + q / 9) % 1)
            L = [(30, gy), (230, gy - hh), (850, gy - hh), (1050, gy)]
            segl = [math.dist(L[i], L[i + 1]) for i in range(3)]; s_ = u * sum(segl)
            for i in range(3):
                if s_ <= segl[i]:
                    f = s_ / segl[i]; x = lerp(L[i][0], L[i + 1][0], f); y = lerp(L[i][1], L[i + 1][1], f); break
                s_ -= segl[i]
            crab_icon(c, x, y - 36, 0.34, t + q)
    # a car below on the open road
    cx = (t * 260) % (W + 400) - 200
    c.set_source_rgb(0.2, 0.45, 0.85); rrect(c, cx, gy + 20, 180, 60, 18); c.fill(); rrect(c, cx + 34, gy - 14, 110, 44, 14); c.fill()
    c.set_source_rgb(*INK)
    for wx in (cx + 40, cx + 140): c.arc(wx, gy + 84, 18, 0, 2 * math.pi); c.fill()


def s6(c, t, d):   # M "And over one road, they built a crab bridge."
    gt = STARTS[6] + t
    TB = wt(6, "built", 1.6) - 0.2
    bg(c, "grid", GRID, t, dim=0.45)
    crab_bridge(c, t, (t - TB) / 0.5)
    pill(c, "OVER ONE ROAD...", W / 2, 400, 60, t, fg=YEL)
    if t > TB + 0.4:
        stamp(c, "A CRAB BRIDGE", W / 2, 520, t - TB - 0.4, col=CRAB, size=80, ang=0.03)
        pill(c, "~5 m TALL  •  BUILT 2015", W / 2, 1240, 40, t - TB - 0.6, fg=CREAM)
    scorebug(c, gt)
    source_tag(c, "Illustration (simplified) · Parks Australia: crab bridge near Drumsite", t - 0.3, y=1340, size=20)


def s7(c, t, d):   # F "No toll. Just claws."
    gt = STARTS[7] + t
    TJ = wt(7, "just", 1.1) - 0.1
    if t < TJ:
        ph(c, TOLL, t, d, 1.15, 1.25, (0.5, 0.55), (0.5, 0.55))
        stamp(c, "NO TOLL.", W / 2, 520, t - 0.25, col=TURF, size=100)
        src = "Photo: tomwieden / Pixabay"
    else:
        tt = t - TJ
        ph(c, HERO, tt, d, 1.6, 1.75, (0.66, 0.42), (0.68, 0.4))
        tele_circle(c, 830, 870, 200, 170, tt - 0.05)
        stamp(c, "JUST CLAWS.", W / 2, 520, tt, col=CRAB, size=100, ang=0.05)
        src = "Photo: Chris Bray / CC BY-SA 4.0"
    one(c, gt, "F", 200, 1060, 0.42, mood="playful")
    scorebug(c, gt)
    source_tag(c, src, t - 0.3, y=1340, size=20)


def tide_gauge(c, t, k, x=W / 2, y=840):
    c.set_source_rgba(*NIGHT, 0.85); rrect(c, x - 450, y - 170, 900, 360, 28); c.fill()
    text(c, "TIDE", x - 400, y - 120, 32, col=YEL, align="left")
    c.set_source_rgba(1, 1, 1, 0.3); c.set_line_width(2); c.move_to(x - 410, y + 120); c.line_to(x + 410, y + 120); c.stroke()
    c.set_source_rgb(*SEA); c.set_line_width(8)
    for j in range(161):
        u = j / 160; xx = x - 410 + 820 * u; yy = y + 20 - 110 * math.sin(u * math.pi * 1.6 - 0.3)
        (c.move_to if j == 0 else c.line_to)(xx, yy)
    c.stroke()
    u = min(1, k) * 0.42 + 0.02; xx = x - 410 + 820 * u; yy = y + 20 - 110 * math.sin(u * math.pi * 1.6 - 0.3)
    c.set_source_rgb(*YEL); c.arc(xx, yy, 16, 0, 2 * math.pi); c.fill()
    if k > 0.85:
        text(c, "HIGH TIDE TURNS", x + 10, y - 115, 34, col=WHITE)
        c.set_source_rgb(*CRAB); c.arc(xx, yy, 26 + 4 * math.sin(t * 8), 0, 2 * math.pi); c.set_line_width(6); c.stroke()


def s8(c, t, d):   # M "Then the mums drop their eggs in the sea, right as the high tide turns."
    gt = STARTS[8] + t
    TS = wt(8, "sea", 1.9) + 0.1; TH = wt(8, "high", 2.9) - 0.1
    if t < TS:
        clip(c, WAVES, t, vign=0.35, dim=0.25)
        card(c, EGGS, t, W / 2, 760, 900, ang=-0.03)
        tele_arrow(c, 860, 1080, 560, 880, t - 0.8, bend=-40)
        pill(c, "MUM + HER EGGS", W / 2, 430, 60, t - 0.2, bgc=CRAB, fg=WHITE)
        src = "Photo: Christopher Andrew Bray / CC BY-SA 4.0 · video: Mario_Krimer / Pixabay"
    else:
        tt = t - TS
        clip(c, WAVES, 3.5 + tt, vign=0.3, dim=0.2)
        c.set_source_rgba(*NIGHT, 0.35); c.paint()
        tide_gauge(c, tt, (t - TS) / max(0.3, TH - TS + 0.5))
        moon_icon(c, 190, 520, 54, tt); text(c, "LAST QUARTER", 290, 535, 34, col=WHITE, align="left", stroke=6)
        src = "Video: Mario_Krimer / Pixabay · Parks Australia: receding high tide, last quarter moon"
    scorebug(c, gt)
    source_tag(c, src, t - 0.3, y=1340, size=19)


def s9(c, t, d):   # F "How many?"
    gt = STARTS[9] + t
    clip(c, WAVES, 1.5 + t, vign=0.35, dim=0.35)
    stamp(c, "HOW MANY?", W / 2, 600, t, col=YEL, fg=INK, size=110, ang=-0.05)
    one(c, gt, "F", 860, 1040, 0.5, mood="curious")
    scorebug(c, gt)


def s10(c, t, d):  # M "Up to a hundred thousand. Each."
    gt = STARTS[10] + t
    TH = wt(10, "hundred", 0.5) - 0.1; TE = wt(10, "each", 1.6) - 0.1
    clip(c, WAVES, 2.5 + t, vign=0.3, dim=0.3)
    k = 0 if t < TH else eout((t - TH) / max(0.4, TE - TH))
    rng = np.random.default_rng(9)
    n = int(1600 * k)
    xs = rng.uniform(80, W - 80, 1600); ys = rng.uniform(500, 1200, 1600)
    for j in range(n):
        c.set_source_rgba(0.55, 0.35, 0.25, 0.85); c.arc(xs[j], ys[j] + 6 * math.sin(t * 3 + j), 6, 0, 2 * math.pi); c.fill()
    v = int(round(100000 * k, -2))
    c.set_source_rgba(*INK, 0.9); rrect(c, 110, 360, 860, 210, 30); c.fill()
    text(c, f"{v:,}", W / 2, 490, 120, col=YEL)
    text(c, "EGGS — UP TO", W / 2, 545, 34, col=WHITE)
    if t > TE: stamp(c, "EACH.", W / 2, 760, t - TE, col=CRAB, size=130, ang=0.06)
    scorebug(c, gt)
    source_tag(c, "Parks Australia: each female up to 100,000 eggs · video: Mario_Krimer / Pixabay", t - 0.3, y=1340, size=19)


def s11(c, t, d):  # F "[deadpan] That's not a family. That's a stadium."
    gt = STARTS[11] + t
    TS = wt(11, "stadium", 1.9) - 0.1
    ph(c, STAD, t, d, 1.0, 1.1, (0.5, 0.55), (0.5, 0.5), vign=0.25)
    rng = np.random.default_rng(3)
    if t > 0.2:   # crabs fill the seats, row by row
        for r_ in range(9):
            for q in range(7):
                if (t - 0.2) * 40 < r_ * 7 + q: continue
                x = 120 + q * 140 + rng.uniform(-20, 20) + (r_ % 2) * 50; y = 560 + r_ * 85
                crab_icon(c, x, y, 0.32 + r_ * 0.03, t + q + r_)
    if t < TS: pill(c, "THAT'S NOT A FAMILY...", W / 2, 420, 58, t, fg=YEL)
    else: stamp(c, "THAT'S A STADIUM", W / 2, 430, t - TS, size=84, col=TURF)
    one(c, gt, "F", 860, 1110, 0.42, mood="neutral")
    scorebug(c, gt)
    source_tag(c, "Photo: Tama66 / Pixabay · crabs: illustration", t - 0.3, y=1340, size=20)


def s12(c, t, d):  # F "And a month later, the babies march back... smaller than a pea!"
    gt = STARTS[12] + t
    TB = wt(12, "babies", 1.4) - 0.1; TP = wt(12, "smaller", 3.0) - 0.15
    if t < TP:
        ph(c, BABY, t, TP, 1.1, 1.3, (0.5, 0.5), (0.52, 0.45))
        pill(c, "A MONTH LATER...", W / 2, 420, 60, t, fg=YEL)
        if t > TB: stamp(c, "THE BABIES MARCH BACK", W / 2, 560, t - TB, col=CRAB, size=64, ang=0.03)
        src = "Photo: Chook keeper / CC BY-SA 4.0 — baby red crabs"
    else:
        tt = t - TP
        ph(c, PEAS, tt, d - TP, 1.1, 1.2, (0.5, 0.5), (0.5, 0.5))
        crab_icon(c, W / 2 + 40, 900, 0.28, gt)
        tele_circle(c, W / 2 + 40, 900, 110, 90, tt - 0.1)
        stamp(c, "SMALLER THAN A PEA!", W / 2, 520, tt, col=TURF, size=76)
        pill(c, "~5 mm", W / 2 + 40, 1060, 50, tt - 0.4, fg=YEL)
        src = "Photo: ha11ok / Pixabay · Parks Australia: babies ~5 mm"
    scorebug(c, gt)
    source_tag(c, src, t - 0.3, y=1340, size=20)


def s13(c, t, d):  # M "Wonder review: five stars. Would cross again."
    gt = STARTS[13] + t
    TF = wt(13, "five", 1.0) - 0.1; TW = wt(13, "would", 1.9) - 0.15
    ph(c, HERO, t, d, 1.0, 1.1, (0.5, 0.5), (0.45, 0.5))
    c.set_source_rgba(*INK, 0.25); c.paint()
    c.set_source_rgba(*CREAM, 0.96); rrect(c, 100, 380, 880, 470, 40); c.fill()
    c.set_source_rgba(*TURF, 1); rrect(c, 100, 380, 880, 110, 40); c.fill(); c.rectangle(100, 450, 880, 40); c.fill()
    text(c, "WONDER REVIEW", W / 2, 458, 60, col=WHITE)
    text(c, "The Great Crab Run, Christmas Island", W / 2, 580, 38, col=INK, alpha=ease(t / 0.3))
    for j in range(5):
        tt = t - TF - j * 0.12
        if tt > 0: star(c, W / 2 + (j - 2) * 124, 710, 54 * back(min(1, tt / 0.25)))
    if t > TW: stamp(c, "WOULD CROSS AGAIN", W / 2, 960, t - TW, col=CRAB, size=76, ang=-0.04)
    one(c, gt, "M", 860, 1150, 0.4)
    scorebug(c, gt)
    source_tag(c, "Photo: Chris Bray / CC BY-SA 4.0", t - 0.3, y=1340, size=20)


def tree_truck(c, x, y, s, t):
    """teaser drawing: a giant Christmas tree lying on a flatbed truck with an '11 TONS' tag (illustration)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgb(0.75, 0.15, 0.15); rrect(c, 260, -40, 150, 110, 16); c.fill()           # cab
    c.set_source_rgb(0.7, 0.85, 0.95); rrect(c, 300, -25, 80, 45, 8); c.fill()
    c.set_source_rgb(0.3, 0.3, 0.34); c.rectangle(-420, 40, 690, 30); c.fill()               # flatbed
    c.set_source_rgb(0.12, 0.45, 0.2)
    c.move_to(-430, 20); c.line_to(220, -60); c.line_to(220, 60); c.close_path(); c.fill()   # tree lying down
    for j in range(7):
        xx = -380 + j * 85; c.set_source_rgb(0.1, 0.38, 0.17); c.move_to(xx, 22); c.line_to(xx + 70, -40 + j * 4); c.line_to(xx + 70, 70 - j * 4); c.close_path(); c.fill()
    c.set_source_rgb(0.4, 0.25, 0.12); c.rectangle(220, -12, 40, 30); c.fill()
    for j in range(5):
        c.set_source_rgb(*(YEL if j % 2 else CRAB)); c.arc(-300 + j * 110, 10 + 18 * math.sin(j), 9, 0, 2 * math.pi); c.fill()
    c.set_source_rgb(*INK)
    for wx in (-360, -220, 180, 340): c.arc(wx, 84, 30, 0, 2 * math.pi); c.fill()
    c.set_source_rgb(*YEL); rrect(c, -170, -150, 240, 70, 14); c.fill()
    text(c, "11 TONS", -50, -100, 46, col=INK)
    c.restore()


def s14(c, t, d):  # F "Follow How On Earth for more... next: how New York moves an eleven-ton Christmas tree!"
    gt = STARTS[14] + t
    TF = wt(14, "follow", 0.2) - 0.15; TN = wt(14, "next", 2.3) - 0.15; TT = wt(14, "eleven", 3.9) - 0.2
    ph(c, WIDE, t, d, 1.15, 1.25, (0.45, 0.6), (0.4, 0.6))
    k = back(min(1, max(0, t - TF) / 0.35))
    c.save(); c.translate(W / 2, 440); c.scale(k, k)
    c.set_source_rgba(*CRAB, 0.96); rrect(c, -420, -110, 840, 220, 30); c.fill()
    text(c, "FOLLOW", 0, -10, 96, col=WHITE); text(c, "HOW ON EARTH", 0, 70, 50, col=YEL); c.restore()
    if t > TN:
        pill(c, "NEXT:", W / 2, 680, 56, t - TN, fg=YEL)
        kk = back(min(1, (t - TN) / 0.4))
        c.set_source_rgba(*NIGHT, 0.85 * min(1, (t - TN) / 0.2)); rrect(c, 70, 740, W - 140, 380, 30); c.fill()
        tree_truck(c, W / 2 + 20, 960, 0.95 * kk, t)
        text(c, "NEW YORK", 220, 800, 36, col=WHITE, alpha=min(1, (t - TN) / 0.3))
    if t > TT: stamp(c, "AN 11-TON CHRISTMAS TREE?!", W / 2, 1190, t - TT, col=YEL, fg=INK, size=56, ang=0.04)
    scorebug(c, gt, sub=None)
    source_tag(c, "Photo: Ian Usher / CC BY-SA 3.0 · tree truck: illustration", t - 0.3, y=1340, size=20)


def s_end(c, t, d):
    ph(c, ROAD, t, d, 1.0, 1.06, (0.5, 0.5), (0.5, 0.5))
    c.set_source_rgba(*INK, 0.45); c.paint()
    end_card_logo(c, t, W / 2, 560, 210, LOGO)
    k = back(min(1, (t + 0.4) / 0.35))
    c.save(); c.translate(W / 2, 990); c.scale(k, k)
    c.set_source_rgba(*CREAM, 0.97); rrect(c, -460, -120, 920, 250, 36); c.fill()
    c.set_source_rgba(*CRAB, 1); c.set_line_width(10); rrect(c, -445, -105, 890, 220, 28); c.stroke()
    text(c, "FOLLOW HOW ON EARTH", 0, -15, 62, col=CRAB)
    text(c, "NEXT: NEW YORK'S 11-TON TREE", 0, 62, 44, col=INK)
    c.restore()
    crab_icon(c, lerp(-100, W + 100, min(1, t / d)), 1240, 0.6, t)
    source_tag(c, "Photo: Chris Bray / CC BY-SA 4.0", t - 0.3, y=1340, size=20)


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s_end]
assert len(SCENES) == len(STARTS), (len(SCENES), len(STARTS))
STINGER = (2, 4, 6, 8, 11, 13, 15)   # sports "replay" stinger on these cuts; others hard-cut on the beat
WIPE = 0.34


def stinger(c, t, dur, draw_prev, draw_new):
    k = ease(t / dur)
    (draw_prev if k < 0.5 else draw_new)()
    x = lerp(-W * 1.5, W * 1.5, k)
    c.save(); c.translate(x, 0); c.rotate(-0.18)
    for j, col in enumerate((YEL, CRAB, INK, CRAB, YEL)):
        c.set_source_rgb(*col); c.rectangle(-300 + j * 90, -500, 90, H + 1000); c.fill()
    c.restore()
    crab_icon(c, x + W / 2 - 80, H / 2, 1.6, t * 3)


def frame(c, gt, surf):
    i = max((j for j in ORDER if STARTS[j] <= gt + 1e-9), key=lambda j: STARTS[j])
    t = gt - STARTS[i]; d = DURS[i]
    c.set_source_rgb(*INK); c.paint()
    k = ORDER.index(i)
    if i in STINGER and k > 0 and t < WIPE:
        p = ORDER[k - 1]
        stinger(c, t, WIPE, lambda: SCENES[p](c, DURS[p] + t, DURS[p]), lambda: SCENES[i](c, t, d))
    else:
        SCENES[i](c, t, d)
    badge(c, gt)
    if i in MO:
        lt = t - (PRE if k == 0 else 0)
        if lt >= 0: captions(c, MO[i]["cap"], MO[i]["dur"], lt, speaker=MO[i].get("speaker"), words=MO[i].get("words"))


def events():
    s = STARTS[:]; s0_ = PRE
    ev = [("whoosh", s[k] - 0.05) for k in STINGER if s[k] > 0]
    ev += [("pop", 0.05), ("pop", s0_ + wt(0, "why", 0.0)), ("scratch", s0_ + wt(0, "road", 2.6) + 0.25)]
    ev += [("ding", s[1] + 0.2), ("applause", s[1] + wt(1, "welcome", 1.8))]
    ev += [("thunder", s[2] + 0.1), ("blast", s[2] + wt(2, "rain", 2.2) - 0.05)]
    ev += [("scratch", s[3] + wt(3, "sideways", 1.2) - 0.1)]
    ev += [("tick", s[4] + 0.2 + 0.25 * k) for k in range(8)]
    ev += [("thunk", s[5] + 0.6), ("trombone", s[5] + wt(5, "crabs", 2.4) + 0.05)]
    ev += [("clank", s[6] + wt(6, "built", 1.6)), ("ding", s[6] + wt(6, "bridge", 2.3))]
    ev += [("ding", s[7] + 0.25), ("clank", s[7] + wt(7, "just", 1.1))]
    ev += [("splash", s[8] + wt(8, "eggs", 1.2)), ("bubble", s[8] + wt(8, "high", 2.9))]
    ev += [("pop", s[9] + 0.05)]
    ev += [("tick", s[10] + wt(10, "hundred", 0.5) + 0.1 * k) for k in range(10)] + [("boom", s[10] + wt(10, "each", 1.6) - 0.05)]
    ev += [("pop", s[11] + 0.3 + 0.3 * k) for k in range(4)] + [("applause", s[11] + wt(11, "stadium", 1.9) + 0.1)]
    ev += [("pop", s[12] + wt(12, "babies", 1.4)), ("ding", s[12] + wt(12, "smaller", 3.0))]
    ev += [("pop", s[13] + wt(13, "five", 1.0) + 0.12 * k) for k in range(5)] + [("thunk", s[13] + wt(13, "would", 1.9))]
    ev += [("pop", s[14] + wt(14, "follow", 0.2)), ("ding", s[14] + wt(14, "next", 2.3)), ("pop", s[14] + wt(14, "eleven", 3.9))]
    ev += [("outro", s[15] + 0.2)]
    return ev


if __name__ == "__main__":
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    if sys.argv[1] == "stills":
        for x in sys.argv[3:]:
            frame(c, float(x), surf); surf.write_to_png(f"{sys.argv[2]}_{x}.png")
    elif sys.argv[1] == "beats":
        for i in ORDER: print(i, round(STARTS[i], 2), round(DURS[i], 2), MO[i]["cap"] if i in MO else "END")
        print("TOTAL", round(TOTAL, 2))
    else:
        json.dump({"total": TOTAL, "events": [e for e in events() if 0 <= e[1] < TOTAL], "voice_offset": PRE, "music_style": "festive", "music_fade": 2.6}, open("events.json", "w"))
        a, b = (int(v) for v in sys.argv[2:4]) if len(sys.argv) > 3 else (0, int(math.ceil(TOTAL * FPS)))
        out = sys.argv[4] if len(sys.argv) > 4 else "video.mp4"
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for f in range(a, b):
            frame(c, f / FPS, surf); p.stdin.write(surf.get_data())
        p.stdin.close(); p.wait(); print("frames", a, b, "total", TOTAL)

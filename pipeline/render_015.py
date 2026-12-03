"""Video 015 — Kariba Dam: HOW ON EARTH NEWS #2 (Friday show; owner request, teased at the end of 014). Posts Fri 4 Dec
2026 10:00 Sydney. "A dam has dug itself an eighty-metre hole."
Facts: EU International Partnerships "Kariba Dam Rehabilitation Project" page (built 1956-59, 128 m arch dam on the Zambezi
between Zambia and Zimbabwe; water from the six sluice gates eroded the rock into a plunge pool ~80 m deep; concrete + steel
cofferdam completed June 2022; ~300,000 m3 of rock removed by drill and blast to reshape the pool; the six spillway gates
are being replaced because concrete expansion affected their operation), Engineering News 2022-02-11 (erosion from routine
spillage followed an undetected rock fault toward the foundation), Zambezi River Authority press release May 2026 (pool
reshaping commissioned Sept 2024; project ~94 % complete, completion targeted end 2026).
Structure: news desk v2 — deadpan British anchor (Stephen Davis, M) + excited field reporter at the dam (Jade, F, African
English); eleven_v3 dialogue at normal speed (lesson from News #1: per_line + 0.9x lost 54 % of viewers in 3 s).
NEW LOOK v12 "night bulletin":
 - split-screen LIVE LINK (studio box + location box with cartoon anchor / reporter, our own avatar.py characters)
 - camcorder viewfinder (REC dot, timecode, corner brackets) on the reporter's real footage
 - x-ray cross-section of the dam with a face (worried eyes): jets from six gates, the hole growing, a hidden crack
   creeping to the dam's feet, cofferdam pop-up, nested "dam's dam" gag, blast counter, reshaped bowl + swirl arrows
 - red/navy news-slab transition, BREAKING straps, fact ticker with sources
usage (work dir with meta.json, media/, clip_*/):  python render_015.py stills <prefix> t1 t2 ...  |  python render_015.py full"""
import cairo, json, math, os, sys, glob, subprocess
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine
from engine import *
from photo import Photo, to_ctx, blur, haze
from photo import finish as _finish
from clips import Clip
import avatar
from avatar import Talk, avatar_card

Image.MAX_IMAGE_PIXELS = None
NEWSRED = (0.80, 0.08, 0.12); NEWSBLUE = (0.04, 0.10, 0.26); AMBER = (1.0, 0.78, 0.2)
TEAL = hexc("1FB5A8"); CREAM = hexc("FFF6E6"); INK = hexc("12141C"); ROCK = hexc("7A5A3E"); WATER = hexc("2E7FB8")
CONC = hexc("C9C4B8")
engine.CAP_ACCENT = AMBER


def finish(a, t, **kw): return _finish(haze(a, t), t, **kw)


meta = json.load(open("meta.json"))
# SHORT CUT support (Bidhan 2026-12-03: TikTok keeps 50-60 s, Instagram/Facebook/YouTube get a 30-45 s cut): a work dir
# may hold a subset of the lines, each meta entry carrying "orig" = its index in the full script. Scenes keep their
# original numbers; dropped lines get STARTS = -100 (their sound events fall before 0 and are filtered out).
ORIG = [m.get("orig", i) for i, m in enumerate(meta)]
MO = {o: m for o, m in zip(ORIG, meta)}
NLINES = 14
PRE, END = 0.6, 2.8
STARTS = [-100.0] * (NLINES + 1); DURS = [0.0] * (NLINES + 1); _t = PRE
for o in ORIG: STARTS[o] = _t; DURS[o] = MO[o]["dur"]; _t += MO[o]["dur"]
STARTS[NLINES] = _t; DURS[NLINES] = END
TOTAL = _t + END
STARTS[ORIG[0]] = 0.0; DURS[ORIG[0]] += PRE   # scene 0 also covers the pre-roll sting (its line time = gt - PRE)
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


REHAB = Photo(M("Kariba_Dam_Rehabilitation"), maxz=1.35)   # Mulengac, CC BY-SA 4.0 — the drained plunge pool
ARCH = Photo(M("KaribaDam"), maxz=1.35)                      # Rhys Jones, CC BY 2.0
WALL = Photo(M("Kariba_Dam_Wall"), maxz=1.35)                # JonGT, CC BY-SA 4.0 — gates + plunge pool
RIVER = Photo(M("Kariba__Zimbabwe_12"), maxz=1.35)           # Suesen, CC BY-SA 3.0 (date stamp cropped out)
TOP = Photo(M("Kariba__Zimbabwe_13"), maxz=1.35)             # Suesen, CC BY-SA 3.0
LAKE = Photo(M("Lake_Kariba"), maxz=1.4)                     # ISS Expedition 4 crew, NASA (PD)
GOAT = Photo(M("pixabay_photo_2189621"), maxz=1.3)           # Alexas_Fotos / Pixabay
BLAST = Photo(M("pixabay_photo_4838142"), maxz=1.3)          # Nyamdorj / Pixabay
DOG = Photo(M("pixabay_photo_7080012"), maxz=1.3)            # TheMilMarZone / Pixabay
CRABS = Photo(M("Crab_migration_extra"), maxz=1.3)           # ChrisBrayPhotography, CC BY-SA 4.0
JET = Clip("clip_jet")                                        # judy_88 / Pixabay (Kurobe Dam, Japan — "another dam")
TICK = ("KARIBA DAM: built 1956-1959 on the Zambezi, between Zambia and Zimbabwe   •   128 m tall concrete arch   •   "
        "Plunge pool scoured ~80 m deep by water from its six spillway gates   •   ~300,000 m³ of rock blasted out to reshape it "
        "(done 2024)   •   Six new spillway gates on the way   •   Sources: EU International Partnerships, Zambezi River Authority, "
        "Engineering News   •   ")

avatar.CAST["stephen"] = {"skin": (0.96, 0.83, 0.74), "hair": (0.42, 0.3, 0.2), "shirt": (0.1, 0.12, 0.2), "style": "short",
                          "bg": (0.08, 0.14, 0.32), "seed": 7, "tie": (0.8, 0.1, 0.14), "glasses": True}
avatar.CAST["jade"] = {"skin": (0.42, 0.27, 0.18), "hair": (0.07, 0.05, 0.04), "shirt": (0.12, 0.62, 0.58), "style": "bun",
                       "bg": (0.55, 0.38, 0.18), "seed": 8}
ANCHOR, REPORTER = avatar.CAST["stephen"], avatar.CAST["jade"]
_BL = {}


def blurred(key, photo, f=(0.5, 0.5), dim=0.55, z=1.0):
    if key not in _BL: _BL[key] = blur(_finish(photo.kb(0, z, z, f, f), 0), 16, dim)
    return _BL[key]


def bg(c, key, photo, t, f=(0.5, 0.5), dim=0.55, z=1.0):
    to_ctx(c, haze(blurred(key, photo, f, dim, z), t, amt=30).astype(np.uint8))


def ph(c, photo, t, d, z0=1.0, z1=1.12, f0=(0.5, 0.5), f1=(0.5, 0.5), vign=0.35):
    to_ctx(c, finish(photo.kb(min(1, max(0, t) / max(d, 0.1)), z0, z1, f0, f1), t, vign=vign))


# ---------------- broadcast graphics ----------------
def bug(c, gt, live=True):
    c.save(); c.translate(60, 262)
    c.set_source_rgba(*NEWSBLUE, 0.92); c.rectangle(0, 0, 380, 60); c.fill()
    c.set_source_rgb(*NEWSRED); c.rectangle(0, 0, 10, 60); c.fill()
    text(c, "HOW ON EARTH NEWS", 24, 42, 32, col=WHITE, align="left")
    if live:
        c.set_source_rgb(*NEWSRED); c.rectangle(388, 0, 112, 60); c.fill()
        c.set_source_rgba(1, 1, 1, 0.5 + 0.5 * math.sin(gt * 6)); c.arc(412, 30, 9, 0, 2 * math.pi); c.fill()
        text(c, "LIVE", 430, 42, 30, col=WHITE, align="left")
    c.restore()


def strap(c, t, head, tab="BREAKING", y=1110, sub=None):
    if t <= 0: return
    k = eout(t / 0.4)
    c.save(); c.rectangle(0, y - 10, W * k + 2, 200); c.clip()
    c.set_source_rgb(*NEWSRED); c.rectangle(40, y, 230, 68); c.fill()
    text(c, tab, 155, y + 47, 34 if len(tab) < 9 else 28, col=WHITE)
    c.set_source_rgba(1, 1, 1, 0.97); c.rectangle(270, y, 770, 68); c.fill()
    w = text_w(c, head, 40); sz = 40 * min(1, 740 / w)
    text(c, head, 288, y + 48, sz, col=NEWSBLUE, align="left")
    if sub:
        c.set_source_rgba(*NEWSBLUE, 0.95); c.rectangle(40, y + 68, 1000, 50); c.fill()
        text(c, sub, 60, y + 104, 28, col=AMBER, align="left")
    c.restore()


def ticker(c, gt, y=1232):
    c.set_source_rgba(*NEWSBLUE, 0.9); c.rectangle(0, y, W, 46); c.fill()
    c.set_source_rgb(*AMBER); c.rectangle(0, y, 140, 46); c.fill()
    w = text_w(c, TICK, 26); x0 = 150 - (gt * 120) % w
    c.save(); c.rectangle(140, y, W - 140, 46); c.clip()
    for k in range(3): text(c, TICK, x0 + k * w, y + 32, 26, col=WHITE, align="left")
    c.restore(); text(c, "FACTS", 70, y + 32, 24, col=NEWSBLUE)


def viewfinder(c, gt, label="KARIBA DAM"):
    """camcorder overlay for the reporter's footage (corner brackets, REC, timecode)"""
    c.set_source_rgba(1, 1, 1, 0.85); c.set_line_width(6)
    for (x, y, sx, sy) in ((90, 360, 1, 1), (W - 90, 360, -1, 1), (90, 1180, 1, -1), (W - 90, 1180, -1, -1)):
        c.move_to(x, y + sy * 70); c.line_to(x, y); c.line_to(x + sx * 70, y); c.stroke()
    if (gt * 1.6) % 1 < 0.6:
        c.set_source_rgb(*NEWSRED); c.arc(W - 250, 400, 13, 0, 2 * math.pi); c.fill()
    text(c, "REC", W - 225, 412, 32, col=WHITE, align="left", stroke=4)
    s = int(gt * 30); text(c, f"00:{s // 1800:02d}:{(s // 30) % 60:02d}:{s % 30:02d}", 130, 412, 28, col=WHITE, align="left", stroke=4)
    text(c, label, 130, 1160, 28, col=WHITE, align="left", stroke=4)


def stamp(c, s, x, y, t, col=NEWSRED, size=100, ang=-0.06, fg=WHITE):
    if t <= 0: return
    k = min(1, t / 0.16); sc = lerp(1.6, 1.0, eout(k))
    w = text_w(c, s, size) + 70
    if w > 980: size *= 980 / w; w = 980
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(sc, sc)
    h = size * 1.3
    c.set_source_rgba(*col, 0.95 * k); rrect(c, -w / 2, -h / 2, w, h, 16); c.fill()
    c.set_source_rgba(1, 1, 1, k); c.set_line_width(6); rrect(c, -w / 2 + 10, -h / 2 + 10, w - 20, h - 20, 10); c.stroke()
    text(c, s, 0, size * 0.36, size, col=fg, alpha=k); c.restore()


def pill(c, s, x, y, size, t, bgc=NEWSBLUE, fg=AMBER, alpha=0.92):
    if t <= 0: return
    a = ease(t / 0.25); w = text_w(c, s, size) + 50
    if w > 1000: size *= 1000 / w; w = 1000
    c.set_source_rgba(*bgc, alpha * a); rrect(c, x - w / 2, y - size * 0.85, w, size * 1.4, size * 0.7); c.fill()
    text(c, s, x, y + size * 0.3, size, col=fg, alpha=a)


def star(c, x, y, r, fill=1.0, col=AMBER, alpha=1):
    c.save(); c.translate(x, y); c.move_to(0, -r)
    for k in range(1, 10):
        rr = r if k % 2 == 0 else r * 0.45; a = -math.pi / 2 + k * math.pi / 5
        c.line_to(rr * math.cos(a), rr * math.sin(a))
    c.close_path(); c.set_source_rgba(*col, alpha * fill); c.fill_preserve()
    c.set_source_rgba(*INK, alpha); c.set_line_width(4); c.stroke(); c.restore()


def anchor_box(c, gt, x, y, s=0.62, active=None, mood="neutral"):
    i = TALK.line(max(0, gt - PRE)); spk = meta[i]["speaker"] if gt >= PRE else None
    m = TALK.mouth(gt - PRE, "M") if gt >= PRE else 0
    avatar_card(c, ANCHOR, x, y, s, gt, mouth=m, active=(spk == "M") if active is None else active, mood=mood, name="STEPHEN", col=AMBER)


def reporter_box(c, gt, x, y, s=0.62, active=None, mood="neutral"):
    i = TALK.line(max(0, gt - PRE)); spk = meta[i]["speaker"] if gt >= PRE else None
    m = TALK.mouth(gt - PRE, "F") if gt >= PRE else 0
    avatar_card(c, REPORTER, x, y, s, gt, mouth=m, active=(spk == "F") if active is None else active, mood=mood, name="JADE", col=TEAL)


# ---------------- the x-ray cross-section (simplified, not to scale) ----------------
DX, DY = 0, 0


def section(c, t, hole=1.0, jets=0.0, crack=0.0, coffer=0.0, drain=0.0, reshape=0.0, swirl=0.0, mood="neutral", blast=0.0,
            nested=0.0, gates_new=0.0):
    """dam cross-section in the band y 470-1160. hole: 0..1 depth growth; crack: 0..1 creep toward the dam's feet;
    coffer: cofferdam pop-up; drain: pool water level drop; reshape: 0..1 deep/pointy -> wide rounded bowl"""
    gy = 900                                   # riverbed level
    c.save()
    # panel
    c.set_source_rgba(*NEWSBLUE, 0.72); rrect(c, 40, 440, W - 80, 760, 30); c.fill()
    c.set_source_rgba(1, 1, 1, 0.25); c.set_line_width(3)
    for gx in range(80, W - 40, 60): c.move_to(gx, 450); c.line_to(gx, 1190)
    c.stroke()
    text(c, "X-RAY: SIDE VIEW (simplified)", W / 2, 490, 28, col=AMBER)
    # rock
    c.set_source_rgb(*ROCK); c.rectangle(60, gy, W - 120, 280); c.fill()
    rng = np.random.default_rng(3)
    for j in range(60):
        c.set_source_rgba(0, 0, 0, 0.18); c.arc(rng.uniform(70, W - 70), rng.uniform(gy + 10, gy + 270), rng.uniform(3, 9), 0, 2 * math.pi); c.fill()
    # reservoir (left)
    c.set_source_rgba(*WATER, 0.95); c.rectangle(60, 560, 340, gy - 560); c.fill()
    for j in range(6):
        y = 580 + j * 50 + 6 * math.sin(t * 2 + j); c.set_source_rgba(1, 1, 1, 0.18); c.rectangle(80, y, 300, 4); c.fill()
    text(c, "LAKE KARIBA", 230, 640, 30, col=WHITE)
    # dam (trapezoid) x 400..520
    c.set_source_rgb(*CONC); c.move_to(400, 520); c.line_to(450, 520); c.line_to(540, gy); c.line_to(400, gy); c.close_path(); c.fill()
    c.set_source_rgba(0, 0, 0, 0.25); c.set_line_width(3)
    for yy in range(560, gy, 40): c.move_to(400, yy); c.line_to(450 + (yy - 520) * 90 / (gy - 520), yy)
    c.stroke()
    # gates on the dam crest
    for j in range(3):
        c.set_source_rgb(*(TEAL if gates_new > 0.5 else (0.3, 0.32, 0.36))); c.rectangle(452 + j * 8, 600 + j * 30, 22, 18); c.fill()
    # dam face (personified)
    fx, fy = 452, 700
    for sx in (-22, 22):
        c.set_source_rgb(1, 1, 1); c.arc(fx + sx, fy, 17, 0, 2 * math.pi); c.fill()
        c.set_source_rgb(*INK); c.set_line_width(3); c.arc(fx + sx, fy, 17, 0, 2 * math.pi); c.stroke()
        look = 6 if mood in ("worried", "down") else 0
        c.arc(fx + sx + 5, fy + look, 7, 0, 2 * math.pi); c.fill()
        if mood == "deadpan":
            c.set_source_rgb(*CONC); c.rectangle(fx + sx - 18, fy - 18, 36, 17); c.fill()
            c.set_source_rgb(*INK); c.move_to(fx + sx - 18, fy - 1); c.line_to(fx + sx + 18, fy - 1); c.stroke()
    c.set_source_rgb(*INK); c.set_line_width(5); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if mood == "worried":
        c.move_to(fx - 16, fy + 52); c.curve_to(fx - 6, fy + 40, fx + 6, fy + 40, fx + 16, fy + 52); c.stroke()
        c.move_to(fx - 36, fy - 30); c.line_to(fx - 10, fy - 24); c.move_to(fx + 36, fy - 30); c.line_to(fx + 10, fy - 24); c.stroke()
    elif mood == "happy":
        c.move_to(fx - 18, fy + 40); c.curve_to(fx - 6, fy + 54, fx + 6, fy + 54, fx + 18, fy + 40); c.stroke()
    else:
        c.move_to(fx - 14, fy + 46); c.line_to(fx + 14, fy + 46); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_BUTT)
    # the hole (plunge pool) right of the dam: deep + pointing toward the dam -> reshaped wide bowl
    depth = 30 + 230 * ease(hole)
    x0, x1 = 600, 900
    lean = (1 - reshape) * 50
    cx = lerp(700, 750, reshape) - lean * 0.4
    bw = lerp(1.0, 1.25, reshape)
    def hole_path():
        c.move_to(x0 - 20 * reshape, gy)
        c.curve_to(lerp(x0 - 40, x0 - 30, reshape) - lean, gy + depth * 0.9, cx - 60 * bw, gy + depth, cx, gy + depth)
        c.curve_to(cx + 80 * bw, gy + depth, x1 + 30 * reshape, gy + depth * lerp(0.7, 0.9, reshape), x1 + 30 * reshape, gy)
        c.close_path()
    pool_top = gy - 40 + 120 * ease(drain)       # water surface; drains down when the cofferdam closes
    c.save(); hole_path(); c.clip()
    c.set_source_rgb(0.07, 0.1, 0.16); c.paint()
    c.set_source_rgba(*WATER, 0.9); c.rectangle(0, pool_top, W, 600); c.fill()
    c.restore()
    # downstream river surface
    c.set_source_rgba(*WATER, 0.85); c.rectangle(540, gy - 40, W - 600, 40 - min(40, 120 * ease(drain)) if coffer > 0 else 40)
    c.fill()
    c.set_source_rgb(*AMBER); c.set_line_width(5); hole_path(); c.stroke()
    if hole > 0.2:
        c.set_source_rgb(*AMBER); c.set_line_width(4); c.set_dash([12, 8])
        c.move_to(x1 + 70, gy); c.line_to(x1 + 70, gy + depth); c.stroke(); c.set_dash([])
        text(c, f"{int(round(80 * ease(hole)))} m", x1 + 70, gy + depth / 2 + 14, 36, col=AMBER, stroke=6)
    # hidden crack creeping toward the dam's feet
    if crack > 0:
        pts = [(cx - 40, gy + depth * 0.8), (600, gy + 190), (560, gy + 170), (520, gy + 150), (480, gy + 110), (450, gy + 60)]
        n = 1 + (len(pts) - 1) * min(1, crack)
        c.set_source_rgb(1.0, 0.3, 0.25); c.set_line_width(7); c.set_dash([18, 10]); c.move_to(*pts[0])
        for j in range(1, int(n) + 1):
            if j < len(pts): c.line_to(*pts[j])
        fr = n - int(n)
        if int(n) < len(pts) - 1 and fr > 0:
            a_, b_ = pts[int(n)], pts[int(n) + 1]; c.line_to(lerp(a_[0], b_[0], fr), lerp(a_[1], b_[1], fr))
        c.stroke(); c.set_dash([])
        text(c, "HIDDEN CRACK", 560, gy + 250, 32, col=(1.0, 0.45, 0.4), stroke=6, alpha=min(1, crack * 2))
    # jets from the gates into the same spot
    if jets > 0:
        for j in range(6):
            ph_ = (t * 2.2 + j * 0.17) % 1
            c.set_source_rgba(0.75, 0.92, 1, 0.85 * min(1, jets)); c.set_line_width(9)
            c.move_to(470, 610 + j * 8); c.curve_to(560, 560 + j * 6, 660, 680, cx - 10 + j * 6, gy + depth * 0.6)
            c.stroke()
            x = lerp(480, cx, ph_); y = lerp(610, gy + depth * 0.6, ph_ ** 1.6) - 70 * math.sin(ph_ * math.pi)
            c.set_source_rgba(1, 1, 1, 0.9 * jets); c.arc(x, y, 8, 0, 2 * math.pi); c.fill()
        for j in range(10):   # spray at the impact point
            a = j * 0.63 + t * 3; r = 20 + 25 * ((t * 2 + j * 0.1) % 1)
            c.set_source_rgba(1, 1, 1, 0.5 * jets); c.arc(cx + r * math.cos(a), gy + depth * 0.6 + r * math.sin(a) * 0.5 - 20, 6, 0, 2 * math.pi); c.fill()
    # cofferdam downstream of the pool
    if coffer > 0:
        hh = 90 * back(min(1, coffer))
        c.set_source_rgb(0.55, 0.58, 0.62); c.rectangle(x1 + 45, gy - hh + 10, 34, hh); c.fill()
        c.set_source_rgb(*AMBER); c.set_line_width(4); c.rectangle(x1 + 45, gy - hh + 10, 34, hh); c.stroke()
        text(c, "COFFERDAM", x1 + 30, gy - hh - 20, 30, col=AMBER, stroke=6, align="right")
    if nested > 0:   # gag: a dam's dam's dam... shrinking copies marching right, above the riverbed
        for j in range(5):
            if nested <= j * 0.16: continue
            k = back(min(1, (nested - j * 0.16) / 0.22)); s_ = 0.72 ** j
            xx = 600 + sum(0.72 ** q * 95 for q in range(j)); hh = 230 * s_ * k
            c.set_source_rgb(*CONC); c.move_to(xx, gy - 40 - hh); c.line_to(xx + 28 * s_, gy - 40 - hh); c.line_to(xx + 60 * s_, gy - 40)
            c.line_to(xx, gy - 40); c.close_path(); c.fill()
            c.set_source_rgb(*INK); c.set_line_width(2); c.stroke()
            for sx in (8, 22):
                c.set_source_rgb(1, 1, 1); c.arc(xx + sx * s_ + 6 * s_, gy - 40 - hh * 0.6, 7 * s_, 0, 2 * math.pi); c.fill()
                c.set_source_rgb(*INK); c.arc(xx + sx * s_ + 8 * s_, gy - 40 - hh * 0.6, 3 * s_, 0, 2 * math.pi); c.fill()
    if swirl > 0:   # water now circles in the reshaped bowl, away from the dam
        for j in range(5):
            a0 = t * 2.5 + j * 1.256
            c.set_source_rgba(1, 1, 1, 0.85 * swirl); c.set_line_width(6)
            c.arc(cx + 20, gy + depth * 0.45, 90 + 10 * j % 30, a0, a0 + 0.9); c.stroke()
            ax, ay = cx + 20 + (90 + 10 * j % 30) * math.cos(a0 + 0.9), gy + depth * 0.45 + (90 + 10 * j % 30) * math.sin(a0 + 0.9)
            c.arc(ax, ay, 9, 0, 2 * math.pi); c.fill()
    if blast > 0:
        rng = np.random.default_rng(int(t * 20))
        for j in range(26):
            a = rng.uniform(0, 2 * math.pi); r = rng.uniform(10, 140) * blast
            c.set_source_rgba(*rng.choice([AMBER, (1, 0.5, 0.2), (1, 1, 1)]), 0.9 * (1 - blast * 0.5))
            c.arc(cx + r * math.cos(a), gy + depth * 0.6 + r * math.sin(a) * 0.6, rng.uniform(5, 16), 0, 2 * math.pi); c.fill()
    c.restore()


def section_bg(c, t, key="wall"):
    bg(c, key, WALL if key == "wall" else REHAB, t, dim=0.5)


# ---------------- scenes ----------------
def s0(c, t, d):   # M "Good evening. Tonight's top story: a dam has dug itself an eighty-metre hole."   (t from 0, line at PRE)
    lt = t - PRE
    ph(c, REHAB, t, d, 1.0, 1.18, (0.62, 0.62), (0.6, 0.7), vign=0.25)
    # the hook claim is on screen from frame 1 (thumbnail)
    s_ = back(min(1, (t + 0.4) / 0.3))
    c.save(); c.translate(W / 2, 470); c.scale(s_, s_); c.rotate(-0.03)
    text(c, "THIS DAM DUG ITSELF", 0, -40, 78, col=WHITE, stroke=16)
    text(c, "AN 80 m HOLE?!", 0, 90, 124, col=AMBER, stroke=18); c.restore()
    TD = wt(0, "dug", 2.1)
    if lt > TD - 0.2:   # arrow onto the real hole in the photo
        k = ease((lt - TD + 0.2) / 0.4)
        c.set_source_rgba(*NEWSRED, 1); c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(300, 760); c.line_to(lerp(300, 560, k), lerp(760, 1000, k)); c.stroke()
        if k > 0.95:
            c.move_to(560, 1000); c.line_to(520, 950); c.move_to(560, 1000); c.line_to(500, 1000); c.stroke()
            c.set_line_width(8); c.arc(640, 1040, 130 + 6 * math.sin(t * 6), 0, 2 * math.pi); c.stroke()
        c.set_line_cap(cairo.LINE_CAP_BUTT)
    if t < 0.9:   # opening sting slab
        k = eout(t / 0.25) * (1 - ease((t - 0.6) / 0.3))
        c.save(); c.translate(W / 2, 900); c.rotate(-0.06)
        c.set_source_rgba(*NEWSRED, 0.95 * k); c.rectangle(-W * k, -60, 2 * W * k, 120); c.fill()
        if k > 0.3: text(c, "HOW ON EARTH NEWS", 0, 22, 70, col=WHITE, alpha=min(1, (k - 0.3) / 0.3))
        c.restore()
    anchor_box(c, t, 860, 1060, 0.55)
    bug(c, t); ticker(c, t)
    source_tag(c, "Photo: Mulengac / CC BY-SA 4.0 — Kariba's plunge pool, drained for the repair", t - 0.6, y=1340, size=20)


def s1(c, t, d):   # F "Live from Kariba Dam! And yes... it is a very big hole!"
    TV = wt(1, "very", 2.9) - 0.15
    gt = STARTS[1] + t
    if t < TV:
        if t < 1.3:   # split-screen live link
            bg(c, "arch", ARCH, t)
            k = eout(t / 0.35)
            c.set_source_rgba(*NEWSBLUE, 0.85); c.rectangle(0, 560, W, 600); c.fill()
            anchor_box(c, gt, lerp(-300, 290, k), 830, 1.15)
            reporter_box(c, gt, lerp(W + 300, 790, k), 830, 1.15)
            text(c, "LIVE LINK", W / 2, 620, 44, col=AMBER, alpha=k)
            text(c, "STUDIO", 290, 1100, 30, col=WHITE, alpha=k); text(c, "KARIBA DAM", 790, 1100, 30, col=WHITE, alpha=k)
        else:
            ph(c, ARCH, t - 1.3, TV - 1.3, 1.25, 1.4, (0.45, 0.6), (0.4, 0.62))
            viewfinder(c, gt)
            reporter_box(c, gt, 860, 980, 0.5)
        strap(c, t - 1.35, "LIVE: KARIBA DAM, ZAMBEZI RIVER", tab="LIVE", sub="JADE  •  FIELD REPORTER  •  ZAMBIA / ZIMBABWE")
        src = "Photo: Rhys Jones / CC BY 2.0"
    else:
        tt = t - TV
        ph(c, REHAB, tt, d - TV, 1.35, 1.5, (0.62, 0.68), (0.62, 0.72))
        viewfinder(c, gt)
        stamp(c, "VERY. BIG. HOLE.", W / 2, 520, tt - 0.25, size=96)
        src = "Photo: Mulengac / CC BY-SA 4.0"
    bug(c, gt)
    source_tag(c, src, t - 0.3, y=1340, size=20)


def s2(c, t, d):   # M "How does a dam dig?"
    gt = STARTS[2] + t
    section_bg(c, t); section(c, t, hole=0.0, mood="neutral")
    anchor_box(c, gt, 830, 760, 0.62, mood="neutral")
    pill(c, "HOW DOES A DAM DIG?", W / 2, 400, 64, t, fg=AMBER)
    bug(c, gt); ticker(c, gt)
    source_tag(c, "Background: JonGT / CC BY-SA 4.0 · diagram: illustration", t - 0.3, y=1340, size=20)


def s3(c, t, d):   # F "Decades of floodwater blasting out of six gates, all hitting the same spot."
    gt = STARTS[3] + t
    TS = wt(3, "six", 3.0) - 0.15
    if t < TS:
        to_ctx(c, finish(JET.at(t + 0.5).astype(np.float32), t, vign=0.3))
        pill(c, "DECADES OF FLOODWATER", W / 2, 420, 60, t + 0.1, fg=CREAM)
        source_tag(c, "Video: judy_88 / Pixabay (another dam, same idea)", t - 0.3, y=1340, size=20)
    else:
        tt = t - TS
        section_bg(c, t); section(c, t, hole=min(1, tt / max(0.5, d - TS)) * 0.7, jets=min(1, tt / 0.3), mood="neutral")
        pill(c, "6 GATES", 250, 400, 64, tt, bgc=NEWSRED, fg=WHITE)
        TP = wt(3, "same", 5.4) - 0.1
        if t > TP: stamp(c, "SAME SPOT", 760, 400, t - TP, col=AMBER, fg=NEWSBLUE, size=70, ang=0.05)
        source_tag(c, "Diagram: illustration (simplified)", tt - 0.3, y=1340, size=20)
    bug(c, gt); ticker(c, gt)


def s4(c, t, d):   # M "So it's been headbutting the riverbed."
    gt = STARTS[4] + t
    ph(c, GOAT, t, d, 1.15, 1.35, (0.6, 0.35), (0.62, 0.32))
    TH = wt(4, "headbutting", 0.6) - 0.1
    stamp(c, "HEADBUTTING", W / 2, 470, t - TH, size=100)
    pill(c, "(THE RIVERBED)", W / 2, 640, 50, t - TH - 0.4, fg=CREAM)
    anchor_box(c, gt, 860, 1060, 0.5, mood="neutral")
    bug(c, gt)
    source_tag(c, "Photo: Alexas_Fotos / Pixabay", t - 0.3, y=1340, size=20)


def s5(c, t, d):   # F "For years! And the hole crept along a hidden crack... toward the dam's own feet."
    gt = STARTS[5] + t
    TC = wt(5, "hidden", 2.9) - 0.1; TF = wt(5, "feet", 5.0) - 0.15
    crack = 0 if t < TC else min(1, (t - TC) / max(0.5, TF - TC + 0.2))
    section_bg(c, t); section(c, t, hole=lerp(0.7, 1.0, min(1, t / 2)), jets=0.5, crack=crack, mood="worried" if t > TF - 0.6 else "neutral")
    if t > TF:
        stamp(c, "THE DAM'S OWN FEET!", W / 2, 400, t - TF, size=70)
    else:
        pill(c, "THE HOLE CREEPS...", W / 2, 400, 60, t - 1.0, fg=AMBER)
    bug(c, gt); ticker(c, gt)
    source_tag(c, "Diagram: illustration (simplified) · Engineering News: erosion followed a rock fault", t - 0.3, y=1340, size=19)


def s6(c, t, d):   # M "[sighs] Classic self-sabotage."
    gt = STARTS[6] + t
    ph(c, WALL, t, d, 1.15, 1.25, (0.75, 0.4), (0.78, 0.42))
    strap(c, t - 0.1, "DAM DIGS HOLE UNDER OWN FEET", sub="EXPERTS: \"CLASSIC SELF-SABOTAGE\"")
    anchor_box(c, gt, 860, 760, 0.6, mood="neutral")
    bug(c, gt); ticker(c, gt)
    source_tag(c, "Photo: JonGT / CC BY-SA 4.0", t - 0.3, y=1340, size=20)


def s7(c, t, d):   # F "So engineers built a dam... for the dam!"
    gt = STARTS[7] + t
    TD = wt(7, "dam", 1.3) - 0.2; TF = wt(7, "for", 1.7) - 0.1
    if t < TF + 0.2:
        section_bg(c, t, "rehab"); section(c, t, hole=1.0, crack=1.0, coffer=max(0, (t - TD) / 0.4), drain=max(0, (t - TD - 0.3) / 0.8), mood="worried")
        pill(c, "ENGINEERS BUILT...", W / 2, 400, 60, t, fg=AMBER)
        source_tag(c, "Diagram: illustration (simplified)", t - 0.3, y=1340, size=20)
    else:
        tt = t - TF - 0.2
        ph(c, REHAB, tt, d, 1.2, 1.3, (0.5, 0.45), (0.5, 0.4))
        c.set_source_rgba(*AMBER, 1); c.set_line_width(8); c.arc(540, 820, 150 + 5 * math.sin(t * 6), 0, 2 * math.pi); c.stroke()
        stamp(c, "A DAM FOR THE DAM", W / 2, 470, tt, col=AMBER, fg=NEWSBLUE, size=80)
        source_tag(c, "Photo: Mulengac / CC BY-SA 4.0 · cofferdam finished 2022 (EU)", tt - 0.3, y=1340, size=20)
    bug(c, gt); ticker(c, gt)


def s8(c, t, d):   # M "[deadpan] A dam's dam. Lovely."
    gt = STARTS[8] + t
    section_bg(c, t, "rehab"); section(c, t, hole=1.0, crack=1.0, coffer=1.0, drain=1.0, nested=t / 0.9, mood="deadpan")
    pill(c, "A DAM'S DAM", W / 2, 400, 70, t - 0.1, fg=AMBER)
    TL = wt(8, "lovely", 0.92) - 0.05
    if t > TL: stamp(c, "LOVELY.", 300, 560, t - TL, col=NEWSBLUE, fg=WHITE, size=70, ang=-0.08)
    anchor_box(c, gt, 170, 1080, 0.42)
    bug(c, gt)
    source_tag(c, "Diagram: illustration (simplified)", t - 0.3, y=1340, size=20)


def s9(c, t, d):   # F "Then they blasted out three hundred thousand cubic metres of rock, to reshape the hole."
    gt = STARTS[9] + t
    TB = wt(9, "blasted", 0.6) - 0.1; TT = wt(9, "three", 1.3) - 0.1; TR = wt(9, "reshape", 4.4) - 0.2
    if t < TR:
        ph(c, BLAST, t, TR, 1.05, 1.25, (0.5, 0.55), (0.52, 0.5))
        if t > TB:   # flash on the blast
            f = max(0, 1 - (t - TB) / 0.25); c.set_source_rgba(1, 0.95, 0.8, 0.5 * f); c.paint()
        if t > TT:
            v = int(round(lerp(0, 300000, eout((t - TT) / 1.4)), -3))
            c.set_source_rgba(*NEWSBLUE, 0.9); rrect(c, 110, 380, 860, 220, 30); c.fill()
            text(c, f"{v:,} m³", W / 2, 510, 110, col=AMBER)
            text(c, "OF ROCK, DRILLED + BLASTED", W / 2, 570, 34, col=WHITE)
        source_tag(c, "Photo: Nyamdorj / Pixabay (a quarry blast, not Kariba) · figure: EU", t - 0.3, y=1340, size=19)
    else:
        tt = t - TR
        section_bg(c, t, "rehab"); section(c, t, hole=1.0, coffer=1.0, drain=1.0, reshape=min(1, tt / 0.8), blast=max(0, 1 - tt / 0.6), mood="worried")
        pill(c, "RESHAPE THE HOLE", W / 2, 400, 64, tt, fg=AMBER)
        source_tag(c, "Diagram: illustration (simplified)", tt - 0.3, y=1340, size=20)
    bug(c, gt); ticker(c, gt)


def s10(c, t, d):  # M "[sarcastic] They fixed a hole... by making it bigger?"
    gt = STARTS[10] + t
    TB = wt(10, "bigger", 1.9) - 0.15
    section_bg(c, t, "rehab"); section(c, t, hole=1.0, coffer=1.0, drain=1.0, reshape=1.0, mood="deadpan")
    pill(c, "FIX A HOLE...", W / 2, 400, 64, t, fg=CREAM)
    if t > TB: stamp(c, "...MAKE IT BIGGER?", W / 2, 540, t - TB, size=72, ang=0.05)
    anchor_box(c, gt, 170, 1080, 0.42, mood="neutral")
    bug(c, gt); ticker(c, gt)
    source_tag(c, "Diagram: illustration (simplified)", t - 0.3, y=1340, size=20)


def s11(c, t, d):  # F "Better shape! Now the water stops chewing toward the dam. And the old gates get replaced."
    gt = STARTS[11] + t
    TG = wt(11, "and", 3.9) - 0.1
    if t < TG:
        section_bg(c, t, "rehab"); section(c, t, hole=1.0, reshape=1.0, swirl=min(1, t / 0.4), jets=0.6, mood="happy" if t > 1.2 else "neutral")
        pill(c, "BETTER SHAPE!", W / 2, 400, 70, t, bgc=TEAL, fg=WHITE)
        if t > wt(11, "stops", 1.8) - 0.1: stamp(c, "NO MORE CHEWING", W / 2, 560, t - wt(11, "stops", 1.8) + 0.1, col=TEAL, size=60, ang=-0.04)
        source_tag(c, "Diagram: illustration (simplified) · ZRA: reshaping done Sept 2024", t - 0.3, y=1340, size=20)
    else:
        tt = t - TG
        ph(c, WALL, tt, d - TG, 1.25, 1.4, (0.82, 0.32), (0.84, 0.3))
        c.set_source_rgba(*AMBER, 1); c.set_line_width(8); rrect(c, 30, 590, 390, 210, 20); c.stroke()
        stamp(c, "6 NEW GATES", W / 2, 860, tt - 0.4, col=TEAL, size=80)
        source_tag(c, "Photo: JonGT / CC BY-SA 4.0 · EU: all six spillway gates replaced", tt - 0.3, y=1340, size=20)
    bug(c, gt); ticker(c, gt)


def s12(c, t, d):  # M "[deadpan] Wonder review: Kariba Dam. Four stars. Please stop digging."
    gt = STARTS[12] + t
    TP = wt(12, "please", 2.9) - 0.15
    if t < TP:
        ph(c, ARCH, t, d, 1.0, 1.1, (0.5, 0.5), (0.45, 0.5))
        c.set_source_rgba(*NEWSBLUE, 0.3); c.paint()
        c.set_source_rgba(*CREAM, 0.96); rrect(c, 100, 380, 880, 520, 40); c.fill()
        c.set_source_rgba(*NEWSRED, 1); rrect(c, 100, 380, 880, 110, 40); c.fill(); c.rectangle(100, 450, 880, 40); c.fill()
        text(c, "WONDER REVIEW", W / 2, 458, 60, col=WHITE)
        TK = wt(12, "kariba", 1.4) - 0.1; TF = wt(12, "four", 2.2) - 0.1
        if t > TK: text(c, "Kariba Dam (and its hole)", W / 2, 590, 46, col=INK, alpha=ease((t - TK) / 0.2))
        for j in range(5):
            tt = t - TF - j * 0.12
            if tt > 0: star(c, W / 2 + (j - 2) * 124, 730, 54 * back(min(1, tt / 0.25)), fill=1.0 if j < 4 else 0.12)
        source_tag(c, "Photo: Rhys Jones / CC BY 2.0", t - 0.3, y=1340, size=20)
    else:
        tt = t - TP
        bg(c, "dog", DOG, tt, dim=0.6)
        meme_card(c, DOG, tt, W / 2, 800, 960)
        stamp(c, "PLEASE STOP DIGGING", W / 2, 440, tt, size=74)
        source_tag(c, "Photo: TheMilMarZone / Pixabay", tt - 0.3, y=1340, size=20)
    anchor_box(c, gt, 860, 1060, 0.5)
    bug(c, gt)


_MC = {}


def meme_card(c, photo, t, x, y, w):
    """the whole landscape photo in a framed card (no 9:16 crop) — for meme beats where the full picture is the joke"""
    if t <= 0: return
    key = id(photo)
    if key not in _MC:
        im = photo.im.convert("RGB"); h = int(im.height * w / im.width)
        a = np.asarray(im.resize((int(w), h), Image.LANCZOS))
        buf = np.zeros((h, int(w), 4), np.uint8); buf[..., 0] = a[..., 2]; buf[..., 1] = a[..., 1]; buf[..., 2] = a[..., 0]; buf[..., 3] = 255
        buf = np.ascontiguousarray(buf); _MC[key] = (buf, cairo.ImageSurface.create_for_data(memoryview(buf), cairo.FORMAT_ARGB32, int(w), h), h)
    _, surf, h = _MC[key]
    k = back(min(1, t / 0.3)); z = 1 + 0.04 * min(1, t / 3)
    c.save(); c.translate(x, y); c.scale(k * z, k * z); c.rotate(-0.02)
    c.set_source_rgba(0, 0, 0, 0.45); rrect(c, -w / 2 + 12, -h / 2 + 16, w, h, 26); c.fill()
    c.save(); rrect(c, -w / 2, -h / 2, w, h, 26); c.clip(); c.set_source_surface(surf, -w / 2, -h / 2); c.paint(); c.restore()
    c.set_source_rgb(1, 1, 1); c.set_line_width(10); rrect(c, -w / 2, -h / 2, w, h, 26); c.stroke()
    c.restore()


def crab_card(c, t, x, y, s):
    if t <= 0: return
    k = back(min(1, t / 0.35))
    c.save(); c.translate(x, y); c.scale(s * k, s * k)
    a = CRABS.kb(0, 1.0, 1.0, (0.5, 0.75), (0.5, 0.75))
    img = finish(a, t, vign=0.2)
    sub = img[400:1500:2, 140:940:2]   # 400x550 crop, half res
    h_, w_ = sub.shape[:2]
    buf = np.zeros((h_, w_, 4), np.uint8); buf[..., 0] = sub[..., 2]; buf[..., 1] = sub[..., 1]; buf[..., 2] = sub[..., 0]; buf[..., 3] = 255
    surf = cairo.ImageSurface.create_for_data(memoryview(np.ascontiguousarray(buf)), cairo.FORMAT_ARGB32, w_, h_)
    c.set_source_rgba(0, 0, 0, 0.4); rrect(c, -w_ / 2 + 10, -h_ / 2 + 12, w_, h_, 24); c.fill()
    c.save(); rrect(c, -w_ / 2, -h_ / 2, w_, h_, 24); c.clip(); c.set_source_surface(surf, -w_ / 2, -h_ / 2); c.paint(); c.restore()
    c.set_source_rgb(*AMBER); c.set_line_width(8); rrect(c, -w_ / 2, -h_ / 2, w_, h_, 24); c.stroke()
    c.restore()


def s13(c, t, d):  # F "This is Jade, at Kariba. Follow How On Earth for more... next: the island that built a bridge for crabs!"
    gt = STARTS[13] + t
    TF = wt(13, "follow", 1.9) - 0.15; TN = wt(13, "next", 3.6) - 0.15; TC = wt(13, "crabs", 6.1) - 0.2
    ph(c, RIVER, t, d, 1.15, 1.25, (0.5, 0.35), (0.48, 0.32))
    if t < TF:
        viewfinder(c, gt, "KARIBA DAM — SIGNING OFF")
        reporter_box(c, gt, 790, 900, 0.75)
        strap(c, t, "JADE, FOR HOW ON EARTH NEWS", tab="LIVE")
    else:
        k = back(min(1, (t - TF) / 0.35))
        c.save(); c.translate(W / 2, 440); c.scale(k, k)
        c.set_source_rgba(*NEWSRED, 0.95); rrect(c, -420, -110, 840, 220, 30); c.fill()
        text(c, "FOLLOW", 0, -10, 96, col=WHITE); text(c, "HOW ON EARTH", 0, 70, 50, col=AMBER); c.restore()
        if t > TN:
            pill(c, "NEXT:", W / 2, 680, 56, t - TN, fg=AMBER)
            crab_card(c, t - TN, W / 2, 920, 0.8)
        if t > TC: stamp(c, "A BRIDGE FOR CRABS?!", W / 2, 1185, t - TC, col=AMBER, fg=NEWSBLUE, size=58, ang=0.04)
    bug(c, gt)
    src = "Photo: Suesen / CC BY-SA 3.0" + (" · crabs: Chris Bray / CC BY-SA 4.0" if t > TN else "")
    source_tag(c, src, t - 0.3, y=1340, size=20)


def s_end(c, t, d):
    ph(c, TOP, t, d, 1.0, 1.06, (0.5, 0.5), (0.5, 0.5))
    c.set_source_rgba(*NEWSBLUE, 0.45); c.paint()
    end_card_logo(c, t, W / 2, 560, 210, LOGO)
    k = back(min(1, (t + 0.4) / 0.35))
    c.save(); c.translate(W / 2, 990); c.scale(k, k)
    c.set_source_rgba(*CREAM, 0.97); rrect(c, -450, -120, 900, 250, 36); c.fill()
    c.set_source_rgba(*NEWSRED, 1); c.set_line_width(10); rrect(c, -435, -105, 870, 220, 28); c.stroke()
    text(c, "FOLLOW HOW ON EARTH", 0, -15, 62, col=NEWSRED)
    text(c, "NEXT: THE CRAB BRIDGE", 0, 62, 44, col=NEWSBLUE)
    c.restore()
    source_tag(c, "Photo: Suesen / CC BY-SA 3.0", t - 0.3, y=1340, size=20)


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s_end]
assert len(SCENES) == len(STARTS), (len(SCENES), len(STARTS))
SLAB = (2, 4, 6, 9, 12, 14)     # red/navy news-slab transition on these cuts; others hard-cut on the beat
WIPE = 0.32


def slab(c, t, dur, draw_prev, draw_new):
    k = ease(t / dur)
    (draw_prev if k < 0.5 else draw_new)()
    x = lerp(-W * 1.4, W * 1.4, k)
    c.save(); c.translate(x, 0); c.rotate(0.12)
    c.set_source_rgb(*NEWSRED); c.rectangle(-260, -400, 300, H + 800); c.fill()
    c.set_source_rgb(*NEWSBLUE); c.rectangle(40, -400, 220, H + 800); c.fill()
    c.set_source_rgb(*AMBER); c.rectangle(260, -400, 26, H + 800); c.fill()
    c.restore()


def frame(c, gt, surf):
    i = max((j for j in ORDER if STARTS[j] <= gt + 1e-9), key=lambda j: STARTS[j])
    t = gt - STARTS[i]; d = DURS[i]
    c.set_source_rgb(*NEWSBLUE); c.paint()
    k = ORDER.index(i)
    if i in SLAB and k > 0 and t < WIPE:
        p = ORDER[k - 1]
        slab(c, t, WIPE, lambda: SCENES[p](c, DURS[p] + t, DURS[p]), lambda: SCENES[i](c, t, d))
    else:
        SCENES[i](c, t, d)
    badge(c, gt)
    if i in MO:
        lt = t - (PRE if k == 0 else 0)
        if lt >= 0: captions(c, MO[i]["cap"], MO[i]["dur"], lt, speaker=MO[i].get("speaker"), words=MO[i].get("words"))


def events():
    s = STARTS[:]; s0_ = PRE
    ev = [("news_open", 0.0)]
    ev += [("whoosh", s[k] - 0.05) for k in SLAB]
    ev += [("pop", s0_ + wt(0, "dug", 2.1)), ("boom", s0_ + wt(0, "hole", 3.5) - 0.05)]
    ev += [("pop", s[1] + 0.1), ("thunk", s[1] + wt(1, "very", 2.9) + 0.1)]
    ev += [("ding", s[2] + 0.1)]
    ev += [("roar", s[3] + 0.0), ("pop", s[3] + wt(3, "six", 3.0)), ("thunk", s[3] + wt(3, "same", 5.4))]
    ev += [("clank", s[4] + wt(4, "headbutting", 0.6)), ("clank", s[4] + wt(4, "headbutting", 0.6) + 0.35)]
    ev += [("crack", s[5] + wt(5, "hidden", 2.9)), ("scratch", s[5] + wt(5, "feet", 5.0) - 0.1)]
    ev += [("trombone", s[6] + 0.9)]
    ev += [("clank", s[7] + wt(7, "dam", 1.3)), ("pop", s[7] + wt(7, "for", 1.7) + 0.2)]
    ev += [("pop", s[8] + 0.1 + 0.18 * k) for k in range(4)] + [("ding", s[8] + wt(8, "lovely", 0.92))]
    ev += [("boom", s[9] + wt(9, "blasted", 0.6))] + [("tick", s[9] + wt(9, "three", 1.3) + 0.12 * k) for k in range(10)]
    ev += [("boom", s[9] + wt(9, "reshape", 4.4) - 0.1)]
    ev += [("scratch", s[10] + wt(10, "bigger", 1.9) - 0.1)]
    ev += [("bubble", s[11] + 0.3), ("ding", s[11] + wt(11, "stops", 1.8)), ("clank", s[11] + wt(11, "and", 3.9) + 0.4)]
    ev += [("pop", s[12] + wt(12, "four", 2.2) + 0.12 * k) for k in range(4)] + [("trombone", s[12] + wt(12, "please", 2.9) - 0.05)]
    ev += [("pop", s[13] + wt(13, "follow", 1.9)), ("ding", s[13] + wt(13, "next", 3.6)), ("pop", s[13] + wt(13, "crabs", 6.1))]
    ev += [("news_close", s[14] - 0.4), ("outro", s[14] + 0.2)]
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
        json.dump({"total": TOTAL, "events": [e for e in events() if 0 <= e[1] < TOTAL], "voice_offset": PRE, "music_style": "news", "music_fade": 2.6}, open("events.json", "w"))
        a, b = (int(v) for v in sys.argv[2:4]) if len(sys.argv) > 3 else (0, int(math.ceil(TOTAL * FPS)))
        out = sys.argv[4] if len(sys.argv) > 4 else "video.mp4"
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for f in range(a, b):
            frame(c, f / FPS, surf); p.stdin.write(surf.get_data())
        p.stdin.close(); p.wait(); print("frames", a, b, "total", TOTAL)

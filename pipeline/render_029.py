"""Video 029 — WHAT IF #2: what if you plugged the Mediterranean? (teased in 028). Posts Fri 18 Dec 2026 10:00 Sydney.
One cut (~48 s; WHAT IF series may run 30-110 s, Bidhan 2026-12-12). Narrator CHARLIE (Australian, eleven_v4) + SARAH (reactions).
Facts: see script_029.json note. Debated numbers are worded "about / maybe / almost" and tagged as estimates on screen.
NEW LOOK v26 "real sea-floor map": seamap.py = NASA Blue Marble + measured sea-floor heights, with a sea level that really
moves (west and east basins separately), camera in lon/lat, YEAR counter; ISS photo of the strait with a bath plug dropped in.
NEW transition: TIDE (a band of real turquoise sea washes up the frame on every cut).
No faces: colour-coded captions + name tags. Music default, new key/tempo.
usage (work dir with meta.json, media/, ../layers.npz):  python render_029.py stills <prefix> t1 t2 ... | beats | full [a b out]"""
import cairo, json, math, os, sys, glob, subprocess
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine
from engine import *
from photo import Photo, to_ctx, blur, haze
from photo import finish as _finish
from clips import extract, Clip
from seamap import SeaMap
import flat

Image.MAX_IMAGE_PIXELS = None
INK = hexc("0B1A2B"); SUN = hexc("FFC94A"); SALT = hexc("FBF6EA"); TURQ = hexc("27C7C0"); CORAL = hexc("FF5A4D")
PINK = hexc("FF6FA8"); SEA = hexc("1470B8"); GREY = hexc("7B8794"); MINT = hexc("3DDC97"); SAND_ = hexc("C49862")
engine.CAP_ACCENT = SUN


def finish(a, t, **kw): return _finish(haze(a, t), t, **kw)


meta = json.load(open("meta.json")); NL = len(meta); assert NL == 9
PRE, END = 0.2, 2.5
STARTS, DURS = [], []; _t = PRE
for m in meta: STARTS.append(_t); DURS.append(m["dur"]); _t += m["dur"]
STARTS.append(_t); DURS.append(END); TOTAL = _t + END
STARTS[0] = 0.0; DURS[0] += PRE


def wt(i, key, default=1.0, nth=0):
    k = 0
    for w in meta[i]["words"]:
        x = w[0].lower().strip(".,!?'\":")
        if x == key.lower() or (len(key) > 2 and x.startswith(key.lower())):
            if k == nth: return w[1]
            k += 1
    print("!! wt default", i, key); return default


def M(p): return [f for f in sorted(glob.glob(f"media/*{p}*")) if os.path.isfile(f) and os.path.getsize(f) > 100][0]


GAP = Photo(M("iss071e414110"), maxz=1.8)       # NASA ISS071-E-414110: the strait, Mediterranean at the bottom
CRUST = Photo(M("4634087"), maxz=1.3)           # mailanmaik: salt flat
RHODES = Photo(M("3759260"), maxz=1.2)          # manfredrichter: Mandraki harbour
SALTV = Clip(extract(M("video_128689"), 1, 6, "clip_salt", crop=(820, 0, 810, 1440)))     # antonlukin: salt flat (drone)
FALLS = Clip(extract(M("video_28707"), 0.2, 5, "clip_falls", crop=(900, 0, 1215, 2160)))  # NorthBoundDrones: Horseshoe Falls
BEACH = Clip(extract(M("video_41352"), 2, 6, "clip_beach", crop=(900, 0, 810, 1440)))     # xat-ch: turquoise sea
MAP = SeaMap(".."); pill, stamp = flat.pill, flat.stamp

flat.use_speaker_colours(engine, {"M": ("CHARLIE", "has a plug", SUN), "F": ("SARAH", "has an ex", PINK)})
FIRST = {}
for _o, m in enumerate(meta): FIRST.setdefault(m["speaker"], _o)

DRYW, DRYE = -2745.0, -3350.0                   # end state: a few brine pools left ("mostly")


def ph(c, photo, t, d, z0=1.0, z1=1.12, f0=(0.5, 0.5), f1=(0.5, 0.5), vign=0.25):
    k = min(1, max(0, t) / max(d, 0.1)); to_ctx(c, finish(photo.kb(k, z0, z1, f0, f1), t, vign=vign))
    e = ease(k); z = lerp(z0, z1, e); cw, ch = W * photo.maxz / z, H * photo.maxz / z; iw, ih = photo.im.size
    cx = min(max(lerp(f0[0], f1[0], e) * iw, cw / 2), iw - cw / 2); cy = min(max(lerp(f0[1], f1[1], e) * ih, ch / 2), ih - ch / 2)
    return lambda x, y: ((x * iw - cx) / cw * W + W / 2, (y * ih - cy) / ch * H + H / 2)      # photo fraction -> screen


def smap(c, t, v0, v1, k, w=0.0, e=None, vign=0.2):
    q = ease(min(1, max(0, k))); v = tuple(lerp(a, b, q) for a, b in zip(v0, v1))
    to_ctx(c, _finish(MAP.frame(v, w, w if e is None else e, t), t, vign=vign))


_MB = {}
def smap_still(c, t, key, v, w, e):
    """static map view (cached): cards on top, gentle zoom"""
    if key not in _MB: _MB[key] = to_surface(_finish(MAP.frame(v, w, e, 0), 0, vign=0.2).astype(np.float32) / 255)
    z = 1.0 + 0.02 * t; c.save(); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2); c.set_source_surface(_MB[key], 0, 0); c.paint(); c.restore()


def series_bug(c, x=56, y=284):
    c.save(); c.translate(x, y); c.set_source_rgba(*INK, 0.9); rrect(c, 0, 0, 300, 60, 30); c.fill()
    c.set_source_rgb(*SUN); rrect(c, 6, 6, 180, 48, 24); c.fill()
    text(c, "WHAT IF", 96, 41, 34, col=INK); text(c, "#2", 240, 42, 34, col=WHITE); c.restore()


def card(c, x, y, w, h, t, ang=0.0, col=WHITE, r=34):
    if t <= 0: return False
    k = back(min(1, t / 0.3)); c.save(); c.translate(x, y); c.rotate(ang); c.scale(k, k)
    c.set_source_rgba(0, 0, 0, 0.35); rrect(c, -w / 2 + 10, -h / 2 + 14, w, h, r); c.fill()
    c.set_source_rgb(*col); rrect(c, -w / 2, -h / 2, w, h, r); c.fill(); return True


def hud(c, lab, val, frac, t, col=TURQ, vlab="WATER LEVEL"):
    """big counter on the left + a draining water-tank gauge on the right"""
    if not card(c, W / 2 - 20, 452, 860, 176, t, col=INK): return
    text(c, lab, -395, -34, 34, col=WHITE, align="left"); text(c, val, -395, 56, min(92, 92 * 450 / text_w(c, val, 92)), col=SUN, align="left")
    text(c, vlab, 395, -34, 34, col=WHITE, align="right")
    c.set_source_rgba(1, 1, 1, 0.2); rrect(c, 95, 0, 300, 56, 18); c.fill()
    f = max(0.0, min(1.0, frac))
    if f > 0.02:
        c.save(); rrect(c, 95, 0, 300, 56, 18); c.clip(); c.set_source_rgb(*col); c.rectangle(95, 0, 300 * f, 56); c.fill(); c.restore()
    c.restore()


def plug(c, x, y, s, t=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for j in range(40):
        c.set_source_rgb(*hexc("8F99A6")); c.set_line_width(13); c.arc(0, -92 - j * 30, 13, 0, 2 * math.pi); c.stroke()
        c.set_source_rgb(*hexc("EEF2F6")); c.set_line_width(6); c.arc(0, -92 - j * 30, 13, 0, 2 * math.pi); c.stroke()
    c.set_source_rgba(0, 0, 0, .3); c.save(); c.translate(12, 66); c.scale(1, .3); c.arc(0, 0, 130, 0, 2 * math.pi); c.restore(); c.fill()
    g = cairo.LinearGradient(-130, 0, 130, 0); g.add_color_stop_rgb(0, *hexc("2B313C")); g.add_color_stop_rgb(.35, *hexc("5B6575")); g.add_color_stop_rgb(1, *hexc("14181F"))
    c.set_source(g); c.move_to(-130, -40); c.line_to(130, -40); c.line_to(98, 62); c.curve_to(60, 84, -60, 84, -98, 62); c.close_path(); c.fill()
    c.set_source_rgb(*hexc("3E4654")); c.save(); c.translate(0, -40); c.scale(1, 0.28); c.arc(0, 0, 130, 0, 2 * math.pi); c.restore(); c.fill()
    c.set_source_rgb(*hexc("E6EBF0")); c.set_line_width(11); c.arc(0, -62, 24, 0, 2 * math.pi); c.stroke(); c.restore()


def arrow(c, pts, k, col, w):
    """flowing arrow along screen points, k 0..1"""
    if k <= 0.02: return
    P = [(lerp(pts[int(u)][0], pts[min(len(pts) - 1, int(u) + 1)][0], u % 1), lerp(pts[int(u)][1], pts[min(len(pts) - 1, int(u) + 1)][1], u % 1)) for u in np.linspace(0, (len(pts) - 1) * min(1, k), 24)]
    a = math.atan2(P[-1][1] - P[-3][1], P[-1][0] - P[-3][0])
    for cc, ww in ((INK, w + 12), (col, w)):
        c.set_source_rgb(*cc); c.set_line_width(ww); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
        c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.stroke()
        s = ww * 1.5; x, y = P[-1]
        c.move_to(x + s * 1.5 * math.cos(a), y + s * 1.5 * math.sin(a)); c.line_to(x + s * math.cos(a + 2.1), y + s * math.sin(a + 2.1)); c.line_to(x + s * math.cos(a - 2.1), y + s * math.sin(a - 2.1)); c.close_path(); c.fill()


def sun(c, x, y, r, t):
    c.save(); c.translate(x, y); c.rotate(t * 0.5)
    for cc, g in ((INK, 12), (SUN, 0)):
        c.set_source_rgb(*cc)
        for j in range(12):
            c.save(); c.rotate(j * math.pi / 6); c.move_to(r * 1.05, -r * .2 - g); c.line_to(r * 1.55 + g, 0); c.line_to(r * 1.05, r * .2 + g); c.close_path(); c.fill(); c.restore()
        c.arc(0, 0, r + g * .7, 0, 2 * math.pi); c.fill()
    c.restore()


def src(c, s): source_tag(c, s, 1, y=1268, size=20)


# ---------------- scenes ----------------
V_W = (4.2, 39.6, 2250); V_E = (21.5, 36.6, 2250)          # camera: (lon, lat, height in map px)


def title(c, t):
    ribbon(c, "WHAT IF YOU PLUGGED", W / 2, 420, 74, t, bg=INK, fg=WHITE)
    ribbon(c, "THE MEDITERRANEAN?", W / 2, 545, 98, t, bg=SUN, fg=INK)


def gap(c, t, d, ptime, z0=1.0, z1=1.12, tag=True):
    f = ph(c, GAP, t, d, z0, z1, (0.455, 0.47), (0.452, 0.46), vign=0.15); s = lerp(z0, z1, ease(min(1, t / d)))
    (xa, ya), (xb, yb) = f(0.385, 0.45), f(0.525, 0.475)
    if t < ptime + 0.05:
        c.set_source_rgb(*WHITE); c.set_line_width(9); c.move_to(xa, ya); c.line_to(xb, yb); c.stroke()
        for x, y in ((xa, ya), (xb, yb)): c.set_source_rgb(*CORAL); c.arc(x, y, 17, 0, 2 * math.pi); c.fill()
        if tag: pill(c, "ABOUT 14 KM", (xa + xb) / 2, (ya + yb) / 2 + 92, 50, t + 0.4, bgc=INK, fg=WHITE)
    for s_, x, y in (("MOROCCO", 0.345, 0.40), ("SPAIN", 0.568, 0.53)): text(c, s_, *f(x, y), 46, col=WHITE, stroke=10)
    x, y = (xa + xb) / 2, (ya + yb) / 2; q = min(1, max(0, t - ptime + 0.28) / 0.28); yy = lerp(690, y - 20, q * q)
    if t >= ptime:       # squash + ripple rings when it lands
        for j in range(3):
            r = (t - ptime) * 420 - j * 70
            if r > 0: c.set_source_rgba(1, 1, 1, max(0, 0.8 - r / 420)); c.set_line_width(9); c.save(); c.translate(x, y + 40); c.scale(1, .45); c.arc(0, 0, 130 + r, 0, 2 * math.pi); c.restore(); c.stroke()
    plug(c, x, yy, 1.38 * s, t)


def s0(c, t, d):   # M "If you plugged this gap... the whole Mediterranean would start to vanish."
    TP = PRE + wt(0, "plugged"); TW = PRE + wt(0, "whole") - 0.12; TV = PRE + wt(0, "start")
    if t < TW:
        gap(c, t, TW, TP + 0.32, 1.0, 1.16); title(c, 1 + t)
        src(c, "Photo: NASA, International Space Station · Strait of Gibraltar")
    else:
        tt = t - TW; lv = -1500 * ease(max(0, t - TV + 0.5) / (d - TV + 0.5))
        smap(c, t, (1.5, 38.8, 1500), (9.5, 39.2, 2300), tt / (d - TW), lv)
        title(c, 1 + t)
        if t > TV: stamp(c, "GOING... GOING...", W / 2, 1140, t - TV, col=CORAL, size=90, ang=-0.04)
        src(c, "Map: NASA Blue Marble + NOAA ETOPO1 sea floor (Tilezen) · simplified")
    series_bug(c)


RIV = [[(0.2, 41.6), (0.5, 41.1), (1.5, 40.4)], [(4.75, 45.1), (4.7, 43.9), (4.9, 42.7)]]         # Ebro, Rhone


def s1(c, t, d):   # M "The sun drinks more than her rivers bring. The Atlantic keeps topping her up."
    TD = wt(1, "drinks") - 0.15; TR = wt(1, "rivers") - 0.12; TA = wt(1, "atlantic") - 0.3; TT = wt(1, "topping") - 0.1
    k = ease(max(0, t - TA + 0.2) / 0.7)
    smap(c, t, (5.2, 40.2, 2000), (-0.6, 36.9, 1500), (t - TA + 0.3) / 0.9, 0)
    if t < TA:
        sun(c, 800, 900, 88, t); 
        if t > TD:
            for j in range(7):      # evaporation: rising wavy streaks over the sea
                q = ((t - TD) * 0.9 + j * 0.31) % 1; x = 330 + j * 92; y = lerp(1130, 830, q) + 30 * math.sin(j * 2)
                for cc, w in ((INK, 20), (SALT, 11)):
                    c.set_source_rgba(*cc, 0.95 * math.sin(math.pi * q)); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND)
                    c.move_to(x, y + 60); c.curve_to(x - 34, y + 30, x + 34, y, x, y - 34); c.stroke()
            pill(c, "SUN TAKES: LOADS", W / 2 - 10, 410, 58, t - TD, bgc=SUN, fg=INK)
        if t > TR:
            for r in RIV: arrow(c, [MAP.xy(*p) for p in r], (t - TR) / 0.4, TURQ, 15)
            pill(c, "RIVERS GIVE: NOT ENOUGH", W / 2 - 10, 512, 52, t - TR, bgc=TURQ, fg=INK)
    else:
        kk = 0.75 + 0.25 * math.sin((t - TA) * 7)
        arrow(c, [MAP.xy(-9.6, 35.9), MAP.xy(-7.0, 35.95), MAP.xy(-3.6, 36.0)], min(1, (t - TA) / 0.45) * (0.93 + 0.07 * kk), CORAL, 40)
        pill(c, "THE ATLANTIC", 270, MAP.xy(-7, 35.95)[1] - 105, 50, t - TA - 0.1, bgc=INK, fg=WHITE)
        if t > TT: stamp(c, "TOP-UP. AGAIN.", W / 2, 440, t - TT, col=CORAL, size=76, ang=-0.03)
    series_bug(c); src(c, "Map: NASA Blue Marble + NOAA ETOPO1 (Tilezen) · arrows not to scale")


def s2(c, t, d):   # F "[sarcastic] So she's high maintenance... and he's been paying."
    TH = wt(2, "high") - 0.12; TP = wt(2, "paying") - 0.12; TA = wt(2, "and") - 0.1
    to_ctx(c, finish(BEACH.at(t).astype(np.float32), t, vign=0.15))
    if card(c, W / 2 - 20, 765, 840, 730, t + 0.12, ang=-0.012):
        c.set_source_rgb(*SEA); rrect(c, -420, -365, 840, 112, 34); c.fill(); c.rectangle(-420, -305, 840, 52); c.fill()
        text(c, "SHARED ACCOUNT", 0, -290, 54, col=WHITE)
        rows = (("MED spent", "water", 0.1, CORAL), ("MED spent", "more water", TH, CORAL), ("ATLANTIC paid", "water", TA, MINT), ("ATLANTIC paid", "water (again)", TA + 0.35, MINT))
        for j, (a, b, st, col) in enumerate(rows):
            if t < st: continue
            y = -185 + j * 116; q = ease((t - st) / 0.18)
            c.set_source_rgba(*col, q); c.arc(-360, y, 30, 0, 2 * math.pi); c.fill(); text(c, "-" if j < 2 else "+", -360, y + 17, 50, col=WHITE)
            text(c, a, -305, y + 17, 46, col=INK, align="left", alpha=q); text(c, b, 390, y + 17, 44, col=GREY, align="right", alpha=q)
        c.set_source_rgb(*hexc("D5DCE3")); c.rectangle(-390, 262, 780, 4); c.fill()
        text(c, "paid by: him. always.", 0, 328, 46, col=CORAL) if t > TP else None
        c.restore()
    if t > TP: stamp(c, "HIGH MAINTENANCE", W / 2 + 10, 1185, t - TP, col=PINK, size=84, ang=-0.05)
    series_bug(c); src(c, "Video: xat-ch / Pixabay · bank app = a joke")


def s3(c, t, d):   # M "Cut him off, and she drops over a metre a year. In about a thousand years? [beat] [deadpan] Mostly salt."
    TD = wt(3, "drops") - 0.15; TY = wt(3, "in") - 0.1; TM = wt(3, "mostly") - 0.12; TT = wt(3, "thousand")
    if t < TM:
        k = ease((t - TD) / (TT + 0.45 - TD)) if t > TD else 0
        smap(c, t, (3.5, 39.4, 2150), V_E, (t - TD) / (TM - TD + 0.2), DRYW * k, DRYE * k)
        n = int(1000 * k); hud(c, "YEAR", f"≈ {n:,}", 1 - 0.93 * k, t + 0.1)
        if t < TD + 0.1: stamp(c, "CUT OFF", W / 2, 900, t - wt(3, "off") + 0.1, col=CORAL, size=130, ang=-0.07)
        elif t < TY: pill(c, "DOWN MORE THAN 1 METRE A YEAR", W / 2, 1180, 48, t - TD - 0.1, bgc=CORAL, fg=WHITE)
        src(c, "Estimate: ≈3,300 km³ net loss a year (Wikipedia) · map simplified")
    else:
        tt = t - TM; to_ctx(c, finish(SALTV.at(tt).astype(np.float32), t, vign=0.15))
        hud(c, "YEAR", "≈ 1,000", 0.07, 1)
        stamp(c, "MOSTLY SALT", W / 2, 830, tt, col=INK, fg=SALT, size=128, ang=-0.04)
        src(c, "Video: antonlukin / Pixabay (salt flat, Bolivia) · estimates vary")
    series_bug(c)


def s4(c, t, d):   # F "[laughs softly] Dry, salty and bitter? That's my dating profile."
    TS = wt(4, "salty") - 0.1; TB = wt(4, "bitter") - 0.1; TP = wt(4, "dating") - 0.15
    to_ctx(c, finish(SALTV.at(1 + t).astype(np.float32), t, vign=0.15))
    if card(c, W / 2 - 20, 780, 780, 820, t + 0.1, ang=0.015):
        c.save(); rrect(c, -360, -380, 720, 400, 26); c.clip(); a = _prof(); c.set_source_surface(a, -360, -380); c.paint(); c.restore()
        text(c, "SARAH", -335, -18, 66, col=WHITE, align="left", stroke=12)
        for j, (s_, st, col) in enumerate((("DRY", 0.05, SAND_), ("SALTY", TS, TURQ), ("BITTER", TB, CORAL))):
            if t < st: continue
            k = back(min(1, (t - st) / 0.22)); c.save(); c.translate(-238 + j * 238, 92); c.scale(k, k); c.set_source_rgb(*col); rrect(c, -110, -40, 220, 80, 40); c.fill(); text(c, s_, 0, 17, 46, col=WHITE); c.restore()
        if t > TP:
            text(c, "Looking for: someone who", 0, 205, 44, col=INK); text(c, "won't cut off my water", 0, 262, 44, col=INK)
            text(c, "5 million years away", 0, 345, 38, col=GREY)
        c.restore()
    if t > TP + 0.35: stamp(c, "IT'S A MATCH?", 690, 1190, t - TP - 0.35, col=PINK, size=78, ang=-0.06)
    series_bug(c); src(c, "Video: antonlukin · Photo: mailanmaik / Pixabay · profile = a joke")


_PR = []
def _prof():
    if not _PR:
        im = CRUST.im; w, h = im.size; cw = min(w, h * 1.8); box = (w / 2 - cw / 2, h * .5 - cw / 3.6, w / 2 + cw / 2, h * .5 + cw / 3.6)
        _PR.append(to_surface(np.asarray(im.resize((720, 400), Image.LANCZOS, box=box), np.float32) / 255))
    return _PR[0]


def s5(c, t, d):   # M "[dramatic] And it's happened before. Nearly six million years ago, the gap closed... and she almost dried up."
    TH = wt(5, "happened") - 0.15; TN = wt(5, "nearly") - 0.15; TG = wt(5, "gap") - 0.2; TA = wt(5, "almost") - 0.2; TU = wt(5, "dried") - 0.1
    if t < TG:
        k = ease((t - TN) / (TG - TN)) if t > TN else 0
        smap(c, t, V_E, (14, 38, 2500), t / TG, 0)
        if t < TN: stamp(c, "IT'S HAPPENED BEFORE", W / 2 - 10, 800, t - TH, col=CORAL, size=88, ang=-0.05)
        else:
            if card(c, W / 2 - 20, 452, 860, 176, t - TN, col=INK):
                text(c, "YEARS AGO", 0, -34, 36, col=WHITE); text(c, f"{int(5960000 * k):,}", 0, 60, 100, col=SUN); c.restore()
        src(c, "Messinian salinity crisis, ≈5.97-5.33 million years ago (CNRS)")
    elif t < TA:
        tt = t - TG; smap(c, t, (-4.6, 37.2, 1300), (-4.9, 36.3, 620), tt / (TA - TG), -300 * ease(tt / (TA - TG)))
        x, y = MAP.xy(-5.6, 35.97); q = min(1, tt / 0.25)
        plug(c, x, lerp(200, y, q * q), 0.95)
        pill(c, "GAP: CLOSED", W / 2, 430, 74, tt - 0.2, bgc=CORAL, fg=WHITE)
        src(c, "Today's map · the real plug was rising rock, not a bath plug")
    else:
        tt = t - TA; k = ease(tt / (d - TA - 0.15)); smap(c, t, (6, 39, 2400), (19, 37, 2500), tt / (d - TA), lerp(-600, DRYW, k), lerp(-600, DRYE, k))
        if t > TU: stamp(c, "SALT UP TO 3 KM THICK", W / 2 - 10, 440, t - TU, col=INK, fg=SALT, size=76, ang=-0.03)
        src(c, "CNRS, 2024 · today's map, simplified (how far it dried is debated)")
    series_bug(c)


def s6(c, t, d):   # M "[excited] Then the Atlantic burst back in! Maybe ten metres higher every day... over a waterfall about a mile high."
    TB = wt(6, "burst") - 0.15; TM = wt(6, "maybe") - 0.15; TO = wt(6, "over") - 0.15; TH = wt(6, "mile") - 0.15; T10 = wt(6, "ten") - 0.1
    if t < TO:
        kw = ease((t - TB) / (TM + 0.5 - TB)) if t > TB else 0; ke = ease((t - TM) / (TO - TM)) if t > TM else 0
        smap(c, t, (-3.2, 37.2, 1300), (16, 37.8, 2400), (t - TB - 0.35) / (TO - TB - 0.3), lerp(DRYW, 0, kw), lerp(DRYE, -900, ke))
        if t < TM:
            x, y = MAP.xy(-5.6, 35.97)
            if t < TB + 0.5: plug(c, x - 900 * ease(max(0, t - TB) / 0.4), y - 700 * ease(max(0, t - TB) / 0.4), 0.95)
            if t > TB:
                (xa, ya), (xb, yb), (xc, yc) = MAP.xy(-9, 35.9), MAP.xy(-4.5, 36.05), MAP.xy(0.5, 37.2); arrow(c, [(xa, ya), (xb, yb), (xc, yc)], (t - TB) / 0.5, SEA, 46)
                stamp(c, "HE'S BACK", W / 2, 470, t - TB, col=SEA, size=150, ang=-0.06)
        else: hud(c, "MAYBE", "+10 M A DAY", 0.15 + 0.75 * ke, t - T10 + 0.15)
        src(c, "10 m+ a day: Scientific American · refill 2-16 years: Univ. of Southampton")
    else:
        tt = t - TO; to_ctx(c, finish(FALLS.at(tt).astype(np.float32), t, vign=0.15))
        k = eout(tt / (TH - TO + 0.15))
        c.set_source_rgba(*INK, 0.82); rrect(c, 90, 350, 860, 860, 36); c.fill()
        c.set_source_rgb(*TURQ); c.rectangle(180, 1130 - 600 * k, 250, 600 * k); c.fill()
        c.set_source_rgba(1, 1, 1, .55)
        for j in range(9):
            yy = (tt * 620 + j * 71) % 600
            if yy < 600 * k - 40: c.rectangle(195 + j * 26, 1130 - 600 * k + yy, 8, 40); c.fill()
        c.set_source_rgb(*CORAL); c.rectangle(620, 1130 - 23, 230, 23); c.fill()
        text(c, "THIS ONE", 305, 1185, 46, col=WHITE); text(c, "NIAGARA", 735, 1185, 46, col=WHITE); text(c, "57 M", 735, 1085, 60, col=CORAL)
        text(c, f"≈{int(1500 * k):,} M", 305, 1100 - 600 * k, 72, col=SUN)
        if t > TH + 0.3: stamp(c, "ABOUT A MILE", 690, 560, t - TH - 0.3, col=SEA, size=60, ang=-0.05)
        src(c, "Off Sicily, ≈1,500 m: Scientific American · Video: NorthBoundDrones")
    series_bug(c)


def s7(c, t, d):   # F "[surprised] Hundreds of thousands of years of silence... and he makes THAT entrance?!"
    TS = wt(7, "silence") - 0.15; TH = wt(7, "he") - 0.1; TE = wt(7, "entrance") - 0.15
    to_ctx(c, finish(FALLS.at(2.2 + t * 0.6).astype(np.float32), t, vign=0.15))
    if card(c, W / 2 - 20, 770, 840, 760, t + 0.1, ang=-0.012):
        c.set_source_rgb(*hexc("DDE8EF")); rrect(c, -420, -380, 840, 110, 34); c.fill(); text(c, "THE ATLANTIC", 0, -308, 48, col=INK)
        def bub(y, s_, me, st, w, big=False):
            if t < st: return
            k = back(min(1, (t - st) / 0.2)); h = 150 if big else 100; x = 390 - w if me else -390
            c.save(); c.translate(x + w / 2, y + h / 2); c.scale(k, k); c.set_source_rgb(*(SEA if me else hexc("E6E9EE"))); rrect(c, -w / 2, -h / 2, w, h, 40); c.fill()
            text(c, s_, 0, (26 if big else 17), 74 if big else 48, col=WHITE if me else INK); c.restore()
        bub(-250, "hello??", True, 0.0, 260); bub(-120, "are we ok", True, 0.35, 320)
        if t > wt(7, "thousands") - 0.1: text(c, "seen · 300,000 years ago", 385, 28, 36, col=GREY, align="right")
        bub(70, "hey stranger", False, TS + 0.35, 400); bub(200, "*SENDS AN OCEAN*", False, TE - 0.3, 780, True)
        c.restore()
    if t > TE: stamp(c, "THAT ENTRANCE", W / 2 + 20, 1180, t - TE, col=PINK, size=92, ang=-0.05)
    series_bug(c); src(c, "Video: NorthBoundDrones / Pixabay · chat = a joke")


def follow_card(c, y, t, sub):
    if card(c, W / 2, y, 920, 250, t, col=INK):
        c.set_source_rgb(*SUN); rrect(c, -460, 105, 920, 20, 10); c.fill()
        text(c, "FOLLOW HOW ON EARTH", 0, -20, 66, col=WHITE); text(c, sub, 0, 64, 42, col=SUN); c.restore()


def s8(c, t, d):   # M "[deadpan] How on Earth? [beat] Follow How On Earth for more. Next: the giant statue... its enemies paid for."
    TF = wt(8, "follow") - 0.12; TN = wt(8, "next") - 0.12; TG = wt(8, "giant") - 0.12; TE = wt(8, "enemies") - 0.12
    if t < TF:
        smap(c, t, (12, 38.2, 2500), (12, 38.2, 2250), t / TF, 0)
        for s_, yy, key, col in (("HOW", 560, "how", WHITE), ("ON", 720, "on", WHITE), ("EARTH?", 910, "earth", SUN)):
            if t > wt(8, key) - 0.06: text(c, s_, W / 2, yy, 170 if s_ != "ON" else 130, col=col, stroke=24)
        src(c, "Map: NASA Blue Marble + NOAA ETOPO1 (Tilezen)")
    elif t < TN:
        smap(c, t, (12, 38.2, 2250), (12, 38.2, 2000), (t - TF) / (TN - TF), 0)
        follow_card(c, 760, t - TF, "A NEW WONDER EVERY DAY"); src(c, "Map: NASA Blue Marble + NOAA ETOPO1 (Tilezen)")
    else:
        tt = t - TN; ph(c, RHODES, tt, d - TN, 1.0, 1.1, (0.2, 0.5), (0.24, 0.5), vign=0.15)
        ribbon(c, "ANCIENT 7 WONDERS 2/7", W / 2, 430, 66, tt, bg=SUN, fg=INK)
        if t > TG: pill(c, "THE GIANT STATUE...", W / 2, 560, 72, t - TG, bgc=INK, fg=WHITE)
        if t > TE: stamp(c, "PAID FOR BY ITS ENEMIES", W / 2 - 10, 1150, t - TE, col=CORAL, size=74, ang=-0.04)
        src(c, "Photo: manfredrichter / Pixabay · Rhodes harbour, Greece")
    if t < TN: series_bug(c)


def s_end(c, t, d):   # same framing as frame 0 -> loops
    gap(c, 0, 1, 9, 1.0 + 0.02 * t, 1.1, tag=False); title(c, 2)
    follow_card(c, 1120, t + 0.1, "NEXT: THE STATUE ITS ENEMIES PAID FOR"); series_bug(c)
    src(c, "Photo: NASA, International Space Station")


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s_end]
SD = 0.36; _SEA = []


def tide(c, t):
    """look v26 transition: a band of real turquoise sea with a foam edge washes up the frame across the cut"""
    if not _SEA: _SEA.append(to_surface(BEACH.at(0.5)[1000:1800].repeat(2, 0)[:1500].astype(np.float32) / 255))
    q = t / SD; y0 = lerp(H + 200, -1100, q); bh = 760 * math.sin(math.pi * min(1, q)) + 80
    def edge(y, ph_): return [(x, y + 46 * math.sin(x / 120 + ph_ + t * 9) + 18 * math.sin(x / 43 + ph_)) for x in range(-20, W + 41, 20)]
    top, bot = edge(y0, 0), edge(y0 + bh, 2)
    c.save(); c.move_to(*top[0]); [c.line_to(*p) for p in top[1:]]; [c.line_to(*p) for p in bot[::-1]]; c.close_path()
    c.set_source_surface(_SEA[0], 0, y0 - 80); c.get_source().set_extend(cairo.EXTEND_REFLECT); c.fill()
    for e, w in ((top, 34), (bot, 18)): c.set_source_rgba(1, 1, 1, 0.9); c.set_line_width(w); c.move_to(*e[0]); [c.line_to(*p) for p in e[1:]]; c.stroke()
    c.restore()


def frame(c, gt, surf):
    i = max((j for j in range(len(STARTS)) if STARTS[j] <= gt + 1e-9), key=lambda j: STARTS[j]); t = gt - STARTS[i]; d = DURS[i]
    c.set_source_rgb(*INK); c.paint(); SCENES[i](c, t, d)
    if i > 0 and t < SD: tide(c, t)
    badge(c, gt)
    if i < NL:
        lt = t - (PRE if i == 0 else 0)
        if lt >= 0:
            spk = meta[i]["speaker"]
            if FIRST.get(spk) == i: flat.name_tag(c, spk, lt + 0.2)
            captions(c, meta[i]["cap"], meta[i]["dur"], lt, speaker=spk, words=meta[i].get("words"))


def events():
    s = STARTS; p = PRE; ev = [("swipe", s[k]) for k in range(1, 10)]
    ev += [("thunk", p + wt(0, "plugged") + .32), ("bubble", p + wt(0, "plugged") + .45), ("whoosh", p + wt(0, "whole") - .1), ("boom", p + wt(0, "start"))]
    ev += [("pop", s[1] + wt(1, "drinks") - .1), ("pour", s[1] + wt(1, "rivers")), ("whoosh", s[1] + wt(1, "atlantic") - .3), ("thunk", s[1] + wt(1, "topping"))]
    ev += [("pop", s[2] + .1), ("pop", s[2] + wt(2, "high")), ("ding", s[2] + wt(2, "and") - .1), ("ding", s[2] + wt(2, "and") + .25)]
    ev += [("thunk", s[3] + wt(3, "off"))] + [("tick", s[3] + wt(3, "drops") + .16 * j) for j in range(12)] + [("bubble", s[3] + wt(3, "drops") + .3), ("boom", s[3] + wt(3, "mostly"))]
    ev += [("pop", s[4] + wt(4, "salty") - .1), ("pop", s[4] + wt(4, "bitter") - .1), ("match", s[4] + wt(4, "profile") + .55)]
    ev += [("boom", s[5] + wt(5, "happened"))] + [("tick", s[5] + wt(5, "nearly") + .17 * j) for j in range(13)] + [("thunk", s[5] + wt(5, "gap") + .05), ("thunk", s[5] + wt(5, "dried") - .1)]
    ev += [("splash", s[6] + wt(6, "burst")), ("roar", s[6] + wt(6, "burst") + .2), ("boom", s[6] + wt(6, "burst")), ("roar", s[6] + wt(6, "over") - .2), ("thunk", s[6] + wt(6, "mile") + .2)]
    ev += [("pop", s[7] + .05), ("pop", s[7] + .35), ("pop", s[7] + wt(7, "silence") + .2), ("splash", s[7] + wt(7, "entrance") - .4)]
    ev += [("pop", s[8] + wt(8, "follow") - .1), ("whoosh", s[8] + wt(8, "next") - .1), ("thunk", s[8] + wt(8, "enemies") - .1), ("outro", s[9] + .15)]
    return ev


if __name__ == "__main__":
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    if sys.argv[1] == "stills":
        for x in sys.argv[3:]: frame(c, float(x), surf); surf.write_to_png(f"{sys.argv[2]}_{x}.png")
    elif sys.argv[1] == "beats":
        for i in range(NL): print(i, round(STARTS[i], 2), round(DURS[i], 2), meta[i]["cap"])
        print("TOTAL", round(TOTAL, 2))
    else:
        json.dump({"total": TOTAL, "events": sorted([e for e in events() if 0 <= e[1] < TOTAL], key=lambda e: e[1]), "voice_offset": PRE, "music_style": "default", "music_fade": 2.4}, open("events.json", "w"))
        a, b = (int(v) for v in sys.argv[2:4]) if len(sys.argv) > 3 else (0, int(math.ceil(TOTAL * FPS)))
        out = sys.argv[4] if len(sys.argv) > 4 else "video.mp4"
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for f in range(a, b): frame(c, f / FPS, surf); p.stdin.write(surf.get_data())
        p.stdin.close(); p.wait(); print("frames", a, b, "total", TOTAL)

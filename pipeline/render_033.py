"""Video 033 — WHAT IF #4: what if you pulled the plug on the Pacific? (teased in 032). Posts Tue 22 Dec 2026 10:00 Sydney.
One cut (~50 s; WHAT IF series may run 30-110 s). Narrator ERIC (American, eleven_v4) + SARAH (American, reactions).
RELATABLE running gag: the share-house drain (nobody wants to see what's down there -> nobody admits it's theirs).
Facts: see script_033.json note (NOAA, USGS, Chiba et al. 2018 / JAMSTEC).
NEW LOOK v30 "plughole": pacmap.py = seamap generalised across the date line: NASA Blue Marble + measured sea floor with
ONE drainable basin (the Pacific, from a lon/lat outline) at Z5, plus Z8 close-ups of Hawaii and the Mariana Trench.
A bath plug + chain pulled out of the middle of the Pacific; WATER LEVEL counter; Everest cut out of a real photo and
dropped into a measured trench cross-section; share-house group chat (callback); rental listing card.
NEW transition: WHIRLPOOL (a turquoise spiral swirls in and drains away across each cut). NEW sfx: gurgle, unplug.
Mauna Kea is sacred in Hawaiian tradition: shown only as measured map data, never personified; the dating joke is about
the reactor's own app matches. No faces: colour-coded captions + name tags.
usage (work dir with meta.json, media/, ../pac ../mar ../haw):  python render_033.py stills <prefix> t1 t2 ... | beats | full [a b out]"""
import cairo, json, math, os, sys, glob, subprocess
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine
from engine import *
from photo import Photo, to_ctx, blur, haze
from photo import finish as _finish
from clips import extract, Clip
from pacmap import PacMap
import flat

Image.MAX_IMAGE_PIXELS = None
INK = hexc("0A1830"); SUN = hexc("FFC94A"); TURQ = hexc("2BD1C9"); CORAL = hexc("FF5A4D"); PINK = hexc("FF6FA8")
SEA = hexc("1470B8"); GREY = hexc("7B8794"); MINT = hexc("3DDC97"); LAVA = hexc("E0643A"); SNOW = hexc("F4F7FB")
engine.CAP_ACCENT = SUN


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


def M(p): return [f for f in sorted(glob.glob(f"media/*{p}*")) if os.path.isfile(f) and os.path.getsize(f) > 100][0]


GRIME = Photo(M("grimydrain"), maxz=1.3)        # 19168820 / Pixabay
EVER = Photo(M("everest"), maxz=1.3)            # 10500861 / Pixabay
BAG = Photo(M("bag"), maxz=1.3)                 # joelsaucedosaucedo / Pixabay
CRAB = Photo(M("Crab_migration"), maxz=1.15)    # ChrisBrayPhotography, CC BY-SA 4.0
SINK = Clip(extract(M("sinkdrain"), 4, 6, "clip_sink", crop=(656, 0, 608, 1080)))   # 2427999 / Pixabay
PAC, MAR, HAW = PacMap("../pac"), PacMap("../mar"), PacMap("../haw")
pill, stamp = flat.pill, flat.stamp

flat.use_speaker_colours(engine, {"M": ("ERIC", "pulled the plug", SUN), "F": ("SARAH", "lives in a share house", PINK)})
FIRST = {}
for _o, m in enumerate(meta): FIRST.setdefault(m["speaker"], _o)

V_ALL = (205, 8, 3300); V_N = (195, 22, 2500)       # camera (lon 0..360, lat, height in map px)
PLUG_LL = (205, 8)


def mp(c, mapo, t, v0, v1, k, lv, vign=0.2):
    q = ease(min(1, max(0, k))); v = tuple(lerp(a, b, q) for a, b in zip(v0, v1))
    to_ctx(c, _finish(mapo.frame(v, lv, t), t, vign=vign))


def ph(c, photo, t, d, z0=1.0, z1=1.12, f0=(0.5, 0.5), f1=(0.5, 0.5), vign=0.25):
    k = min(1, max(0, t) / max(d, 0.1)); to_ctx(c, finish(photo.kb(k, z0, z1, f0, f1), t, vign=vign))


def series_bug(c, x=56, y=284):
    c.save(); c.translate(x, y); c.set_source_rgba(*INK, 0.9); rrect(c, 0, 0, 300, 60, 30); c.fill()
    c.set_source_rgb(*SUN); rrect(c, 6, 6, 180, 48, 24); c.fill()
    text(c, "WHAT IF", 96, 41, 34, col=INK); text(c, "#4", 240, 42, 34, col=WHITE); c.restore()


def card(c, x, y, w, h, t, ang=0.0, col=WHITE, r=34):
    if t <= 0: return False
    k = back(min(1, t / 0.3)); c.save(); c.translate(x, y); c.rotate(ang); c.scale(k, k)
    c.set_source_rgba(0, 0, 0, 0.35); rrect(c, -w / 2 + 10, -h / 2 + 14, w, h, r); c.fill()
    c.set_source_rgb(*col); rrect(c, -w / 2, -h / 2, w, h, r); c.fill(); return True


def hud(c, val, frac, t, lab="WATER LEVEL", sub="PACIFIC LEFT"):
    if not card(c, W / 2 - 20, 452, 860, 176, t, col=INK): return
    text(c, lab, -395, -34, 34, col=WHITE, align="left"); text(c, val, -395, 56, min(88, 88 * 450 / text_w(c, val, 88)), col=SUN, align="left")
    text(c, sub, 395, -34, 34, col=WHITE, align="right")
    c.set_source_rgba(1, 1, 1, 0.2); rrect(c, 95, 0, 300, 56, 18); c.fill()
    f = max(0.0, min(1.0, frac))
    if f > 0.02:
        c.save(); rrect(c, 95, 0, 300, 56, 18); c.clip(); c.set_source_rgb(*TURQ); c.rectangle(95, 0, 300 * f, 56); c.fill(); c.restore()
    c.restore()


def plug(c, x, y, s, chain_to=None):
    """rubber bath plug; the chain runs up to chain_to (screen point) or off the top"""
    c.save()
    tx, ty = chain_to if chain_to else (x + 40, -60)
    n = max(4, int(math.hypot(tx - x, ty - (y - 80 * s)) / (28 * s)))
    for j in range(n):
        q = j / n; cx_, cy_ = lerp(x, tx, q), lerp(y - 80 * s, ty, q) + 30 * s * math.sin(math.pi * q)
        c.set_source_rgb(*hexc("8F99A6")); c.set_line_width(12 * s); c.arc(cx_, cy_, 12 * s, 0, 2 * math.pi); c.stroke()
        c.set_source_rgb(*hexc("EEF2F6")); c.set_line_width(5 * s); c.arc(cx_, cy_, 12 * s, 0, 2 * math.pi); c.stroke()
    c.translate(x, y); c.scale(s, s)
    c.set_source_rgba(0, 0, 0, .3); c.save(); c.translate(12, 66); c.scale(1, .3); c.arc(0, 0, 130, 0, 2 * math.pi); c.restore(); c.fill()
    g = cairo.LinearGradient(-130, 0, 130, 0); g.add_color_stop_rgb(0, *hexc("2B313C")); g.add_color_stop_rgb(.35, *hexc("5B6575")); g.add_color_stop_rgb(1, *hexc("14181F"))
    c.set_source(g); c.move_to(-130, -40); c.line_to(130, -40); c.line_to(98, 62); c.curve_to(60, 84, -60, 84, -98, 62); c.close_path(); c.fill()
    c.set_source_rgb(*hexc("3E4654")); c.save(); c.translate(0, -40); c.scale(1, 0.28); c.arc(0, 0, 130, 0, 2 * math.pi); c.restore(); c.fill()
    c.set_source_rgb(*hexc("E6EBF0")); c.set_line_width(11); c.arc(0, -62, 24, 0, 2 * math.pi); c.stroke(); c.restore()


def swirl(c, x, y, r, t, a=1.0):
    """whirlpool over a plughole: spiral foam arms + dark core"""
    if r < 4 or a <= 0: return
    c.save(); c.translate(x, y); c.scale(1, 0.55)
    g = cairo.RadialGradient(0, 0, 0, 0, 0, r); g.add_color_stop_rgba(0, *hexc("06203F"), a); g.add_color_stop_rgba(0.35, *hexc("0E4F86"), 0.85 * a); g.add_color_stop_rgba(1, *TURQ, 0)
    c.set_source(g); c.arc(0, 0, r, 0, 2 * math.pi); c.fill()
    for j in range(5):
        c.set_source_rgba(1, 1, 1, 0.7 * a); c.set_line_width(max(2, r * 0.035)); c.set_line_cap(cairo.LINE_CAP_ROUND)
        for s in range(34):
            q = s / 34; ang = j * 2 * math.pi / 5 + t * 5 + q * 4.2; rr = r * (0.12 + 0.85 * q)
            p = (rr * math.cos(ang), rr * math.sin(ang))
            c.move_to(*p) if s == 0 else c.line_to(*p)
        c.stroke()
    c.restore()


def src(c, s): source_tag(c, s, 1, y=1268, size=20)
def title(c, t):
    ribbon(c, "WHAT IF YOU PULLED", W / 2, 420, 76, t, bg=INK, fg=WHITE)
    ribbon(c, "THE PACIFIC'S PLUG?", W / 2, 545, 96, t, bg=SUN, fg=INK)


# ---------------- scenes ----------------
def s0(c, t, d):   # M "Pull the plug on the Pacific... and you'd uncover more ground than every continent combined."
    TP = PRE + wt(0, "plug") + 0.15; TU = PRE + wt(0, "uncover") - 0.1; TE = PRE + wt(0, "every") - 0.12
    k = ease(max(0, t - TP) / (d - TP)); lv = -4300 * k ** 1.4
    mp(c, PAC, t, V_ALL, (200, 12, 3500), t / d, lv)
    x, y = PAC.xy(*PLUG_LL); q = ease(max(0, t - TP + 0.05) / 0.35)
    swirl(c, x, y + 60, (300 + 120 * math.sin(t * 2)) * min(1, max(0, t - TP) / 0.3), t)
    plug(c, x, lerp(y, -260, q), 1.25, chain_to=(lerp(x + 60, x + 160, q), lerp(-60, -400, q)))
    if t < TU: title(c, 1 + t)
    else:
        hud(c, f"-{int(-lv):,} M", 1 - 0.5 * k, t - TU)
        if t > TE: stamp(c, "MORE THAN ALL LAND COMBINED", W / 2 - 10, 1150, t - TE, col=CORAL, size=62, ang=-0.04)
    series_bug(c); src(c, "Map: NASA Blue Marble + NOAA ETOPO1 sea floor (Tilezen) · NOAA: Pacific > all land")


def chat(c, t, rows, head="HOUSE CHAT (5)", y=770):
    if not card(c, W / 2 - 20, y, 840, 760, t + 0.1, ang=-0.012): return
    c.set_source_rgb(*hexc("DDE8EF")); rrect(c, -420, -380, 840, 110, 34); c.fill(); c.rectangle(-420, -320, 840, 50); c.fill()
    text(c, head, 0, -308, 48, col=INK)
    yy = -230
    for s_, who, st, me in rows:
        if t < st: continue
        k = back(min(1, (t - st) / 0.2)); w = min(760, text_w(c, s_, 46) + 70); x = 390 - w if me else -390
        c.save(); c.translate(x + w / 2, yy + 50); c.scale(k, k); c.set_source_rgb(*(SEA if me else hexc("E6E9EE"))); rrect(c, -w / 2, -45, w, 90, 40); c.fill()
        text(c, s_, 0, 16, 46, col=WHITE if me else INK); c.restore()
        if who: text(c, who, x + (w if me else 0), yy - 4, 28, col=GREY, align="right" if me else "left")
        yy += 132
    c.restore()


def s1(c, t, d):   # F "Like cleaning a share-house drain. Nobody wants to see what's down there."
    TS = wt(1, "share") - 0.12; TN = wt(1, "nobody") - 0.1; TD = wt(1, "down") - 0.1
    if t < TN:
        to_ctx(c, finish(SINK.at(t).astype(np.float32), t, vign=0.15))
        if t > TS: pill(c, "THE SHARE-HOUSE DRAIN", W / 2, 470, 64, t - TS, bgc=PINK, fg=WHITE)
        src(c, "Video: 2427999 / Pixabay")
    else:
        ph(c, GRIME, t - TN, d - TN, 1.05, 1.3, (0.4, 0.45), (0.33, 0.43), vign=0.3)
        chat(c, t - TN, [("who's cleaning the drain", "Sam", 0.0, False), ("not it", "Jess", 0.35, False), ("not it", "Mo", 0.6, False)], y=720)
        if t > TD: stamp(c, "NOBODY WANTS TO LOOK", W / 2, 1185, t - TD, col=PINK, size=70, ang=-0.05)
        src(c, "Photo: 19168820 / Pixabay · chat = a joke")
    series_bug(c)


def bars(c, t, k):
    """Mauna Kea from the sea floor vs Everest from sea level (USGS numbers), drawn to scale"""
    if not card(c, W / 2, 790, 820, 820, t, col=INK): return
    base, sc = 330, 600 / 10211
    c.set_source_rgba(*TURQ, 0.35); c.rectangle(-330, base - 6000 * sc, 300, 6000 * sc); c.fill()
    for x0, h, lab, num, col in ((-330, 10211, "MAUNA KEA", "10,211 M", LAVA), (60, 8849, "EVEREST", "8,849 M", SNOW)):
        hh = h * sc * ease(k)
        c.set_source_rgb(*col); c.move_to(x0, base); c.line_to(x0 + 150, base - hh); c.line_to(x0 + 300, base); c.close_path(); c.fill()
        text(c, lab, x0 + 150, base + 62, 40, col=WHITE); text(c, num, x0 + 150, base - hh - 26, 46, col=SUN)
    c.set_source_rgb(1, 1, 1); c.rectangle(-380, base, 760, 5); c.fill()
    if k > 0.6: text(c, "6,000 M UNDER WATER", -180, base - 2000 * sc, 28, col=WHITE, stroke=7)
    text(c, "measured from its base", 0, -360, 30, col=GREY); c.restore()


def s2(c, t, d):   # M "Over half the planet's seawater... gone. And Hawaii's not an island anymore. From the sea floor, Mauna Kea is taller than Everest."
    TG = wt(2, "gone") - 0.1; TH = wt(2, "hawaii") - 0.3; TF = wt(2, "from") - 0.1; TT = wt(2, "taller") - 0.15
    if t < TH:
        k = ease(t / TH); lv = lerp(-4300, -5600, k)
        mp(c, PAC, t, (200, 12, 3500), (204, 19.5, 1500), t / TH, lv)
        hud(c, f"-{int(-lv):,} M", 0.5 - 0.2 * k, 1)
        if t > TG: stamp(c, "OVER HALF THE SEAWATER: GONE", W / 2, 1150, t - TG, col=CORAL, size=60, ang=-0.04)
        src(c, "NOAA Ocean Exploration · map: NASA Blue Marble + NOAA ETOPO1 (Tilezen)")
    else:
        tt = t - TH; mp(c, HAW, t, (203.5, 19.4, 1278), (204.5, 19.8, 1000), tt / (d - TH), -6000)
        x, y = HAW.xy(204.53, 19.82)
        if t < TF + 0.4:
            pill(c, "HAWAII: NOT AN ISLAND", W / 2, 470, 64, tt, bgc=INK, fg=WHITE)
            c.set_source_rgb(*CORAL); c.arc(x, y, 16, 0, 2 * math.pi); c.fill()
            if t > TF - 0.3: pill(c, "MAUNA KEA", x, y - 70, 48, t - TF + 0.3, bgc=CORAL, fg=WHITE)
        if t > TF: bars(c, t - TF - 0.2, (t - TF - 0.2) / 0.9)
        if t > TT + 0.5: stamp(c, "TALLER THAN EVEREST", W / 2, 1230, t - TT - 0.5, col=LAVA, size=74, ang=-0.04)
        src(c, "USGS: Mauna Kea ≈10,211 m from the ocean floor · Everest 8,849 m")
    series_bug(c)


def s3(c, t, d):   # F "Taller than it says? Unlike every guy on my dating apps."
    TU = wt(3, "unlike") - 0.12; TG = wt(3, "guy") - 0.1; TD = wt(3, "dating") - 0.1
    mp(c, HAW, t, (204.5, 19.8, 1000), (204.5, 19.8, 900), t / d, -6000, vign=0.4)
    if card(c, W / 2 - 20, 780, 820, 800, t + 0.12, ang=0.012):
        c.set_source_rgb(*PINK); rrect(c, -410, -400, 820, 110, 34); c.fill(); c.rectangle(-410, -340, 820, 50); c.fill()
        text(c, "SARAH'S MATCHES", 0, -328, 50, col=WHITE)
        rows = (("Jake", "6'0\"", "5'8\"", 0.1), ("Tom", "6'1\"", "5'9\"", TU), ("Ben", "6'2\"", "5'10\"", TG), ("Chris", "\"tall\"", "?", TG + 0.3))
        for j, (n_, says, real, st) in enumerate(rows):
            if t < st: continue
            y = -200 + j * 125; q = ease((t - st) / 0.2)
            c.set_source_rgba(*hexc("F1E4EA"), q); c.arc(-330, y, 40, 0, 2 * math.pi); c.fill(); text(c, n_[0], -330, y + 16, 44, col=PINK, alpha=q)
            text(c, n_, -265, y + 16, 46, col=INK, align="left", alpha=q); text(c, says, 170, y + 16, 46, col=GREY, align="right", alpha=q)
            c.set_source_rgba(*CORAL, q); c.set_line_width(7); c.move_to(50, y); c.line_to(185, y); c.stroke()
            text(c, real, 360, y + 16, 46, col=CORAL, align="right", alpha=q)
        c.restore()
    if t > TD: stamp(c, "HEIGHT: LIED", W / 2 + 10, 1210, t - TD, col=PINK, size=88, ang=-0.05)
    series_bug(c); src(c, "Matches = a joke · map: NASA Blue Marble + NOAA ETOPO1 (Tilezen)")


_EV = []
def ever_surface():
    if not _EV:
        im = EVER.im; w, h = im.size; box = (w * 0.38, h * 0.05, w * 0.92, h * 0.55)
        _EV.append(to_surface(np.asarray(im.resize((420, 390), Image.LANCZOS, box=box), np.float32) / 255))
    return _EV[0]


def section(c, t, k_drop, show_gap):
    """measured cross-section: sea level, trench to 10,935 m, Everest (real photo, cut to a mountain) dropped in"""
    if not card(c, W / 2, 800, 860, 860, t, col=INK): return
    top, sc = -330, 640 / 11000
    c.set_source_rgba(*SEA, 0.5); c.rectangle(-430, top, 860, 640); c.fill()
    g = cairo.LinearGradient(0, top, 0, top + 660); g.add_color_stop_rgb(0, *hexc("D9C49D")); g.add_color_stop_rgb(1, *hexc("6B3A2C"))
    c.set_source(g); c.move_to(-430, top); c.line_to(-430, top + 5000 * sc); c.line_to(-200, top + 5500 * sc); c.line_to(-110, top + 10935 * sc)
    c.line_to(110, top + 10935 * sc); c.line_to(220, top + 6000 * sc); c.line_to(430, top + 5600 * sc); c.line_to(430, top + 700); c.line_to(-430, top + 700); c.close_path(); c.fill()
    c.set_source_rgb(1, 1, 1); c.rectangle(-430, top - 3, 860, 6); c.fill(); text(c, "SEA LEVEL (TODAY)", -415, top - 20, 30, col=WHITE, align="left")
    text(c, "10,935 M", 0, top + 10935 * sc + 46, 42, col=SUN)
    hh = 8849 * sc; yb = lerp(top - 520, top + 10935 * sc, eout(k_drop)); xw = 130
    c.save(); c.move_to(-xw, yb); c.line_to(-20, yb - hh); c.line_to(15, yb - hh + 18); c.line_to(xw, yb); c.close_path(); c.clip()
    c.save(); c.translate(-xw - 40, yb - hh - 10); c.scale((2 * xw + 80) / 420, (hh + 10) / 390); c.set_source_surface(ever_surface(), 0, 0); c.paint(); c.restore(); c.restore()
    if k_drop > 0.98: text(c, "EVEREST 8,849 M", 0, yb - hh - 22, 38, col=WHITE, stroke=8)
    if show_gap > 0:
        y0, y1 = top, yb - hh; q = ease(show_gap)
        c.set_source_rgb(*CORAL); c.set_line_width(8); c.move_to(170, y0); c.line_to(170, lerp(y0, y1, q)); c.stroke()
        for yy in (y0, lerp(y0, y1, q)): c.rectangle(150, yy - 4, 40, 8); c.fill()
        text(c, "≈2 KM", 300, (y0 + y1) / 2 + 16, 56, col=CORAL, stroke=8)
    c.restore()


def s4(c, t, d):   # M "Keep draining. The Mariana Trench drops nearly eleven kilometres. Drop Everest in... and there's still two kilometres to spare."
    TM = wt(4, "mariana") - 0.2; TE = wt(4, "eleven") - 0.1; TD = wt(4, "drop", nth=1) - 0.1; TS = wt(4, "still") - 0.1
    if t < TD:
        k = ease(t / TD); lv = lerp(-6200, -10300, k)
        mp(c, MAR, t, (144, 14, 2700), (142.4, 11.4, 1500), (t - TM + 0.5) / (TD - TM + 0.5), lv)
        hud(c, f"-{int(-lv):,} M", 0.2 - 0.15 * k, t + 0.1, sub="NEARLY EMPTY")
        if t > TM: pill(c, "MARIANA TRENCH", W / 2, 1150, 62, t - TM, bgc=INK, fg=WHITE)
        if t > TE: stamp(c, "NEARLY 11 KM DEEP", W / 2, 1030, t - TE, col=CORAL, size=70, ang=-0.04)
        src(c, "NOAA: Challenger Deep ≈10,935 m · map: NASA Blue Marble + Tilezen/GMRT")
    else:
        mp(c, MAR, t, (142.4, 11.4, 1500), (142.4, 11.4, 1300), (t - TD) / (d - TD), -10300, vign=0.45)
        section(c, t - TD + 0.15, (t - TD) / 0.7, (t - TS) / 0.6 if t > TS else 0)
        if t > TS + 0.6: stamp(c, "2 KM TO SPARE", W / 2, 1230, t - TS - 0.6, col=CORAL, size=80, ang=-0.04)
        src(c, "To scale: NOAA (trench), Nepal/China 2020 survey (Everest) · Photo: 10500861 / Pixabay")
    series_bug(c)


def s5(c, t, d):   # F "Two kilometres of spare room? In this economy?"
    TR = wt(5, "room") - 0.1; TE = wt(5, "economy") - 0.12
    mp(c, MAR, t, (142.4, 11.4, 1300), (142.3, 11.35, 1100), t / d, -10300, vign=0.45)
    if card(c, W / 2 - 20, 780, 820, 720, t + 0.12, ang=-0.014):
        c.set_source_rgb(*MINT); rrect(c, -410, -360, 820, 110, 34); c.fill(); c.rectangle(-410, -300, 820, 50); c.fill()
        text(c, "ROOM FOR RENT", 0, -288, 52, col=INK)
        for j, (s_, st) in enumerate((("2 km of headroom", 0.1), ("ocean views (no ocean)", TR - 0.1), ("bills not included", TR + 0.3))):
            if t > st: text(c, "+ " + s_, -360, -150 + j * 92, 46, col=INK, align="left")
        if t > TE - 0.2: text(c, "$9,999 / WEEK", 0, 250, 84, col=CORAL)
        c.restore()
    if t > TE: stamp(c, "IN THIS ECONOMY?", W / 2 + 10, 1210, t - TE, col=SEA, size=88, ang=-0.05)
    series_bug(c); src(c, "Listing = a joke")


def s6(c, t, d):   # M "And down at the bottom of that trench... a deep-sea camera spotted a plastic bag."
    TB = wt(6, "bottom") - 0.1; TC = wt(6, "camera") - 0.2; TP = wt(6, "plastic") - 0.1
    if t < TC:
        mp(c, MAR, t, (142.3, 11.35, 1100), (142.2, 11.33, 700), t / TC, -10850)
        x, y = MAR.xy(142.2, 11.33)
        if t > TB: c.set_source_rgb(*CORAL); c.arc(x, y, 18, 0, 2 * math.pi); c.fill(); pill(c, "THE VERY BOTTOM", x, y - 80, 52, t - TB, bgc=INK, fg=WHITE)
        hud(c, "-10,898 M", 0.03, 1, lab="DEPTH", sub="DEEP-SEA CAMERA")
        src(c, "Map: NASA Blue Marble + Tilezen/GMRT · simplified")
    else:
        ph(c, BAG, t - TC, d - TC, 1.0, 1.18, (0.4, 0.4), (0.36, 0.35), vign=0.35)
        if t > TP: stamp(c, "A PLASTIC BAG", W / 2, 760, t - TP, col=INK, fg=SNOW, size=110, ang=-0.05)
        pill(c, "FOUND AT 10,898 M · MARIANA TRENCH", W / 2, 1150, 44, t - TC, bgc=CORAL, fg=WHITE)
        src(c, "Chiba et al. 2018, JAMSTEC Deep-sea Debris Database · Photo (not the real bag): joelsaucedosaucedo / Pixabay")
    series_bug(c)


def s7(c, t, d):   # F "Classic drain. And nobody's gonna admit it's theirs."
    TN = wt(7, "nobody") - 0.1; TA = wt(7, "admit") - 0.1; TT = wt(7, "theirs") - 0.1
    ph(c, BAG, 3 + t, d, 1.18, 1.25, (0.36, 0.35), (0.36, 0.35), vign=0.45)
    chat(c, t, [("whose is this??", "Sam", 0.0, False), ("not mine", "Jess", TN, False), ("not mine", "Mo", TA, False), ("never seen it", "you", TT - 0.1, True)], head="HOUSE CHAT (5)")
    if t > TT + 0.25: stamp(c, "NOT MINE", W / 2, 1210, t - TT - 0.25, col=PINK, size=110, ang=-0.06)
    series_bug(c); src(c, "Chat = a joke · Photo: joelsaucedosaucedo / Pixabay")


def follow_card(c, y, t, sub):
    if card(c, W / 2, y, 940, 250, t, col=INK):
        c.set_source_rgb(*SUN); rrect(c, -470, 105, 940, 20, 10); c.fill()
        text(c, "FOLLOW HOW ON EARTH", 0, -20, 66, col=WHITE); text(c, sub, 0, 64, min(42, 42 * 880 / text_w(c, sub, 42)), col=SUN); c.restore()


def s8(c, t, d):   # M "How on Earth? Follow How On Earth for more. Next: the island that built a bridge... for crabs."
    TF = wt(8, "follow") - 0.12; TN = wt(8, "next") - 0.12; TB = wt(8, "bridge") - 0.12; TC = wt(8, "crabs") - 0.12
    if t < TN:
        mp(c, PAC, t, (200, 12, 3500), (200, 12, 3200), t / TN, -6500)
        if t < TF:
            for s_, yy, key, col in (("HOW", 560, "how", WHITE), ("ON", 720, "on", WHITE), ("EARTH?", 910, "earth", SUN)):
                if t > wt(8, key) - 0.06: text(c, s_, W / 2, yy, 170 if s_ != "ON" else 130, col=col, stroke=24)
        else: follow_card(c, 760, t - TF, "A NEW WONDER EVERY DAY")
        src(c, "Map: NASA Blue Marble + NOAA ETOPO1 (Tilezen)"); series_bug(c)
    else:
        tt = t - TN; ph(c, CRAB, tt, d - TN, 1.0, 1.1, (0.5, 0.62), (0.5, 0.66), vign=0.15)
        ribbon(c, "NEXT", W / 2, 430, 66, tt, bg=SUN, fg=INK)
        if t > TB: pill(c, "AN ISLAND BUILT A BRIDGE...", W / 2, 560, 60, t - TB, bgc=INK, fg=WHITE)
        if t > TC: stamp(c, "FOR CRABS", W / 2 - 10, 1150, t - TC, col=CORAL, size=110, ang=-0.04)
        src(c, "Photo: Chris Bray, CC BY-SA 4.0 (Wikimedia Commons) · Christmas Island")


def s_end(c, t, d):   # same framing as frame 0 -> loops
    mp(c, PAC, t, V_ALL, V_ALL, 0, 0)
    x, y = PAC.xy(*PLUG_LL); plug(c, x, y, 1.25, chain_to=(x + 60, -60)); title(c, 2)
    follow_card(c, 1120, t + 0.1, "NEXT: THE ISLAND THAT BUILT A BRIDGE FOR CRABS"); series_bug(c)
    src(c, "Map: NASA Blue Marble + NOAA ETOPO1 sea floor (Tilezen)")


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s_end]
SD = 0.4


def whirl(c, t):
    """look v30 transition: a turquoise whirlpool swirls in over the cut and drains away down the middle"""
    q = t / SD; r = 1500 * math.sin(math.pi * min(1, q)); a = math.sin(math.pi * min(1, q))
    c.save(); c.translate(W / 2, H / 2)
    g = cairo.RadialGradient(0, 0, 0, 0, 0, max(r, 1)); g.add_color_stop_rgba(0, *hexc("06203F"), a); g.add_color_stop_rgba(0.5, *SEA, 0.95 * a); g.add_color_stop_rgba(0.92, *TURQ, 0.9 * a); g.add_color_stop_rgba(1, *TURQ, 0)
    c.set_source(g); c.arc(0, 0, max(r, 1), 0, 2 * math.pi); c.fill()
    for j in range(7):
        c.set_source_rgba(1, 1, 1, 0.75 * a); c.set_line_width(26); c.set_line_cap(cairo.LINE_CAP_ROUND)
        for s in range(40):
            u = s / 40; ang = j * 2 * math.pi / 7 + q * 9 + u * 4.6; rr = r * (0.05 + 0.9 * u)
            p = (rr * math.cos(ang), rr * math.sin(ang)); c.move_to(*p) if s == 0 else c.line_to(*p)
        c.stroke()
    c.restore()


def frame(c, gt, surf):
    i = max((j for j in range(len(STARTS)) if STARTS[j] <= gt + 1e-9), key=lambda j: STARTS[j]); t = gt - STARTS[i]; d = DURS[i]
    c.set_source_rgb(*INK); c.paint(); SCENES[i](c, t, d)
    if i > 0 and t < SD: whirl(c, t)
    badge(c, gt)
    if i < NL:
        lt = t - (PRE if i == 0 else 0)
        if lt >= 0:
            spk = meta[i]["speaker"]
            if FIRST.get(spk) == i: flat.name_tag(c, spk, lt + 0.2)
            captions(c, meta[i]["cap"], meta[i]["dur"], lt, speaker=spk, words=meta[i].get("words"))


def events():
    s = STARTS; p = PRE; ev = [("whoosh", s[k] + 0.05) for k in range(1, 10)] + [("gurgle", s[k] + 0.1) for k in (2, 4)]
    ev += [("unplug", p + wt(0, "plug") + .15), ("gurgle", p + wt(0, "plug") + .4), ("boom", p + wt(0, "every"))]
    ev += [("pop", s[1] + wt(1, "nobody")), ("pop", s[1] + wt(1, "nobody") + .35), ("pop", s[1] + wt(1, "nobody") + .6), ("thunk", s[1] + wt(1, "down"))]
    ev += [("thunk", s[2] + wt(2, "gone"))] + [("tick", s[2] + .2 + .2 * j) for j in range(6)] + [("pop", s[2] + wt(2, "mauna")), ("boom", s[2] + wt(2, "taller") + .5)]
    ev += [("pop", s[3] + .1), ("pop", s[3] + wt(3, "unlike")), ("pop", s[3] + wt(3, "guy")), ("scratch", s[3] + wt(3, "dating"))]
    ev += [("tick", s[4] + .3 * j) for j in range(5)] + [("boom", s[4] + wt(4, "eleven")), ("whoosh", s[4] + wt(4, "drop", nth=1)), ("thunk", s[4] + wt(4, "drop", nth=1) + .6), ("ding", s[4] + wt(4, "still") + .6)]
    ev += [("pop", s[5] + .1), ("pop", s[5] + wt(5, "room")), ("kaching", s[5] + wt(5, "economy") - .2)]
    ev += [("bubble", s[6] + .2), ("pop", s[6] + wt(6, "bottom")), ("boom", s[6] + wt(6, "plastic"))]
    ev += [("pop", s[7] + .05), ("pop", s[7] + wt(7, "nobody")), ("pop", s[7] + wt(7, "admit")), ("thunk", s[7] + wt(7, "theirs") + .35)]
    ev += [("pop", s[8] + wt(8, "follow") - .1), ("whoosh", s[8] + wt(8, "next") - .1), ("thunk", s[8] + wt(8, "crabs") - .1), ("outro", s[9] + .15)]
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

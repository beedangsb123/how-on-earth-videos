"""Video 036 — ANCIENT 7 WONDERS #4/7: the Lighthouse of Alexandria, "the ancient wonder that ended up... under a castle"
(teased in 035). Posts Fri 25 Dec 2026 10:00 Sydney (= Christmas Eve, 6 pm ET). ONE cut 30-45 s.
Narrator BRIAN (American, eleven_v4) + LILY (British, reactions). RELATABLE running gag: THE EX EVERYONE REGRETS —
set up in line 1 (tall, bright, always gets you home), the rebound fort "all walls, zero light" (line 4), digging up her
past = scrolling his ex's photos back to 2016 (line 6), "seven hundred years and nobody's over her" (line 7).
Facts: see script_036.json note (Live Science 2025, Archaeology magazine 2025, Egypt's egymonuments.gov.eg Qaitbay Fort).
NEW LOOK v33 "old flame": the REAL 1909 reconstruction drawing by Hermann Thiersch (public domain) on parchment, with a
living fire on its roof and sweeping light beams; THEN/NOW split hook; a dating-profile card; height ruler; the drawing
shakes, cracks and tilts in the earthquakes; the real Qaitbay citadel (Pixabay) with the lighthouse's ghost outline on
top; WALLS / LIGHT meters; blocks rising out of a real underwater photo on a drawn crane hook; a drawn phone scrolling an
ex's photo grid back to 2016 (no app name, logo or UI); the DIGITAL TWIN: the same drawing turned into a glowing cyan
scan with a sweeping laser line.  NEW transition BEAM SWEEP (a lighthouse beam wipes across the cut, never black).
No faces: colour-coded captions + name tags.
usage (work dir with meta.json, media/):  python render_036.py stills <prefix> t1 t2 ... | beats | full [a b out]"""
import cairo, json, math, os, sys, glob, subprocess
import numpy as np
from PIL import Image, ImageFilter, ImageOps
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine
from engine import *
from photo import Photo, to_ctx, blur, haze
from photo import finish as _finish
import flat

INK = hexc("14213D"); FLAME = hexc("FF9F1C"); SUN = hexc("FFD166"); TEAL = hexc("2EC4B6"); RED = hexc("E63946")
PINK = hexc("FF5D8F"); GREEN = hexc("3DDC84"); CYAN = hexc("4CC9F0"); GREY = hexc("8D99AE"); PAPER = hexc("F3E3C3")
SAND = hexc("D9B27C")
engine.CAP_ACCENT = SUN


def finish(a, t, **kw): return _finish(haze(a, t), t, **kw)


meta = json.load(open("meta.json")); NL = len(meta); assert NL == 9
PRE, END = 0.2, 2.6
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


def M(p): return [f for f in sorted(glob.glob(f"media/*{p}*")) if os.path.isfile(f) and os.path.getsize(f) > 1000][0]


CASTLE = Photo(M("p1289497"), maxz=1.25)    # Qaitbay citadel front (MhSaleemAlZayat / Pixabay)
CASTLE2 = Photo(M("p1446962"), maxz=1.25)   # Qaitbay from the harbour (islam102 / Pixabay)
HARBOUR = Photo(M("p3948105"), maxz=1.25)   # Alexandria harbour (maryaamelsadek / Pixabay)
STONES = Photo(M("p234021"), maxz=1.25)     # submerged stone wall (TanteTati / Pixabay) — NOT Alexandria
CANYON = Photo(M("p4397689"), maxz=1.2)     # Grand Canyon (TemperateSage / Pixabay)
DRAW = M("Thiersch")                        # H. Thiersch 1909 reconstruction (public domain, Commons)
pill, stamp = flat.pill, flat.stamp

flat.use_speaker_colours(engine, {"M": ("BRIAN", "history nerd", SUN), "F": ("LILY", "still not over her ex", PINK)})
FIRST = {}
for _o, m in enumerate(meta): FIRST.setdefault(m["speaker"], _o)

# ---------- prepared surfaces ----------
PH = H + 260   # taller than the frame, so a drifting parchment never leaves a bare band at the bottom
_par = engine.fbm(PH // 4, W // 4, octaves=5, seed=36, base=3)
_par = np.asarray(Image.fromarray((_par * 255).astype(np.uint8)).resize((W, PH), Image.BICUBIC), np.float32) / 255
_gr = np.random.default_rng(7).normal(0, 1, (PH, W)).astype(np.float32)          # paper grain + fibres (edge-band check)
_fib = np.asarray(Image.fromarray(np.clip(128 + 60 * _gr, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur((6, 0.6))), np.float32) / 255 - 0.5
_par = _par + 0.05 * _gr + 0.45 * _fib
_pc = np.stack([0.80 + 0.17 * _par, 0.66 + 0.18 * _par, 0.44 + 0.16 * _par], 2)
_yy = np.linspace(0, 1, PH)[:, None, None]; _pc = _pc * (0.86 + 0.14 * np.sin(_yy * math.pi))
PARCH = to_surface(np.clip(_pc, 0, 1).astype(np.float32))

_d = Image.open(DRAW).convert("L"); _da = np.asarray(_d, np.float32) / 255
_ink = np.clip((0.85 - _da) / 0.6, 0, 1)                  # line darkness 0..1
DW, DH = _d.size


def ink_surface(col, glow=False):
    """the drawing's lines as a coloured ARGB surface (transparent paper)"""
    a = _ink.copy()
    if glow: a = np.maximum(a, np.asarray(Image.fromarray((a * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(6)), np.float32) / 255 * 1.6).clip(0, 1)
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, DW, DH); buf = np.ndarray((DH, DW, 4), np.uint8, s.get_data(), strides=(s.get_stride(), 4, 1))
    buf[..., 0] = (col[2] * 255 * a).astype(np.uint8); buf[..., 1] = (col[1] * 255 * a).astype(np.uint8)
    buf[..., 2] = (col[0] * 255 * a).astype(np.uint8); buf[..., 3] = (a * 255).astype(np.uint8); s.mark_dirty(); return s


INK_S = ink_surface(hexc("2B1D10")); CYAN_S = ink_surface(CYAN, glow=True); GHOST_S = ink_surface(WHITE, glow=True)
TOWER_X, TOWER_TOP = 0.51, 0.285       # lantern position in the drawing (fraction of width / height, measured from the ink)


def drawing(c, x, y, w, t, surf=None, ang=0.0, alpha=1.0, piv=(0.5, 1.0), fire=0.0, beams=0.0):
    """place the drawing: (x, y) = where the pivot point of the drawing lands; w = drawn width"""
    s = w / DW; c.save(); c.translate(x, y); c.rotate(ang); c.translate(-piv[0] * w, -piv[1] * DH * s); c.scale(s, s)
    c.set_source_surface(surf or INK_S, 0, 0); c.paint_with_alpha(alpha); c.restore()
    if fire > 0 or beams > 0:
        fx = x - piv[0] * w + TOWER_X * w; fy = y - piv[1] * DH * s + TOWER_TOP * DH * s
        if ang: # rotate the fire point with the drawing
            dx, dy = fx - x, fy - y; fx, fy = x + dx * math.cos(ang) - dy * math.sin(ang), y + dx * math.sin(ang) + dy * math.cos(ang)
        if beams > 0: beam_rays(c, fx, fy, t, beams)
        if fire > 0: flame(c, fx, fy, w / 1000 * fire, t)


def flame(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    g = cairo.RadialGradient(0, -10, 0, 0, -10, 150)
    g.add_color_stop_rgba(0, 1, 0.85, 0.4, 0.9); g.add_color_stop_rgba(1, 1, 0.5, 0.1, 0)
    c.set_source(g); c.arc(0, -10, 150, 0, 2 * math.pi); c.fill()
    for k, (col, sc) in enumerate(((FLAME, 1.0), (SUN, 0.62), (WHITE, 0.3))):
        c.save(); c.scale(sc, sc); c.set_source_rgb(*col); c.move_to(-34, 0)
        for j in range(7):
            u = j / 6; xx = lerp(-34, 34, u); hh = 70 + 38 * math.sin(t * 9 + j * 1.7 + k) * (1 - abs(u - 0.5) * 1.4)
            c.line_to(xx, -hh * (1 - abs(u - 0.5)))
        c.line_to(34, 0); c.curve_to(30, 26, -30, 26, -34, 0); c.fill(); c.restore()
    c.restore()


def beam_rays(c, x, y, t, k):
    for sgn in (-1, 1):
        a0 = sgn * (0.35 + 0.25 * math.sin(t * 1.6)) + (math.pi if sgn < 0 else 0)
        g = cairo.RadialGradient(x, y, 0, x, y, 1400); g.add_color_stop_rgba(0, 1, 0.92, 0.6, 0.55 * k); g.add_color_stop_rgba(1, 1, 0.92, 0.6, 0)
        c.save(); c.set_source(g); c.move_to(x, y)
        c.line_to(x + 1500 * math.cos(a0 - 0.09), y + 1500 * math.sin(a0 - 0.09)); c.line_to(x + 1500 * math.cos(a0 + 0.09), y + 1500 * math.sin(a0 + 0.09))
        c.close_path(); c.fill(); c.restore()


def parchment(c, dy=0, t=0.0):
    c.set_source_surface(PARCH, 0, max(-250, min(0, dy))); c.paint()
    # engraved sea across the bottom band (continues the drawing's own waves; keeps the edge band textured)
    c.save(); c.set_line_width(4)
    for j, y0 in enumerate(range(H - 360, H + 20, 26)):
        c.set_source_rgba(0.17, 0.11, 0.06, 0.35 + 0.25 * (j % 3 == 0)); ph_ = j * 1.3 + t * (1.2 + 0.2 * (j % 4))
        c.move_to(-20, y0)
        for x in range(-20, W + 40, 30): c.line_to(x, y0 + 9 * math.sin(x / (70 + 9 * (j % 5)) + ph_))
        c.stroke()
    c.restore()


def ph(c, photo, t, d, z0=1.0, z1=1.12, f0=(0.5, 0.5), f1=(0.5, 0.5), vign=0.25, dim=1.0):
    k = min(1, max(0, t) / max(d, 0.1)); a = photo.kb(k, z0, z1, f0, f1)
    to_ctx(c, finish(a * dim, t, vign=vign))


def bgblur(c, photo, t, k=0.5, dim=0.62):
    to_ctx(c, finish(blur(photo.kb(k, 1.15, 1.2).astype(np.uint8), 24, dim), t, vign=0.2))


def series_bug(c, x=56, y=284):
    c.save(); c.translate(x, y); c.set_source_rgba(*INK, 0.9); rrect(c, 0, 0, 380, 60, 30); c.fill()
    c.set_source_rgb(*SUN); rrect(c, 6, 6, 250, 48, 24); c.fill()
    text(c, "ANCIENT 7", 131, 41, 34, col=INK); text(c, "4/7", 318, 42, 34, col=WHITE); c.restore()


def card(c, x, y, w, h, t, ang=0.0, col=WHITE, r=34):
    if t <= 0: return False
    k = back(min(1, t / 0.3)); c.save(); c.translate(x, y); c.rotate(ang); c.scale(k, k)
    c.set_source_rgba(0, 0, 0, 0.35); rrect(c, -w / 2 + 10, -h / 2 + 14, w, h, r); c.fill()
    c.set_source_rgb(*col); rrect(c, -w / 2, -h / 2, w, h, r); c.fill(); return True


def src(c, s): source_tag(c, s, 1, y=1268, size=20)


# ---------------- scenes ----------------
def s0(c, t, d):   # M "Tall. Bright. Guided ships for a thousand years... now she's under a castle."
    TB = PRE + wt(0, "bright") - 0.05; TG = PRE + wt(0, "guided") - 0.1; TN = PRE + wt(0, "now") - 0.08; TU = PRE + wt(0, "under") - 0.05
    if t < TN:
        parchment(c, -int(20 * t) - 30, t)
        z = 1.0 + 0.04 * t
        drawing(c, W / 2 + 40, 1520, 1250 * z, t, fire=1.0, beams=ease((t - TB) / 0.4) if t > TB else 0)
        ribbon(c, "AN ANCIENT WONDER...", W / 2, 400, 74, 1 + t, bg=INK, fg=WHITE)
        ribbon(c, "NOW UNDER A CASTLE?!", W / 2, 515, 88, 1 + t, bg=SUN, fg=INK)
        if t > 0.15: pill(c, "TALL", 230, 820, 58, t - 0.15, bgc=INK, fg=SUN)
        if t > TB: pill(c, "BRIGHT", 230, 920, 58, t - TB, bgc=FLAME, fg=INK)
        if t > TG: pill(c, "GUIDED SHIPS 1,000+ YEARS", W / 2, 1180, 46, t - TG, bgc=INK, fg=WHITE)
        src(c, "Drawing: H. Thiersch, 1909 reconstruction (public domain)")
    else:
        tt = t - TN; ph(c, CASTLE, tt, d - TN, 1.0, 1.1, (0.5, 0.55), (0.5, 0.5), vign=0.2)
        drawing(c, W / 2 + 40, 1050, 1150, t, surf=GHOST_S, alpha=0.45 * ease(tt / 0.3), fire=0.8)
        pill(c, "THEN: A WONDER OF THE WORLD", W / 2, 420, 44, tt, bgc=INK, fg=SUN)
        if t > TU: stamp(c, "NOW: UNDER A CASTLE", W / 2, 1150, t - TU, col=RED, size=84, ang=-0.04)
        src(c, "Qaitbay Citadel, Alexandria · Photo: MhSaleemAlZayat / Pixabay · outline: Thiersch 1909")
    series_bug(c)


def s1(c, t, d):   # F "Tall, bright, always gets you home? That's the ex everyone regrets."
    TB = wt(1, "bright") - 0.1; TA = wt(1, "always") - 0.1; TE = wt(1, "ex") - 0.1
    bgblur(c, HARBOUR, t, 0.3)
    if card(c, W / 2 - 10, 790, 860, 820, t + 0.12, ang=-0.012):
        c.set_source_rgb(*PAPER); rrect(c, -400, -380, 800, 430, 26); c.fill()
        c.save(); rrect(c, -400, -380, 800, 430, 26); c.clip(); c.set_source_surface(PARCH, -540, -800); c.paint()
        drawing(c, 30, 60, 700, t, fire=0.9, beams=0.6); c.restore()
        text(c, "PHAROS, 2,300", -390, 120, 56, col=INK, align="left")
        rows = (("100 m tall (for real)", 0.15, INK), ("lights up a room", TB, INK), ("always gets you home", TA, GREEN))
        for j, (s_, st, col) in enumerate(rows):
            if t > st: text(c, s_, -390, 196 + j * 64, 44, col=col, align="left", alpha=ease((t - st) / 0.2))
        c.restore()
    if t > TA + 0.4: pill(c, "GREEN FLAG", 760, 470, 44, t - TA - 0.4, bgc=GREEN, fg=INK)
    if t > TE: stamp(c, "THE EX EVERYONE REGRETS", W / 2, 1210, t - TE, col=PINK, size=66, ang=-0.05)
    series_bug(c); src(c, "Profile = a joke · Photo: maryaamelsadek / Pixabay")


def ruler(c, x, y0, y1, k, t):
    c.save(); c.set_source_rgba(*INK, 0.85); rrect(c, x - 30, y1 - 20, 60, y0 - y1 + 40, 20); c.fill()
    yk = lerp(y0, y1, ease(k)); c.set_source_rgb(*SUN); rrect(c, x - 18, yk, 36, y0 - yk, 14); c.fill()
    for j in range(11):
        yy = lerp(y0, y1, j / 10); c.set_source_rgb(*WHITE); c.rectangle(x + 30, yy - 2, 22 if j % 5 else 40, 4); c.fill()
    c.restore()
    text(c, f"{int(100 * ease(k))} m", x + 70, yk + 18, 64, col=INK, align="left", stroke=0)


def s2(c, t, d):   # M "The Lighthouse of Alexandria. A hundred metres tall... with a fire on the roof."
    TH = wt(2, "hundred") - 0.2; TF = wt(2, "fire") - 0.1
    parchment(c, -60 - int(10 * t), t)
    z = 1.0 + 0.05 * ease(t / d) + (0.25 * ease((t - TF) / 0.6) if t > TF else 0)
    fy = 1400 + (300 * ease((t - TF) / 0.6) if t > TF else 0)
    drawing(c, W / 2 + 60 - (140 * ease((t - TF) / 0.6) if t > TF else 0), fy, 1150 * z, t, fire=1.0 + (0.6 if t > TF else 0), beams=0.7)
    pill(c, "THE LIGHTHOUSE OF ALEXANDRIA", W / 2, 430, 50, t, bgc=INK, fg=SUN)
    pill(c, "BUILT c. 280 BC", W / 2, 520, 40, t - 0.2, bgc=FLAME, fg=INK)
    if TH < t < TF + 0.2: ruler(c, 150, 1220, 640, (t - TH) / 0.9, t)
    if t > TH + 0.9 and t < TF + 0.2: pill(c, "= 328 FT", 270, 760, 44, t - TH - 0.9, bgc=INK, fg=WHITE)
    if t > TF: stamp(c, "FIRE ON THE ROOF", W / 2, 1150, t - TF, col=FLAME, fg=INK, size=88, ang=-0.04)
    if t > TF + 0.35: pill(c, "SEEN UP TO ~50 KM AWAY (ANCIENT WRITERS)", W / 2, 640, 34, t - TF - 0.35, bgc=INK, fg=WHITE)
    series_bug(c); src(c, "Live Science / Archaeology (AIA), 2025 · Drawing: H. Thiersch 1909 (PD)")


def cracks(c, k, seed=3):
    rng = np.random.default_rng(seed); c.save(); c.set_source_rgba(*INK, 0.9); c.set_line_width(7)
    for j in range(5):
        x, y = 380 + j * 90, 520 + 120 * j % 300
        c.move_to(x, y)
        for q in range(int(6 * ease(k))): x += rng.uniform(-40, 40); y += rng.uniform(30, 80); c.line_to(x, y)
        c.stroke()
    c.restore()


def s3(c, t, d):   # M "Then earthquakes knocked her down... and a sultan built a fort right on top of her."
    TE = wt(3, "earthquakes") - 0.1; TK = wt(3, "knocked"); TS = wt(3, "sultan") - 0.15; TT = wt(3, "top") - 0.1
    if t < TS:
        sh = 18 * math.sin(t * 55) * (1 if t > TE else 0) * max(0, 1 - max(0, t - TK - 0.6))
        fall = ease((t - TK - 0.2) / 0.7) if t > TK + 0.2 else 0
        parchment(c, int(sh), t)
        drawing(c, W / 2 + 40 + sh, 1400, 1150, t, ang=0.5 * fall, piv=(0.62, 1.0), fire=max(0, 1 - fall * 1.5), alpha=1 - 0.3 * fall)
        if t > TE: cracks(c, (t - TE) / 0.5)
        if t > TE: stamp(c, "EARTHQUAKES", W / 2, 460, t - TE, col=RED, size=96, ang=-0.05)
        if t > TK + 0.4: pill(c, "COLLAPSED BY THE 1300s", W / 2, 1180, 46, t - TK - 0.4, bgc=INK, fg=SUN)
        src(c, "Live Science 2025 · Drawing: H. Thiersch 1909 (PD), shaken by us")
    else:
        tt = t - TS; ph(c, CASTLE2, tt, d - TS, 1.0, 1.12, (0.5, 0.35), (0.5, 0.3), vign=0.2)
        pill(c, "1477: A FORT ON HER RUINS", W / 2, 430, 50, tt, bgc=INK, fg=SUN)
        if t > TT:
            k = ease((t - TT) / 0.3)
            c.save(); c.set_source_rgba(*SUN, 0.95); c.set_line_width(8); c.set_dash([20, 12]); c.arc(W / 2 - 30, 700, 200 * (0.8 + 0.2 * k), 0, 2 * math.pi); c.stroke(); c.restore()
            stamp(c, "RIGHT ON TOP OF HER", W / 2, 1150, t - TT, col=RED, size=76, ang=-0.04)
        src(c, "egymonuments.gov.eg (Qaitbay Fort, 1477–79) · Photo: islam102 / Pixabay")
    series_bug(c)


def meter(c, lab, val, y, k, col):
    text(c, lab, -380, y, 46, col=WHITE, align="left")
    c.set_source_rgb(*hexc("2A3550")); rrect(c, -380, y + 24, 760, 54, 27); c.fill()
    if val > 0: c.set_source_rgb(*col); rrect(c, -380, y + 24, max(54, 760 * val * ease(k)), 54, 27); c.fill()
    text(c, f"{int(100 * val * ease(k))}%", 380, y, 46, col=col, align="right")


def s4(c, t, d):   # F "Classic rebound. All walls. Zero light."
    TA = wt(4, "all") - 0.1; TZ = wt(4, "zero") - 0.1
    ph(c, CASTLE, t, d, 1.08, 1.2, (0.5, 0.45), (0.5, 0.4), vign=0.3, dim=0.9)
    if t > 0.1: stamp(c, "CLASSIC REBOUND", W / 2, 470, t - 0.1, col=PINK, size=92, ang=-0.05)
    if card(c, W / 2, 900, 860, 330, t - TA + 0.15, col=INK):
        meter(c, "WALLS", 1.0, -80, (t - TA) / 0.4, GREEN)
        if t > TZ - 0.15: meter(c, "LIGHT", 0.0, 60, 1, RED)
        c.restore()
    series_bug(c); src(c, "Meters = a joke · Photo: MhSaleemAlZayat / Pixabay")


def block(c, x, y, w, h, t, seed):
    """a stone block textured from the real underwater photo, hanging from a drawn crane hook"""
    c.save(); c.set_source_rgb(*hexc("3A3A3A")); c.set_line_width(6); c.move_to(x, -100); c.line_to(x, y - h / 2 - 50); c.stroke()
    c.set_line_width(10); c.arc(x, y - h / 2 - 30, 22, math.pi * 0.1, math.pi * 1.4); c.stroke()
    for sx in (-1, 1): c.set_line_width(5); c.move_to(x, y - h / 2 - 14); c.line_to(x + sx * w * 0.38, y - h / 2); c.stroke()
    c.set_source_rgba(0, 0, 0, 0.35); rrect(c, x - w / 2 + 10, y - h / 2 + 14, w, h, 12); c.fill()
    c.save(); rrect(c, x - w / 2, y - h / 2, w, h, 12); c.clip()
    a = STONES.kb(0.3 + 0.1 * seed, 1.3, 1.3, (0.2 + 0.15 * seed, 0.5), (0.2 + 0.15 * seed, 0.5))
    s = to_surface(np.asarray(Image.fromarray(a.astype(np.uint8)).resize((int(w) + 2, int(h) + 2)), np.float32) / 255)
    c.set_source_surface(s, x - w / 2, y - h / 2); c.paint()
    c.set_source_rgba(1, 1, 1, 0.18); c.rectangle(x - w / 2, y - h / 2, w, 10); c.fill(); c.restore(); c.restore()


def s5(c, t, d):   # M "In 2025, they hauled twenty-two of her blocks out of the sea."
    T2 = wt(5, "2025") - 0.05; TH = wt(5, "hauled") - 0.1; TS = wt(5, "sea") - 0.1
    ph(c, STONES, t, d, 1.05, 1.18, (0.5, 0.5), (0.45, 0.55), vign=0.3)
    wl = 760                                      # water surface line drawn across the photo
    c.save(); g = cairo.LinearGradient(0, 0, 0, wl); g.add_color_stop_rgba(0, *hexc("BDE7F2"), 0.92); g.add_color_stop_rgba(1, *hexc("7CC6DE"), 0.75)
    c.set_source(g); c.rectangle(0, 0, W, wl); c.fill()
    c.set_source_rgba(1, 1, 1, 0.8); c.set_line_width(6); c.move_to(0, wl)
    for x in range(0, W + 40, 40): c.line_to(x, wl + 8 * math.sin(x / 60 + t * 4))
    c.stroke(); c.restore()
    k = ease((t - TH) / 1.4) if t > TH else 0
    for j, (x, w_, h_) in enumerate(((300, 240, 170), (620, 300, 200), (860, 200, 150))):
        y = lerp(1150, 560 - 40 * j, max(0, min(1, k * 1.25 - 0.15 * j)))
        block(c, x, y, w_, h_, t, j)
    if t > T2: stamp(c, "2025", 210, 420, t - T2, col=TEAL, fg=INK, size=96, ang=-0.06)
    n = int(22 * ease((t - TH) / 1.2)) if t > TH else 0
    if t > TH: pill(c, f"{n} BLOCKS LIFTED", W / 2 + 120, 420, 54, t - TH, bgc=INK, fg=SUN)
    if t > TS - 0.3: pill(c, "SOME UP TO 80 TONS", W / 2, 1180, 50, t - TS + 0.3, bgc=INK, fg=WHITE)
    series_bug(c); src(c, "Live Science / Archaeology (AIA), 2025 · Photo (NOT Alexandria): TanteTati / Pixabay · blocks drawn")


TILES = None


def tiles():
    global TILES
    if TILES is None:
        TILES = []
        for j, (p, f) in enumerate([(HARBOUR, (0.3, 0.5)), (CANYON, (0.5, 0.4)), (CASTLE2, (0.5, 0.8)), (STONES, (0.6, 0.5)), (CASTLE, (0.2, 0.6)), (HARBOUR, (0.8, 0.5))]):
            a = p.kb(0, 1.6, 1.6, f, f)[560:1360, 140:940]
            im = Image.fromarray(a.astype(np.uint8)).resize((250, 250)).filter(ImageFilter.GaussianBlur(1.2))
            TILES.append(to_surface(np.asarray(im, np.float32) / 255))
    return TILES


def phone(c, t, scroll, year):
    c.save(); c.translate(W / 2, 830)
    c.set_source_rgba(0, 0, 0, 0.4); rrect(c, -330 + 12, -460 + 16, 660, 920, 70); c.fill()
    c.set_source_rgb(*hexc("1C1C24")); rrect(c, -330, -460, 660, 920, 70); c.fill()
    c.set_source_rgb(*hexc("FAFAFA")); rrect(c, -300, -430, 600, 860, 50); c.fill()
    c.save(); rrect(c, -300, -430, 600, 860, 50); c.clip()
    c.set_source_rgb(*PINK); c.arc(-230, -350, 44, 0, 2 * math.pi); c.fill()
    text(c, "his_ex", -170, -334, 44, col=INK, align="left"); text(c, year, 270, -334, 44, col=RED, align="right")
    c.rectangle(-300, -290, 600, 720); c.clip()
    T = tiles(); off = scroll % 600
    for r in range(-1, 5):
        for q in range(3):
            x = -298 + q * 200; y = -290 + r * 200 - off
            c.set_source_surface(T[(r + int(scroll // 200) + q * 2) % len(T)], x, y); c.paint()
            c.set_source_rgb(1, 1, 1); c.rectangle(x - 2, y, 4, 200); c.fill(); c.rectangle(x, y - 2, 200, 4); c.fill()
    c.restore(); c.restore()


def s6(c, t, d):   # F "They're digging up her past? Same. His ex's Instagram, back to 2016."
    TD = wt(6, "digging") - 0.1; TS = wt(6, "same") - 0.1; TH = wt(6, "his") - 0.1; TB = wt(6, "back") - 0.1
    if t < TS:
        ph(c, STONES, t, TS, 1.18, 1.25, (0.45, 0.55), (0.5, 0.5), vign=0.3, dim=0.85)
        if t > TD: stamp(c, "DIGGING UP HER PAST?", W / 2, 760, t - TD, col=TEAL, fg=INK, size=80, ang=-0.05)
        src(c, "Photo (NOT Alexandria): TanteTati / Pixabay")
    else:
        bgblur(c, CASTLE2, t, 0.6, 0.55)
        sp = 0 if t < TH else 2600 * ease((t - TH) / (d - TH))
        yrs = int(round(lerp(2026, 2016, ease((t - TH) / max(0.3, TB + 0.3 - TH))))) if t > TH else 2026
        phone(c, t, sp, str(yrs))
        if t < TH + 0.1: stamp(c, "SAME.", W / 2, 470, t - TS, col=PINK, size=110, ang=-0.06)
        if t > TB: stamp(c, "BACK TO 2016", W / 2, 1200, t - TB, col=RED, size=92, ang=-0.05)
        src(c, "Phone + grid drawn by us (no real app or account)")
    series_bug(c)


def s7(c, t, d):   # F "Seven hundred years... and nobody's over her."
    TS = wt(7, "seven") - 0.1; TN = wt(7, "nobody") - 0.1
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *hexc("0F3D6E")); g.add_color_stop_rgb(1, *hexc("1D6FA3"))
    c.set_source(g); c.paint()
    for j in range(0, H, 40):   # scan noise rows so no edge band is flat
        c.set_source_rgba(*CYAN, 0.05 + 0.05 * ((j * 7919) % 13) / 13); c.rectangle(0, j, W, 20); c.fill()
    c.set_source_rgba(*CYAN, 0.32); c.set_line_width(3)
    for x in range(0, W + 60, 60): c.move_to(x + (t * 20) % 60, 0); c.line_to(x + (t * 20) % 60, H)
    for y in range(0, H + 60, 60): c.move_to(0, y); c.line_to(W, y)
    c.stroke()
    sy = lerp(1300, 300, (t * 0.7) % 1.0)
    drawing(c, W / 2 + 40, 1280, 1150 * (1 + 0.04 * t), t, surf=CYAN_S)
    c.set_source_rgba(*CYAN, 0.9); c.rectangle(0, sy - 3, W, 6); c.fill()
    gg = cairo.LinearGradient(0, sy - 120, 0, sy); gg.add_color_stop_rgba(0, *CYAN, 0); gg.add_color_stop_rgba(1, *CYAN, 0.25)
    c.set_source(gg); c.rectangle(0, sy - 120, W, 120); c.fill()
    pill(c, "2025: REBUILDING HER IN 3D", W / 2, 430, 50, t, bgc=INK, fg=CYAN)
    if t > TS: pill(c, "700 YEARS AFTER THE FALL", W / 2, 530, 42, t - TS, bgc=SUN, fg=INK)
    if t > TN: stamp(c, "NOBODY'S OVER HER", W / 2, 1160, t - TN, col=PINK, size=90, ang=-0.05)
    series_bug(c); src(c, "Digital-twin project (Live Science 2025) · scan look drawn by us from Thiersch 1909 (PD)")


def follow_card(c, y, t, sub):
    if card(c, W / 2, y, 940, 250, t, col=INK):
        c.set_source_rgb(*SUN); rrect(c, -470, 105, 940, 20, 10); c.fill()
        text(c, "FOLLOW HOW ON EARTH", 0, -20, 66, col=WHITE); text(c, sub, 0, 64, min(42, 42 * 880 / text_w(c, sub, 42)), col=SUN); c.restore()


def s8(c, t, d):   # M "How on Earth? Follow How On Earth for more. Next: the canyon with zero dinosaurs."
    TF = wt(8, "follow") - 0.12; TN = wt(8, "next") - 0.12; TC = wt(8, "canyon") - 0.12; TZ = wt(8, "zero") - 0.12
    if t < TN:
        ph(c, HARBOUR, t, TN, 1.0, 1.1, (0.55, 0.45), (0.6, 0.4), vign=0.2)
        drawing(c, W / 2 + 160, 1000, 760, t, surf=GHOST_S, alpha=0.55, fire=0.9, beams=0.8)
        if t < TF:
            for s_, yy, key, col in (("HOW", 560, "how", WHITE), ("ON", 720, "on", WHITE), ("EARTH?", 910, "earth", SUN)):
                if t > wt(8, key) - 0.06: text(c, s_, W / 2, yy, 170 if s_ != "ON" else 130, col=col, stroke=24)
        else: follow_card(c, 760, t - TF, "A NEW WONDER EVERY DAY")
        src(c, "Alexandria harbour · Photo: maryaamelsadek / Pixabay"); series_bug(c)
    else:
        tt = t - TN; ph(c, CANYON, tt, d - TN, 1.0, 1.1, (0.5, 0.5), (0.5, 0.6), vign=0.15)
        ribbon(c, "NEXT", W / 2, 430, 66, tt, bg=SUN, fg=INK)
        if t > TC: pill(c, "THE CANYON WITH...", W / 2, 560, 60, t - TC, bgc=INK, fg=WHITE)
        if t > TZ: stamp(c, "ZERO DINOSAURS", W / 2 - 10, 1150, t - TZ, col=RED, size=100, ang=-0.04)
        src(c, "Grand Canyon · Photo: TemperateSage / Pixabay")


def s_end(c, t, d):   # same framing as frame 0 -> loops
    parchment(c, 0, t); drawing(c, W / 2 + 40, 1520, 1250, t, fire=1.0, beams=0.8)
    ribbon(c, "AN ANCIENT WONDER...", W / 2, 400, 74, 2, bg=INK, fg=WHITE)
    ribbon(c, "NOW UNDER A CASTLE?!", W / 2, 515, 88, 2, bg=SUN, fg=INK)
    follow_card(c, 1170, t + 0.1, "NEXT: THE CANYON WITH ZERO DINOSAURS"); series_bug(c)
    src(c, "Drawing: H. Thiersch, 1909 reconstruction (public domain)")


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s_end]
SD = 0.34


def beam_sweep(c, t):
    """look v33 transition: a warm lighthouse beam sweeps left -> right across the cut (bright, never black)"""
    q = t / SD; x = lerp(-500, W + 500, ease(q)); a = math.sin(math.pi * min(1, q))
    g = cairo.LinearGradient(x - 420, 0, x + 420, 0)
    for o, al in ((0, 0), (0.35, 0.55 * a), (0.5, 0.95 * a), (0.65, 0.55 * a), (1, 0)): g.add_color_stop_rgba(o, 1, 0.93, 0.68, al)
    c.save(); c.set_source(g); c.move_to(x - 300, 0); c.line_to(x + 140, 0); c.line_to(x + 300, H); c.line_to(x - 140, H); c.close_path(); c.fill(); c.restore()


def frame(c, gt, surf):
    i = max((j for j in range(len(STARTS)) if STARTS[j] <= gt + 1e-9), key=lambda j: STARTS[j]); t = gt - STARTS[i]; d = DURS[i]
    c.set_source_rgb(*INK); c.paint(); SCENES[i](c, t, d)
    if i > 0 and t < SD and i in (1, 3, 5, 7, 9): beam_sweep(c, t)
    elif i > 0 and t < 0.22: wipe(c, t, col=SUN)
    badge(c, gt)
    if i < NL:
        lt = t - (PRE if i == 0 else 0)
        if lt >= 0:
            spk = meta[i]["speaker"]
            if FIRST.get(spk) == i: flat.name_tag(c, spk, lt + 0.2)
            captions(c, meta[i]["cap"], meta[i]["dur"], lt, speaker=spk, words=meta[i].get("words"))


def events():
    s = STARTS; p = PRE; ev = [("whoosh", s[k] + 0.05) for k in (2, 4, 6, 8)] + [("swipe", s[k]) for k in (1, 3, 5, 7, 9)]
    ev += [("roar", 0.0), ("pop", p + wt(0, "tall")), ("pop", p + wt(0, "bright")), ("ding", p + wt(0, "guided")), ("boom", p + wt(0, "now")), ("thunk", p + wt(0, "under"))]
    ev += [("match", s[1] + .1), ("pop", s[1] + wt(1, "bright")), ("pop", s[1] + wt(1, "always")), ("ding", s[1] + wt(1, "always") + .4), ("scratch", s[1] + wt(1, "ex"))]
    ev += [("pop", s[2] + .1), ("pop", s[2] + .3)] + [("tick", s[2] + wt(2, "hundred") - .2 + .09 * j) for j in range(10)] + [("roar", s[2] + wt(2, "fire")), ("boom", s[2] + wt(2, "fire"))]
    ev += [("thunder", s[3] + wt(3, "earthquakes")), ("crack", s[3] + wt(3, "knocked")), ("thunk", s[3] + wt(3, "knocked") + .8), ("pop", s[3] + wt(3, "sultan")), ("clank", s[3] + wt(3, "top"))]
    ev += [("scratch", s[4] + .1), ("ding", s[4] + wt(4, "all")), ("trombone", s[4] + wt(4, "zero"))]
    ev += [("splash", s[5] + .1), ("pop", s[5] + wt(5, "2025")), ("clank", s[5] + wt(5, "hauled"))] + [("tick", s[5] + wt(5, "hauled") + .1 * j) for j in range(10)] + [("splash", s[5] + wt(5, "sea")), ("thunk", s[5] + wt(5, "sea") + .1)]
    ev += [("pop", s[6] + wt(6, "digging")), ("scratch", s[6] + wt(6, "same")), ("whoosh", s[6] + wt(6, "his")), ("ding", s[6] + wt(6, "back"))]
    ev += [("bubble", s[7] + .1), ("pop", s[7] + wt(7, "seven")), ("trombone", s[7] + wt(7, "nobody"))]
    ev += [("boom", s[8] + wt(8, "how") - .05), ("pop", s[8] + wt(8, "follow") - .1), ("whoosh", s[8] + wt(8, "next") - .1), ("thunk", s[8] + wt(8, "zero") - .1), ("outro", s[9] + .15)]
    return ev


if __name__ == "__main__":
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    if sys.argv[1] == "stills":
        for x in sys.argv[3:]: frame(c, float(x), surf); surf.write_to_png(f"{sys.argv[2]}_{x}.png")
    elif sys.argv[1] == "beats":
        for i in range(NL): print(i, round(STARTS[i], 2), round(DURS[i], 2), meta[i]["cap"])
        print("TOTAL", round(TOTAL, 2))
    else:
        json.dump({"total": TOTAL, "events": sorted([e for e in events() if 0 <= e[1] < TOTAL], key=lambda e: e[1]), "voice_offset": PRE, "music_style": "arabic", "music_fade": 2.4, "hf_shelf": [5000, -4.5]}, open("events.json", "w"))
        a, b = (int(v) for v in sys.argv[2:4]) if len(sys.argv) > 3 else (0, int(math.ceil(TOTAL * FPS)))
        out = sys.argv[4] if len(sys.argv) > 4 else "video.mp4"
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for f in range(a, b): frame(c, f / FPS, surf); p.stdin.write(surf.get_data())
        p.stdin.close(); p.wait(); print("frames", a, b, "total", TOTAL)

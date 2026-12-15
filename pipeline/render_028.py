"""Video 028 — ANCIENT 7 WONDERS #1/7: the Great Pyramid of Giza (teased in 027). Posts Thu 17 Dec 2026 10:00 Sydney.
One cut, 30-45 s. Narrator DANIEL (British, dry, eleven_v4) + LAURA (short reactions). Ends on a deadpan "How on Earth?".
Facts: History.com (about 481 ft / 147 m; tallest human-made structure for more than 3,800 years; overtaken by Lincoln
Cathedral's spire, 1311, about 525 ft; blown down 1548); NatGeo (2.3 million blocks); IEEE Spectrum (Smil: ~20 years);
University of Amsterdam 2014 (right dampness halves the pulling force; tomb painting of Djehutihotep); Live Science
(172 men hauling, a person pouring water over the sand, c. 1900 BC -> about 600 years AFTER the pyramid, so "likely").
NEW LOOK v25 "papyrus": the star is a REAL 1882 engraving of the tomb painting, toned as papyrus; eng() = a camera that
flies over it, ew() maps engraving pixels to the screen, so rings / water drops / arrows stick to the drawn people.
Photos of the pyramid: only Khufu's (no smooth cap — the capped one everybody posts is Khafre's).
NEW transition: SAND SWEEP (a diagonal band of real desert sand crosses the frame). NEW sfx: "pour".
No faces for the speakers: colour-coded captions + name tags. Music "arabic" (new key/tempo).
usage (work dir with meta.json, media/):  python render_028.py stills <prefix> t1 t2 ... | beats | full [a b out]"""
import cairo, json, math, os, sys, glob, subprocess
import numpy as np
from PIL import Image, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine
from engine import *
from photo import Photo, to_ctx, blur, haze
from photo import finish as _finish
from clips import extract, Clip
import flat

Image.MAX_IMAGE_PIXELS = None
INK = hexc("1B120A"); SUN = hexc("FFC94A"); PAPY = hexc("F3E2B8"); TEAL = hexc("1FB7B0"); CORAL = hexc("F4503A")
PINK = hexc("FF6FA8"); MINT = hexc("3DDC97"); AQUA = hexc("35B6FF"); GREY = hexc("7C7468"); LAPIS = hexc("17438F")
engine.CAP_ACCENT = SUN


def finish(a, t, **kw): return _finish(haze(a, t), t, **kw)


meta = json.load(open("meta.json"))
NL = len(meta); assert NL == 9
PRE, END = 0.3, 2.6
STARTS, DURS = [], []; _t = PRE
for m in meta: STARTS.append(_t); DURS.append(m["dur"]); _t += m["dur"]
STARTS.append(_t); DURS.append(END); TOTAL = _t + END
STARTS[0] = 0.0; DURS[0] += PRE


def wt(i, key, default, nth=0):
    k = 0
    for w in meta[i]["words"]:
        x = w[0].lower().strip(".,!?'\":")
        if x == key.lower() or (len(key) > 2 and x.startswith(key.lower())):   # short keys ("a", "in") must match exactly
            if k == nth: return w[1]
            k += 1
    return default


def M(prefix): return [f for f in sorted(glob.glob(f"media/*{prefix}*")) if os.path.getsize(f) > 100][0]


HERO = Photo(M("2137982"), maxz=1.7)      # Staleybk: Khufu's pyramid, portrait
FACE = WIDE = Photo(M("2137978"), maxz=1.4)      # Staleybk: one whole face of Khufu's pyramid
BLOCKS = Photo(M("2137974"), maxz=1.5)    # Staleybk: the blocks, close
LINC = Photo(M("4799324"), maxz=1.3)      # MemoryCatcher: Lincoln Cathedral central tower
TOWN = Photo(M("8844590"), maxz=1.3)      # TimHill: Lincoln at sunset
ROCK = Photo(M("7137959"), maxz=1.4)      # ELG21: Rock of Gibraltar + strait
SANDP = Photo(M("2042738"), maxz=1.2)     # nike159: sand ripples
SANDV = Clip(extract(M("video_69307"), 4, 7, "clip_sand", crop=(1300, 0, 1215, 2160)))

flat.use_speaker_colours(engine, {"M": ("DANIEL", "deadpan narrator", SUN), "F": ("LAURA", "has questions", PINK)})
FIRST = {}
for _o, m in enumerate(meta): FIRST.setdefault(m["speaker"], _o)

# ---------------- the engraving as papyrus ----------------
def _papyrus():
    im = Image.open(M("Egipto")).convert("L").crop((0, 0, 1920, 890))
    a = np.asarray(im.resize((3840, 1780), Image.LANCZOS).filter(ImageFilter.UnsharpMask(3, 140, 2)), np.float32)
    k = np.clip((a - 70) / 130, 0, 1)[..., None]                       # 0 = ink, 1 = paper
    h, w = a.shape; rng = np.random.default_rng(5)
    n = fbm(h, w, octaves=6, seed=8, base=4); n = (n - n.mean()) / n.std()
    fib = np.repeat(rng.standard_normal((h // 3 + 1, 1)), 3, 0)[:h] * 5 + np.repeat(rng.standard_normal((1, w // 3 + 1)), 3, 1)[:, :w] * 4
    paper = np.array([232, 202, 142], np.float32) + (n * 10 + fib)[..., None] * np.array([1, .95, .8])
    out = paper * k + np.array([52, 28, 16], np.float32) * (1 - k)
    # generous papyrus margin so tall crops never run off the sheet
    big = Image.new("RGB", (w + 800, h + 4200)); pad = Image.fromarray(np.clip(paper, 0, 255).astype(np.uint8))
    for yy in range(0, h + 4200, h): 
        for xx in (0, w): big.paste(pad, (xx, yy))
    big.paste(Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)), (400, 2100))
    return big


PAP = _papyrus()
_VIEW = [0, 0, 1]


def eng(c, t, k, a, b, vign=0.45):
    """camera over the engraving. a, b = (cx, cy, height) in engraving px (1920 wide); k 0..1"""
    e = ease(min(1, max(0, k))); cx, cy, h = (lerp(p, q, e) for p, q in zip(a, b))
    w = h * W / H; s = 2.0; X = cx * s + 400; Y = cy * s + 2100
    im = PAP.resize((W, H), Image.BICUBIC, box=(X - w * s / 2, Y - h * s / 2, X + w * s / 2, Y + h * s / 2))
    to_ctx(c, _finish(np.asarray(im, np.float32), t, vign=vign))
    _VIEW[:] = [cx, cy, H / h]


def ew(x, y): cx, cy, s = _VIEW; return W / 2 + (x - cx) * s, H / 2 + (y - cy) * s


def spotlight(c, x, y, r, k, dark=0.55):
    """darken everything except a circle (the man with the jug)"""
    c.save(); c.rectangle(0, 0, W, H); c.arc(x, y, r, 0, 2 * math.pi); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    c.set_source_rgba(0.12, 0.06, 0.02, dark * k); c.fill()
    c.set_source_rgba(*AQUA, k); c.set_line_width(12); c.arc(x, y, r, 0, 2 * math.pi); c.stroke(); c.restore()


def water(c, t, n=16, x0=762, y0=580, y1=694):
    """blue drops falling from the jug along the engraved zigzag"""
    for j in range(n):
        q = (t * 1.5 + j / n) % 1; x, y = ew(x0 + 3 * math.sin(j * 2.1) + 6 * q, lerp(y0, y1, q)); r = _VIEW[2] * 3.2
        c.set_source_rgba(*AQUA, 0.95); c.move_to(x, y - 1.9 * r)
        c.curve_to(x + 1.2 * r, y - .2 * r, x + r, y + r, x, y + r); c.curve_to(x - r, y + r, x - 1.2 * r, y - .2 * r, x, y - 1.9 * r); c.fill()


pill, stamp = flat.pill, flat.stamp


def ph(c, photo, t, d, z0=1.0, z1=1.12, f0=(0.5, 0.5), f1=(0.5, 0.5), vign=0.3):
    to_ctx(c, finish(photo.kb(min(1, max(0, t) / max(d, 0.1)), z0, z1, f0, f1), t, vign=vign))


_BL = {}
def bg(c, key, photo, t, f=(0.5, 0.5), dim=0.7, z=1.0):
    if key not in _BL: _BL[key] = blur(_finish(photo.kb(0, z, z, f, f), 0), 14, dim)
    to_ctx(c, haze(_BL[key], t, amt=34).astype(np.uint8))


def series_bug(c, x=56, y=284):
    c.save(); c.translate(x, y)
    c.set_source_rgba(*INK, 0.88); rrect(c, 0, 0, 500, 60, 30); c.fill()
    c.set_source_rgb(*SUN); rrect(c, 6, 6, 388, 48, 24); c.fill()
    text(c, "ANCIENT 7 WONDERS", 200, 40, 32, col=INK); text(c, "1/7", 446, 41, 32, col=WHITE); c.restore()


def card(c, x, y, w, h, t, ang=0.0, col=PAPY, r=34):
    """papyrus card pop; returns True while it should be filled (caller restores the context)"""
    if t <= 0: return False
    k = back(min(1, t / 0.3)); c.save(); c.translate(x, y); c.rotate(ang); c.scale(k, k)
    c.set_source_rgba(0, 0, 0, 0.35); rrect(c, -w / 2 + 10, -h / 2 + 14, w, h, r); c.fill()
    c.set_source_rgb(*col); rrect(c, -w / 2, -h / 2, w, h, r); c.fill(); return True


def jug(c, x, y, s=1.0, ang=0.0):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    c.set_source_rgb(*hexc("C4602F")); c.move_to(-20, -60); c.curve_to(-60, -20, -50, 50, 0, 60); c.curve_to(50, 50, 60, -20, 20, -60); c.close_path(); c.fill()
    rrect(c, -28, -78, 56, 20, 8); c.fill()
    c.set_source_rgb(*LAPIS); c.rectangle(-45, -8, 90, 14); c.fill(); c.restore()


def crown(c, x, y, s, t):
    if t <= 0: return
    k = back(min(1, t / 0.35)); c.save(); c.translate(x, y - 16 * abs(math.sin(t * 3))); c.scale(s * k, s * k)
    c.move_to(-100, 40); c.line_to(-120, -50); c.line_to(-55, -5); c.line_to(0, -85); c.line_to(55, -5); c.line_to(120, -50); c.line_to(100, 40); c.close_path()
    c.set_source_rgb(*SUN); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    for xx, cc in ((-55, CORAL), (0, AQUA), (55, CORAL)): c.set_source_rgb(*cc); c.arc(xx, 16, 12, 0, 2 * math.pi); c.fill()
    c.restore()


def title(c, t):
    ribbon(c, "TALLEST ON EARTH FOR", W / 2, 420, 74, t, bg=INK, fg=WHITE)
    ribbon(c, "3,800 YEARS?!", W / 2, 560, 128, t, bg=SUN, fg=INK)


# ---------------- scenes ----------------
def s0(c, t, d):   # M "This pyramid was the tallest building on Earth... for three thousand eight hundred years."
    T2 = PRE + wt(0, "for", 2.6) - 0.1; TC = PRE + wt(0, "three", 3.0) - 0.1; TH = PRE + wt(0, "tallest", 1.0) - 0.1
    if t < T2:
        ph(c, HERO, t, T2, 1.75, 1.35, (0.5, 0.34), (0.5, 0.38), vign=0.2)
        k = 0.35 + 0.65 * eout(min(1, t / 0.9))          # height ruler grows beside the pyramid
        c.set_source_rgba(*INK, 0.6); rrect(c, 70, 720, 26, 480, 13); c.fill()
        c.set_source_rgb(*SUN); rrect(c, 70, 720 + 480 * (1 - k), 26, 480 * k, 13); c.fill()
        for j in range(9): c.set_source_rgb(*WHITE); c.rectangle(70, 720 + 60 * j, 46 if j % 2 == 0 else 34, 4); c.fill()
        text(c, f"{int(481 * k)} FT", 130, 780, 66, col=WHITE, align="left", stroke=12)
        title(c, 1 + t)
        if t > TH: stamp(c, "NO. 1", 800, 790, t - TH, col=CORAL, size=96, ang=0.08)
        src = "Photo: Staleybk / Pixabay · original height ≈481 ft: History.com"
    else:
        tt = t - T2
        ph(c, WIDE, tt, d - T2, 1.0, 1.2, (0.5, 0.5), (0.5, 0.42), vign=0.2)
        ribbon(c, "TALLEST ON EARTH FOR", W / 2, 430, 76, 1 + tt, bg=SUN, fg=INK)
        n = int(3800 * eout(min(1, (t - TC) / 1.35))) if t > TC else 0
        k = 1 + 0.05 * math.sin(min(1, max(0, t - TC - 1.3) / 0.3) * math.pi)
        c.save(); c.translate(W / 2, 1060); c.scale(k, k)
        c.set_source_rgba(*INK, 0.92); rrect(c, -390, -110, 780, 200, 40); c.fill()
        text(c, f"{n:,} YEARS", 0, 30, 112, col=SUN); c.restore()
        src = "Photo: Staleybk / Pixabay · more than 3,800 years: History.com"
    series_bug(c)
    source_tag(c, src, t - 0.2 if t < T2 else 1, y=1268, size=20)


def s1(c, t, d):   # F "[laughs softly] My longest relationship was a phone contract."
    TR = wt(1, "relationship", 0.65) - 0.1; TP = wt(1, "phone", 1.8) - 0.1
    bg(c, "wide", WIDE, t, (0.5, 0.5), dim=0.95, z=1.1)
    if card(c, W / 2 - 20, 760, 840, 620, t + 0.15, ang=-0.015):
        text(c, "LONGEST COMMITMENTS", 0, -225, 54, col=INK)
        for j, (lab, val, w_, col, st) in enumerate((("THE PYRAMID", "3,800 YEARS", 720, SUN, 0.05), ("ME", "24 MONTHS", 26, PINK, TR))):
            y = -130 + j * 190
            if t < st: continue
            k = eout(min(1, (t - st) / 0.45)); text(c, lab, -360, y, 40, col=GREY, align="left")
            c.set_source_rgb(*col); rrect(c, -360, y + 22, max(20, w_ * k), 64, 14); c.fill()
            text(c, val, -340 if j == 0 else -310, y + 68, 42, col=INK, align="left")
        if t > TP:
            c.set_source_rgb(*INK); rrect(c, 150, 118, 88, 160, 18); c.fill(); c.set_source_rgb(*AQUA); rrect(c, 160, 132, 68, 124, 8); c.fill()
            text(c, "PHONE PLAN", -360, 225, 46, col=CORAL, align="left"); text(c, "(it auto-renewed)", -360, 272, 34, col=GREY, align="left")
        c.restore()
    series_bug(c)
    source_tag(c, "Photo: Staleybk / Pixabay · chart = a joke (not to scale)", t - 0.2, y=1268, size=20)


def s2(c, t, d):   # M "Their likely secret weapon? [beat] [deadpan] A man with a jug."
    TM = wt(2, "a", 1.85) - 0.12; TJ = wt(2, "jug", 2.5) - 0.12
    if t < TM:
        ph(c, BLOCKS, t, TM, 1.0, 1.3, (0.5, 0.75), (0.5, 0.6), vign=0.25)
        n = 2.3 * eout(min(1, t / 0.8))
        c.set_source_rgba(*INK, 0.9); rrect(c, 120, 560, 800, 250, 40); c.fill()
        text(c, f"{n:.1f} MILLION", 520, 680, 110, col=SUN); text(c, "BLOCKS · IN ABOUT 20 YEARS", 520, 760, 46, col=WHITE)
        src = "Photo: Staleybk / Pixabay · NatGeo, IEEE Spectrum (V. Smil)"
    else:
        tt = t - TM
        eng(c, tt, tt / 0.9, (712, 560, 560), (712, 575, 430)); x, y = ew(705, 560)
        spotlight(c, x, y, 400, min(1, tt / 0.2)); water(c, t)
        stamp(c, "THIS GUY", W / 2, 420, tt - 0.05, col=LAPIS, size=110, ang=-0.05)
        if t > TJ: pop_text(c, "A JUG?!", W / 2 + 40, 1170, 150, t - TJ, col=PINK, stroke=20)
        src = "Egyptian tomb scene, c. 1900 BC · 1882 engraving (Univ. of Seville)"
    series_bug(c); source_tag(c, src, 1, y=1268, size=20)


def s3(c, t, d):   # M "Here he is, in an Egyptian tomb painting. A hundred and seventy-two men drag a giant statue... and one chap waters the sand."
    TE = wt(3, "egyptian", 1.2) - 0.1; TH = wt(3, "a", 2.6, 0) - 0.1; TS = wt(3, "seventy", 3.5) - 0.1
    TG = wt(3, "giant", 4.8) - 0.15; TO = wt(3, "one", 6.4) - 0.2; TW = wt(3, "waters", 6.9) - 0.1
    if t < TH:         # pull back from the man to the whole scene
        eng(c, t, t / 1.5, (712, 575, 430), (720, 450, 1250)); water(c, t)
        if t > TE: pill(c, "REAL TOMB PAINTING", W / 2, 440, 60, t - TE, bgc=LAPIS, fg=SUN)
    elif t < TG:       # along the rows of haulers
        tt = t - TH; eng(c, t, tt / (TG - TH), (900, 560, 820), (1640, 480, 820))
        n = int(172 * eout(min(1, tt / 1.2)))
        if card(c, W / 2, 440, 620, 190, tt, ang=-0.03, col=INK): text(c, f"{n} MEN", 0, 40, 120, col=SUN); c.restore()
        for j in range(4):
            x, y = ew(800, (292, 464, 633, 806)[j]); x2, _ = ew(1780, 0)
            c.set_source_rgba(*CORAL, 0.75 * min(1, tt * 2)); c.set_line_width(7); c.move_to(x, y); c.line_to(x2, y); c.stroke()
    elif t < TO:       # the statue
        tt = t - TG; eng(c, t, tt / (TO - TG), (470, 470, 1100), (470, 400, 820))
        pill(c, "ONE GIANT STATUE", W / 2, 440, 66, tt, bgc=CORAL, fg=WHITE)
    else:
        tt = t - TO; eng(c, t, tt / 0.5, (700, 520, 900), (715, 580, 400)); x, y = ew(705, 560)
        spotlight(c, x, y, 420, min(1, tt / 0.25)); water(c, t)
        stamp(c, "ONE CHAP", W / 2, 420, tt - 0.05, col=LAPIS, size=116, ang=0.04)
        if t > TW: pill(c, "WATERING THE SAND", W / 2, 1170, 62, t - TW, bgc=AQUA, fg=INK)
    series_bug(c)
    source_tag(c, "Tomb of Djehutihotep, c. 1900 BC · engraving 1882 · 172 men: Live Science", t, y=1268, size=20)


def s4(c, t, d):   # F "[sarcastic] Oh, every group project has that guy."
    TE = wt(4, "every", 0.7) - 0.1; TT = wt(4, "that", 1.9) - 0.15
    eng(c, t, t / d, (1250, 520, 900), (1180, 520, 800))
    if card(c, W / 2 - 20, 770, 850, 700, t - 0.02, ang=0.012, col=WHITE):
        c.set_source_rgb(*LAPIS); rrect(c, -425, -350, 850, 110, 34); c.fill(); c.rectangle(-425, -290, 850, 50); c.fill()
        text(c, "GROUP PROJECT: PYRAMID", 0, -276, 50, col=WHITE)
        rows = (("Guys 1-60", "pulling", 0.15, MINT), ("Guys 61-120", "pulling", 0.35, MINT), ("Guys 121-172", "still pulling", TE, MINT), ("Jug guy", "\"hydration lead\"", TT, AQUA))
        for j, (a, b, st, col) in enumerate(rows):
            if t < st: continue
            q = ease((t - st) / 0.2); y = -170 + j * 130
            if j == 3: c.set_source_rgba(*SUN, 0.35 + 0.15 * math.sin(t * 9)); rrect(c, -405, y - 58, 810, 118, 22); c.fill()
            c.set_source_rgba(*col, q); c.arc(-355, y, 30, 0, 2 * math.pi); c.fill()
            if j == 3: jug(c, -355, y + 2, 0.36, 0.3)
            text(c, a, -305, y + 16, 46, col=INK, align="left", alpha=q); text(c, b, 395, y + 15, 40, col=GREY if j < 3 else CORAL, align="right", alpha=q)
        c.restore()
    if t > TT + 0.25: stamp(c, "THAT GUY", 720, 1190, t - TT - 0.25, col=PINK, size=84, ang=-0.07)
    series_bug(c); source_tag(c, "1882 engraving (Univ. of Seville) · job titles = a joke", 1, y=1268, size=20)


def sledge(c, x, y, s, push, mound, rope):
    """block on a wooden sledge; mound 0..1 = the sand heap that builds up in front on DRY sand"""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgb(*hexc("D9B878")); c.move_to(120, 0); c.curve_to(160, -95 * mound, 215, -95 * mound, 270, 0); c.close_path(); c.fill()
    c.set_source_rgb(*hexc("7A4A22")); c.move_to(-150, -22); c.line_to(130, -22); c.curve_to(160, -22, 165, -50, 178, -58); c.line_to(150, 0); c.line_to(-150, 0); c.close_path(); c.fill()
    g = cairo.LinearGradient(0, -190, 0, -22); g.add_color_stop_rgb(0, *hexc("F1DDB0")); g.add_color_stop_rgb(1, *hexc("C49A5C"))
    c.set_source(g); c.rectangle(-120, -190, 220, 168); c.fill(); c.set_source_rgba(*INK, 0.6); c.set_line_width(5); c.rectangle(-120, -190, 220, 168); c.stroke()
    c.set_source_rgb(*INK); c.set_line_width(7); c.move_to(165, -45); c.line_to(165 + rope, -75); c.stroke(); c.restore()


def s5(c, t, d):   # M "Physicists tested it. Damp sand halves the effort. [beat] [deadpan] So he did half the work."
    TD = wt(5, "damp", 1.9) - 0.15; TH = wt(5, "halves", 2.3) - 0.1; TS = wt(5, "so", 4.3) - 0.15; THf = wt(5, "half", 4.74) - 0.1
    if t < TS:
        to_ctx(c, finish(SANDV.at(t).astype(np.float32), t, vign=0.25))
        wet = eout(min(1, max(0, t - TD) / 0.5))
        for j, (lab, y, col) in enumerate((("DRY SAND", 690, SUN), ("DAMP SAND", 1040, AQUA))):
            a = 1.0 if j == 0 else wet
            if a <= 0.01: continue
            dx = 12 * math.sin(t * 17) if j == 0 else 140 * ease((t - TD) / 1.8)
            c.save(); c.translate(0 if j == 0 else (1 - a) * W, 0)
            c.set_source_rgba(*INK, 0.82); rrect(c, 60, y - 250, 860, 330, 34); c.fill()
            c.set_source_rgb(*(hexc("E3BE7A") if j == 0 else hexc("9A6B38"))); rrect(c, 84, y - 12, 812, 68, 18); c.fill()
            sledge(c, 290 + dx, y - 8, 0.92, 0, 1.0 if j == 0 else 0.0, 110)
            text(c, lab, 880, y - 196, 40, col=col, align="right")
            full = 1.0 if j == 0 else (lerp(1, 0.5, ease((t - TH) / 0.5)) if t > TH else 1.0)
            c.set_source_rgba(1, 1, 1, 0.2); rrect(c, 560, y - 150, 320, 46, 23); c.fill()
            c.set_source_rgb(*(CORAL if j == 0 else MINT)); rrect(c, 560, y - 150, 320 * full, 46, 23); c.fill()
            text(c, f"PULL {int(round(full * 100))}%", 880, y - 52, 46, col=WHITE, align="right"); c.restore()
        if t > TH + 0.25: stamp(c, "HALF THE EFFORT", W / 2 - 20, 1178, t - TH - 0.25, col=MINT, fg=INK, size=84, ang=-0.04)
        pill(c, "PHYSICS LAB, 2014", W / 2, 400, 46, t, bgc=LAPIS, fg=WHITE) if t < 9 else None
        src = "Univ. of Amsterdam, 2014 · Video: JustYøu / Pixabay"
    else:
        tt = t - TS; eng(c, t, tt / 1.4, (1150, 560, 900), (712, 575, 480)); x, y = ew(705, 560); water(c, t)
        if tt > 0.8: spotlight(c, x, y, 380, min(1, (tt - 0.8) / 0.25), dark=0.45)
        if t > THf - 0.35 and card(c, W / 2, 470, 860, 270, t - THf + 0.35, ang=-0.02, col=INK):
            k = eout(min(1, (t - THf + 0.2) / 0.5))
            for lab, yy, col in (("172 GUYS", -60, CORAL), ("JUG GUY", 55, AQUA)):
                text(c, lab, -390, yy + 16, 46, col=WHITE, align="left"); c.set_source_rgb(*col); rrect(c, -110, yy - 32, 370 * k, 62, 16); c.fill()
                text(c, f"{int(50 * k)}%", 395, yy + 18, 54, col=col, align="right")
            c.restore()
        if t > THf + 0.35: stamp(c, "EMPLOYEE OF THE MONTH", W / 2, 1170, t - THf - 0.35, col=SUN, fg=INK, size=62, ang=0.03)
        src = "1882 engraving (Univ. of Seville) · scoreboard = our joke"
    series_bug(c); source_tag(c, src, 1, y=1268, size=20)


def s6(c, t, d):   # M "[dramatic] And who finally took her crown? [beat] [deadpan] A cathedral... in Lincoln."
    TT = wt(6, "took", 0.9) - 0.1; TA = wt(6, "a", 1.8) - 0.12; TI = wt(6, "in", 2.8) - 0.1
    if t < TA:
        ph(c, HERO, t, TA, 1.35, 1.2, (0.5, 0.45), (0.5, 0.5), vign=0.25)
        fly = ease(max(0, t - TT) / 0.8); crown(c, W / 2 + 560 * fly, 560 - 260 * fly, 1.15, t + 0.2)
        pill(c, "THE CHAMPION · SINCE c. 2530 BC", W / 2, 400, 48, t, bgc=INK, fg=SUN)
        src = "Photo: Staleybk / Pixabay · dates: History.com"
    else:
        tt = t - TA; ph(c, LINC, tt, d - TA, 1.0, 1.06, (0.5, 0.55), (0.5, 0.52), vign=0.2)
        k = eout(min(1, tt / 0.7))            # the lost spire, dashed, on top of today's central tower (tower top ~ x .50)
        x0, yb = W * 0.50, 760; top = yb - 350 * k
        c.save(); c.set_source_rgba(*SUN, 0.22); c.move_to(x0 - 115, yb); c.line_to(x0, top); c.line_to(x0 + 115, yb); c.close_path(); c.fill_preserve()
        c.set_source_rgb(*SUN); c.set_line_width(9); c.set_dash([26, 16], -t * 40); c.stroke(); c.restore()
        if tt > 0.5: crown(c, x0, top - 18, 0.42, tt - 0.5)
        pill(c, "1311 · SPIRE ≈525 FT", 700, 900, 50, tt - 0.25, bgc=INK, fg=SUN)
        if t > TI: stamp(c, "LINCOLN, ENGLAND", W / 2 - 20, 1120, t - TI, col=LAPIS, size=92, ang=-0.04)
        src = "Photo: MemoryCatcher / Pixabay · spire blew down in 1548: History.com"
    series_bug(c); source_tag(c, src, 1, y=1268, size=20)


def s7(c, t, d):   # F "[surprised] She got dumped for a guy called Lincoln?!"
    TD = wt(7, "dumped", 0.46) - 0.1; TL = wt(7, "lincoln", 1.64) - 0.1
    ph(c, TOWN, t, d, 1.0, 1.12, (0.6, 0.5), (0.62, 0.45), vign=0.3)
    if card(c, W / 2 - 20, 730, 820, 620, t + 0.1, ang=-0.012, col=WHITE):
        c.set_source_rgb(*hexc("E9E4DA")); rrect(c, -410, -310, 820, 100, 34); c.fill()
        text(c, "PYRAMID", 0, -242, 46, col=INK)
        c.set_source_rgb(*hexc("E6E6EC")); rrect(c, -380, -170, 560, 104, 40); c.fill(); text(c, "we need to talk", -345, -104, 50, col=INK, align="left")
        if t > TD: c.set_source_rgb(*AQUA); rrect(c, -20, -36, 390, 104, 40); c.fill(); text(c, "after 3,800 yrs?", 345, 28, 44, col=WHITE, align="right")
        if t > TD + 0.6: c.set_source_rgb(*hexc("E6E6EC")); rrect(c, -380, 98, 700, 170, 40); c.fill(); text(c, "it's not you.", -345, 160, 48, col=INK, align="left"); text(c, "it's the extra 44 feet", -345, 225, 52, col=CORAL, align="left")
        c.restore()
    if t > TL: stamp(c, "DUMPED FOR LINCOLN", W / 2 - 10, 1140, t - TL, col=PINK, size=78, ang=-0.05)
    series_bug(c); source_tag(c, "Photo: TimHill / Pixabay · 525 − 481 = 44 ft · chat = a joke", 1, y=1268, size=20)


def follow_card(c, y, t, sub):
    if card(c, W / 2, y, 900, 250, t, col=INK):
        c.set_source_rgb(*SUN); rrect(c, -450, 105, 900, 20, 10); c.fill()
        text(c, "FOLLOW HOW ON EARTH", 0, -20, 64, col=WHITE); text(c, sub, 0, 62, 40, col=SUN); c.restore()


def plug(c, x, y, s, t):
    """bath plug on a chain, lowered into the strait"""
    c.save(); c.translate(x, y); c.scale(s, s); c.set_source_rgb(*hexc("DADFE6")); c.set_line_width(9)
    for j in range(16): c.arc(0, -90 - j * 34, 14, 0, 2 * math.pi); c.stroke()
    c.set_source_rgb(*hexc("20242C")); c.move_to(-130, -40); c.line_to(130, -40); c.line_to(95, 60); c.line_to(-95, 60); c.close_path(); c.fill()
    c.set_source_rgb(*hexc("3A404C")); c.save(); c.translate(0, -40); c.scale(1, 0.28); c.arc(0, 0, 130, 0, 2 * math.pi); c.restore(); c.fill()
    c.set_source_rgb(*hexc("DADFE6")); c.arc(0, -62, 26, 0, 2 * math.pi); c.set_line_width(10); c.stroke(); c.restore()


def s8(c, t, d):   # M "[deadpan] How on Earth? [beat] Follow How On Earth for more. Next: what if you plugged the Mediterranean? It's happened before."
    TF = wt(8, "follow", 1.56) - 0.12; TN = wt(8, "next", 3.44) - 0.12; TP = wt(8, "plugged", 4.4) - 0.1; TI = wt(8, "it's", 6.07) - 0.1
    if t < TF:
        ph(c, HERO, t, TF, 1.0, 1.06, (0.5, 0.5), (0.5, 0.5), vign=0.3)
        for s_, yy, key, dft, col in (("HOW", 520, "how", .18, WHITE), ("ON", 680, "on", .34, WHITE), ("EARTH?", 870, "earth", .58, SUN)):
            if t > wt(8, key, dft) - 0.06: text(c, s_, W / 2, yy, 170 if s_ != "ON" else 130, col=col, stroke=22)
        src = "Photo: Staleybk / Pixabay"
    elif t < TN:
        ph(c, WIDE, t - TF, TN - TF, 1.2, 1.05, (0.5, 0.45), (0.5, 0.5), vign=0.2)
        follow_card(c, 760, t - TF, "A NEW WONDER EVERY DAY"); src = "Photo: Staleybk / Pixabay"
    else:
        tt = t - TN; ph(c, ROCK, tt, d - TN, 1.0, 1.12, (0.4, 0.5), (0.35, 0.52), vign=0.2)
        if t > TP: plug(c, 380, lerp(300, 930, eout((t - TP) / 0.7)), 1.15, t)
        ribbon(c, "WHAT IF...", W / 2, 430, 96, tt, bg=SUN, fg=INK)
        if t > TP:
            pill(c, "YOU PLUGGED THE MEDITERRANEAN?", W / 2, 560, 50, t - TP, bgc=INK, fg=WHITE)
        if t > TI: stamp(c, "IT'S HAPPENED BEFORE", W / 2, 1140, t - TI, col=CORAL, size=78, ang=-0.04)
        src = "Photo: ELG21 / Pixabay · Strait of Gibraltar"
    if t < TN: series_bug(c)
    source_tag(c, src, 1, y=1268, size=20)


def s_end(c, t, d):   # same framing as frame 0 -> loops
    ph(c, HERO, t, d, 1.62, 1.75, (0.5, 0.36), (0.5, 0.34), vign=0.2)
    title(c, 2)
    follow_card(c, 900, t + 0.1, "NEXT: PLUG THE MEDITERRANEAN?"); series_bug(c)
    source_tag(c, "Photo: Staleybk / Pixabay", 1, y=1268, size=20)


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s_end]
SD = 0.36
_SAND = None


def sand_sweep(c, t):
    """look v25 transition: a diagonal band of real desert sand (with loose grains) sweeps across the cut"""
    global _SAND
    if _SAND is None: _SAND = to_surface(_finish(SANDP.kb(0, 1, 1), 0, vign=0).astype(np.float32) / 255)
    q = t / SD; x0 = lerp(-900, W + 500, q); bw = 620 * math.sin(math.pi * min(1, q)) + 60
    c.save(); c.move_to(x0, 0); c.line_to(x0 + bw, 0); c.line_to(x0 + bw - 420 + 420, H); c.line_to(x0 - 420 + 420, H)
    c.new_path(); c.move_to(x0 + 260, 0); c.line_to(x0 + 260 + bw, 0); c.line_to(x0 + bw - 160, H); c.line_to(x0 - 160, H); c.close_path()
    c.set_source_surface(_SAND, 0, 0); c.fill()
    rng = np.random.default_rng(int(t * 60)); c.set_source_rgba(*hexc("F0B25E"), 0.9)
    for _ in range(170):
        y = rng.uniform(0, H); e = x0 + 260 - 420 * y / H; x = e + (rng.uniform(-170, 0) if rng.random() < .6 else bw + rng.uniform(0, 110))
        c.arc(x, y, rng.uniform(2, 7), 0, 2 * math.pi); c.fill()
    c.restore()


def frame(c, gt, surf):
    i = max((j for j in range(len(STARTS)) if STARTS[j] <= gt + 1e-9), key=lambda j: STARTS[j])
    t = gt - STARTS[i]; d = DURS[i]
    c.set_source_rgb(*INK); c.paint()
    SCENES[i](c, t, d)
    if i > 0 and t < SD: sand_sweep(c, t)
    badge(c, gt)
    if i < NL:
        lt = t - (PRE if i == 0 else 0)
        if lt >= 0:
            spk = meta[i]["speaker"]
            if FIRST.get(spk) == i: flat.name_tag(c, spk, lt + 0.2)
            captions(c, meta[i]["cap"], meta[i]["dur"], lt, speaker=spk, words=meta[i].get("words"))


def events():
    s = STARTS; p = PRE
    ev = [("swipe", s[k]) for k in range(1, 10)]
    ev += [("pop", 0.05), ("thunk", p + wt(0, "tallest", 1.0)), ("whoosh", p + wt(0, "for", 2.6) - 0.1)] + [("tick", p + wt(0, "three", 3.0) + 0.11 * j) for j in range(11)]
    ev += [("pop", s[1] + wt(1, "relationship", .65)), ("ding", s[1] + wt(1, "phone", 1.8) - 0.1)]
    ev += [("boom", s[2] + 0.1), ("thunk", s[2] + wt(2, "a", 1.85) - 0.1), ("pour", s[2] + wt(2, "jug", 2.5) + 0.25)]
    ev += [("pop", s[3] + wt(3, "egyptian", 1.2))] + [("tick", s[3] + wt(3, "a", 2.6) + 0.1 * j) for j in range(10)]
    ev += [("boom", s[3] + wt(3, "giant", 4.8)), ("thunk", s[3] + wt(3, "one", 6.4) - 0.15), ("pour", s[3] + wt(3, "waters", 6.9))]
    ev += [("pop", s[4] + 0.15), ("pop", s[4] + 0.35), ("pop", s[4] + wt(4, "every", .7)), ("ding", s[4] + wt(4, "that", 1.9) - .1)]
    ev += [("clank", s[5] + 0.35), ("pour", s[5] + wt(5, "damp", 1.9) - 0.1), ("thunk", s[5] + wt(5, "halves", 2.3) + 0.2), ("pop", s[5] + wt(5, "half", 4.7) - 0.3), ("match", s[5] + wt(5, "work", 5.2) + 0.3)]
    ev += [("pop", s[6] + 0.1), ("whoosh", s[6] + wt(6, "took", .9)), ("thunk", s[6] + wt(6, "in", 2.8))]
    ev += [("pop", s[7] + wt(7, "dumped", .46)), ("pop", s[7] + wt(7, "dumped", .46) + 0.6), ("scratch", s[7] + wt(7, "lincoln", 1.64) - 0.45)]
    ev += [("pop", s[8] + wt(8, "follow", 1.56)), ("whoosh", s[8] + wt(8, "next", 3.4) - .1), ("bubble", s[8] + wt(8, "plugged", 4.4) + .5), ("boom", s[8] + wt(8, "it's", 6.07) - .1), ("outro", s[9] + 0.15)]
    return ev


if __name__ == "__main__":
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    if sys.argv[1] == "stills":
        for x in sys.argv[3:]: frame(c, float(x), surf); surf.write_to_png(f"{sys.argv[2]}_{x}.png")
    elif sys.argv[1] == "beats":
        for i in range(NL): print(i, round(STARTS[i], 2), round(DURS[i], 2), meta[i]["cap"])
        print("TOTAL", round(TOTAL, 2))
    else:
        json.dump({"total": TOTAL, "events": [e for e in events() if 0 <= e[1] < TOTAL], "voice_offset": PRE, "music_style": "arabic", "music_fade": 2.4}, open("events.json", "w"))
        a, b = (int(v) for v in sys.argv[2:4]) if len(sys.argv) > 3 else (0, int(math.ceil(TOTAL * FPS)))
        out = sys.argv[4] if len(sys.argv) > 4 else "video.mp4"
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for f in range(a, b): frame(c, f / FPS, surf); p.stdin.write(surf.get_data())
        p.stdin.close(); p.wait(); print("frames", a, b, "total", TOTAL)

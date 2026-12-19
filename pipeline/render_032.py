"""Video 032 — ANCIENT 7 WONDERS #3/7: the Hanging Gardens of Babylon, "the world wonder that might be in the wrong city"
(teased in 031). Posts Mon 21 Dec 2026 10:00 Sydney. One cut (~43 s). Narrator HUGH (Scottish storyteller, eleven_v4)
+ LAURA (American, reactions). Opening: FACT-FIRST (031 was relatable).
RELATABLE running gag: the boyfriend who "lives in Canada" -> no photos together -> "it's long distance" -> "that's my type".
Facts: script_032.json note (OUP / Stephanie Dalley, Oxford; Nineveh -> Babylon ~440 km).
NEW LOOK v29 "lapis & garden": lapis-blue + garden-green palette, real 19th-c. prints + the real Nineveh garden relief (CC0),
a NEW real satellite map (pipeline/mesomap.py: NASA GIBS Blue Marble tiles, any region) with a route that draws itself,
a drawn Archimedes-type screw lifting water, chat bubbles + a dating-profile card for the running gag.
NEW transition: VINES (a curtain of leafy vines drops across the cut and swings away).
usage (work dir with meta.json, media/, ../map/):  python render_032.py stills <prefix> t1 t2 ... | beats | full [a b out]"""
import cairo, json, math, os, sys, glob, subprocess
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine
from engine import *
from photo import Photo, to_ctx, blur, haze
from photo import finish as _finish
from clips import extract, Clip
from mesomap import MesoMap
import flat

Image.MAX_IMAGE_PIXELS = None
INK = hexc("0E1830"); LAPIS = hexc("2D5BD3"); SKY = hexc("6FB8FF"); LEAF = hexc("3DBE6E"); LIME = hexc("B6F36B")
SUN = hexc("FFC94A"); CORAL = hexc("FF5A4D"); PINK = hexc("FF7AB6"); GREY = hexc("7B8794"); SAND = hexc("E9D3A6")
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
    raise KeyError(f"wt: word '{key}' not in line {i}")


def M(p): return [f for f in sorted(glob.glob(f"media/*{p}*")) if os.path.isfile(f) and os.path.getsize(f) > 100][0]


WELL = Photo(M("Wellcome"), maxz=1.15)                     # Wellcome Collection CC BY 4.0: Babylon + the hanging gardens (print)
HGP = M("Hanging_Gardens_of_Babylon")                       # 19th-c. print (PD)
RELIEF = Photo(M("41061723220"), maxz=1.12)                 # Gary Todd CC0: Nineveh garden relief, North Palace, 645-635 BC
RUINS = M("80384")                                          # 12019 / Pixabay: Babylon ruins, Hillah
LION = M("4188048")                                         # falco / Pixabay: Ishtar Gate lion (Pergamon Museum)
PHONE = Clip(extract(M("video_202987"), 2.0, 6, "clip_phone", crop=(1300, 0, 1215, 2160)))   # Natures_Embrace: hands texting
GARD = Clip(extract(M("video_126231"), 4.0, 6, "clip_gard", crop=(660, 0, 608, 1080)))     # Matthias_Groeneveld: garden aqueduct, Madeira
SEA = Clip(extract(M("video_160767"), 1.0, 7, "clip_sea", crop=(1300, 0, 1215, 2160)))       # CREY_zz: ocean from above
MAP = MesoMap("../map", 38, 27.5, 50, 41)
pill, stamp = flat.pill, flat.stamp
BAB = (44.42, 32.54); NIN = (43.15, 36.36)
V_BAB = (44.42, 32.54, 260); V_BOTH = (43.75, 33.9, 720)

flat.use_speaker_colours(engine, {"M": ("HUGH", "storyteller", SKY), "F": ("LAURA", "has dated worse", PINK)})
FIRST = {}
for _o, m in enumerate(meta): FIRST.setdefault(m["speaker"], _o)


def lerpv(a, b, k): q = ease(min(1, max(0, k))); return tuple(lerp(x, y, q) for x, y in zip(a, b))


def mapf(c, t, v, vign=0.2): to_ctx(c, finish(MAP.frame(*v, t), t, vign=vign))


def ph(c, photo, t, d, z0=1.0, z1=1.12, f0=(0.5, 0.5), f1=(0.5, 0.5), vign=0.25, **kw):
    k = min(1, max(0, t) / max(d, 0.1)); to_ctx(c, finish(photo.kb(k, z0, z1, f0, f1), t, vign=vign, **kw))


def clip(c, cl, t, vign=0.15): to_ctx(c, finish(cl.at(t).astype(np.float32), t, vign=vign))


_BG = {}
def blurbg(c, path, t):
    """a small landscape photo fills the 9:16 frame as a blurred, slowly drifting backdrop (no flat bands)"""
    if path not in _BG: _BG[path] = Photo(path, maxz=1.3)
    a = _BG[path].kb(min(1, t / 6), 1.0, 1.1); to_ctx(c, finish(blur(a.astype(np.uint8), 18, 0.62).astype(np.float32), t, vign=0.2))


def series_bug(c, x=56, y=284):
    c.save(); c.translate(x, y); c.set_source_rgba(*INK, 0.9); rrect(c, 0, 0, 470, 60, 30); c.fill()
    c.set_source_rgb(*SUN); rrect(c, 6, 6, 362, 48, 24); c.fill()
    text(c, "ANCIENT 7 WONDERS", 187, 41, 30, col=INK); text(c, "3/7", 418, 42, 34, col=WHITE); c.restore()


def title(c, t):
    ribbon(c, "THE WORLD WONDER", W / 2, 440, 76, t, bg=INK, fg=WHITE)
    ribbon(c, "NOBODY CAN FIND", W / 2, 565, 92, t, bg=LEAF, fg=INK)


def card(c, x, y, w, h, t, ang=0.0, col=WHITE, r=34):
    if t <= 0: return False
    k = back(min(1, t / 0.3)); c.save(); c.translate(x, y); c.rotate(ang); c.scale(k, k)
    c.set_source_rgba(0, 0, 0, 0.35); rrect(c, -w / 2 + 10, -h / 2 + 14, w, h, r); c.fill()
    c.set_source_rgb(*col); rrect(c, -w / 2, -h / 2, w, h, r); c.fill(); return True


def bubble(c, s, x, y, t, right=False, col=WHITE, fg=INK, size=46, maxw=720):
    """chat bubble that pops in (own design, no app branding)"""
    if t <= 0: return
    k = back(min(1, t / 0.25)); w = min(maxw, text_w(c, s, size) + 70); size = min(size, size * (maxw - 70) / max(1, text_w(c, s, size)))
    h = size * 1.9; c.save(); c.translate(x, y); c.scale(k, k)
    c.set_source_rgba(0, 0, 0, 0.3); rrect(c, -w / 2 + 6, -h / 2 + 8, w, h, h / 2.2); c.fill()
    c.set_source_rgb(*col); rrect(c, -w / 2, -h / 2, w, h, h / 2.2); c.fill()
    tx = w / 2 - 30 if right else -w / 2 + 30
    c.move_to(tx, h / 2 - 10); c.line_to(tx + (24 if right else -24), h / 2 + 22); c.line_to(tx + (-30 if right else 30), h / 2 - 4); c.close_path(); c.fill()
    text(c, s, 0, size * 0.36, size, col=fg); c.restore()


def heart(c, x, y, s, col=CORAL, broken=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for side in (-1, 1):
        c.save(); c.translate(side * broken * 14, broken * 6); c.rotate(side * broken * 0.25)
        c.move_to(0, 30); c.curve_to(side * -10, 18, side * -46, -2, side * -46, -22); c.curve_to(side * -46, -44, side * -22, -52, 0, -30)
        if broken > 0: c.line_to(side * 6, -12); c.line_to(side * -4, 4); c.line_to(side * 4, 18)
        c.close_path(); c.set_source_rgb(*col); c.fill(); c.restore()
    c.restore()


def pin(c, x, y, t, col, lab, ly=-110, size=46):
    if t <= 0: return
    k = back(min(1, t / 0.3)); c.save(); c.translate(x, y); c.scale(k, k)
    c.set_source_rgba(0, 0, 0, 0.35); c.arc(4, 6, 26, 0, 2 * math.pi); c.fill()
    for cc, r in ((INK, 30), (col, 20), (WHITE, 7)): c.set_source_rgb(*cc); c.arc(0, 0, r, 0, 2 * math.pi); c.fill()
    for j in range(2):
        q = (t * 0.9 + j / 2) % 1; c.set_source_rgba(*col, 0.7 * (1 - q)); c.set_line_width(5); c.arc(0, 0, 36 + 70 * q, 0, 2 * math.pi); c.stroke()
    c.restore(); pill(c, lab, x, y + ly, size, t - 0.1, bgc=INK, fg=col)


def src(c, s): source_tag(c, s, 1, y=1268, size=20)


MAPSRC = "Map: NASA Blue Marble (public domain)"


# ---------------- scenes ----------------
def s0(c, t, d):   # M "[dramatic] It's one of the Seven Wonders of the World... and nobody has ever found a trace of it in Babylon."
    TN = PRE + wt(0, "nobody") - 0.15; TT = PRE + wt(0, "trace") - 0.1; TB = PRE + wt(0, "babylon") - 0.1
    if t < TN:      # frame 1 = the wonder itself (a 19th-c. imagining) + the claim
        ph(c, WELL, t, TN + 1, 1.3, 1.18, (0.5, 0.74), (0.5, 0.7), vign=0.2); title(c, 1 + t)
        if t > PRE + wt(0, "seven") - 0.1: stamp(c, "1 OF THE 7 WONDERS", W / 2, 1150, t - PRE - wt(0, "seven") + 0.1, col=SUN, fg=INK, size=70, ang=0.04)
        src(c, "Print: Babylon + the hanging gardens (Wellcome Collection, CC BY 4.0)")
    else:
        tt = t - TN; blurbg(c, RUINS, tt)
        flat.proof(c, RUINS, tt, W / 2, 800, 900, ang=-0.025)
        pill(c, "BABYLON, IRAQ, TODAY", W / 2, 500, 54, tt - 0.1, bgc=INK, fg=SAND)
        if t > TT:      # a search bar that finds nothing
            if card(c, W / 2, 1120, 860, 120, t - TT, col=WHITE, r=60):
                c.set_source_rgb(*GREY); c.set_line_width(7); c.arc(-370, -4, 22, 0, 2 * math.pi); c.stroke(); c.move_to(-354, 12); c.line_to(-336, 30); c.stroke()
                s_ = "hanging gardens"[:int(min(1, (t - TT) / 0.6) * 15)]
                text(c, s_, -320, 16, 44, col=INK, align="left"); c.restore()
        if t > TB + 0.2: stamp(c, "0 RESULTS", W / 2 + 10, 1000, t - TB - 0.2, col=CORAL, size=96, ang=-0.05)
        src(c, "Photo: 12019 / Pixabay")
    series_bug(c)


def s1(c, t, d):   # F "[sarcastic] Oh, so it's the boyfriend who lives in Canada."
    TB = wt(1, "boyfriend") - 0.1; TC = wt(1, "canada") - 0.1
    a = PHONE.at(t).astype(np.float32); g = np.clip((np.arange(H) - 1250) / 670, 0, 1)[:, None, None]
    a = a * (1 + 1.3 * g) + g * np.array([60, 28, 48])          # 2026-12-19: lift the dark bottom of the clip (edge-band check)
    to_ctx(c, finish(a, t, vign=0.0))
    bubble(c, "is your boyfriend real??", W / 2 - 120, 560, t - 0.05, col=WHITE)
    if t > TB: bubble(c, "yes!! he just lives in Canada", W / 2 + 70, 740, t - TB, right=True, col=PINK, fg=WHITE)
    if t > TC + 0.25: stamp(c, "NEVER MET HIM", W / 2, 1110, t - TC - 0.25, col=INK, fg=PINK, size=92, ang=-0.05)
    series_bug(c); src(c, "Video: Natures_Embrace / Pixabay · chat = a joke")


def s2(c, t, d):   # M "Herodotus described Babylon in detail... and never once mentioned a garden."
    TD = wt(2, "detail") - 0.2; TN = wt(2, "never") - 0.1; TG = wt(2, "garden") - 0.1
    blurbg(c, LION, t)
    flat.proof(c, LION, t, W / 2, 600, 860, ang=0.02)
    pill(c, "HERODOTUS, GREEK HISTORIAN, ~430 BC", W / 2, 400, 40, t - 0.1, bgc=INK, fg=SUN)
    if card(c, W / 2, 1035, 840, 330, t - TD + 0.3, ang=-0.015):
        text(c, "HIS NOTES ON BABYLON:", -380, -100, 40, col=GREY, align="left")
        for j, (s_, st) in enumerate((("HUGE WALLS", 0.0), ("THE TEMPLE", 0.35))):
            if t > TD - 0.3 + st:
                y = -30 + 70 * j; text(c, s_, -330, y + 14, 50, col=INK, align="left")
                c.set_source_rgb(*LEAF); c.set_line_width(10); c.move_to(-380, y); c.line_to(-366, y + 14); c.line_to(-344, y - 14); c.stroke()
        if t > TN:
            y = 110; text(c, "A GARDEN", -330, y + 14, 50, col=CORAL, align="left")
            c.set_source_rgb(*CORAL); c.set_line_width(10); c.move_to(-382, y - 14); c.line_to(-350, y + 14); c.move_to(-350, y - 14); c.line_to(-382, y + 14); c.stroke()
        c.restore()
    if t > TG + 0.1: stamp(c, "NOT ONE WORD", W / 2 + 30, 1240, t - TG - 0.1, col=CORAL, size=72, ang=-0.05)
    series_bug(c); src(c, "Photo: Ishtar Gate lion (Babylon), falco / Pixabay · Herodotus, Histories bk 1")


def s3(c, t, d):   # F "[laughs] Not even one photo together?"
    TP = wt(3, "photo") - 0.1
    ph(c, WELL, t + 3, d + 6, 1.3, 1.36, (0.5, 0.3), (0.52, 0.3), vign=0.3)
    k = min(1, t / 0.3)
    c.save(); c.set_source_rgba(*INK, 0.45 * k); c.paint(); c.restore()
    if card(c, W / 2, 760, 760, 760, t, ang=-0.04, col=WHITE, r=10):     # polaroid
        im = _hg_surf(); c.set_source_surface(im, -340, -340); c.paint()
        text(c, "us, apparently", 0, 330, 48, col=INK); c.restore()
    if t > TP: stamp(c, "JUST FAN ART", W / 2 + 20, 1235, t - TP, col=SUN, fg=INK, size=90, ang=0.05)
    series_bug(c); src(c, "Every picture of it was drawn centuries later · print: 19th c. (public domain)")


_HS = []
def _hg_surf():
    if not _HS:
        im = Image.open(HGP).convert("RGB"); w, h = im.size; s = min(w, h); box = ((w - s) // 2 + 40, 0, (w - s) // 2 + s - 40, s)
        _HS.append(to_surface(np.asarray(im.resize((680, 600), Image.LANCZOS, box=box), np.float32) / 255))
    return _HS[0]


def s4(c, t, d):   # M "One Oxford scholar thinks it was real... just in a different city. Nineveh. Over four hundred kilometres away."
    TR = wt(4, "real") - 0.1; TD = wt(4, "different") - 0.2; TN = wt(4, "nineveh") - 0.15; TO = wt(4, "over") - 0.1
    v = V_BAB if t < TD else lerpv(V_BAB, V_BOTH, (t - TD) / 1.4)
    mapf(c, t, v)
    bx, by = MAP.xy(*BAB, *v); nx, ny = MAP.xy(*NIN, *v)
    if t > TD + 0.3:     # route draws itself Babylon -> Nineveh
        k = eout((t - TD - 0.3) / 1.6); ex, ey = lerp(bx, nx, k), lerp(by, ny, k)
        c.set_source_rgba(*INK, 0.8); c.set_line_width(18); c.move_to(bx, by); c.line_to(ex, ey); c.stroke()
        c.set_source_rgb(*SUN); c.set_line_width(9); c.set_dash([30, 18], -t * 80); c.move_to(bx, by); c.line_to(ex, ey); c.stroke(); c.set_dash([])
    pin(c, bx, by, t + 0.2, SAND, "BABYLON", ly=110)
    if t > TN: pin(c, nx, ny, t - TN, LEAF, "NINEVEH (MOSUL TODAY)", ly=-100, size=42)
    if t < TD:
        if card(c, W / 2, 470, 860, 150, t - 0.1, col=INK):
            text(c, "STEPHANIE DALLEY, OXFORD:", 0, -18, 38, col=SUN); text(c, "\"IT WAS REAL...\"", 0, 44, 50, col=WHITE); c.restore()
    if t > TO:
        k = eout((t - TO) / 1.2)
        if card(c, W / 2, 1150, 620, 150, t - TO, col=INK):
            text(c, f"{int(440 * k)} KM", 0, 30, 96, col=SUN); c.restore()
    series_bug(c); src(c, "Theory: Stephanie Dalley (Oxford), still debated · " + MAPSRC)


def s5(c, t, d):   # F "So it's not fake. It's long distance."
    TF = wt(5, "fake") - 0.1; TL = wt(5, "long") - 0.15
    v = (43.75, 33.9, 720 - 30 * t); mapf(c, t, v)
    bx, by = MAP.xy(*BAB, *v); nx, ny = MAP.xy(*NIN, *v)
    c.set_source_rgba(*PINK, 0.95); c.set_line_width(8); c.set_dash([4, 22], -t * 60); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(bx, by); c.curve_to(bx + 300, by - 150, nx + 300, ny + 200, nx, ny); c.stroke(); c.set_dash([]); c.set_line_cap(cairo.LINE_CAP_BUTT)
    pin(c, bx, by, 1, SAND, "BABYLON", ly=110); pin(c, nx, ny, 1, LEAF, "NINEVEH", ly=-100)
    q = (bx + nx) / 2 + 240, (by + ny) / 2
    heart(c, q[0], q[1], 1.6 + 0.12 * math.sin(t * 8), col=PINK)
    if t > TF: stamp(c, "NOT FAKE", W / 2 - 160, 1040, t - TF, col=LEAF, fg=INK, size=74, ang=0.05)
    if t > TL: stamp(c, "LONG DISTANCE", W / 2 + 40, 1170, t - TL, col=PINK, size=88, ang=-0.04)
    series_bug(c); src(c, MAPSRC)


def screw(c, x, y, h, t, lift=1.0):
    """a drawn water screw (the 'Archimedes' screw) turning and lifting water up a slope"""
    c.save(); c.translate(x, y); c.rotate(-0.55)
    r = 70; L = h
    g = cairo.LinearGradient(0, -r, 0, r); g.add_color_stop_rgb(0, *hexc("E6A85C")); g.add_color_stop_rgb(0.5, *hexc("B8742E")); g.add_color_stop_rgb(1, *hexc("7A4A1C"))
    c.set_source(g); rrect(c, -L / 2, -r, L, 2 * r, 30); c.fill()          # bronze tube
    ph_ = t * 5
    c.save(); rrect(c, -L / 2, -r, L, 2 * r, 30); c.clip()
    for j in range(-9, 10):                                                   # helix flights (S-curves that travel up)
        xx = j * 46 + (ph_ * 46 / (2 * math.pi)) % 46
        c.set_source_rgb(*hexc("5A3410")); c.set_line_width(9); c.move_to(xx - 26, -r); c.curve_to(xx + 10, -r * 0.4, xx - 10, r * 0.4, xx + 26, r); c.stroke()
        c.set_source_rgba(1, 0.9, 0.6, 0.5); c.set_line_width(3); c.move_to(xx - 20, -r); c.curve_to(xx + 16, -r * 0.4, xx - 4, r * 0.4, xx + 32, r); c.stroke()
    c.restore()
    for j in range(7):                                                        # water pockets moving up
        xx = -L / 2 + ((j / 7 + t * 0.35) % 1) * L * lift
        c.set_source_rgba(*SKY, 0.9); c.arc(xx, r - 30, 22, 0, 2 * math.pi); c.fill()
    c.set_source_rgb(*INK); c.set_line_width(8); rrect(c, -L / 2, -r, L, 2 * r, 30); c.stroke()
    for j in range(10):                                                       # water pouring out of the top end
        q = (t * 1.6 + j / 10) % 1; xx = L / 2 + 10 + 60 * q; yy = -r + 40 + 260 * q * q
        c.set_source_rgba(*SKY, 0.85 * (1 - q * 0.5)); c.arc(xx, yy, 14 - 6 * q, 0, 2 * math.pi); c.fill()
    c.restore()
    g = cairo.LinearGradient(0, y + 260, 0, y + 420); g.add_color_stop_rgba(0, *SKY, 0.0); g.add_color_stop_rgba(1, *LAPIS, 0.9)
    c.set_source(g); c.rectangle(x - 420, y + 250, 420, 170); c.fill()                # the pool at the bottom
    for j in range(4):
        c.set_source_rgba(1, 1, 1, 0.5); c.set_line_width(4); yy = y + 300 + 30 * j
        c.move_to(x - 410, yy); [c.line_to(x - 410 + k * 20, yy + 6 * math.sin(k * 0.6 + t * 4 + j)) for k in range(21)]; c.stroke()
    text(c, "RIVER", x - 210, y + 400, 34, col=WHITE)
    text(c, "TERRACE", x + 300, y - 330, 34, col=LIME, stroke=8)


def s6(c, t, d):   # M "Built by a different king, Sennacherib, with giant bronze water screws... and someone else got the credit."
    TK = wt(6, "king") - 0.2; TS = wt(6, "sennacherib") - 0.1; TB = wt(6, "bronze") - 0.2; TC = wt(6, "someone") - 0.15; TCR = wt(6, "credit") - 0.15
    if t < TB:
        ph(c, RELIEF, t, TB + 1, 1.0, 1.12, (0.5, 0.35), (0.5, 0.45), vign=0.25)
        pill(c, "THE REAL NINEVEH GARDEN, CARVED IN STONE", W / 2, 440, 38, t - 0.1, bgc=INK, fg=LIME)
        if t > TS: stamp(c, "KING SENNACHERIB, ~700 BC", W / 2, 1150, t - TS, col=LEAF, fg=INK, size=62, ang=-0.03)
        src(c, "Relief: North Palace, Nineveh, c. 640 BC (British Museum) · Gary Todd, CC0")
    else:
        tt = t - TB; ph(c, RELIEF, tt + 3, d, 1.25, 1.3, (0.5, 0.7), (0.5, 0.72), vign=0.3)
        c.set_source_rgba(*INK, 0.5 * min(1, tt / 0.3)); c.paint()
        if tt > 0: screw(c, W / 2, 760, 720, tt)
        if t < TC: pill(c, "BRONZE WATER SCREWS", W / 2, 440, 60, tt, bgc=SUN, fg=INK)
        if t < TC: pill(c, "CENTURIES BEFORE ARCHIMEDES", W / 2, 1235, 46, tt - 0.5, bgc=INK, fg=SKY)
        if t > TC:
            if card(c, W / 2, 1110, 860, 200, t - TC, col=WHITE, ang=0.02):
                text(c, "CREDIT GOES TO...", 0, -30, 40, col=GREY)
                s_ = "NEBUCHADNEZZAR" if t > TCR else "SENNACHERIB"
                text(c, s_, 0, 52, 70, col=CORAL if t > TCR else LEAF)
                if t > TCR: c.set_source_rgb(*LEAF); c.set_line_width(8); c.move_to(-300, -2); c.line_to(300, -2); c.stroke(); text(c, "SENNACHERIB", 0, 8, 34, col=LEAF, alpha=0.6)
                c.restore()
        src(c, "Screws cast in bronze: Dalley / OUP · screw drawn")
    series_bug(c)


def s7(c, t, d):   # F "[sighs] Gorgeous, unavailable, and four hundred kilometres away. Yep... that's my type."
    TU = wt(7, "unavailable") - 0.1; TF = wt(7, "four") - 0.1; TY = wt(7, "type") - 0.15
    clip(c, GARD, t)
    if card(c, W / 2, 800, 780, 820, t + 0.1, ang=-0.015):
        c.save(); rrect(c, -390, -410, 780, 470, 34); c.clip(); a = RELIEF.kb(0.2, 1.0, 1.0, (0.5, 0.3), (0.5, 0.3))
        s_ = to_surface(np.asarray(Image.fromarray(a.astype(np.uint8)).resize((780, 1387)), np.float32)[300:770] / 255); c.set_source_surface(s_, -390, -410); c.paint(); c.restore()
        text(c, "HANGING GARDENS, 2,700", -360, 30, 46, col=WHITE, align="left", stroke=12)
        for j, (s_, st, col) in enumerate((("GORGEOUS", 0.05, LEAF), ("UNAVAILABLE", TU, GREY), ("440 KM AWAY", TF, CORAL))):
            if t < st: continue
            k = back(min(1, (t - st) / 0.22)); w = text_w(c, s_, 40) + 50
            c.save(); c.translate([-200, 150, -40][j], 140 + (j // 2) * 100); c.scale(k, k)
            c.set_source_rgb(*col); rrect(c, -w / 2, -36, w, 72, 36); c.fill(); text(c, s_, 0, 14, 40, col=WHITE); c.restore()
        text(c, "Looking for: a king who takes credit", 0, 360, 34, col=GREY)
        c.restore()
    if t > TY: stamp(c, "MY TYPE", W / 2 - 30, 1250, t - TY, col=PINK, size=100, ang=-0.06)
    series_bug(c); src(c, "Video: Matthias_Groeneveld / Pixabay · profile = a joke")


def follow_card(c, y, t, sub):
    if card(c, W / 2, y, 920, 250, t, col=INK):
        c.set_source_rgb(*SUN); rrect(c, -460, 105, 920, 20, 10); c.fill()
        text(c, "FOLLOW HOW ON EARTH", 0, -20, 66, col=WHITE); text(c, sub, 0, 64, 40, col=SUN); c.restore()


def s8(c, t, d):   # M "[deadpan] How on Earth? [beat] Follow How On Earth for more. Next: what if you pulled the plug... on the Pacific?"
    TF = wt(8, "follow") - 0.12; TN = wt(8, "next") - 0.12; TP = wt(8, "plug") - 0.15; TPA = wt(8, "pacific") - 0.15
    if t < TF:
        ph(c, WELL, t, d, 1.05, 1.12, (0.5, 0.5), (0.5, 0.45), vign=0.2)
        for s_, yy, key, col in (("HOW", 560, "how", WHITE), ("ON", 720, "on", WHITE), ("EARTH?", 910, "earth", SUN)):
            if t > wt(8, key) - 0.06: text(c, s_, W / 2, yy, 170 if s_ != "ON" else 130, col=col, stroke=24)
        src(c, "Print: Wellcome Collection, CC BY 4.0")
    elif t < TN:
        ph(c, WELL, t, d, 1.12, 1.15, (0.5, 0.45), (0.5, 0.44), vign=0.2); follow_card(c, 760, t - TF, "A NEW WONDER EVERY DAY")
        src(c, "Print: Wellcome Collection, CC BY 4.0")
    else:
        tt = t - TN; clip(c, SEA, tt)
        ribbon(c, "WHAT IF #4", W / 2, 430, 66, tt, bg=SKY, fg=INK)
        if t > TP:          # a bath plug + chain dropping in
            k = eout((t - TP) / 0.5); y = lerp(640, 860, k)
            c.set_source_rgb(*GREY); c.set_line_width(10)
            for j in range(int((y - 560) / 46)): c.arc(W / 2, y - 60 - j * 46, 18, 0, 2 * math.pi); c.stroke()
            c.set_source_rgb(*INK); rrect(c, W / 2 - 110, y - 40, 220, 90, 30); c.fill(); c.set_source_rgb(*hexc("C9D2DA")); rrect(c, W / 2 - 96, y - 30, 192, 70, 24); c.fill()
        if t > TPA: stamp(c, "PULL THE PACIFIC'S PLUG?", W / 2 - 10, 1120, t - TPA, col=CORAL, size=76, ang=-0.04)
        src(c, "Video: CREY_zz / Pixabay")
    if t < TN: series_bug(c)


def s_end(c, t, d):   # same framing as frame 0 -> loops
    ph(c, WELL, 0, 1, 1.3, 1.3, (0.5, 0.74), (0.5, 0.74), vign=0.2); title(c, 2)
    follow_card(c, 1120, t + 0.1, "NEXT: PULL THE PACIFIC'S PLUG?"); series_bug(c)
    src(c, "Print: Wellcome Collection, CC BY 4.0")


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s_end]
SD = 0.36


def vines(c, t):
    """look v29 transition: a curtain of leafy vines drops across the cut and swings away"""
    q = t / SD; rs = np.random.default_rng(3)
    for j in range(16):
        x = j * W / 15 + rs.uniform(-20, 20); L = H * (0.55 + 0.5 * rs.random()) * math.sin(math.pi * min(1, q)) ** 0.7
        sway = 40 * math.sin(q * 6 + j)
        c.set_source_rgb(*hexc("1F7A43")); c.set_line_width(10)
        c.move_to(x, -20); c.curve_to(x + sway, L * 0.3, x - sway, L * 0.6, x + sway * 0.5, L); c.stroke()
        for k in range(int(L / 70)):
            yy = k * 70 + 20; xx = x + sway * math.sin(yy / max(L, 1) * 3) * 0.6
            c.save(); c.translate(xx, yy); c.rotate((-1) ** k * 0.9 + j)
            c.set_source_rgb(*(LEAF if (j + k) % 3 else LIME)); c.scale(1, 0.5); c.arc(18, 0, 26, 0, 2 * math.pi); c.fill(); c.restore()


def frame(c, gt, surf):
    i = max((j for j in range(len(STARTS)) if STARTS[j] <= gt + 1e-9), key=lambda j: STARTS[j]); t = gt - STARTS[i]; d = DURS[i]
    c.set_source_rgb(*INK); c.paint(); SCENES[i](c, t, d)
    if i > 0 and t < SD: vines(c, t)
    badge(c, gt)
    if i < NL:
        lt = t - (PRE if i == 0 else 0)
        if lt >= 0:
            spk = meta[i]["speaker"]
            if FIRST.get(spk) == i: flat.name_tag(c, spk, lt + 0.2)
            captions(c, meta[i]["cap"], meta[i]["dur"], lt, speaker=spk, words=meta[i].get("words"))


def events():
    s = STARTS; p = PRE; ev = [("swipe", s[k]) for k in range(1, 10)]
    ev += [("ding", p + wt(0, "seven")), ("whoosh", p + wt(0, "nobody") - .15), ("tick", p + wt(0, "trace")), ("tick", p + wt(0, "trace") + .2), ("buzz", p + wt(0, "babylon") + .2)]
    ev += [("pop", s[1] + .05), ("pop", s[1] + wt(1, "boyfriend")), ("thunk", s[1] + wt(1, "canada") + .25)]
    ev += [("pop", s[2] + wt(2, "detail") - .3), ("pop", s[2] + wt(2, "detail") + .05), ("scratch", s[2] + wt(2, "never")), ("thunk", s[2] + wt(2, "garden") + .1)]
    ev += [("pop", s[3] + .05), ("ding", s[3] + wt(3, "photo"))]
    ev += [("whoosh", s[4] + wt(4, "different") - .2), ("boom", s[4] + wt(4, "nineveh"))] + [("tick", s[4] + wt(4, "over") + .12 * j) for j in range(9)]
    ev += [("pop", s[5] + wt(5, "fake")), ("match", s[5] + wt(5, "long"))]
    ev += [("thunk", s[6] + wt(6, "sennacherib")), ("whoosh", s[6] + wt(6, "bronze") - .2), ("clank", s[6] + wt(6, "screws")), ("scratch", s[6] + wt(6, "credit"))]
    ev += [("pop", s[7] + .05), ("pop", s[7] + wt(7, "unavailable")), ("pop", s[7] + wt(7, "four")), ("match", s[7] + wt(7, "type"))]
    ev += [("thunk", s[8] + wt(8, "earth") + .35), ("pop", s[8] + wt(8, "follow") - .1), ("whoosh", s[8] + wt(8, "next") - .1), ("splash", s[8] + wt(8, "plug") + .3), ("outro", s[9] + .15)]
    return ev


if __name__ == "__main__":
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    if sys.argv[1] == "stills":
        for x in sys.argv[3:]: frame(c, float(x), surf); surf.write_to_png(f"{sys.argv[2]}_{x}.png")
    elif sys.argv[1] == "beats":
        for i in range(NL): print(i, round(STARTS[i], 2), round(DURS[i], 2), meta[i]["cap"])
        print("TOTAL", round(TOTAL, 2))
    else:
        json.dump({"total": TOTAL, "events": sorted([e for e in events() if 0 <= e[1] < TOTAL], key=lambda e: e[1]), "voice_offset": PRE, "music_style": "arabic", "music_fade": 2.4, "speaker_db": {"F": -1.0}}, open("events.json", "w"))
        a, b = (int(v) for v in sys.argv[2:4]) if len(sys.argv) > 3 else (0, int(math.ceil(TOTAL * FPS)))
        out = sys.argv[4] if len(sys.argv) > 4 else "video.mp4"
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for f in range(a, b): frame(c, f / FPS, surf); p.stdin.write(surf.get_data())
        p.stdin.close(); p.wait(); print("frames", a, b, "total", TOTAL)

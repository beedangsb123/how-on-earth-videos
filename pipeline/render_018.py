"""Video 018 — Grand Prismatic Spring, Yellowstone (teased in 017: "the hot spring painted by microbes").
Posts Mon 7 Dec 2026 10:00 Sydney (US evening). "Welcome to America's biggest hot spring... painted by microbes!"
Facts: USGS YVO "Yellowstone's spectacular spring story: Grand Prismatic and Little Dipper" (largest hot spring in the US;
centre near boiling; sounded at over 120 ft (uncertain); colours = pigments of heat-loving microorganisms that thrive at
different temperatures; F. Hayden named it "Prismatic" for its colouring, 1871); NPS "Grand Prismatic Spring" (more than
121 ft deep; colourless + yellow thermophiles in the hottest water, orange/brown/green in cooler water); NPS "Hot springs"
(intense blue: sunlight passes into deep, clear water and blue is scattered the most).
Structure NEW: "OPEN HOME" — an over-the-top realtor (Sarah, F) gives a house tour of the spring to a picky deadpan
buyer (Liam, M) who owns the punchlines ("a bathtub with a mold problem", "a kettle", "Rainbow Soup was taken",
"Five stars... I'm not getting in"); verdict callback "Sold!".
NEW LOOK v15 "real-estate listing": swinging FOR SALE sign + SOLD rider, listing ticker along the top edge (fills the
top band), listing card with fact rows, magnifier lens with drawn microbe "tenants" (one crew per ring), neon ring
outlines on the real aerial, a seating-chart thermometer from the hot centre to the cool edge, sunlight-into-deep-water
cut-away, depth gauge, star-rating review card, realtor + buyer avatar cards, for-sale-sign swipe transition.
usage (work dir with meta.json, media/, clip_*/):  python render_018.py stills <prefix> t1 t2 ... | beats | full [a b out]"""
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
from avatar import Talk, avatar_card, call_tile, speaker_icon

Image.MAX_IMAGE_PIXELS = None
INK = hexc("15171E"); PAPER = hexc("FBF8F0"); RED = hexc("D7263D"); TEAL = hexc("1FB5C9"); DEEP = hexc("0E4C92")
YEL = hexc("FFD23F"); ORA = hexc("F28C38"); BRN = hexc("8C5A2B"); GRN = hexc("5BA35B"); GOLDY = hexc("FFC93C")
SKY = hexc("38B6FF"); CREAM = hexc("FFF4DC")
engine.CAP_ACCENT = SKY


def finish(a, t, **kw): return _finish(haze(a, t), t, **kw)


meta = json.load(open("meta.json"))
ORIG = [m.get("orig", i) for i, m in enumerate(meta)]   # short cut: lines keep their full-script numbers
MO = {o: m for o, m in zip(ORIG, meta)}
NLINES = 13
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


SOUTH = Photo(M("Aerial_image_of_Grand_Prismatic_Spring__view_from_the_south"), maxz=1.3)   # Carsten Steger, CC BY-SA 4.0
EAST = Photo(M("Aerial_image_of_Grand_Prismatic_Spring__view_from_the_east"), maxz=1.3)     # Carsten Steger, CC BY-SA 4.0
TALL = Photo(M("Aerial_view_of_Grand_Prismatic__23428929375"), maxz=1.25)                    # Yellowstone NP, PD
EDGE = Photo(M("Grand_Prismatic_Spring__22755808179"), maxz=1.3)                             # Yellowstone NP, PD
PEACO = Photo(M("Grand_prismatic_spring.jpg"), maxz=1.3)                                     # Jim Peaco / NPS, PD
MAP71 = Photo(M("UpperGeyserBasin1871"), maxz=1.3)                                           # F. V. Hayden 1871, PD
STEAM = Photo(M("pixabay_photo_3799782"), maxz=1.3)                                          # MikeGoad / Pixabay
MATS = Photo(M("pixabay_photo_3864527"), maxz=1.3)                                           # MikeGoad / Pixabay
SOUP = Photo(M("pixabay_photo_4508015"), maxz=1.3)                                           # RitaE / Pixabay
KETTLE = Photo(M("pixabay_photo_6966011"), maxz=1.3)                                         # Engin_Akyurt / Pixabay
DENALI = Photo(M("Pretty_Rocks__1f650c53"), maxz=1.3)                                         # Mary Lewandowski / NPS, PD

avatar.CAST["sarah_realtor"] = {"skin": (0.96, 0.8, 0.68), "hair": (0.55, 0.3, 0.12), "shirt": (0.84, 0.15, 0.24), "style": "bob",
                                "bg": (0.1, 0.45, 0.6), "seed": 18, "long": True}
avatar.CAST["liam_buyer"] = {"skin": (0.72, 0.52, 0.38), "hair": (0.1, 0.08, 0.06), "shirt": (0.25, 0.3, 0.38), "style": "quiff",
                             "bg": (0.35, 0.32, 0.3), "seed": 19, "glasses": True}
SR, LB = avatar.CAST["sarah_realtor"], avatar.CAST["liam_buyer"]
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


def who(gt):
    return meta[TALK.line(max(0, gt - PRE))]["speaker"] if gt >= PRE else "F"


def _tile(c, ch, spk, gt, x, y, s, mood, name, col):
    """2026-12-05 (Bidhan: "make it seem like a Teams call, rectangle camera video"): video-call camera tile"""
    if s <= 0.01: return
    m = TALK.mouth(gt - PRE, spk) if gt >= PRE else 0
    w = max(250, min(340, 300 * s / 0.36)); h = w * 0.75
    x = max(60 + w / 2, min(915 - w / 2, x)); y = min(y, 1290 - h / 2)
    call_tile(c, ch, x, y, w, gt, mouth=m, active=who(gt) == spk, mood=mood, name=name, col=col)


FACES = False   # 2026-12-06 v3 (Bidhan: "you may not need the small faces... it doesn't make sense"): no host tiles at all;
                # speakers are shown by colour-coded captions + a name tag on their first line (PLAYBOOK 2f)
import flat
flat.use_speaker_colours(engine, {"F": ("SARAH", "realtor", hexc("FFC93C")), "M": ("LIAM", "buyer", hexc("5EC2FF"))})
FIRST = {}
for _o in ORIG: FIRST.setdefault(MO[_o]["speaker"], _o)


def sarah(c, gt, x, y, s=0.4, mood="excited"):
    if not FACES: return
    _tile(c, SR, "F", gt, x, y, s, mood, "Sarah · realtor", GOLDY)


def liam(c, gt, x, y, s=0.4, mood="serious"):
    if not FACES: return
    _tile(c, LB, "M", gt, x, y, s, mood, "Liam · buyer", SKY)


def cap_icon(gt, spk):
    ch, col = (SR, GOLDY) if spk == "F" else (LB, SKY)
    m = TALK.mouth(gt - PRE, spk) if gt >= PRE else 0
    return lambda c, x, y: speaker_icon(c, ch, x, y, 36, gt, mouth=m, col=col)


# ---------------- listing graphics ----------------
def stamp(c, s, x, y, t, col=RED, size=100, ang=-0.06, fg=WHITE):
    if t <= 0: return
    k = min(1, t / 0.16); sc = lerp(1.6, 1.0, eout(k))
    w = text_w(c, s, size) + 70
    if w > 980: size *= 980 / w; w = 980
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(sc, sc)
    h = size * 1.3
    c.set_source_rgba(*col, 0.95 * k); rrect(c, -w / 2, -h / 2, w, h, 16); c.fill()
    c.set_source_rgba(1, 1, 1, k); c.set_line_width(6); rrect(c, -w / 2 + 10, -h / 2 + 10, w - 20, h - 20, 10); c.stroke()
    text(c, s, 0, size * 0.36, size, col=fg, alpha=k); c.restore()


def pill(c, s, x, y, size, t, bgc=INK, fg=GOLDY, alpha=0.92):
    if t <= 0: return
    a = ease(t / 0.25); w = text_w(c, s, size) + 50
    if w > 1000: size *= 1000 / w; w = 1000
    c.set_source_rgba(*bgc, alpha * a); rrect(c, x - w / 2, y - size * 0.85, w, size * 1.4, size * 0.7); c.fill()
    text(c, s, x, y + size * 0.3, size, col=fg, alpha=a)


_MC = {}


def card(c, photo, t, x, y, w, ang=-0.02, col=WHITE):
    """the whole photo in a framed card (no 9:16 crop); returns (h) of the card"""
    if t <= 0: return 0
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
    return h


def sale_sign(c, x, y, t, s=1.0, sold=-1.0, text1="FOR SALE", text2="OPEN HOME"):
    """swinging real-estate yard sign on a post; sold > 0 slaps a SOLD rider on top"""
    if t <= 0: return
    sw = 0.18 * math.exp(-t * 1.8) * math.sin(t * 7) + 0.015 * math.sin(t * 2)
    c.save(); c.translate(x, y - 300 * (1 - eout(min(1, t / 0.35)))); c.scale(s, s)
    c.set_source_rgb(0.95, 0.95, 0.96); c.rectangle(-14, -40, 28, 420); c.fill()           # post
    c.rectangle(-230, -40, 460, 22); c.fill()                                                # arm
    c.set_source_rgb(0.3, 0.3, 0.32)
    for hx in (-170, 170): c.rectangle(hx - 3, -18, 6, 40); c.fill()
    c.save(); c.translate(0, 20); c.rotate(sw)
    c.set_source_rgba(0, 0, 0, 0.35); rrect(c, -210 + 10, 0 + 14, 420, 250, 16); c.fill()
    c.set_source_rgb(*RED); rrect(c, -210, 0, 420, 250, 16); c.fill()
    c.set_source_rgb(1, 1, 1); rrect(c, -190, 20, 380, 210, 10); c.fill()
    text(c, text1, 0, 115, 62, col=RED); text(c, text2, 0, 190, 40, col=INK)
    if sold > 0:
        k = min(1, sold / 0.15); sc = lerp(1.8, 1.0, eout(k))
        c.save(); c.translate(0, -50); c.rotate(-0.08); c.scale(sc, sc)
        c.set_source_rgba(*GOLDY, k); rrect(c, -200, -50, 400, 100, 14); c.fill()
        c.set_source_rgba(*INK, k); c.set_line_width(5); rrect(c, -200, -50, 400, 100, 14); c.stroke()
        text(c, "SOLD!", 0, 26, 76, col=INK, alpha=k); c.restore()
    c.restore(); c.restore()


def listing_bug(c, gt):
    c.save(); c.translate(56, 262)
    c.set_source_rgba(*INK, 0.88); rrect(c, 0, 0, 640, 64, 14); c.fill()
    c.set_source_rgb(*RED); rrect(c, 10, 10, 150, 44, 10); c.fill()
    text(c, "OPEN HOME", 85, 42, 24, col=WHITE)
    text(c, "LISTING #018 · YELLOWSTONE", 400, 43, 26, col=GOLDY)
    c.restore()


TICK = "  OPEN HOME TODAY  ·  GRAND PRISMATIC SPRING, YELLOWSTONE  ·  1 BATH (VERY LARGE)  ·  HEATING INCLUDED  ·  TENANTS: MICROBES  ·  NO DIVING  ·"


def ticker(c, gt):
    """listing ticker along the top edge (fills the top band for the edge check + jokes)"""
    c.save()
    g = cairo.LinearGradient(0, 0, 0, 120); g.add_color_stop_rgba(0, *CREAM, 0.97); g.add_color_stop_rgba(1, *CREAM, 0.9)
    c.set_source(g); c.rectangle(0, 0, W, 108); c.fill()
    for j in range(0, W, 36):   # rainbow ring stripe under it (the spring's own colours)
        c.set_source_rgb(*[DEEP, TEAL, YEL, ORA, BRN, GRN][(j // 36) % 6]); c.rectangle(j, 108, 36, 12); c.fill()
    c.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(34)
    w = c.text_extents(TICK).x_advance; x0 = -((gt * 140) % w)
    c.set_source_rgb(*INK)
    for k in range(3): c.move_to(x0 + k * w, 68); c.show_text(TICK)
    c.restore()


def microbe(c, x, y, r, col, gt, seed=0, mood="happy"):
    """tiny cartoon microbe 'tenant' (original drawing): wobbly blob + eyes + smile"""
    c.save(); c.translate(x, y)
    wob = [1 + 0.08 * math.sin(gt * 4 + seed + k * 1.7) for k in range(12)]
    for k in range(13):
        a = k / 12 * 2 * math.pi; rr = r * wob[k % 12]
        (c.move_to if k == 0 else c.line_to)(rr * math.cos(a), rr * 0.85 * math.sin(a))
    c.close_path(); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgba(*INK, 0.85); c.set_line_width(max(2, r * 0.08)); c.stroke()
    for sx in (-1, 1):
        c.set_source_rgb(1, 1, 1); c.arc(sx * r * 0.33, -r * 0.15, r * 0.22, 0, 2 * math.pi); c.fill()
        c.set_source_rgb(*INK); c.arc(sx * r * 0.33 + r * 0.05, -r * 0.12, r * 0.11, 0, 2 * math.pi); c.fill()
    c.set_source_rgb(*INK); c.set_line_width(max(2, r * 0.08))
    if mood == "angry":
        for sx in (-1, 1): c.move_to(sx * r * 0.55, -r * 0.5); c.line_to(sx * r * 0.12, -r * 0.35); c.stroke()
        c.arc(0, r * 0.45, r * 0.22, math.pi + 0.3, -0.3); c.stroke()
    else:
        c.arc(0, r * 0.12, r * 0.25, 0.3, math.pi - 0.3); c.stroke()
    c.restore()


def lens(c, x, y, r, t, gt, crews):
    """magnifier lens popping in with microbes inside; crews = [(colour, n)]"""
    if t <= 0: return
    k = back(min(1, t / 0.3))
    c.save(); c.translate(x, y); c.scale(k, k)
    c.set_source_rgba(0, 0, 0, 0.4); c.arc(10, 14, r, 0, 2 * math.pi); c.fill()
    c.set_source_rgb(*CREAM); c.arc(0, 0, r, 0, 2 * math.pi); c.fill()
    c.save(); c.arc(0, 0, r - 6, 0, 2 * math.pi); c.clip()
    rng = np.random.default_rng(5); j = 0
    for col, n in crews:
        for q in range(n):
            a = rng.uniform(0, 2 * math.pi); d = rng.uniform(0.1, 0.78) * r
            microbe(c, d * math.cos(a) + 8 * math.sin(gt * 2 + j), d * math.sin(a), rng.uniform(26, 40), col, gt, seed=j); j += 1
    c.restore()
    c.set_source_rgb(0.2, 0.2, 0.24); c.set_line_width(22); c.arc(0, 0, r, 0, 2 * math.pi); c.stroke()
    c.set_line_width(36); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(r * 0.72, r * 0.72); c.line_to(r * 1.25, r * 1.25); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.5); c.set_line_width(8); c.arc(0, 0, r - 22, 3.6, 4.4); c.stroke()
    c.restore()


def ring_outlines(c, cx, cy, rx, ry, t, labels=None):
    """neon ellipses tracing the rings on the photo, drawn one by one"""
    cols = [DEEP, TEAL, YEL, ORA, BRN]
    for j, col in enumerate(cols):
        u = min(1, max(0, (t - 0.18 * j) / 0.35))
        if u <= 0: continue
        s = 0.42 + 0.17 * j
        c.save(); c.translate(cx, cy); c.scale(rx * s, ry * s)
        c.arc(0, 0, 1, -math.pi / 2, -math.pi / 2 + 2 * math.pi * u); c.restore()
        c.set_source_rgba(*col, 0.35); c.set_line_width(22); c.stroke_preserve()
        c.set_source_rgba(1, 1, 1, 0.95); c.set_line_width(5); c.stroke()


def stars(c, x, y, n_on, t, size=70):
    for j in range(5):
        u = min(1, max(0, (t - 0.12 * j) / 0.2)); on = j < n_on and u > 0
        c.save(); c.translate(x + (j - 2) * size * 1.25, y); c.scale(back(u) if on else 1, back(u) if on else 1)
        c.move_to(0, -size / 2)
        for k in range(1, 10):
            rr = size / 2 if k % 2 == 0 else size * 0.22; a = -math.pi / 2 + k * math.pi / 5
            c.line_to(rr * math.cos(a), rr * math.sin(a))
        c.close_path(); c.set_source_rgb(*(GOLDY if on else (0.75, 0.76, 0.8))); c.fill_preserve()
        c.set_source_rgb(*INK); c.set_line_width(4); c.stroke(); c.restore()


def thermometer(c, x, y, h, level, t):
    """vertical thermometer: level 0..1"""
    if t <= 0: return
    k = back(min(1, t / 0.3)); c.save(); c.translate(x, y); c.scale(k, k)
    c.set_source_rgb(1, 1, 1); rrect(c, -34, -h, 68, h, 34); c.fill(); c.arc(0, 30, 58, 0, 2 * math.pi); c.fill()
    c.set_source_rgb(*RED); c.arc(0, 30, 44, 0, 2 * math.pi); c.fill(); rrect(c, -18, -h * level, 36, h * level + 20, 18); c.fill()
    c.set_source_rgb(*INK); c.set_line_width(5); rrect(c, -34, -h, 68, h, 34); c.stroke()
    for j in range(1, 8): c.move_to(34, -h * j / 8); c.line_to(54, -h * j / 8); c.stroke()
    c.restore()


def crossec(c, t, gt):
    """cut-away of the spring: deep clear water, sunlight going in, blue scattered back up (illustration)"""
    top = 760
    c.save()
    # ground
    g = cairo.LinearGradient(0, top, 0, 1300); g.add_color_stop_rgb(0, *hexc("C9B38A")); g.add_color_stop_rgb(1, *hexc("7A5C3A"))
    c.set_source(g); c.rectangle(0, top, W, 560); c.fill()
    # bowl of water
    c.move_to(90, top); c.curve_to(200, top + 520, 880, top + 520, 990, top); c.close_path()
    g = cairo.LinearGradient(0, top, 0, top + 420); g.add_color_stop_rgb(0, *hexc("7FE3F0")); g.add_color_stop_rgb(1, *hexc("0B3D91"))
    c.set_source(g); c.fill()
    # mats at the rim
    for j, col in enumerate([YEL, ORA, BRN, GRN]):
        c.set_source_rgb(*col); c.rectangle(90 - 70 * (j + 1), top - 10, 70, 20); c.fill(); c.rectangle(990 + 70 * j, top - 10, 70, 20); c.fill()
    # sun + rays into the water
    sx, sy = 870, 480
    c.set_source_rgb(*GOLDY); c.arc(sx, sy, 60, 0, 2 * math.pi); c.fill()
    for j in range(8):
        a = j * math.pi / 4 + gt; c.set_line_width(8); c.move_to(sx + 75 * math.cos(a), sy + 75 * math.sin(a)); c.line_to(sx + 105 * math.cos(a), sy + 105 * math.sin(a)); c.stroke()
    for j in range(3):
        u = min(1, max(0, (t - 0.2 * j) / 0.6))
        x0, y0 = sx - 40 - 60 * j, sy + 40; x1, y1 = 420 - 60 * j, top + 300
        c.set_source_rgba(1, 1, 0.85, 0.9); c.set_line_width(10); c.move_to(x0, y0); c.line_to(lerp(x0, x1, u), lerp(y0, y1, u)); c.stroke()
        if u >= 1:   # blue bounces back up
            v = min(1, (t - 0.2 * j - 0.6) / 0.5)
            if v > 0:
                c.set_source_rgba(*SKY, 1); c.set_line_width(12); c.move_to(x1, y1); c.line_to(lerp(x1, x1 - 160, v), lerp(y1, top - 260, v)); c.stroke()
    c.restore()


def depth_gauge(c, t, u):
    x0, top = 160, 560
    c.set_source_rgba(*INK, 0.75); rrect(c, x0 - 70, top - 40, 140, 760, 30); c.fill()
    c.set_source_rgb(*SKY); rrect(c, x0 - 40, top, 80, 680 * u, 20); c.fill()
    for j in range(7):
        c.set_source_rgb(1, 1, 1); c.rectangle(x0 + 40, top + j * 110, 26, 6); c.fill()
    ft = int(120 * eout(u))
    text(c, f"{ft} FT", x0 + 330, top + 680 * u + 20, 90, col=WHITE, stroke=12)
    # a tiny diver going down (and declining)
    dy = top + 680 * u - 40
    c.set_source_rgb(*GOLDY); c.arc(x0 + 120, dy, 22, 0, 2 * math.pi); c.fill()


# ---------------- scenes ----------------
def s0(c, t, d):   # F hook "Welcome to America's biggest hot spring... painted by microbes!"
    gt = t
    ph(c, SOUTH, t, d, 1.0, 1.18, (0.5, 0.45), (0.5, 0.47), vign=0.2)
    s_ = back(min(1, (t + 0.4) / 0.3))   # hook on frame 1 (thumbnail)
    c.save(); c.translate(W / 2, 470); c.scale(s_, s_); c.rotate(-0.03)
    text(c, "AMERICA'S BIGGEST HOT SPRING", 0, -40, 58, col=WHITE, stroke=14)
    text(c, "PAINTED BY MICROBES?!", 0, 62, 76, col=YEL, stroke=16); c.restore()
    TM = wt(0, "microbes", 2.6) + PRE - 0.1
    if t > TM:
        rng = np.random.default_rng(2)
        for j in range(9):
            u = min(1, (t - TM - 0.05 * j) / 0.25)
            if u > 0: microbe(c, rng.uniform(140, 940), rng.uniform(760, 1180), 40 * back(u), [YEL, ORA, GRN, BRN][j % 4], gt, seed=j)
    sale_sign(c, 820, 1040 if t < TM else 1500, t - 0.1, s=0.62)
    if t > 0.5: sarah(c, gt, 230, 1190, 0.36 * eout(min(1, (t - 0.5) / 0.25)))   # 2026-12-05 (Bidhan): every speaker shows a face
    listing_bug(c, gt)
    source_tag(c, "Photo: Carsten Steger / CC BY-SA 4.0 — Grand Prismatic Spring", t - 0.6, y=1340, size=20)


def s1(c, t, d):   # M "[deadpan] So it's a bathtub. With a mold problem."
    gt = STARTS[1] + t
    TB = wt(1, "bathtub", 0.7) - 0.1; TM = wt(1, "mold", 1.9) - 0.1
    bg(c, "east", EAST, t, dim=0.6)
    h = card(c, EAST, t, W / 2, 760, 880, ang=0.02, col=WHITE)
    if t > TB:
        stamp(c, "A BATHTUB?", W / 2, 430, t - TB, col=SKY, fg=INK, size=86, ang=-0.04)
        # rubber duck bobbing in the middle (original drawing)
        bx, by = W / 2 + 10, 760 + 8 * math.sin(t * 3)
        c.set_source_rgb(*YEL); c.save(); c.translate(bx, by); c.scale(1.3, 1); c.arc(0, 0, 40, 0, 2 * math.pi); c.restore(); c.fill()
        c.arc(bx + 34, by - 40, 28, 0, 2 * math.pi); c.fill()
        c.set_source_rgb(*ORA); c.move_to(bx + 58, by - 44); c.line_to(bx + 84, by - 36); c.line_to(bx + 58, by - 30); c.close_path(); c.fill()
        c.set_source_rgb(*INK); c.arc(bx + 40, by - 48, 5, 0, 2 * math.pi); c.fill()
    if t > TM:
        stamp(c, "WITH A MOLD PROBLEM.", W / 2, 1120, t - TM, col=GRN, size=66, ang=0.04)
    liam(c, gt, 860, 1180 if t < TM else 1260, 0.36, mood="serious")
    listing_bug(c, gt)
    source_tag(c, "Photo: Carsten Steger / CC BY-SA 4.0 · duck: illustration", t - 0.3, y=1340, size=20)


def s2(c, t, d):   # F "Those are tenants! Heat-loving microbes. Every ring, a different crew."
    gt = STARTS[2] + t
    TT = wt(2, "tenants", 0.4) - 0.1; TH = wt(2, "heat", 1.2) - 0.1; TR = wt(2, "every", 2.6) - 0.1
    if t < TR:
        ph(c, MATS, t, TR, 1.15, 1.3, (0.45, 0.6), (0.5, 0.6))
        stamp(c, "THOSE ARE TENANTS!", W / 2, 420, t - TT, col=RED, size=78, ang=-0.04)
        lens(c, W / 2 - 60, 850, 250, t - TH, gt, [(YEL, 5), (ORA, 5), (GRN, 4)])
        pill(c, "HEAT-LOVING MICROBES", W / 2, 1180, 46, t - TH - 0.2, fg=YEL)
        src = "Photo: MikeGoad / Pixabay · NPS: thermophiles make the colours"
    else:
        tt = t - TR
        ph(c, SOUTH, tt, d - TR, 1.0, 1.06, (0.5, 0.45), (0.5, 0.45), vign=0.2)
        ring_outlines(c, W / 2, 870, 470, 500, tt)
        pill(c, "EVERY RING = A DIFFERENT CREW", W / 2, 420, 46, tt, fg=GOLDY)
        src = "Photo: Carsten Steger / CC BY-SA 4.0"
    sarah(c, gt, 860, 1190, 0.36)
    listing_bug(c, gt)
    source_tag(c, src, t - 0.3, y=1340, size=20)


def s3(c, t, d):   # M "Okay... why's the middle so blue?"
    gt = STARTS[3] + t
    ph(c, EDGE, t, d, 1.25, 1.4, (0.2, 0.5), (0.15, 0.5))
    pill(c, "WHY'S THE MIDDLE SO BLUE?", W / 2, 420, 54, t, fg=SKY)
    for j in range(3):
        u = min(1, max(0, (t - 0.3 - 0.2 * j) / 0.3))
        text(c, "?", 260 + 280 * j, 760 + 30 * math.sin(t * 4 + j), 150 * back(u), col=SKY, stroke=12, alpha=u)
    liam(c, gt, 860, 1180, 0.4, mood="curious")
    listing_bug(c, gt)
    source_tag(c, "Photo: Yellowstone National Park (public domain)", t - 0.3, y=1340, size=20)


def s4(c, t, d):   # F "The center's near boiling, so it stays clear... and deep, clear water looks blue."
    gt = STARTS[4] + t
    TB = wt(4, "boiling", 0.7) - 0.1; TD = wt(4, "deep", 2.9) - 0.15
    if t < TD:
        ph(c, PEACO, t, TD, 1.5, 1.7, (0.5, 0.5), (0.52, 0.5))
        thermometer(c, 200, 1050, 520, 0.95 * eout(min(1, (t - TB + 0.3) / 0.8)), t - TB + 0.3)
        if t > TB: stamp(c, "CENTER: NEAR BOILING", W / 2 + 60, 430, t - TB, col=RED, size=66, ang=-0.03)
        pill(c, "TOO HOT FOR THE COLORS = CLEAR", W / 2 + 60, 600, 36, t - TB - 0.8, fg=WHITE)
        src = "Photo: Jim Peaco / NPS (PD) · USGS: centre near boiling"
    else:
        tt = t - TD
        bg(c, "edge", EDGE, tt, f=(0.2, 0.5), dim=0.6)
        crossec(c, tt, gt)
        stamp(c, "DEEP + CLEAR = BLUE", W / 2, 420, tt, col=DEEP, size=78, ang=0.03)
        pill(c, "sunlight goes in... blue bounces back", W / 2, 600, 34, tt - 0.5, fg=SKY)
        src = "Illustration (simplified) · NPS: deep, clear water scatters blue"
    sarah(c, gt, 860, 1190, 0.34)
    listing_bug(c, gt)
    source_tag(c, src, t - 0.3, y=1340, size=20)


def s5(c, t, d):   # M "So the best room in the house... is a kettle."
    gt = STARTS[5] + t
    TK = wt(5, "kettle", 2.28) - 0.12
    if t < TK:
        ph(c, PEACO, t, TK, 1.2, 1.35, (0.4, 0.5), (0.5, 0.5))
        k = back(min(1, t / 0.3)); c.save(); c.translate(W / 2, 760); c.scale(k, k)
        c.set_source_rgba(*GOLDY, 0.95); rrect(c, -360, -90, 720, 180, 30); c.fill()
        text(c, "THE PENTHOUSE", 0, -8, 70, col=INK); text(c, "best room in the house", 0, 52, 34, col=INK); c.restore()
        src = "Photo: Jim Peaco / NPS (public domain)"
    else:
        tt = t - TK
        ph(c, KETTLE, tt, d - TK, 1.25, 1.35, (0.5, 0.55), (0.5, 0.52))
        for j in range(6):   # drawn steam puffs
            u = (tt * 0.8 + j / 6) % 1
            c.set_source_rgba(1, 1, 1, 0.5 * (1 - u)); c.arc(W / 2 + 40 * math.sin(j + tt * 2), 820 - 360 * u, 40 + 60 * u, 0, 2 * math.pi); c.fill()
        stamp(c, "...IS A KETTLE.", W / 2, 430, tt, col=INK, fg=GOLDY, size=96, ang=-0.05)
        src = "Photo: Engin_Akyurt / Pixabay"
    liam(c, gt, 860, 1180, 0.36, mood="serious")
    listing_bug(c, gt)
    source_tag(c, src, t - 0.3, y=1340, size=20)


SEATS = [("YELLOW", YEL, "hottest"), ("ORANGE", ORA, "cooler"), ("BROWN", BRN, "cooler"), ("GREEN", GRN, "cooler")]


def s6(c, t, d):   # F "It cools as it spreads. Yellow likes it hottest... orange, brown and green take the cooler seats."
    gt = STARTS[6] + t
    TY = wt(6, "yellow", 1.5) - 0.1; TO = wt(6, "orange", 3.2) - 0.1; TBr = wt(6, "brown", 3.7) - 0.1; TG = wt(6, "green", 4.1) - 0.1
    TS = wt(6, "seats", 5.2) - 0.15
    ph(c, SOUTH, t, d, 1.05, 1.2, (0.5, 0.45), (0.38, 0.45), vign=0.2)
    # spreading arrows from the centre
    for j in range(8):
        a = j * math.pi / 4 + 0.3; u = min(1, t / 1.2)
        c.set_source_rgba(1, 1, 1, 0.85); c.set_line_width(8)
        c.move_to(W / 2 + 80 * math.cos(a), 870 + 80 * math.sin(a)); c.line_to(W / 2 + (80 + 330 * u) * math.cos(a), 870 + (80 + 330 * u) * math.sin(a)); c.stroke()
    # seating chart (hot -> cool) as a gradient bar with seats
    c.set_source_rgba(*INK, 0.86); rrect(c, 70, 360, 940, 230, 28); c.fill()
    g = cairo.LinearGradient(110, 0, 970, 0); g.add_color_stop_rgb(0, *RED); g.add_color_stop_rgb(1, *SKY)
    c.set_source(g); rrect(c, 110, 390, 860, 34, 17); c.fill()
    text(c, "HOT", 140, 470, 30, col=WHITE, align="left"); text(c, "COOLER", 940, 470, 30, col=WHITE, align="right")
    for j, (nm, col, note) in enumerate(SEATS):
        tw = [TY, TO, TBr, TG][j]; u = min(1, max(0, (t - tw) / 0.25))
        if u <= 0: continue
        x = 200 + j * 230
        microbe(c, x, 530, 44 * back(u), col, gt, seed=j)
        text(c, nm, x, 600 + 0 * u, 0.1 + 30 * u, col=col, stroke=6)
    if t > TS: stamp(c, "THE COOLER SEATS", W / 2, 1150, t - TS, col=GRN, size=70, ang=0.03)
    sarah(c, gt, 860, 1190 if t < TS else 1300, 0.34)
    listing_bug(c, gt)
    source_tag(c, "Photo: Carsten Steger / CC BY-SA 4.0 · NPS: yellow in the hottest water", t - 0.3, y=1340, size=20)


def s7(c, t, d):   # M "[sarcastic] Microbes. Fighting over the thermostat."
    gt = STARTS[7] + t
    TF = wt(7, "fighting", 0.9) - 0.1
    bg(c, "south", SOUTH, t, dim=0.5)
    # thermostat dial
    k = back(min(1, t / 0.3)); c.save(); c.translate(W / 2, 820); c.scale(k, k)
    c.set_source_rgba(0, 0, 0, 0.4); c.arc(10, 14, 230, 0, 2 * math.pi); c.fill()
    c.set_source_rgb(0.94, 0.94, 0.96); c.arc(0, 0, 230, 0, 2 * math.pi); c.fill()
    g = cairo.LinearGradient(-200, 0, 200, 0); g.add_color_stop_rgb(0, *SKY); g.add_color_stop_rgb(1, *RED)
    c.set_source(g); c.set_line_width(30); c.arc(0, 0, 180, math.pi * 0.8, math.pi * 2.2); c.stroke()
    ang = math.pi * 1.5 + (0.9 * math.sin(t * 9) if t > TF else 0)
    c.set_source_rgb(*INK); c.set_line_width(16); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(0, 0); c.line_to(150 * math.cos(ang), 150 * math.sin(ang)); c.stroke()
    c.arc(0, 0, 26, 0, 2 * math.pi); c.fill()
    c.restore()
    if t > TF:
        microbe(c, W / 2 - 300, 1050 + 10 * math.sin(t * 9), 70, YEL, gt, seed=1, mood="angry")
        microbe(c, W / 2 + 300, 1050 - 10 * math.sin(t * 9), 70, GRN, gt, seed=2, mood="angry")
        c.set_source_rgb(*INK); c.set_line_width(8)
        c.move_to(W / 2 - 240, 1030); c.line_to(W / 2 - 40, 850); c.stroke(); c.move_to(W / 2 + 240, 1030); c.line_to(W / 2 + 40, 850); c.stroke()
        text(c, "MINE!", W / 2 - 300, 940, 46, col=YEL, stroke=8); text(c, "NO, MINE!", W / 2 + 300, 940, 46, col=GRN, stroke=8)
    pill(c, "THERMOSTAT WARS", W / 2, 420, 60, t, fg=RED, bgc=CREAM)
    liam(c, gt, 860, 1250, 0.32, mood="serious")
    listing_bug(c, gt)
    source_tag(c, "Illustration", t - 0.3, y=1340, size=20)


def s8(c, t, d):   # F "In 1871, a geologist named it Prismatic."
    gt = STARTS[8] + t
    TP = wt(8, "prismatic", 2.4) - 0.15
    ph(c, MAP71, t, d, 1.3, 1.45, (0.5, 0.45), (0.45, 0.45))
    c.set_source_rgba(0.35, 0.22, 0.08, 0.25); c.paint()
    stamp(c, "1871", W / 2, 460, t - 0.1, col=BRN, size=110, ang=-0.05)
    pill(c, "a geologist's survey", W / 2, 640, 38, t - 0.5, fg=CREAM)
    if t > TP:
        u = min(1, (t - TP) / 0.6); s_ = "PRISMATIC"[:max(1, int(9 * u))]
        c.set_source_rgba(*CREAM, 0.95); rrect(c, 140, 880, 800, 170, 20); c.fill()
        text(c, s_, W / 2, 1000, 110, col=DEEP)
    sarah(c, gt, 860, 1240, 0.32)
    listing_bug(c, gt)
    source_tag(c, "Map: F. V. Hayden survey, 1871 (public domain) · USGS: Hayden named it Prismatic", t - 0.3, y=1340, size=19)


def s9(c, t, d):   # M "Because Rainbow Soup was taken."
    gt = STARTS[9] + t
    TT = wt(9, "taken", 1.3) - 0.1
    ph(c, SOUP, t, d, 1.2, 1.3, (0.4, 0.6), (0.42, 0.62))
    pill(c, "NAME IDEA: RAINBOW SOUP", W / 2, 430, 50, t, fg=ORA)
    if t > TT: stamp(c, "TAKEN.", W / 2, 760, t - TT, col=RED, size=140, ang=-0.12)
    liam(c, gt, 860, 1180, 0.38, mood="playful")
    listing_bug(c, gt)
    source_tag(c, "Photo: RitaE / Pixabay", t - 0.3, y=1340, size=20)


def s10(c, t, d):  # F "[laughs] And it's over a hundred and twenty feet deep!"
    gt = STARTS[10] + t
    ph(c, PEACO, t, d, 1.4, 1.6, (0.45, 0.5), (0.5, 0.5))
    c.set_source_rgba(*DEEP, 0.35); c.paint()
    depth_gauge(c, t, min(1, max(0, (t - 0.4) / 1.4)))
    pill(c, "OVER 120 FT DEEP", W / 2 + 100, 420, 60, t - 0.4, fg=SKY)
    sarah(c, gt, 860, 1190, 0.34)
    listing_bug(c, gt)
    source_tag(c, "Photo: Jim Peaco / NPS (PD) · USGS + NPS: over 120 ft deep", t - 0.3, y=1340, size=20)


def s11(c, t, d):  # M "[deadpan] Five stars... I'm not getting in."
    gt = STARTS[11] + t
    TN = wt(11, "not", 1.3) - 0.15
    ph(c, TALL, t, d, 1.05, 1.15, (0.5, 0.6), (0.5, 0.62))
    k = back(min(1, t / 0.3)); c.save(); c.translate(W / 2, 600); c.scale(k, k)
    c.set_source_rgba(*CREAM, 0.97); rrect(c, -430, -170, 860, 340, 30); c.fill()
    c.set_source_rgb(*SKY); c.set_line_width(8); rrect(c, -415, -155, 830, 310, 24); c.stroke()
    text(c, "BUYER REVIEW", 0, -80, 50, col=INK); c.restore()
    stars(c, W / 2, 640, 5, t - 0.1, size=100)
    if t > TN: stamp(c, "I'M NOT GETTING IN.", W / 2, 960, t - TN, col=RED, size=70, ang=-0.04)
    liam(c, gt, 860, 1200, 0.38, mood="serious")
    listing_bug(c, gt)
    source_tag(c, "Photo: Yellowstone National Park (public domain)", t - 0.3, y=1340, size=20)


def s12(c, t, d):  # F "Sold! Follow How On Earth for more... next: the road that slid off a mountain!"
    gt = STARTS[12] + t
    TF = wt(12, "follow", 1.2) - 0.15; TN = wt(12, "next", 3.4) - 0.15; TS = wt(12, "slid", 4.8) - 0.15
    if t < TF:
        ph(c, TALL, t, TF, 1.15, 1.2, (0.5, 0.6), (0.5, 0.58))
        sale_sign(c, W / 2, 620, t + 1.0, s=1.1, sold=t - 0.05)
        src = "Photo: Yellowstone National Park (public domain)"
    elif t < TN:
        tt = t - TF
        ph(c, SOUTH, tt, TN - TF, 1.1, 1.18, (0.5, 0.45), (0.5, 0.45), vign=0.2)
        k = back(min(1, tt / 0.35))
        c.save(); c.translate(W / 2, 620); c.scale(k, k)
        c.set_source_rgba(*DEEP, 0.96); rrect(c, -420, -110, 840, 220, 30); c.fill()
        text(c, "FOLLOW", 0, -10, 96, col=WHITE); text(c, "HOW ON EARTH", 0, 70, 50, col=YEL); c.restore()
        src = "Photo: Carsten Steger / CC BY-SA 4.0"
    else:
        tt = t - TN
        ph(c, DENALI, tt, d - TN, 1.7, 1.8, (0.8, 0.28), (0.78, 0.3))
        pill(c, "NEXT:", W / 2, 420, 64, tt, fg=YEL)
        if t > TS: stamp(c, "THE ROAD THAT SLID OFF A MOUNTAIN?!", W / 2, 640, t - TS, col=GOLDY, fg=INK, size=54, ang=0.03)
        src = "Photo: Mary Lewandowski / NPS (public domain) — Pretty Rocks, Denali"
    sarah(c, gt, 860, 1190, 0.36)   # her face stays on through the follow + teaser (Bidhan 2026-12-05)
    listing_bug(c, gt)
    source_tag(c, src, t - 0.3, y=1340, size=20)


def s_end(c, t, d):
    ph(c, SOUTH, t, d, 1.0, 1.06, (0.5, 0.45), (0.5, 0.45), vign=0.2)
    c.set_source_rgba(*INK, 0.2); c.paint()
    end_card_logo(c, t, W / 2, 560, 210, LOGO)
    k = back(min(1, (t + 0.4) / 0.35))
    c.save(); c.translate(W / 2, 990); c.scale(k, k)
    c.set_source_rgba(*CREAM, 0.97); rrect(c, -460, -120, 920, 250, 36); c.fill()
    c.set_source_rgba(*DEEP, 1); c.set_line_width(10); rrect(c, -445, -105, 890, 220, 28); c.stroke()
    text(c, "FOLLOW HOW ON EARTH", 0, -15, 62, col=DEEP)
    text(c, "NEXT: THE ROAD THAT KEPT SLIDING", 0, 62, 42, col=INK)
    c.restore()
    source_tag(c, "Photo: Carsten Steger / CC BY-SA 4.0", t - 0.3, y=1340, size=20)


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s_end]
assert len(SCENES) == len(STARTS), (len(SCENES), len(STARTS))
SWIPE = (1, 3, 6, 8, 10, 12, 13)   # for-sale-sign swipe on these cuts; others hard-cut on the beat
WIPE = 0.34


def sign_swipe(c, t, dur, draw_prev, draw_new):
    """a giant red-and-white FOR SALE board slides diagonally across the frame — look v15 transition"""
    k = ease(t / dur)
    (draw_prev if k < 0.5 else draw_new)()
    x = lerp(-W * 1.6, W * 1.6, k)
    c.save(); c.translate(W / 2 + x, H / 2); c.rotate(-0.2)
    c.set_source_rgba(0, 0, 0, 0.35); c.rectangle(-560 + 30, -1300 + 30, 1120, 2600); c.fill()
    c.set_source_rgb(*RED); c.rectangle(-560, -1300, 1120, 2600); c.fill()
    c.set_source_rgb(1, 1, 1); c.rectangle(-500, -1300, 1000, 2600); c.fill()
    for j in range(-6, 7):
        text(c, "FOR SALE  ·  OPEN HOME", 0, j * 200, 64, col=RED if j % 2 else INK)
    c.restore()


def frame(c, gt, surf):
    i = max((j for j in ORDER if STARTS[j] <= gt + 1e-9), key=lambda j: STARTS[j])
    t = gt - STARTS[i]; d = DURS[i]
    c.set_source_rgb(*INK); c.paint()
    k = ORDER.index(i)
    if i in SWIPE and k > 0 and t < WIPE:
        p = ORDER[k - 1]
        sign_swipe(c, t, WIPE, lambda: SCENES[p](c, DURS[p] + t, DURS[p]), lambda: SCENES[i](c, t, d))
    else:
        SCENES[i](c, t, d)
    ticker(c, gt)
    badge(c, gt)
    if i in MO:
        lt = t - (PRE if k == 0 else 0)
        if lt >= 0:
            spk = MO[i].get("speaker")
            if not FACES and FIRST.get(spk) == i: flat.name_tag(c, spk, lt + 0.2)
            captions(c, MO[i]["cap"], MO[i]["dur"], lt, speaker=spk, words=MO[i].get("words"), icon=cap_icon(gt, spk) if FACES else None)


def events():
    s = STARTS[:]; s0_ = PRE
    ev = [("whoosh", s[k] - 0.05) for k in SWIPE if s[k] > 0]
    ev += [("pop", 0.05), ("clank", 0.25), ("bubble", s0_ + wt(0, "microbes", 2.6))]
    ev += [("splash", s[1] + wt(1, "bathtub", 0.7)), ("trombone", s[1] + wt(1, "mold", 1.9) + 0.1)]
    ev += [("thunk", s[2] + wt(2, "tenants", 0.4)), ("bubble", s[2] + wt(2, "heat", 1.2))] + [("pop", s[2] + wt(2, "every", 2.6) + 0.18 * k) for k in range(5)]
    ev += [("pop", s[3] + 0.3 + 0.2 * k) for k in range(3)]
    ev += [("tick", s[4] + wt(4, "boiling", 0.7) - 0.3 + 0.1 * k) for k in range(8)] + [("ding", s[4] + wt(4, "deep", 2.9))]
    ev += [("ding", s[5] + 0.1), ("scratch", s[5] + wt(5, "kettle", 2.28) - 0.15)]
    ev += [("pop", s[6] + wt(6, w, 2.0)) for w in ("yellow", "orange", "brown", "green")] + [("thunk", s[6] + wt(6, "seats", 5.2))]
    ev += [("buzz", s[7] + wt(7, "fighting", 0.9))]
    ev += [("thunk", s[8] + 0.1)] + [("tick", s[8] + wt(8, "prismatic", 2.4) + 0.07 * k) for k in range(9)]
    ev += [("trombone", s[9] + wt(9, "taken", 1.3))]
    ev += [("bubble", s[10] + 0.4), ("boom", s[10] + 1.8)]
    ev += [("ding", s[11] + 0.1 + 0.12 * k) for k in range(5)] + [("scratch", s[11] + wt(11, "not", 1.3) - 0.1)]
    ev += [("clank", s[12] + 0.05), ("applause", s[12] + 0.15), ("pop", s[12] + wt(12, "follow", 1.2)), ("ding", s[12] + wt(12, "next", 3.4)),
           ("crack", s[12] + wt(12, "slid", 4.8))]
    ev += [("outro", s[13] + 0.2)]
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
        json.dump({"total": TOTAL, "events": [e for e in events() if 0 <= e[1] < TOTAL], "voice_offset": PRE, "music_style": "default", "music_fade": 2.6, "speaker_db": {"M": 1.3}}, open("events.json", "w"))
        a, b = (int(v) for v in sys.argv[2:4]) if len(sys.argv) > 3 else (0, int(math.ceil(TOTAL * FPS)))
        out = sys.argv[4] if len(sys.argv) > 4 else "video.mp4"
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for f in range(a, b):
            frame(c, f / FPS, surf); p.stdin.write(surf.get_data())
        p.stdin.close(); p.wait(); print("frames", a, b, "total", TOTAL)

"""Video 020 — 7 WONDERS #1/7: Machu Picchu (teased in 019: "the city that's mostly underground").
Posts Wed 9 Dec 2026 10:00 Sydney (US evening). "Toolbox talk, crew. Sixty percent of Machu Picchu... is underground."
Facts: National Geographic "Machu Picchu secrets" + Discover "How the Inca built Machu Picchu" (engineer Kenneth Wright:
~60 % of the construction is underground — deep foundations + crushed-rock drainage; up to 80 in of rain a year (NOVA:
about 76 in); finest walls use no mortar, joints so tight paper can't be slid in; built on two fault lines; in quakes the
stones are said to "dance" and settle back; 500+ years).
Structure NEW: "TOOLBOX TALK" (PLAYBOOK 2d) — site safety officer Dana (F) runs the morning briefing ("Toolbox talk,
crew", "Hazard one... Hazard two...", "Any questions?", "Sign the sheet"); the sarcastic new guy Jake (M) owns the
relatable jokes (gutters, landlord, flat-pack shelf); running gag "my gutters" pays off as his "question".
NEW LOOK v17 "site safety board": hazard-tape ticker along the top edge, clipboard bug "TOOLBOX TALK · 7 WONDERS 1/7",
yellow warning triangles per hazard, x-ray cut-away of the hidden 60 % (foundations + crushed-rock drainage), drawn
gutter / leaky-ceiling / wobbly-shelf gags, fault lines cracking across the real photo, bouncing stone blocks, sign-in
sheet, hazard-tape swipe transition. No faces (PLAYBOOK 2026-12-06): colour-coded captions + name tags.
usage (work dir with meta.json, media/, clip_*/):  python render_020.py stills <prefix> t1 t2 ... | beats | full [a b out]"""
import cairo, json, math, os, sys, glob, subprocess
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine
from engine import *
from photo import Photo, to_ctx, blur, haze
from photo import finish as _finish
from clips import Clip, extract
import flat

Image.MAX_IMAGE_PIXELS = None
INK = hexc("15171E"); CREAM = hexc("FFF4DC"); RED = hexc("D7263D"); HIVIS = hexc("FFD400"); ORA = hexc("FF7A1A")
SKY = hexc("5EC2FF"); GRN = hexc("5BA35B"); STONE = hexc("A79E8F"); DSTONE = hexc("6E665B"); SOIL = hexc("7A5233")
PINK = hexc("FF8FB1")
engine.CAP_ACCENT = HIVIS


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


def wt(i, key, default):
    if i not in MO: return default
    for w in MO[i]["words"]:
        if w[0].lower().strip(".,!?'\":").startswith(key.lower()): return w[1]
    return default


LOGO = cairo.ImageSurface.create_from_png(os.path.join(os.path.dirname(os.path.abspath(__file__)), "logo.png"))


def M(prefix):
    fs = [f for f in sorted(glob.glob(f"media*/{prefix}*")) if os.path.getsize(f) > 0]
    return fs[0] if fs else None


HERO = Photo(M("80_-_Machu_Picchu"), maxz=1.3)       # Martin St-Amant, CC BY-SA 3.0 (Commons)
WIDE = Photo(M("94_-_Machu_Picchu"), maxz=1.3)       # Martin St-Amant, CC BY-SA 3.0 (Commons)
CITY = Photo(M("pixabay_photo_43394"), maxz=1.3)     # LoggaWiggler / Pixabay
TERR = Photo(M("pixabay_photo_1018768"), maxz=1.3)   # MonicaVolpin / Pixabay
FOG = Photo(M("pixabay_photo_1868536"), maxz=1.3)    # Pexels / Pixabay
WALL = Photo(M("pixabay_photo_336179"), maxz=1.3)    # kolibri5 / Pixabay (Inca stonework, Cusco)
LLAMA = Photo(M("pixabay_photo_2774925"), maxz=1.3)  # mailanmaik / Pixabay
SHAKE = Photo(M("pixabay_photo_43387"), maxz=1.35)   # LoggaWiggler / Pixabay
CHICHEN = Photo(M("pixabay_photo_3774303"), maxz=1.3)  # Makalu / Pixabay (teaser: Chichen Itza)
extract(M("pixabay_video_131884"), 1, 8, "clip_clouds", crop=(0, 0, 608, 1080))   # ucuzucuyorum / Pixabay
CLOUDS = Clip("clip_clouds")

flat.use_speaker_colours(engine, {"F": ("DANA", "safety officer", HIVIS), "M": ("JAKE", "new guy", SKY)})
FIRST = {}
for _o in ORIG: FIRST.setdefault(MO[_o]["speaker"], _o)
_BL = {}


def blurred(key, photo, f=(0.5, 0.5), dim=0.55, z=1.0):
    if key not in _BL: _BL[key] = blur(_finish(photo.kb(0, z, z, f, f), 0), 16, dim)
    return _BL[key]


def bg(c, key, photo, t, f=(0.5, 0.5), dim=0.55, z=1.0):
    to_ctx(c, haze(blurred(key, photo, f, dim, z), t, amt=30).astype(np.uint8))


def ph(c, photo, t, d, z0=1.0, z1=1.12, f0=(0.5, 0.5), f1=(0.5, 0.5), vign=0.35, shake=0.0):
    a = finish(photo.kb(min(1, max(0, t) / max(d, 0.1)), z0, z1, f0, f1), t, vign=vign)
    if shake > 0:
        dx = int(shake * math.sin(t * 47)); dy = int(shake * 0.6 * math.cos(t * 39))
        a = np.roll(np.roll(a, dx, 1), dy, 0)
    to_ctx(c, a)


# ---------------- site-safety graphics ----------------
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


def pill(c, s, x, y, size, t, bgc=INK, fg=HIVIS, alpha=0.92):
    if t <= 0: return
    a = ease(t / 0.25); w = text_w(c, s, size) + 50
    if w > 1000: size *= 1000 / w; w = 1000
    c.set_source_rgba(*bgc, alpha * a); rrect(c, x - w / 2, y - size * 0.85, w, size * 1.4, size * 0.7); c.fill()
    text(c, s, x, y + size * 0.3, size, col=fg, alpha=a)


def tape(c, x0, y0, x1, y1, h, off=0.0, alpha=1.0):
    """yellow/black hazard tape from (x0,y0) to (x1,y1), height h"""
    L = math.hypot(x1 - x0, y1 - y0); a = math.atan2(y1 - y0, x1 - x0)
    c.save(); c.translate(x0, y0); c.rotate(a)
    c.rectangle(0, -h / 2, L, h); c.clip()
    c.set_source_rgba(*HIVIS, alpha); c.paint()
    c.set_source_rgba(*INK, alpha)
    s = h * 1.1; k0 = int(-off // s) - 2
    for k in range(k0, k0 + int(L / s) + 6):
        x = k * s + off
        c.move_to(x, h / 2); c.line_to(x + s / 2, h / 2); c.line_to(x + s / 2 + h, -h / 2); c.line_to(x + h, -h / 2); c.close_path(); c.fill()
    c.restore()


TICK = "  TOOLBOX TALK  ·  SITE: MACHU PICCHU, PERU  ·  7 WONDERS 1/7  ·  HAZARDS: RAIN, FAULT LINES  ·  60% OF THE JOB IS UNDERGROUND  ·  SIGN THE SHEET  ·"


def ticker(c, gt):
    """hazard-tape band + scrolling site notice along the top edge (fills the top band for the edge check)"""
    c.save()
    c.set_source_rgba(*INK, 0.93); c.rectangle(0, 0, W, 92); c.fill()
    tape(c, 0, 106, W, 106, 28, off=gt * 60)
    c.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(32)
    tw = c.text_extents(TICK).x_advance; x0 = -((gt * 140) % tw)
    c.set_source_rgb(*HIVIS)
    for k in range(3): c.move_to(x0 + k * tw, 60); c.show_text(TICK)
    c.restore()


def clip_bug(c, gt):
    """clipboard bug under the badge: TOOLBOX TALK · 7 WONDERS 1/7"""
    c.save(); c.translate(56, 280)
    c.set_source_rgba(*INK, 0.88); rrect(c, 0, 0, 660, 64, 14); c.fill()
    c.set_source_rgb(*HIVIS); rrect(c, 10, 10, 210, 44, 10); c.fill()
    text(c, "TOOLBOX TALK", 115, 42, 24, col=INK)
    text(c, "7 WONDERS · 1/7 · MACHU PICCHU", 440, 43, 25, col=WHITE)
    c.restore()


def warn(c, x, y, r, t, icon="rain", gt=0.0):
    """yellow warning triangle sign that swings in, with a drawn icon"""
    if t <= 0: return
    k = back(min(1, t / 0.3)); sw = 0.12 * math.exp(-t * 2.5) * math.sin(t * 9)
    c.save(); c.translate(x, y); c.rotate(sw); c.scale(k, k)
    def tri(rr):
        c.move_to(0, -rr); c.line_to(rr * 0.92, rr * 0.62); c.line_to(-rr * 0.92, rr * 0.62); c.close_path()
    c.set_source_rgba(0, 0, 0, 0.4); c.save(); c.translate(8, 12); tri(r); c.restore(); c.fill()
    c.set_source_rgb(*INK); tri(r); c.fill()
    c.set_source_rgb(*HIVIS); tri(r * 0.84); c.fill()
    c.set_source_rgb(*INK); c.set_line_width(r * 0.05)
    if icon == "rain":
        for (cx, cy, rr) in ((-r * 0.18, -r * 0.02, r * 0.2), (r * 0.08, -r * 0.1, r * 0.24), (r * 0.3, 0.0, r * 0.17)):
            c.arc(cx, cy, rr, 0, 2 * math.pi); c.fill()
        c.rectangle(-r * 0.36, -r * 0.02, r * 0.82, r * 0.17); c.fill()
        for j in range(4):
            dx = -r * 0.3 + j * r * 0.2; dy = (gt * 2 + j * 0.3) % 1 * r * 0.18
            c.move_to(dx, r * 0.24 + dy); c.line_to(dx - r * 0.05, r * 0.36 + dy); c.stroke()
    elif icon == "quake":
        c.set_line_width(r * 0.07)
        c.move_to(-r * 0.5, r * 0.3)
        for j, (px, py) in enumerate([(-0.3, 0.0), (-0.15, 0.32), (0.0, -0.2), (0.15, 0.3), (0.3, 0.0), (0.5, 0.3)]):
            c.line_to(px * r, py * r)
        c.stroke()
    elif icon == "!":
        text(c, "!", 0, r * 0.45, r * 0.9, col=INK)
    c.restore()


def rain(c, t, n=90, alpha=0.55, seed=4, slant=0.25):
    rng = np.random.default_rng(seed)
    c.set_line_width(3); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for j in range(n):
        x0 = rng.uniform(-200, W + 100); sp = rng.uniform(1400, 2100); ln = rng.uniform(40, 80); ph0 = rng.uniform(0, 1)
        y = ((t * sp / H + ph0) % 1.0) * (H + 200) - 100
        x = x0 + y * slant
        c.set_source_rgba(0.85, 0.92, 1, alpha); c.move_to(x, y); c.line_to(x + ln * slant, y + ln); c.stroke()


def gauge(c, x, y, h, u, t, lab="80 IN / YEAR"):
    """rain gauge tube filling up"""
    if t <= 0: return
    k = back(min(1, t / 0.3)); c.save(); c.translate(x, y); c.scale(k, k)
    c.set_source_rgba(1, 1, 1, 0.9); rrect(c, -55, -h, 110, h, 22); c.fill()
    c.set_source_rgb(*SKY); rrect(c, -42, -h * u + 10, 84, h * u - 18, 16); c.fill()
    c.set_source_rgb(*INK); c.set_line_width(5); rrect(c, -55, -h, 110, h, 22); c.stroke()
    for j in range(1, 8): c.move_to(-55, -h * j / 8); c.line_to(-30, -h * j / 8); c.stroke()
    c.restore()
    text(c, f"{int(80 * eout(u))} IN", x, y - h * k - 30, 64, col=WHITE, stroke=12)


def house(c, t, gt, overflow=1.0, x0=W / 2, y0=980, s=1.0, fix=False):
    """drawn house front with a gutter that overflows (relatable gag)"""
    c.save(); c.translate(x0, y0); c.scale(s, s)
    c.set_source_rgba(0, 0, 0, 0.35); rrect(c, -330, -150, 680, 480, 20); c.fill()
    c.set_source_rgb(*hexc("F3E6CF")); c.rectangle(-320, -140, 640, 460); c.fill()           # wall
    c.set_source_rgb(*hexc("9C4A3A")); c.move_to(-390, -140); c.line_to(0, -400); c.line_to(390, -140); c.close_path(); c.fill()  # roof
    c.set_source_rgb(*hexc("5E7FA3")); c.rectangle(-230, -40, 150, 140); c.fill(); c.rectangle(80, -40, 150, 140); c.fill()
    c.set_source_rgb(*hexc("6B4A3A")); c.rectangle(-60, 120, 120, 200); c.fill()
    # gutter
    c.set_source_rgb(*hexc("B8BEC6")); rrect(c, -400, -150, 800, 34, 10); c.fill()
    c.set_source_rgb(*INK); c.set_line_width(4); rrect(c, -400, -150, 800, 34, 10); c.stroke()
    c.set_source_rgb(*hexc("B8BEC6")); c.rectangle(372, -120, 26, 420); c.fill()                # downpipe
    if fix:
        text(c, "FIXED", 0, -105, 30, col=GRN)
    elif overflow > 0:
        # water pouring over the gutter edge in sheets
        for j in range(14):
            x = -380 + j * 56 + 6 * math.sin(gt * 6 + j)
            ln = 120 + 200 * overflow * (0.6 + 0.4 * math.sin(gt * 4 + j * 1.3))
            g = cairo.LinearGradient(0, -120, 0, -120 + ln); g.add_color_stop_rgba(0, *SKY, 0.95); g.add_color_stop_rgba(1, *SKY, 0.0)
            c.set_source(g); rrect(c, x, -122, 24, ln, 10); c.fill()
        for j in range(10):   # splashes
            u = (gt * 1.7 + j * 0.13) % 1
            c.set_source_rgba(*SKY, 0.8 * (1 - u)); c.arc(-360 + j * 80, 330 - 40 * u, 10 + 16 * u, 0, 2 * math.pi); c.fill()
    c.restore()


def drizzle(c, t, x0=W / 2, y0=560):
    """one sad little cloud with three drops"""
    c.save(); c.translate(x0, y0)
    c.set_source_rgba(0.9, 0.92, 0.96, 0.96)
    for (cx, cy, r) in ((-60, 10, 50), (0, -20, 66), (64, 6, 48)): c.arc(cx, cy, r, 0, 2 * math.pi); c.fill()
    c.rectangle(-100, 10, 200, 46); c.fill()
    c.set_source_rgb(*SKY)
    for j in range(3):
        u = (t * 0.9 + j * 0.33) % 1
        c.arc(-40 + j * 40, 80 + 140 * u, 9, 0, 2 * math.pi); c.fill()
    c.restore()


def cutaway(c, t, gt, top=880):
    """x-ray cut-away of a terrace: soil on top, crushed-rock drainage layer, stone retaining wall; rain soaks down"""
    k = eout(min(1, t / 0.5))
    y = lerp(H, top, k)
    c.save()
    c.set_source_rgba(*INK, 0.55); c.rectangle(0, y - 30, W, H - y + 30); c.fill()
    # stepped terraces (3 steps) in profile
    steps = [(0, y + 0), (360, y + 120), (720, y + 240)]
    for j, (sx, sy) in enumerate(steps):
        ww = W - sx + 40
        c.set_source_rgb(*GRN); c.rectangle(sx, sy, ww, 26); c.fill()                       # grass
        c.set_source_rgb(*SOIL); c.rectangle(sx, sy + 26, ww, 70); c.fill()                 # soil
        rng = np.random.default_rng(10 + j)
        c.set_source_rgb(*hexc("BDB4A4")); c.rectangle(sx, sy + 96, ww, 90); c.fill()       # crushed rock
        for q in range(70):
            px = sx + rng.uniform(0, ww); py = sy + 100 + rng.uniform(0, 80); r = rng.uniform(6, 14)
            c.set_source_rgb(*(hexc("8F877A") if q % 2 else hexc("D8D0C0"))); c.arc(px, py, r, 0, 2 * math.pi); c.fill()
        # stone retaining wall face at the step edge
        c.set_source_rgb(*DSTONE); c.rectangle(sx - 34, sy - 6, 40, 230); c.fill()
        for q in range(6):
            c.set_source_rgb(*STONE); rrect(c, sx - 32, sy - 2 + q * 38, 36, 34, 6); c.fill()
    # bedrock
    c.set_source_rgb(*hexc("5A5249")); c.rectangle(0, y + 420, W, H); c.fill()
    rng = np.random.default_rng(21)   # textured bedrock (strata + speckles) so the bottom band isn't flat (edge check)
    for q in range(260 if y + 440 < H else 0):
        px = rng.uniform(0, W); py = rng.uniform(y + 430, H); r = rng.uniform(4, 16)
        c.set_source_rgba(*(hexc("7D7368") if q % 2 else hexc("3E3832")), 0.9); c.arc(px, py, r, 0, 2 * math.pi); c.fill()
    c.set_source_rgba(*hexc("8A8074"), 0.7); c.set_line_width(4)
    for q in range(8):
        yy = y + 460 + q * 70; c.move_to(0, yy)
        for xx in range(0, W + 60, 60): c.line_to(xx, yy + 12 * math.sin(xx * 0.01 + q))
        c.stroke()
    # water arrows soaking down + out
    for j in range(6):
        u = (gt * 0.7 + j / 6) % 1
        x = 120 + j * 160; sy = y + (0 if x < 360 else 120 if x < 720 else 240)
        yy = sy + 10 + u * 200
        c.set_source_rgba(*SKY, 0.95 * (1 - u * 0.5)); c.arc(x, yy, 11, 0, 2 * math.pi); c.fill()
    c.restore()
    if t > 0.5:
        lbl_y = y + 150
        pill(c, "CRUSHED ROCK = DRAIN", 560, lbl_y + 170, 40, t - 0.5, fg=HIVIS)
        pill(c, "SOIL", 860, y + 300, 30, t - 0.7, bgc=SOIL, fg=WHITE)


def underground(c, t, frac=0.6, y0=1010):
    """hook x-ray: the hidden 60 % below the visible ruins, drawn as foundations + drainage under the photo"""
    k = eout(min(1, t / 0.45))
    if k <= 0: return
    y = lerp(H, y0, k)
    c.save()
    g = cairo.LinearGradient(0, y, 0, H); g.add_color_stop_rgba(0, 0.05, 0.12, 0.22, 0.72); g.add_color_stop_rgba(1, 0.08, 0.18, 0.3, 0.7)
    c.set_source(g); c.rectangle(0, y, W, H - y); c.fill()
    c.set_source_rgba(0.45, 0.85, 1, 0.9); c.set_line_width(3)
    rng = np.random.default_rng(7)
    for row in range(int((H - y) / 52) + 1):   # x-ray outlines of buried stone foundations + rubble (to the bottom edge)
        yy = y + 30 + row * 52
        x = -rng.uniform(0, 60)
        while x < W:
            w = rng.uniform(70, 150); rrect(c, x, yy, w, 44, 8); c.stroke(); x += w + 6
    c.set_dash([12, 10]); c.set_source_rgba(*HIVIS, 1); c.set_line_width(6)
    c.move_to(0, y); c.line_to(W, y); c.stroke(); c.set_dash([])
    c.restore()


def chat(c, t, x, y, lines, who="LANDLORD", seen="Seen 3 weeks ago"):
    """phone-style chat bubble (our own design)"""
    if t <= 0: return
    k = back(min(1, t / 0.3)); c.save(); c.translate(x, y); c.scale(k, k)
    c.set_source_rgba(0, 0, 0, 0.4); rrect(c, -380 + 10, -30 + 14, 760, 100 + 70 * len(lines), 40); c.fill()
    c.set_source_rgb(0.96, 0.96, 0.98); rrect(c, -380, -30, 760, 100 + 70 * len(lines), 40); c.fill()
    text(c, who, -330, 26, 34, col=hexc("7C7F8A"), align="left")
    for j, s in enumerate(lines): text(c, s, -330, 100 + 70 * j, 50, col=INK, align="left")
    c.restore()
    if t > 0.7: text(c, seen, x + 300 * k, y + 120 + 70 * len(lines), 28, col=WHITE, align="right", stroke=6)


def ceiling_leak(c, t, gt):
    """drawn ceiling with a drip into a bucket"""
    c.save()
    c.set_source_rgb(*hexc("EDE7DC")); c.rectangle(0, 330, W, 120); c.fill()
    c.set_source_rgba(0.5, 0.42, 0.3, 0.45); c.save(); c.translate(W / 2, 450); c.scale(1.6, 0.5); c.arc(0, 0, 90, 0, 2 * math.pi); c.restore(); c.fill()
    u = (gt * 1.3) % 1
    c.set_source_rgb(*SKY); c.arc(W / 2, 470 + 420 * u * u, 14, 0, 2 * math.pi); c.fill()
    # bucket
    c.set_source_rgb(*hexc("9AA3AE")); c.move_to(W / 2 - 110, 900); c.line_to(W / 2 + 110, 900); c.line_to(W / 2 + 85, 1060); c.line_to(W / 2 - 85, 1060); c.close_path(); c.fill()
    c.set_source_rgb(*INK); c.set_line_width(5); c.move_to(W / 2 - 110, 900); c.line_to(W / 2 + 110, 900); c.stroke()
    c.restore()


def faults(c, t, pts_list):
    for j, pts in enumerate(pts_list):
        u = min(1, max(0, (t - 0.25 * j) / 0.5))
        if u <= 0: continue
        n = max(2, int(len(pts) * u))
        for wdt, col, al in ((22, RED, 0.35), (8, RED, 1.0), (3, WHITE, 0.9)):
            c.set_source_rgba(*col, al); c.set_line_width(wdt)
            c.move_to(*pts[0])
            for p in pts[1:n]: c.line_to(*p)
            c.stroke()


def jag(x0, y0, x1, y1, n=14, amp=40, seed=1):
    rng = np.random.default_rng(seed)
    return [(lerp(x0, x1, k / n) + (rng.uniform(-amp, amp) if 0 < k < n else 0), lerp(y0, y1, k / n) + (rng.uniform(-amp, amp) * 0.5 if 0 < k < n else 0)) for k in range(n + 1)]


FAULTS = [jag(-20, 700, W + 20, 980, seed=3), jag(-20, 1080, W + 20, 860, seed=8)]


def paper(c, t, x, y):
    """a sheet of paper trying to slide into a joint... and bouncing off"""
    if t <= 0: return
    u = min(1, t / 0.5); bounce = max(0, t - 0.5)
    dx = lerp(-420, -40, eout(u)) - 60 * math.sin(min(1, bounce / 0.4) * math.pi)
    rot = -0.1 + 0.25 * math.sin(min(1, bounce / 0.4) * math.pi)
    c.save(); c.translate(x + dx, y); c.rotate(rot)
    c.set_source_rgba(0, 0, 0, 0.3); c.rectangle(-150 + 8, -100 + 10, 300, 200); c.fill()
    c.set_source_rgb(1, 1, 1); c.rectangle(-150, -100, 300, 200); c.fill()
    c.set_source_rgba(0.4, 0.55, 0.9, 0.6); c.set_line_width(3)
    for j in range(6): c.move_to(-130, -70 + j * 28); c.line_to(130, -70 + j * 28); c.stroke()
    c.restore()


def shelf(c, t, gt, x=W / 2, y=760):
    """flat-pack shelf, wobbling, with three spare screws dropping out"""
    wob = 0.06 * math.sin(gt * 7) * (1 + 0.5 * math.sin(gt * 2.3))
    c.save(); c.translate(x, y + 330); c.rotate(wob); c.translate(0, -330)
    c.set_source_rgba(0, 0, 0, 0.35); c.rectangle(-230 + 12, -330 + 16, 460, 660); c.fill()
    wood = hexc("E2C08D"); edge = hexc("B98D55")
    c.set_source_rgb(*wood); c.rectangle(-230, -330, 30, 660); c.fill(); c.rectangle(200, -330, 30, 660); c.fill()
    for j in range(4):
        yy = -330 + j * 210; c.set_source_rgb(*wood); c.rectangle(-230, yy, 460, 30); c.fill()
        c.set_source_rgb(*edge); c.rectangle(-230, yy + 26, 460, 4); c.fill()
    # stuff on the shelves
    c.set_source_rgb(*RED); c.rectangle(-150, -300 + 210, 60, 110); c.fill()
    c.set_source_rgb(*SKY); c.rectangle(-80, -280 + 210, 50, 90); c.fill()
    c.set_source_rgb(*GRN); c.arc(100, -150 + 420, 50, math.pi, 0); c.fill()
    c.restore()
    for j in range(3):   # screws
        u = min(1, max(0, (t - 0.6 - 0.25 * j) / 0.5))
        if u <= 0: continue
        sx = x + 340 + 20 * (j % 2); sy = lerp(y - 260 + j * 150, y - 160 + j * 150, eout(u))
        c.save(); c.translate(sx, sy); c.rotate(0.6 + j)
        c.set_source_rgb(0.7, 0.72, 0.76); c.rectangle(-6, -30, 12, 60); c.fill(); c.arc(0, -32, 16, 0, 2 * math.pi); c.fill()
        c.set_source_rgb(*INK); c.set_line_width(3)
        for q in range(5): c.move_to(-7, -20 + q * 11); c.line_to(7, -15 + q * 11); c.stroke()
        c.restore()


def blocks(c, t, gt, x0=W / 2, y0=1060, settle=1.0):
    """mortarless stone wall that bounces in a quake and settles back into place"""
    rng = np.random.default_rng(12)
    rows = [[150, 200, 170, 190], [190, 160, 210, 150], [170, 220, 140, 180]]
    shake = max(0.0, 1 - settle)
    for r, ws in enumerate(rows):
        x = x0 - sum(ws) / 2 - 6 * 1.5
        for q, w in enumerate(ws):
            ph = rng.uniform(0, 6.28)
            dy = -abs(math.sin(gt * 11 + ph)) * 40 * shake
            dx = math.sin(gt * 9 + ph) * 10 * shake
            yy = y0 - (r + 1) * 104
            c.set_source_rgba(0, 0, 0, 0.35); rrect(c, x + dx + 8, yy + dy + 10, w, 100, 14); c.fill()
            g = cairo.LinearGradient(0, yy + dy, 0, yy + dy + 100); g.add_color_stop_rgb(0, *hexc("C9C1B2")); g.add_color_stop_rgb(1, *hexc("8D8576"))
            c.set_source(g); rrect(c, x + dx, yy + dy, w, 100, 14); c.fill()
            c.set_source_rgba(*INK, 0.6); c.set_line_width(3); rrect(c, x + dx, yy + dy, w, 100, 14); c.stroke()
            x += w + 2


def sheet(c, t, x=W / 2, y=760, sign=0.0):
    """sign-in sheet on a clipboard; sign > 0 scribbles a signature"""
    if t <= 0: return
    k = back(min(1, t / 0.3)); c.save(); c.translate(x, y); c.scale(k, k); c.rotate(-0.03)
    c.set_source_rgba(0, 0, 0, 0.4); rrect(c, -330 + 12, -400 + 16, 660, 800, 30); c.fill()
    c.set_source_rgb(*hexc("8C5A2B")); rrect(c, -330, -400, 660, 800, 30); c.fill()
    c.set_source_rgb(1, 1, 1); c.rectangle(-290, -330, 580, 700); c.fill()
    c.set_source_rgb(0.75, 0.76, 0.8); rrect(c, -110, -430, 220, 80, 16); c.fill()
    text(c, "TOOLBOX TALK SIGN-IN", 0, -260, 38, col=INK)
    text(c, "Site: Machu Picchu", 0, -205, 30, col=hexc("555A66"))
    c.set_source_rgb(0.7, 0.72, 0.78); c.set_line_width(3)
    for j in range(6): c.move_to(-250, -120 + j * 80); c.line_to(250, -120 + j * 80); c.stroke()
    text(c, "DANA", -240, -132, 32, col=INK, align="left")
    if sign > 0:   # scribble for JAKE
        u = min(1, sign / 0.6)
        c.set_source_rgb(*hexc("1F4FD1")); c.set_line_width(6); c.move_to(-240, -70)
        n = int(30 * u)
        for q in range(n): c.line_to(-240 + q * 14, -60 - 22 * math.sin(q * 1.3) - 8 * math.cos(q * 0.7))
        c.stroke()
    c.restore()


def chirp_waves(c, t, x, y):
    for j in range(4):
        u = (t * 1.2 + j * 0.25) % 1
        c.set_source_rgba(*HIVIS, 0.9 * (1 - u)); c.set_line_width(8)
        c.arc(x, y, 60 + 220 * u, -0.9, 0.9); c.stroke(); c.arc(x, y, 60 + 220 * u, math.pi - 0.9, math.pi + 0.9); c.stroke()


# ---------------- scenes ----------------
def s0(c, t, d):   # F hook "Toolbox talk, crew. Sixty percent of Machu Picchu... is underground."
    ph(c, HERO, t, d, 1.0, 1.14, (0.47, 0.52), (0.47, 0.56), vign=0.2)
    TU = wt(0, "underground", 4.6) + PRE - 0.15
    underground(c, t - TU + 0.2, y0=1040)
    s_ = back(min(1, (t + 0.4) / 0.3))   # hook on frame 1 (thumbnail)
    c.save(); c.translate(W / 2, 520); c.scale(s_, s_); c.rotate(-0.03)
    text(c, "60% OF MACHU PICCHU", 0, -40, 72, col=WHITE, stroke=16)
    text(c, "IS UNDERGROUND?!", 0, 66, 84, col=HIVIS, stroke=16); c.restore()
    warn(c, 880, 790, 110, t - 0.3, icon="!", gt=t)
    if t > TU: pill(c, "THE HIDDEN 60%", W / 2, 1130, 48, t - TU, fg=SKY)
    clip_bug(c, t)
    source_tag(c, "Photo: Martin St-Amant / CC BY-SA 3.0 · Nat Geo: ~60% of the work is underground", t - 0.6, y=1268, size=19)


def s1(c, t, d):   # M "Cool. So we're standing on the forty percent."
    gt = STARTS[1] + t
    ph(c, CITY, t, d, 1.15, 1.25, (0.5, 0.45), (0.5, 0.48))
    TF = wt(1, "forty", 1.4) - 0.1
    underground(c, 1.0, y0=1000)
    # YOU ARE HERE pin
    k = back(min(1, t / 0.3)); c.save(); c.translate(W / 2 + 120, 640 - 20 * abs(math.sin(t * 4))); c.scale(k, k)
    c.set_source_rgb(*RED); c.arc(0, -60, 50, 0, 2 * math.pi); c.fill(); c.move_to(-40, -30); c.line_to(0, 40); c.line_to(40, -30); c.close_path(); c.fill()
    c.set_source_rgb(1, 1, 1); c.arc(0, -60, 20, 0, 2 * math.pi); c.fill(); c.restore()
    pill(c, "YOU ARE HERE", W / 2 + 120, 500, 40, t, fg=WHITE, bgc=RED)
    if t > TF:
        stamp(c, "40% (THE VISIBLE BIT)", W / 2, 860, t - TF, col=HIVIS, fg=INK, size=62, ang=0.03)
        text(c, "60%", W / 2, 1180, 120, col=SKY, stroke=12, alpha=min(1, (t - TF) / 0.3))
    clip_bug(c, gt)
    source_tag(c, "Photo: LoggaWiggler / Pixabay", t - 0.3, y=1268, size=20)


def s2(c, t, d):   # F "Hazard one: rain. Up to eighty inches a year."
    gt = STARTS[2] + t
    TR = wt(2, "rain", 0.9) - 0.1; TE = wt(2, "eighty", 1.9) - 0.15
    to_ctx(c, finish(CLOUDS.at(t * 0.9).astype(np.float32) * 0.85, gt, vign=0.3))
    if t > TR: rain(c, t, n=110)
    warn(c, W / 2 - 230, 640, 190, t - 0.05, icon="rain", gt=gt)
    pill(c, "HAZARD 1: RAIN", W / 2 - 230, 860, 46, t - 0.1, fg=HIVIS)
    gauge(c, 820, 1120, 520, min(1, max(0, (t - TE) / 1.3)), t - TE + 0.4)
    clip_bug(c, gt)
    source_tag(c, "Video: ucuzucuyorum / Pixabay · Discover: up to 80 in of rain a year", t - 0.3, y=1268, size=20)


def s3(c, t, d):   # M "[sighs] Eighty inches? My gutters quit after one drizzle."
    gt = STARTS[3] + t
    TG = wt(3, "gutters", 1.3) - 0.1; TD = wt(3, "drizzle", 2.3) - 0.1
    bg(c, "fog", FOG, t, dim=0.5)
    drizzle(c, gt, W / 2 - 200, 520)
    house(c, t, gt, overflow=min(1, max(0, (t - TD + 0.3) / 0.6)) if t > TG else 0.0, y0=1000, s=0.95)
    if t > TG: stamp(c, "MY GUTTERS:", W / 2 + 170, 470, t - TG, col=INK, fg=HIVIS, size=58, ang=0.04)
    if t > TD: stamp(c, "QUIT.", W / 2 + 230, 600, t - TD, col=RED, size=84, ang=-0.08)
    clip_bug(c, gt)
    source_tag(c, "Illustration · background: Pexels / Pixabay", t - 0.3, y=1268, size=20)


def s4(c, t, d):   # F "So the Inca drained it from below: crushed rock under the terraces."
    gt = STARTS[4] + t
    TB = wt(4, "below", 1.4) - 0.15
    ph(c, TERR, t, d, 1.2, 1.32, (0.4, 0.35), (0.45, 0.4))
    pill(c, "DRAINED FROM BELOW", W / 2, 470, 52, t - 0.2, fg=HIVIS)
    if t > TB: cutaway(c, t - TB, gt, top=760)
    clip_bug(c, gt)
    source_tag(c, "Photo: MonicaVolpin / Pixabay · cut-away simplified · Nat Geo / NOVA (K. Wright)", t - 0.3, y=1268, size=19)


def s5(c, t, d):   # M "[sarcastic] Fixing leaks in advance? My landlord's still 'looking into' mine."
    gt = STARTS[5] + t
    TL = wt(5, "landlord", 2.0) - 0.15
    bg(c, "terr", TERR, t, dim=0.45)
    if t < TL:
        stamp(c, "FIXING LEAKS... IN ADVANCE?", W / 2, 560, t - 0.1, col=HIVIS, fg=INK, size=56, ang=-0.03)
        warn(c, W / 2, 920, 200, t - 0.3, icon="!", gt=gt)
    else:
        tt = t - TL
        ceiling_leak(c, tt, gt)
        chat(c, tt, W / 2, 620, ["Looking into it."], who="LANDLORD", seen="Seen 3 weeks ago")
    clip_bug(c, gt)
    source_tag(c, "Illustration", t - 0.3, y=1268, size=20)


def s6(c, t, d):   # F "Hazard two: it sits on two fault lines."
    gt = STARTS[6] + t
    TF = wt(6, "fault", 1.8) - 0.15
    ph(c, WIDE, t, d, 1.15, 1.25, (0.42, 0.55), (0.45, 0.55), shake=6 if t > TF else 0)
    warn(c, W / 2, 560, 170, t - 0.05, icon="quake", gt=gt)
    pill(c, "HAZARD 2: TWO FAULT LINES", W / 2, 760, 46, t - 0.15, fg=HIVIS)
    if t > TF: faults(c, t - TF, [[(x, y + 150) for x, y in p] for p in FAULTS])
    clip_bug(c, gt)
    source_tag(c, "Photo: Martin St-Amant / CC BY-SA 3.0 · lines drawn for illustration · Nat Geo", t - 0.3, y=1268, size=19)


def s7(c, t, d):   # M "[sarcastic] Great location. Love that for us."
    gt = STARTS[7] + t
    TL = wt(7, "love", 1.0) - 0.1
    ph(c, LLAMA, t, d, 1.15, 1.22, (0.3, 0.5), (0.32, 0.5))
    stamp(c, "GREAT LOCATION", W / 2, 520, t - 0.05, col=GRN, size=78, ang=-0.04)
    if t > TL: stamp(c, "LOVE THAT FOR US.", W / 2, 1100, t - TL, col=INK, fg=HIVIS, size=70, ang=0.05)
    clip_bug(c, gt)
    source_tag(c, "Photo: mailanmaik / Pixabay", t - 0.3, y=1268, size=20)


def s8(c, t, d):   # F "No mortar. The stones fit so tight, you can't slide paper between them."
    gt = STARTS[8] + t
    TS = wt(8, "stones", 1.1) - 0.1; TP = wt(8, "paper", 3.2) - 0.25
    ph(c, WALL, t, d, 1.25, 1.4, (0.5, 0.55), (0.5, 0.58))
    stamp(c, "NO MORTAR", W / 2, 470, t - 0.05, col=RED, size=90, ang=-0.05)
    if t > TS: pill(c, "JUST A PERFECT FIT", W / 2, 640, 44, t - TS, fg=HIVIS)
    if t > TP:
        paper(c, t - TP, W / 2 + 120, 900)
        if t > TP + 0.55: stamp(c, "NOPE.", W / 2 + 200, 1110, t - TP - 0.55, col=INK, fg=WHITE, size=80, ang=0.08)
    clip_bug(c, gt)
    source_tag(c, "Photo: kolibri5 / Pixabay (Inca stonework, Cusco) · Discover: no mortar", t - 0.3, y=1268, size=19)


def s9(c, t, d):   # M "Meanwhile my flat-pack shelf wobbles... with three screws left over."
    gt = STARTS[9] + t
    TT = wt(9, "three", 3.1) - 0.15
    bg(c, "wall", WALL, t, dim=0.4)
    pill(c, "MEANWHILE, AT JAKE'S:", W / 2, 420, 46, t, fg=SKY)
    shelf(c, t - TT + 0.6, gt, y=840)
    if t > TT: stamp(c, "3 SPARE SCREWS", W / 2, 1190, t - TT, col=RED, size=64, ang=-0.04)
    clip_bug(c, gt)
    source_tag(c, "Illustration", t - 0.3, y=1268, size=20)


def s10(c, t, d):  # F "In a quake, the stones are said to bounce... and settle back. Any questions?"
    gt = STARTS[10] + t
    TB = wt(10, "bounce", 1.8) - 0.1; TS = wt(10, "settle", 2.9) - 0.1; TQ = wt(10, "any", 4.0) - 0.15
    if t < TQ:
        shake = 9 if TB - 0.6 < t < TS + 0.2 else 0
        ph(c, SHAKE, t, TQ, 1.15, 1.25, (0.5, 0.5), (0.5, 0.52), shake=shake)
        settle = 0.0 if t < TS else min(1, (t - TS) / 0.5)
        if t > TB - 0.6: blocks(c, t, gt, y0=1150, settle=settle if t > TB - 0.6 else 1)
        if t > TB: stamp(c, "BOUNCE...", W / 2 - 160, 520, t - TB, col=ORA, size=78, ang=-0.06)
        if t > TS: stamp(c, "...AND SETTLE BACK", W / 2 + 60, 660, t - TS, col=GRN, size=62, ang=0.04)
        src = "Photo: LoggaWiggler / Pixabay · Nat Geo: stones said to 'dance' in quakes"
    else:
        tt = t - TQ
        ph(c, HERO, tt, d - TQ, 1.1, 1.14, (0.5, 0.55), (0.5, 0.55), vign=0.3)
        stamp(c, "ANY QUESTIONS?", W / 2, 640, tt, col=HIVIS, fg=INK, size=84, ang=-0.03)
        src = "Photo: Martin St-Amant / CC BY-SA 3.0"
    clip_bug(c, gt)
    source_tag(c, src, t - 0.3, y=1268, size=19)


def s11(c, t, d):  # M "Yeah. Can they come fix my gutters?"
    gt = STARTS[11] + t
    TG = wt(11, "gutters", 1.5) - 0.15
    bg(c, "hero", HERO, t, dim=0.5)
    # raised hand
    k = back(min(1, t / 0.25)); c.save(); c.translate(860, 560 - 30 * k); c.scale(k, k); c.rotate(0.15 * math.sin(t * 8))
    c.set_source_rgb(*hexc("F2C9A0")); rrect(c, -60, -40, 120, 150, 40); c.fill()
    for j in range(4): rrect(c, -58 + j * 30, -130, 26, 110, 13); c.fill()
    rrect(c, 60, -10, 30, 80, 15); c.fill()
    c.set_source_rgb(*SKY); c.rectangle(-60, 100, 120, 160); c.fill(); c.restore()
    house(c, t, gt, overflow=1.0, x0=W / 2 - 120, y0=1020, s=0.75)
    if t > TG: stamp(c, "FIX MY GUTTERS?", W / 2, 470, t - TG, col=SKY, fg=INK, size=78, ang=0.04)
    clip_bug(c, gt)
    source_tag(c, "Illustration · photo: Martin St-Amant / CC BY-SA 3.0", t - 0.3, y=1268, size=20)


def s12(c, t, d):  # F "[laughs] Sign the sheet. Follow How On Earth so you don't miss number two... the pyramid that chirps when you clap!"
    gt = STARTS[12] + t
    TSg = wt(12, "sign", 0.9) - 0.1; TF = wt(12, "follow", 2.0) - 0.15; TN = wt(12, "number", 4.0) - 0.15; TC = wt(12, "chirps", 5.9) - 0.15
    if t < TF:
        bg(c, "hero", HERO, t, dim=0.5)
        sheet(c, t + 0.3, W / 2, 760, sign=t - TSg)
        src = "Illustration · photo: Martin St-Amant / CC BY-SA 3.0"
    elif t < TN:
        tt = t - TF
        ph(c, HERO, tt, TN - TF, 1.05, 1.1, (0.47, 0.52), (0.47, 0.52), vign=0.2)
        k = back(min(1, tt / 0.35))
        c.save(); c.translate(W / 2, 640); c.scale(k, k)
        c.set_source_rgba(*INK, 0.95); rrect(c, -430, -120, 860, 240, 30); c.fill()
        tape(c, -430, -128, 430, -128, 22, off=gt * 60)
        text(c, "FOLLOW", 0, -6, 96, col=WHITE); text(c, "HOW ON EARTH", 0, 78, 52, col=HIVIS); c.restore()
        src = "Photo: Martin St-Amant / CC BY-SA 3.0"
    else:
        tt = t - TN
        ph(c, CHICHEN, tt, d - TN, 1.2, 1.32, (0.5, 0.55), (0.5, 0.5))
        pill(c, "NEXT: 7 WONDERS · 2/7", W / 2, 430, 56, tt, fg=HIVIS)
        if t > TC:
            chirp_waves(c, t - TC, W / 2, 900)
            stamp(c, "THE PYRAMID THAT CHIRPS?!", W / 2, 640, t - TC, col=HIVIS, fg=INK, size=60, ang=0.03)
        src = "Photo: Makalu / Pixabay — Chichen Itza, Mexico"
    clip_bug(c, gt)
    source_tag(c, src, t - 0.3, y=1268, size=20)


def s_end(c, t, d):
    ph(c, HERO, t, d, 1.0, 1.05, (0.47, 0.52), (0.47, 0.52), vign=0.2)
    c.set_source_rgba(*INK, 0.25); c.paint()
    end_card_logo(c, t, W / 2, 560, 210, LOGO)
    k = back(min(1, (t + 0.4) / 0.35))
    c.save(); c.translate(W / 2, 990); c.scale(k, k)
    c.set_source_rgba(*INK, 0.95); rrect(c, -460, -120, 920, 250, 36); c.fill()
    tape(c, -460, 130, 460, 130, 22, off=t * 60)
    text(c, "FOLLOW HOW ON EARTH", 0, -15, 62, col=WHITE)
    text(c, "NEXT: 7 WONDERS 2/7 · THE PYRAMID THAT CHIRPS", 0, 62, 34, col=HIVIS)
    c.restore()
    source_tag(c, "Photo: Martin St-Amant / CC BY-SA 3.0", t - 0.3, y=1268, size=20)


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s_end]
assert len(SCENES) == len(STARTS), (len(SCENES), len(STARTS))
SWIPE = (2, 4, 6, 8, 10, 12, 13)   # hazard-tape swipe on these cuts; others hard-cut on the beat
WIPE = 0.32


def tape_swipe(c, t, dur, draw_prev, draw_new):
    """a giant band of hazard tape sweeps diagonally across the frame — look v17 transition"""
    k = ease(t / dur)
    (draw_prev if k < 0.5 else draw_new)()
    x = lerp(-W * 1.7, W * 1.7, k)
    c.save(); c.translate(W / 2 + x, H / 2); c.rotate(-0.35)
    c.set_source_rgba(0, 0, 0, 0.35); c.rectangle(-520 + 30, -1400, 1040, 2800); c.fill()
    c.save(); c.rectangle(-520, -1400, 1040, 2800); c.clip(); c.set_source_rgb(*HIVIS); c.paint()
    c.set_source_rgb(*INK)
    for j in range(-12, 13):
        y = j * 240
        c.move_to(-520, y); c.line_to(520, y - 300); c.line_to(520, y - 180); c.line_to(-520, y + 120); c.close_path(); c.fill()
    c.restore(); c.restore()


def frame(c, gt, surf):
    i = max((j for j in ORDER if STARTS[j] <= gt + 1e-9), key=lambda j: STARTS[j])
    t = gt - STARTS[i]; d = DURS[i]
    c.set_source_rgb(*INK); c.paint()
    k = ORDER.index(i)
    if i in SWIPE and k > 0 and t < WIPE:
        p = ORDER[k - 1]
        tape_swipe(c, t, WIPE, lambda: SCENES[p](c, DURS[p] + t, DURS[p]), lambda: SCENES[i](c, t, d))
    else:
        SCENES[i](c, t, d)
    ticker(c, gt)
    badge(c, gt)
    if i in MO:
        lt = t - (PRE if k == 0 else 0)
        if lt >= 0:
            spk = MO[i].get("speaker")
            if FIRST.get(spk) == i: flat.name_tag(c, spk, lt + 0.2)
            captions(c, MO[i]["cap"], MO[i]["dur"], lt, speaker=spk, words=MO[i].get("words"))


def events():
    s = STARTS[:]; s0_ = PRE
    ev = [("whoosh", s[k] - 0.05) for k in SWIPE if s[k] > 0]
    ev += [("clank", 0.05), ("pop", 0.3), ("boom", s0_ + wt(0, "underground", 4.6))]
    ev += [("pop", s[1] + 0.1), ("ding", s[1] + wt(1, "forty", 1.4))]
    ev += [("thunk", s[2] + 0.1), ("thunder", s[2] + wt(2, "rain", 0.9))] + [("tick", s[2] + wt(2, "eighty", 1.9) + 0.1 * k) for k in range(10)]
    ev += [("splash", s[3] + wt(3, "gutters", 1.3)), ("trombone", s[3] + wt(3, "drizzle", 2.3) + 0.1)]
    ev += [("pop", s[4] + 0.2), ("thunk", s[4] + wt(4, "below", 1.4)), ("bubble", s[4] + wt(4, "crushed", 2.2))]
    ev += [("pop", s[5] + 0.1), ("bubble", s[5] + wt(5, "landlord", 2.0)), ("ding", s[5] + wt(5, "looking", 2.8))]
    ev += [("thunk", s[6] + 0.1), ("roar", s[6] + wt(6, "fault", 1.8)), ("crack", s[6] + wt(6, "fault", 1.8) + 0.25)]
    ev += [("thunk", s[7] + 0.05), ("scratch", s[7] + wt(7, "love", 1.0) - 0.1)]
    ev += [("thunk", s[8] + 0.05), ("whoosh", s[8] + wt(8, "paper", 3.2) - 0.25), ("clank", s[8] + wt(8, "paper", 3.2) + 0.25)]
    ev += [("pop", s[9] + 0.1)] + [("clank", s[9] + wt(9, "three", 3.1) - 0.1 + 0.25 * k) for k in range(3)] + [("trombone", s[9] + wt(9, "over", 3.9) + 0.2)]
    ev += [("roar", s[10] + wt(10, "bounce", 1.8) - 0.6), ("thunk", s[10] + wt(10, "settle", 2.9) + 0.3), ("ding", s[10] + wt(10, "any", 4.0))]
    ev += [("pop", s[11] + 0.05), ("splash", s[11] + wt(11, "gutters", 1.5))]
    ev += [("scratch", s[12] + wt(12, "sign", 0.9)), ("pop", s[12] + wt(12, "follow", 2.0)), ("ding", s[12] + wt(12, "number", 4.0))]
    ev += [("pop", s[12] + wt(12, "chirps", 5.9) + 0.12 * k) for k in range(3)] + [("applause", s[12] + wt(12, "clap", 6.6))]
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
        json.dump({"total": TOTAL, "events": [e for e in events() if 0 <= e[1] < TOTAL], "voice_offset": PRE, "music_style": "latin", "music_fade": 2.6, "speaker_db": {"M": 0.8}}, open("events.json", "w"))
        a, b = (int(v) for v in sys.argv[2:4]) if len(sys.argv) > 3 else (0, int(math.ceil(TOTAL * FPS)))
        out = sys.argv[4] if len(sys.argv) > 4 else "video.mp4"
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for f in range(a, b):
            frame(c, f / FPS, surf); p.stdin.write(surf.get_data())
        p.stdin.close(); p.wait(); print("frames", a, b, "total", TOTAL)

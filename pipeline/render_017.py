"""Video 017 — the Rockefeller Center Christmas Tree 2026 (teased in 016; trend: lit Wed 2 Dec 2026, in US news).
Posts Sun 6 Dec 2026 10:00 Sydney (US evening). "This eleven-ton tree just got a job in New York."
Facts: KTAR/AP Nov 2026 (76 ft Norway spruce, 11 tons, ~75 years old, West Edmeston NY, cut Thu 5 Nov, crane hoisted it
onto a flatbed truck, ~200 miles to Midtown, 50,000+ LEDs, 900-lb Swarovski star, lit 2 Dec, milled into lumber for
Habitat for Humanity); Secret NYC 2026 (100-ft flatbed, escorted by sheriff's deputies + state police, crews hammer a
spike into the trunk, crane lifts it off the trailer and sets it in place); 6sqft "10 things" (steel spike in the base,
four guy wires at its midpoint, ~5 miles of wire, scaffolding for the lights, Libeskind star 2018).
Structure NEW: "THE JOB INTERVIEW" — upbeat HR interviewer Jess (Jessica, F) interviews THE TREE itself (Eric, M, deadpan,
a drawn cartoon face on the real photo) who owns the punchlines; verdict callback "You're hired!".
NEW LOOK v14 "HR office": interview bug (REC dot, candidate no.), résumé card that fills in, ID lanyard badge, the tree's
drawn face + sunglasses + paparazzi flashes, drawn crane + steel spike + 4 guy wires illustrations, rule-of-three
"dress code" counters, calendar flip, paper-sheet swipe transition, HIRED rubber stamp, teaser card.
usage (work dir with meta.json, media/, clip_*/):  python render_017.py stills <prefix> t1 t2 ... | beats | full"""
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
PINE = hexc("1F6B3A"); PINED = hexc("0F3D20"); RED = hexc("D7263D"); GOLDY = hexc("FFC93C"); INK = hexc("15171E")
PAPER = hexc("FBF8F0"); BLUEP = hexc("2D5BD3"); WOOD = hexc("C98B4E"); NIGHT = hexc("0D1733"); TEAL = hexc("2EC4B6")
engine.CAP_ACCENT = GOLDY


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


HERO = Photo(M("Rockefeller_Christmas_Tree_Close-Up_2018"), maxz=1.3)        # Matthew Binebrink, CC BY-SA 4.0
WIDE = Photo(M("Rockefeller_Center_Christmas_Tree_2021__51770696938"), maxz=1.3)  # Anthony Quintano, CC BY 2.0
DAY = Photo(M("Christmas_Tree_at_Rockefeller_Center_IV"), maxz=1.3)            # zenmasterdod, CC BY-SA 2.0
BARE = Photo(M("Rockefeller_tree__New_york_city"), maxz=1.3)                    # Vickygupta2910, CC0 (tree going up)
SPRING = Photo(M("Grand_prismatic_spring"), maxz=1.3)                           # Jim Peaco, NPS, public domain
CVDESK = Photo(M("pixabay_photo_2580867"), maxz=1.3)                            # 5138153 / Pixabay
COP = Photo(M("pixabay_photo_2672366"), maxz=1.0)                               # Alexas_Fotos / Pixabay (toy police car)
CRANEP = Photo(M("pixabay_photo_2875654"), maxz=1.3)                            # Tama66 / Pixabay
PLANKS = Photo(M("pixabay_photo_1846972"), maxz=1.3)                            # Pexels / Pixabay
FRAME = Photo(M("pixabay_photo_19696"), maxz=1.3)                               # PublicDomainPictures / Pixabay
LIGHTS = Photo(M("pixabay_photo_7672443"), maxz=1.3)                            # MolnarSzabolcsErdely / Pixabay
SPRUCE = Photo(M("pixabay_photo_7242605"), maxz=1.3)                            # fotoblend / Pixabay
extract(M("pixabay_video_192357"), 5, 7, "clip_forest", crop=(1300, 0, 1215, 2160))   # D-GM / Pixabay
extract(M("pixabay_video_46216"), 5, 8, "clip_road", crop=(656, 0, 608, 1080))        # 14547655 / Pixabay
FOREST, ROAD = Clip("clip_forest"), Clip("clip_road")

avatar.CAST["jess_hr"] = {"skin": (0.86, 0.64, 0.5), "hair": (0.32, 0.18, 0.1), "shirt": (0.17, 0.36, 0.83), "style": "bun",
                          "bg": (0.12, 0.2, 0.45), "seed": 17, "glasses": True}
JH = avatar.CAST["jess_hr"]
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


# ---------------- HR-office graphics ----------------
def hr_bug(c, gt, sub="INTERVIEW"):
    c.save(); c.translate(56, 262)
    c.set_source_rgba(*INK, 0.88); rrect(c, 0, 0, 600, 64, 14); c.fill()
    c.set_source_rgb(*RED); c.arc(34, 32, 12 * (0.75 + 0.25 * math.sin(gt * 6)), 0, 2 * math.pi); c.fill()
    text(c, sub, 58, 44, 30, col=WHITE, align="left")
    c.set_source_rgb(*GOLDY); rrect(c, 300, 8, 290, 48, 10); c.fill()
    text(c, "CANDIDATE #017", 445, 42, 26, col=INK)
    c.restore()


def tree_face(c, x, y, s, gt, mood="deadpan", shades=False, look=0.0):
    """the tree's own cartoon face (drawn on the real photo): big eyes with heavy deadpan lids + a talking mouth"""
    m = TALK.mouth(gt - PRE, "M") if gt >= PRE else 0.0
    c.save(); c.translate(x, y); c.scale(s, s)
    blink = 1.0 if (gt * 0.9 + 0.3) % 3.7 < 0.12 else 0.0
    lid = {"deadpan": 0.48, "happy": 0.15, "shock": 0.0, "ouch": 0.0}.get(mood, 0.3)
    for sx in (-1, 1):
        ex = sx * 70
        c.set_source_rgba(0, 0, 0, 0.35); c.save(); c.translate(ex + 4, 6); c.scale(1, 1.15); c.arc(0, 0, 50, 0, 2 * math.pi); c.restore(); c.fill()
        c.set_source_rgb(1, 1, 1); c.save(); c.translate(ex, 0); c.scale(1, 1.15); c.arc(0, 0, 48, 0, 2 * math.pi); c.restore(); c.fill()
        if mood == "ouch":   # squeezed shut: > <
            c.set_source_rgb(*INK); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.move_to(ex - 26 * sx, -22); c.line_to(ex + 18 * sx, 0); c.line_to(ex - 26 * sx, 22); c.stroke()
        else:
            c.set_source_rgb(*INK); c.arc(ex + 10 * look + 6, 8, 20, 0, 2 * math.pi); c.fill()
            c.set_source_rgb(1, 1, 1); c.arc(ex + 10 * look + 12, 0, 6, 0, 2 * math.pi); c.fill()
            lh = max(lid, blink)
            if lh > 0:
                c.set_source_rgb(*PINED); c.save(); c.translate(ex, 0); c.scale(1, 1.15)
                c.rectangle(-52, -56, 104, 104 * lh); c.restore(); c.fill()
                c.set_source_rgb(*INK); c.set_line_width(6); c.move_to(ex - 50, -55 + 120 * lh); c.line_to(ex + 50, -55 + 120 * lh); c.stroke()
        c.set_source_rgb(1, 1, 1); c.set_line_width(5); c.save(); c.translate(ex, 0); c.scale(1, 1.15); c.arc(0, 0, 48, 0, 2 * math.pi); c.restore(); c.stroke()
    if shades:
        c.set_source_rgb(0.05, 0.05, 0.07)
        for sx in (-1, 1):
            rrect(c, sx * 70 - 62, -40, 124, 78, 26); c.fill()
        c.set_line_width(10); c.move_to(-10, -10); c.line_to(10, -10); c.stroke()
        c.set_source_rgba(1, 1, 1, 0.5); c.set_line_width(5); c.move_to(-110, -26); c.line_to(-80, -26); c.stroke(); c.move_to(30, -26); c.line_to(60, -26); c.stroke()
    # mouth
    mw = 70; mh = 10 + 46 * m
    if mood == "happy" and m < 0.1:
        c.set_source_rgb(*INK); c.set_line_width(10); c.arc(0, 90, 50, 0.2, math.pi - 0.2); c.stroke()
    elif mood == "ouch":
        c.set_source_rgb(*INK); c.save(); c.translate(0, 112); c.scale(1, 0.6 + m); c.arc(0, 0, 30, 0, 2 * math.pi); c.restore(); c.fill()
    else:
        c.set_source_rgb(0.25, 0.05, 0.06); c.save(); c.translate(0, 110); c.scale(mw, max(6, mh) / 2); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.fill()
        c.set_source_rgb(*INK); c.set_line_width(6); c.save(); c.translate(0, 110); c.scale(mw, max(6, mh) / 2); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.stroke()
    c.restore()


def jess(c, gt, x, y, s=0.45, mood="neutral"):
    i = TALK.line(max(0, gt - PRE)); spk = meta[i]["speaker"] if gt >= PRE else "F"
    m = TALK.mouth(gt - PRE, "F") if gt >= PRE else 0
    avatar_card(c, JH, x, y, s, gt, mouth=m, active=spk == "F", mood=mood, name="JESS · HR", col=GOLDY)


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


def rubber(c, s, x, y, t, col=RED, size=150, ang=-0.12):
    """ink rubber stamp (hollow, distressed) — the HIRED stamp"""
    if t <= 0: return
    k = min(1, t / 0.14); sc = lerp(2.2, 1.0, eout(k))
    w = text_w(c, s, size) + 80; h = size * 1.35
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(sc, sc)
    c.set_source_rgba(*col, 0.92 * k); c.set_line_width(14); rrect(c, -w / 2, -h / 2, w, h, 22); c.stroke()
    c.set_line_width(5); rrect(c, -w / 2 + 18, -h / 2 + 18, w - 36, h - 36, 14); c.stroke()
    text(c, s, 0, size * 0.36, size, col=col, alpha=0.95 * k)
    rng = np.random.default_rng(len(s))
    c.set_source_rgba(1, 1, 1, 0.35 * k)
    for _ in range(40):
        c.arc(rng.uniform(-w / 2, w / 2), rng.uniform(-h / 2, h / 2), rng.uniform(2, 7), 0, 2 * math.pi); c.fill()
    c.restore()


def pill(c, s, x, y, size, t, bgc=INK, fg=GOLDY, alpha=0.92):
    if t <= 0: return
    a = ease(t / 0.25); w = text_w(c, s, size) + 50
    if w > 1000: size *= 1000 / w; w = 1000
    c.set_source_rgba(*bgc, alpha * a); rrect(c, x - w / 2, y - size * 0.85, w, size * 1.4, size * 0.7); c.fill()
    text(c, s, x, y + size * 0.3, size, col=fg, alpha=a)


def tick_mark(c, x, y, s, k, col=PINE):
    if k <= 0: return
    c.save(); c.set_source_rgb(*col); c.set_line_width(12 * s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    p = [(x - 22 * s, y), (x - 6 * s, y + 18 * s), (x + 26 * s, y - 22 * s)]
    c.move_to(*p[0])
    if k < 0.4: c.line_to(lerp(p[0][0], p[1][0], k / 0.4), lerp(p[0][1], p[1][1], k / 0.4))
    else: c.line_to(*p[1]); u = min(1, (k - 0.4) / 0.6); c.line_to(lerp(p[1][0], p[2][0], u), lerp(p[1][1], p[2][1], u))
    c.stroke(); c.restore()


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


def resume(c, t, x, y, rows, k_rows, title="RÉSUMÉ", s=1.0, ang=-0.03):
    """paper résumé card on a clipboard; rows [(label, value)], k_rows = how many rows are filled (float)"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    kk = back(min(1, max(0, t) / 0.3)); c.scale(kk, kk)
    c.set_source_rgba(0, 0, 0, 0.4); rrect(c, -380 + 14, -300 + 18, 760, 600, 24); c.fill()
    c.set_source_rgb(*WOOD); rrect(c, -390, -310, 780, 620, 26); c.fill()
    c.set_source_rgb(*PAPER); rrect(c, -360, -270, 720, 560, 12); c.fill()
    c.set_source_rgb(0.75, 0.76, 0.8); rrect(c, -90, -330, 180, 70, 16); c.fill()
    c.set_source_rgb(0.5, 0.52, 0.56); c.set_line_width(5); rrect(c, -90, -330, 180, 70, 16); c.stroke()
    text(c, title, 0, -190, 56, col=INK)
    c.set_source_rgb(*RED); c.rectangle(-300, -165, 600, 6); c.fill()
    for j, (lab, val) in enumerate(rows):
        yy = -95 + j * 82; u = k_rows - j
        text(c, lab, -300, yy, 32, col=(0.45, 0.47, 0.52), align="left")
        if u > 0:
            s_ = val[:max(1, int(len(val) * min(1, u * 1.6)))]
            text(c, s_, -110, yy, 36, col=INK, align="left")
    c.restore()


def badge_id(c, x, y, t, s=1.0):
    """ID lanyard badge 'NEW HIRE' swinging in"""
    if t <= 0: return
    sw = 0.25 * math.exp(-t * 2.2) * math.sin(t * 9)
    c.save(); c.translate(x, y - 260 * (1 - eout(min(1, t / 0.4)))); c.rotate(sw); c.scale(s, s)
    c.set_source_rgb(*RED); c.set_line_width(14)
    c.move_to(-60, -260); c.line_to(0, -90); c.line_to(60, -260); c.stroke()
    c.set_source_rgb(0.7, 0.72, 0.76); rrect(c, -22, -100, 44, 30, 6); c.fill()
    c.set_source_rgba(0, 0, 0, 0.35); rrect(c, -142, -66, 300, 200, 20); c.fill()
    c.set_source_rgb(1, 1, 1); rrect(c, -150, -74, 300, 200, 20); c.fill()
    c.set_source_rgb(*PINE); rrect(c, -150, -74, 300, 58, 20); c.fill(); c.rectangle(-150, -40, 300, 24); c.fill()
    text(c, "NEW HIRE", 0, -32, 34, col=WHITE)
    # tiny tree mugshot
    c.set_source_rgb(*PINE); c.move_to(-100, 100); c.line_to(-60, 0); c.line_to(-20, 100); c.close_path(); c.fill()
    c.set_source_rgb(*GOLDY); c.arc(-60, 0, 8, 0, 2 * math.pi); c.fill()
    text(c, "N. SPRUCE", 50, 40, 28, col=INK); text(c, "11 TONS", 50, 84, 26, col=RED)
    c.restore()


def flashes(c, t, seed=1, n=6, rate=7.0):
    """paparazzi camera flashes"""
    rng = np.random.default_rng(seed)
    xs = rng.uniform(80, W - 80, 40); ys = rng.uniform(380, 1250, 40)
    for j in range(n):
        ph_ = (t * rate / n + j / n) % 1
        if ph_ < 0.12:
            q = (int(t * rate / n + j / n) * 7 + j) % 40
            a = 1 - ph_ / 0.12; x, y = xs[q], ys[q]
            g = cairo.RadialGradient(x, y, 0, x, y, 170)
            g.add_color_stop_rgba(0, 1, 1, 1, 0.95 * a); g.add_color_stop_rgba(1, 1, 1, 1, 0)
            c.set_source(g); c.arc(x, y, 170, 0, 2 * math.pi); c.fill()
            c.set_source_rgba(1, 1, 1, a); c.set_line_width(5)
            for k in range(4):
                an = k * math.pi / 4; c.move_to(x - 110 * math.cos(an), y - 110 * math.sin(an)); c.line_to(x + 110 * math.cos(an), y + 110 * math.sin(an)); c.stroke()


def draw_tree(c, x, y, h, lean=0.0, lights=False, t=0.0, star_=False):
    """simple drawn spruce standing at (x, y=base), height h; lean = rotation in rad"""
    c.save(); c.translate(x, y); c.rotate(lean)
    c.set_source_rgb(0.42, 0.26, 0.12); c.rectangle(-h * 0.035, -h * 0.12, h * 0.07, h * 0.14); c.fill()
    for j in range(5):
        y0 = -h * 0.1 - j * h * 0.17; wdt = h * (0.32 - j * 0.055)
        c.set_source_rgb(*(PINE if j % 2 == 0 else hexc("267A44")))
        c.move_to(-wdt, y0); c.line_to(0, y0 - h * 0.3); c.line_to(wdt, y0); c.close_path(); c.fill()
    if lights:
        rng = np.random.default_rng(3)
        for q in range(60):
            u = rng.uniform(0.05, 0.92); yy = -h * 0.1 - u * h * 0.85; ww = h * 0.3 * (1 - u) * rng.uniform(-0.95, 0.95)
            on = 0.5 + 0.5 * math.sin(t * 6 + q)
            c.set_source_rgba(*[(1, 0.3, 0.3), (1, 0.85, 0.2), (0.3, 0.7, 1), (0.4, 1, 0.5)][q % 4], 0.5 + 0.5 * on); c.arc(ww, yy, 7, 0, 2 * math.pi); c.fill()
    if star_:
        star(c, 0, -h * 0.98, h * 0.07)
    c.restore()


def star(c, x, y, r, fill=1.0, col=GOLDY, alpha=1):
    c.save(); c.translate(x, y); c.move_to(0, -r)
    for k in range(1, 10):
        rr = r if k % 2 == 0 else r * 0.45; a = -math.pi / 2 + k * math.pi / 5
        c.line_to(rr * math.cos(a), rr * math.sin(a))
    c.close_path(); c.set_source_rgba(*col, alpha * fill); c.fill_preserve()
    c.set_source_rgba(*INK, alpha); c.set_line_width(4); c.stroke(); c.restore()


def crane_scene(c, t, k_lower, spike_k=1.0, label_t=-1):
    """illustration: a crawler crane lowers the tree (hanging vertical) onto a steel spike in the plaza"""
    gy = 1180
    c.set_source_rgba(0.55, 0.56, 0.6, 0.95); c.rectangle(0, gy, W, 140); c.fill()
    c.set_source_rgba(1, 1, 1, 0.15)
    for j in range(12): c.rectangle(j * 100, gy, 4, 140); c.fill()
    # crane body (right)
    c.set_source_rgb(*GOLDY); rrect(c, 760, gy - 150, 260, 110, 14); c.fill()
    c.set_source_rgb(*INK); rrect(c, 740, gy - 50, 300, 46, 20); c.fill()
    for wx in range(770, 1020, 50): c.set_source_rgb(0.3, 0.3, 0.32); c.arc(wx, gy - 27, 16, 0, 2 * math.pi); c.fill()
    c.set_source_rgb(0.7, 0.85, 0.95); rrect(c, 930, gy - 140, 70, 60, 8); c.fill()
    # boom
    bx0, by0, bx1, by1 = 820, gy - 120, 420, 330
    c.set_source_rgb(*GOLDY); c.set_line_width(30); c.move_to(bx0, by0); c.line_to(bx1, by1); c.stroke()
    c.set_source_rgb(*INK); c.set_line_width(3)
    for j in range(12):
        u0, u1 = j / 12, (j + 1) / 12
        c.move_to(lerp(bx0, bx1, u0) - 10, lerp(by0, by1, u0)); c.line_to(lerp(bx0, bx1, u1) + 10, lerp(by0, by1, u1)); c.stroke()
    # cable + hanging tree
    hy = lerp(560, 760, eout(k_lower)); tx = 420 + 6 * math.sin(t * 2.2) * (1 - k_lower)
    c.set_source_rgb(0.15, 0.15, 0.18); c.set_line_width(5); c.move_to(bx1, by1); c.line_to(tx, hy - 360); c.stroke()
    th = 560; base = hy + 200 * eout(k_lower) - 0
    draw_tree(c, tx, min(gy - 6, base + 220 * eout(k_lower)), th, lean=0.03 * math.sin(t * 2.2) * (1 - k_lower))
    # spike
    if spike_k > 0:
        c.set_source_rgb(0.62, 0.65, 0.7); c.move_to(420 - 16, gy + 4); c.line_to(420, gy - 70 * min(1, spike_k)); c.line_to(420 + 16, gy + 4); c.close_path(); c.fill()
        c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
    if label_t > 0:
        c.set_source_rgb(*GOLDY); c.set_line_width(5); c.move_to(450, gy - 40); c.line_to(640, gy - 220); c.line_to(760, gy - 220); c.stroke()
        pill(c, "STEEL SPIKE", 830, gy - 220, 36, label_t, bgc=INK, fg=GOLDY)


def guy_wires(c, t, k, walk=0.0):
    """illustration: tree held by 4 guy wires from its midpoint to the plaza; the tree tries to wander off"""
    gy = 1180
    c.set_source_rgba(0.55, 0.56, 0.6, 0.95); c.rectangle(0, gy, W, 140); c.fill()
    lean = 0.06 * math.sin(t * 5) * walk; x = W / 2 + 30 * math.sin(t * 5) * walk
    draw_tree(c, x, gy - 4, 820, lean=lean)
    my = gy - 4 - 820 * 0.5
    anchors = [(90, gy + 40), (300, gy + 70), (W - 300, gy + 70), (W - 90, gy + 40)]
    for j, (ax, ay) in enumerate(anchors):
        u = eout(min(1, max(0, k * 4 - j)))
        if u <= 0: continue
        mx = x + (-60 if ax < W / 2 else 60)
        c.set_source_rgb(0.1, 0.1, 0.12); c.set_line_width(6); c.move_to(mx, my); c.line_to(lerp(mx, ax, u), lerp(my, ay, u)); c.stroke()
        c.set_source_rgb(*GOLDY); c.arc(lerp(mx, ax, u), lerp(my, ay, u), 12, 0, 2 * math.pi); c.fill()


def calendar(c, x, y, t, month="JANUARY", s=1.0):
    k = back(min(1, max(0, t) / 0.3))
    c.save(); c.translate(x, y); c.scale(s * k, s * k); c.rotate(0.04)
    c.set_source_rgba(0, 0, 0, 0.4); rrect(c, -230 + 12, -250 + 16, 460, 500, 26); c.fill()
    c.set_source_rgb(*PAPER); rrect(c, -230, -250, 460, 500, 26); c.fill()
    c.set_source_rgb(*RED); rrect(c, -230, -250, 460, 140, 26); c.fill(); c.rectangle(-230, -150, 460, 40); c.fill()
    text(c, month, 0, -160, 58, col=WHITE)
    for j in range(5):
        for q in range(7):
            c.set_source_rgba(*INK, 0.15); rrect(c, -200 + q * 58, -80 + j * 62, 46, 46, 8); c.fill()
    c.set_source_rgb(*PINE); c.set_line_width(10); c.arc(-200 + 3 * 58 + 23, -80 + 1 * 62 + 23, 34, 0, 2 * math.pi); c.stroke()
    c.restore()


def hot_spring_card(c, t, x, y):
    card(c, SPRING, t, x, y, 860, ang=0.03, col=GOLDY)


# ---------------- scenes ----------------
def s0(c, t, d):   # F "This eleven-ton tree just got a job in New York."  (scene from 0, line at PRE)
    gt = t
    ph(c, HERO, t, d, 1.05, 1.22, (0.5, 0.62), (0.5, 0.52), vign=0.25)
    s_ = back(min(1, (t + 0.4) / 0.3))   # hook on frame 1 (thumbnail)
    c.save(); c.translate(W / 2, 450); c.scale(s_, s_); c.rotate(-0.03)
    text(c, "THIS 11-TON TREE", 0, -40, 86, col=WHITE, stroke=16)
    text(c, "JUST GOT A JOB?!", 0, 70, 96, col=GOLDY, stroke=16); c.restore()
    tree_face(c, W / 2 + 10, 880, 1.3, gt, mood="deadpan", look=-0.4)
    lt = t - PRE
    badge_id(c, W / 2 + 290, 1110, lt - wt(0, "job", 2.0) + 0.1, s=0.75)
    hr_bug(c, gt)
    source_tag(c, "Photo: Matthew Binebrink / CC BY-SA 4.0 — Rockefeller Center tree", t - 0.6, y=1340, size=20)


def s1(c, t, d):   # M "[deadpan] Seventy-five years of standing still. Finally, a career."
    gt = STARTS[1] + t
    TF = wt(1, "finally", 2.3) - 0.1
    clip(c, FOREST, t, vign=0.3)
    yrs = int(75 * eout(min(1, t / max(0.5, TF - 0.3))))
    c.set_source_rgba(*INK, 0.85); rrect(c, 140, 360, 800, 230, 30); c.fill()
    text(c, f"{yrs}", W / 2 - 120, 520, 150, col=GOLDY)
    text(c, "YEARS", W / 2 + 140, 470, 56, col=WHITE); text(c, "STANDING STILL", W / 2 + 140, 535, 36, col=(0.8, 0.85, 0.9))
    # little Zzz above the treetops
    for j in range(3):
        u = ((t * 0.6 + j / 3) % 1)
        text(c, "z", 760 + 40 * j + 30 * u, 900 - 160 * u, 40 + 20 * j, col=WHITE, alpha=1 - u, stroke=5)
    if t > TF: stamp(c, "FINALLY, A CAREER.", W / 2, 720, t - TF, col=PINE, size=76, ang=0.03)
    hr_bug(c, gt)
    source_tag(c, "Video: D-GM / Pixabay · the 2026 tree is ~75 years old (AP)", t - 0.3, y=1340, size=20)


ROWS = [("NAME", "Norway spruce"), ("AGE", "about 75"), ("FROM", "West Edmeston, NY"), ("HEIGHT", "76 ft"), ("WEIGHT", "11 tons")]


def s2(c, t, d):   # F "So, how did you get here?"
    gt = STARTS[2] + t
    ph(c, CVDESK, t, d, 1.1, 1.2, (0.62, 0.62), (0.62, 0.64))
    c.set_source_rgba(*INK, 0.55); c.paint()
    resume(c, t, W / 2, 720, ROWS, t * 3.2)
    jess(c, gt, 860, 1130, 0.42, mood="curious")
    hr_bug(c, gt)
    source_tag(c, "Photo: 5138153 / Pixabay · facts: AP, 6sqft", t - 0.3, y=1340, size=20)


def tree_truck(c, x, y, s, t):
    """drawn flatbed truck with the tree lying on it (illustration)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgb(0.85, 0.18, 0.2); rrect(c, 260, -40, 150, 110, 16); c.fill()
    c.set_source_rgb(0.7, 0.85, 0.95); rrect(c, 300, -25, 80, 45, 8); c.fill()
    c.set_source_rgb(0.3, 0.3, 0.34); c.rectangle(-460, 40, 730, 30); c.fill()
    c.set_source_rgb(0.12, 0.45, 0.2)
    c.move_to(-470, 20); c.line_to(220, -70); c.line_to(220, 70); c.close_path(); c.fill()
    for j in range(7):
        xx = -400 + j * 88; c.set_source_rgb(0.1, 0.38, 0.17); c.move_to(xx, 22); c.line_to(xx + 70, -46 + j * 5); c.line_to(xx + 70, 70 - j * 5); c.close_path(); c.fill()
    c.set_source_rgb(0.4, 0.25, 0.12); c.rectangle(220, -12, 40, 30); c.fill()
    c.set_source_rgb(*INK)
    for wx in (-400, -260, 180, 340): c.arc(wx, 84, 30, 0, 2 * math.pi); c.fill()
    c.restore()


def s3(c, t, d):   # M "Cut down, craned onto a flatbed, then two hundred miles to Manhattan."
    gt = STARTS[3] + t
    clip(c, ROAD, t, vign=0.3, dim=0.15)
    steps = [("CUT DOWN", wt(3, "cut", 0.1)), ("CRANED", wt(3, "craned", 0.8)), ("FLATBED", wt(3, "flatbed", 1.6))]
    c.set_source_rgba(*PAPER, 0.95); rrect(c, 120, 340, 840, 300, 26); c.fill()
    for j, (s_, tw) in enumerate(steps):
        y = 420 + j * 84; k = (t - tw) / 0.3
        c.set_source_rgba(*INK, 0.25); rrect(c, 170, y - 34, 56, 56, 10); c.fill()
        tick_mark(c, 198, y - 6, 1.1, k)
        text(c, s_, 260, y + 12, 50, col=INK if k > 0 else (0.6, 0.6, 0.65), align="left")
    TM = wt(3, "two", 2.4) - 0.1
    x = lerp(-500, W + 500, min(1, max(0, (t - TM + 0.4) / max(1.0, d - TM + 0.4)))) if t > TM - 0.4 else -600
    tree_truck(c, x, 1010, 0.8, t)
    if t > TM:
        c.set_source_rgba(*INK, 0.88); rrect(c, 90, 1150, 900, 90, 20); c.fill()
        u = min(1, (t - TM) / max(0.5, d - TM - 0.2))
        c.set_source_rgb(*GOLDY); rrect(c, 110, 1170, 860 * u, 50, 14); c.fill()
        text(c, f"WEST EDMESTON  >  {int(200 * u)} MI  >  MANHATTAN", W / 2, 1208, 30, col=WHITE if u < 0.6 else INK)
    hr_bug(c, gt)
    source_tag(c, "Video: 14547655 / Pixabay · truck: illustration · AP: ~200 miles", t - 0.3, y=1340, size=20)


def s4(c, t, d):   # F "[laughs] With a police escort?!"
    gt = STARTS[4] + t
    TP = wt(4, "police", 1.0) - 0.15
    clip(c, ROAD, 3 + t, vign=0.3, dim=0.3)
    card(c, COP, t - 0.05, W / 2, 780, 900, ang=-0.03, col=WHITE)
    on = int(t * 8) % 2
    for side, col in ((-1, (1, 0.15, 0.15)), (1, (0.2, 0.4, 1))):
        a = 0.55 if (on == (side > 0)) else 0.1
        g = cairo.RadialGradient(W / 2 + side * 380, 450, 0, W / 2 + side * 380, 450, 520)
        g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, *col, 0); c.set_source(g); c.paint()
    if t > TP: stamp(c, "A POLICE ESCORT?!", W / 2, 470, t - TP, col=BLUEP, size=80, ang=-0.04)
    pill(c, "REAL: deputies + state police", W / 2, 1130, 34, t - TP - 0.6, fg=WHITE)
    jess(c, gt, 860, 1130, 0.34, mood="excited")
    hr_bug(c, gt)
    source_tag(c, "Photo: Alexas_Fotos / Pixabay (toy car) · Secret NYC 2026", t - 0.3, y=1340, size=20)


def s5(c, t, d):   # M "I'm a celebrity now. With sap."
    gt = STARTS[5] + t
    TS = wt(5, "sap", 1.5) - 0.1
    ph(c, HERO, t, d, 1.15, 1.25, (0.45, 0.55), (0.5, 0.55))
    flashes(c, t, seed=2)
    tree_face(c, W / 2 + 30, 880, 0.9, gt, mood="happy", shades=True)
    pill(c, "CELEBRITY STATUS", W / 2, 420, 58, t, bgc=RED, fg=WHITE)
    if t > TS: stamp(c, "WITH SAP.", W / 2, 560, t - TS, col=PINE, size=96, ang=0.05)
    hr_bug(c, gt)
    source_tag(c, "Photo: Matthew Binebrink / CC BY-SA 4.0", t - 0.3, y=1340, size=20)


def s6(c, t, d):   # F "Okay, so how do you stand up?"
    gt = STARTS[6] + t
    ph(c, BARE, t, d, 1.3, 1.4, (0.5, 0.42), (0.5, 0.38))
    pill(c, "HOW DO YOU STAND UP?", W / 2, 420, 58, t, fg=GOLDY)
    for j in range(3):
        u = min(1, max(0, (t - 0.3 - 0.2 * j) / 0.3))
        text(c, "?", 260 + 280 * j, 700 + 30 * math.sin(t * 4 + j), 140 * back(u), col=GOLDY, stroke=12, alpha=u)
    jess(c, gt, 860, 1130, 0.4, mood="curious")
    hr_bug(c, gt)
    source_tag(c, "Photo: Vickygupta2910 / CC0 — the tree going up", t - 0.3, y=1340, size=20)


def s7(c, t, d):   # M "A crane lowers me onto a steel spike. In my foot."
    gt = STARTS[7] + t
    TS = wt(7, "steel", 1.4) - 0.1; TF = wt(7, "foot", 2.8) - 0.1
    bg(c, "bare", BARE, t, f=(0.5, 0.35), dim=0.5)
    k = min(1, t / max(0.8, TF))
    crane_scene(c, t, k, spike_k=(t - TS + 0.3) / 0.3, label_t=t - TS)
    pill(c, "A CRANE LOWERS IT...", W / 2, 400, 56, t, fg=GOLDY)
    if t > TF:
        stamp(c, "IN MY FOOT.", W / 2, 540, t - TF, col=RED, size=96, ang=-0.05)
        for j in range(5):
            a = j * 1.2566 + t * 2; text(c, "*", 420 + 110 * math.cos(a), 1120 + 50 * math.sin(a), 70, col=GOLDY, stroke=6)
    hr_bug(c, gt)
    source_tag(c, "Illustration (simplified) · Time Out, Secret NYC: crane + steel spike", t - 0.3, y=1340, size=20)


def s8(c, t, d):   # F "[sarcastic] That's not a job. That's a piercing."
    gt = STARTS[8] + t
    TP = wt(8, "piercing", 1.5) - 0.15
    bg(c, "bare", BARE, t, f=(0.5, 0.35), dim=0.55)
    # zoomed cartoon trunk with a big ring "piercing"
    c.set_source_rgb(0.45, 0.28, 0.13); rrect(c, 340, 520, 400, 760, 30); c.fill()
    c.set_source_rgba(0.3, 0.18, 0.08, 0.8); c.set_line_width(6)
    for j in range(7): c.move_to(370 + j * 55, 530); c.curve_to(360 + j * 55, 800, 390 + j * 55, 1000, 370 + j * 55, 1270); c.stroke()
    if t > TP:
        kk = back(min(1, (t - TP) / 0.25))
        c.set_source_rgb(*GOLDY); c.set_line_width(26 * kk); c.arc(540, 980, 90 * kk, 0, 2 * math.pi); c.stroke()
        c.set_source_rgba(1, 1, 1, 0.7); c.set_line_width(8 * kk); c.arc(540, 980, 90 * kk, -2.4, -1.6); c.stroke()
        stamp(c, "THAT'S A PIERCING.", W / 2, 420, t - TP, col=INK, fg=GOLDY, size=78)
    else:
        pill(c, "THAT'S NOT A JOB...", W / 2, 420, 58, t, fg=WHITE)
    jess(c, gt, 860, 1130, 0.4, mood="playful")
    hr_bug(c, gt)
    source_tag(c, "Illustration", t - 0.3, y=1340, size=20)


def s9(c, t, d):   # M "Then four cables hold my waist... so I don't wander off."
    gt = STARTS[9] + t
    TW = wt(9, "wander", 2.4) - 0.1; TC = wt(9, "cables", 0.6) - 0.1
    bg(c, "day", DAY, t, f=(0.5, 0.3), dim=0.5)
    walk = 1.0 if t > TW else 0.0
    guy_wires(c, t, (t - TC) / 0.8, walk=walk)
    pill(c, "4 CABLES AT THE WAIST", W / 2, 400, 54, t - TC, fg=GOLDY)
    if t > TW: stamp(c, "SO I DON'T WANDER OFF", W / 2, 530, t - TW, col=PINE, size=70)
    hr_bug(c, gt)
    source_tag(c, "Illustration · 6sqft: four guy wires at its midpoint", t - 0.3, y=1340, size=20)


def s10(c, t, d):  # F "Dress code?"
    gt = STARTS[10] + t
    ph(c, LIGHTS, t, d, 1.3, 1.4, (0.5, 0.5), (0.5, 0.5))
    stamp(c, "DRESS CODE?", W / 2, 620, t, col=GOLDY, fg=INK, size=110, ang=-0.05)
    jess(c, gt, 860, 1130, 0.42, mood="curious")
    hr_bug(c, gt)
    source_tag(c, "Photo: MolnarSzabolcsErdely / Pixabay", t - 0.3, y=1340, size=20)


def s11(c, t, d):  # M "Fifty thousand lights, five miles of wire... and a nine-hundred-pound hat."
    gt = STARTS[11] + t
    T1 = wt(11, "fifty", 0.0); T2 = wt(11, "five", 1.4) - 0.1; T3 = wt(11, "nine", 2.9) - 0.15
    if t < T3:
        ph(c, LIGHTS if t < T2 else HERO, t, d, 1.15 if t < T2 else 1.3, 1.25 if t < T2 else 1.4, (0.5, 0.5), (0.5, 0.55))
        n = int(50000 * eout(min(1, (t - T1) / 0.8)))
        c.set_source_rgba(*INK, 0.85); rrect(c, 120, 360, 840, 170, 28); c.fill()
        text(c, f"{n:,} LIGHTS", W / 2, 470, 84, col=GOLDY)
        if t > T2:
            m_ = min(5, int(5 * eout((t - T2) / 0.7)) + 1)
            c.set_source_rgba(*INK, 0.85); rrect(c, 120, 560, 840, 150, 28); c.fill()
            text(c, f"{m_} MILES OF WIRE", W / 2, 660, 72, col=WHITE)
            # a wire snaking across
            c.set_source_rgb(0.1, 0.5, 0.2); c.set_line_width(8)
            for j in range(80):
                u = j / 79 * min(1, (t - T2) / 0.8); xx = 60 + 960 * u; yy = 900 + 60 * math.sin(u * 14)
                (c.move_to if j == 0 else c.line_to)(xx, yy)
            c.stroke()
        src = "Photo: MolnarSzabolcsErdely / Pixabay" if t < T2 else "Photo: Matthew Binebrink / CC BY-SA 4.0"
    else:
        tt = t - T3
        ph(c, HERO, tt, d - T3, 1.6, 1.7, (0.5, 0.0), (0.5, 0.0))
        c.set_source_rgb(*GOLDY); c.set_line_width(10); c.arc(W / 2, 880, 210 + 10 * math.sin(tt * 6), 0, 2 * math.pi); c.stroke()
        stamp(c, "900-POUND HAT", W / 2, 400, tt, col=RED, size=84, ang=0.04)
        pill(c, "Swarovski star (2026: 900 lb)", W / 2, 1180, 34, tt - 0.4, fg=WHITE)
        src = "Photo: Matthew Binebrink / CC BY-SA 4.0 · AP: 50,000+ LEDs, 900-lb star"
    hr_bug(c, gt)
    source_tag(c, src, t - 0.3, y=1340, size=20)


def s12(c, t, d):  # F "And in January? Retirement?"
    gt = STARTS[12] + t
    TR = wt(12, "retirement", 1.0) - 0.1
    bg(c, "lights", LIGHTS, t, dim=0.3)
    calendar(c, W / 2, 760, t)
    if t > TR: stamp(c, "RETIREMENT?", W / 2, 400, t - TR, col=PINE, size=90, ang=-0.04)
    jess(c, gt, 860, 1150, 0.38, mood="curious")
    hr_bug(c, gt)
    source_tag(c, "Photo: MolnarSzabolcsErdely / Pixabay · on display until 9 Jan (AP)", t - 0.3, y=1340, size=20)


def s13(c, t, d):  # M "[deadpan] They mill me into lumber... for Habitat for Humanity homes."
    gt = STARTS[13] + t
    TH = wt(13, "habitat", 1.6) - 0.15
    if t < TH:
        ph(c, PLANKS, t, d, 1.1, 1.2, (0.5, 0.5), (0.52, 0.5))
        stamp(c, "MILLED INTO LUMBER", W / 2, 520, t - 0.3, col=WOOD, size=76, ang=0.03)
        tree_face(c, W / 2, 880, 0.8, gt, mood="deadpan")
        src = "Photo: Pexels / Pixabay"
    else:
        tt = t - TH
        ph(c, FRAME, tt, d - TH, 1.1, 1.22, (0.5, 0.5), (0.5, 0.45))
        stamp(c, "HABITAT FOR HUMANITY HOMES", W / 2, 470, tt, col=PINE, size=58)
        src = "Photo: PublicDomainPictures / Pixabay · AP: milled into lumber for Habitat for Humanity"
    hr_bug(c, gt)
    source_tag(c, src, t - 0.3, y=1340, size=19)


def s14(c, t, d):  # F "From Christmas tree to front door. You're hired! Follow How On Earth for more... next: the hot spring painted by microbes!"
    gt = STARTS[14] + t
    TH = wt(14, "hired", 2.2) - 0.1; TF = wt(14, "follow", 3.0) - 0.15; TN = wt(14, "next", 4.9) - 0.15
    if t < TF:
        ph(c, FRAME, t, TF, 1.15, 1.25, (0.5, 0.5), (0.48, 0.5))
        pill(c, "CHRISTMAS TREE  >  FRONT DOOR", W / 2, 420, 46, t, fg=GOLDY)
        jess(c, gt, 860, 1130, 0.42, mood="excited")
        if t > TH: rubber(c, "HIRED!", W / 2, 720, t - TH, col=RED, size=170)
        src = "Photo: PublicDomainPictures / Pixabay"
    elif t < TN:
        tt = t - TF
        ph(c, WIDE, tt, TN - TF, 1.1, 1.18, (0.4, 0.5), (0.4, 0.45))
        k = back(min(1, tt / 0.35))
        c.save(); c.translate(W / 2, 560); c.scale(k, k)
        c.set_source_rgba(*PINE, 0.96); rrect(c, -420, -110, 840, 220, 30); c.fill()
        text(c, "FOLLOW", 0, -10, 96, col=WHITE); text(c, "HOW ON EARTH", 0, 70, 50, col=GOLDY); c.restore()
        badge_id(c, W / 2, 1040, tt, s=0.7)
        src = "Photo: Anthony Quintano / CC BY 2.0"
    else:
        tt = t - TN
        bg(c, "spring", SPRING, tt, dim=0.55)
        pill(c, "NEXT:", W / 2, 400, 60, tt, fg=GOLDY)
        hot_spring_card(c, tt, W / 2, 760)
        TP = wt(14, "painted", 6.3) - 0.15 - TN
        if tt > TP: stamp(c, "PAINTED BY MICROBES?!", W / 2, 1140, tt - TP, col=GOLDY, fg=INK, size=62, ang=0.04)
        src = "Photo: Jim Peaco / NPS (public domain) — Grand Prismatic Spring"
    hr_bug(c, gt)
    source_tag(c, src, t - 0.3, y=1340, size=20)


def s_end(c, t, d):
    ph(c, HERO, t, d, 1.0, 1.06, (0.5, 0.7), (0.5, 0.7))
    c.set_source_rgba(*INK, 0.2); c.paint()
    end_card_logo(c, t, W / 2, 560, 210, LOGO)
    k = back(min(1, (t + 0.4) / 0.35))
    c.save(); c.translate(W / 2, 990); c.scale(k, k)
    c.set_source_rgba(*PAPER, 0.97); rrect(c, -460, -120, 920, 250, 36); c.fill()
    c.set_source_rgba(*PINE, 1); c.set_line_width(10); rrect(c, -445, -105, 890, 220, 28); c.stroke()
    text(c, "FOLLOW HOW ON EARTH", 0, -15, 62, col=PINE)
    text(c, "NEXT: THE RAINBOW HOT SPRING", 0, 62, 44, col=INK)
    c.restore()
    source_tag(c, "Photo: Matthew Binebrink / CC BY-SA 4.0", t - 0.3, y=1340, size=20)


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s_end]
assert len(SCENES) == len(STARTS), (len(SCENES), len(STARTS))
SWIPE = (1, 3, 5, 7, 10, 12, 14, 15)   # paper-sheet swipe on these cuts; others hard-cut on the beat
WIPE = 0.34


def paper_swipe(c, t, dur, draw_prev, draw_new):
    """a résumé sheet slides diagonally across the frame (with a paper clip) — new look v14 transition"""
    k = ease(t / dur)
    (draw_prev if k < 0.5 else draw_new)()
    x = lerp(-W * 1.6, W * 1.6, k)
    c.save(); c.translate(W / 2 + x, H / 2); c.rotate(-0.22)
    c.set_source_rgba(0, 0, 0, 0.35); c.rectangle(-560 + 30, -1300 + 30, 1120, 2600); c.fill()
    c.set_source_rgb(*PAPER); c.rectangle(-560, -1300, 1120, 2600); c.fill()
    c.set_source_rgba(*BLUEP, 0.25); c.set_line_width(4)
    for j in range(40): c.move_to(-520, -1200 + j * 64); c.line_to(520, -1200 + j * 64); c.stroke()
    c.set_source_rgba(*RED, 0.5); c.move_to(-420, -1300); c.line_to(-420, 1300); c.stroke()
    text(c, "HOW ON EARTH HR", 0, -40, 70, col=PINE); text(c, "CANDIDATE #017", 0, 50, 50, col=INK)
    c.restore()


def garland(c, gt):
    """festive pine garland with twinkling bulbs along the top edge (fills the top band: edge-band check + look v14)"""
    c.save()
    g = cairo.LinearGradient(0, 0, 0, 150); g.add_color_stop_rgba(0, *hexc("2E8B4E"), 0.95); g.add_color_stop_rgba(0.7, *PINE, 0.85); g.add_color_stop_rgba(1, *PINE, 0)
    c.set_source(g); c.rectangle(0, 0, W, 150); c.fill()
    rng = np.random.default_rng(21)
    for j in range(140):   # needles
        x = rng.uniform(0, W); y = rng.uniform(0, 95); a = rng.uniform(-0.9, 0.9)
        c.set_source_rgba(*(hexc("4FB36B") if j % 3 else hexc("0F3D20")), 0.8); c.set_line_width(5)
        c.move_to(x, y); c.line_to(x + 34 * math.cos(a), y + 34 * math.sin(a)); c.stroke()
    c.set_source_rgba(*GOLDY, 0.9); c.set_line_width(4)
    for j in range(41):
        x = j * W / 40; y = 70 + 28 * math.sin(j * 0.8)
        (c.move_to if j == 0 else c.line_to)(x, y)
    c.stroke()
    cols = [(1, 0.25, 0.25), GOLDY, (0.35, 0.65, 1), (0.4, 1, 0.5)]
    for j in range(20):
        x = 27 + j * 54; y = 70 + 28 * math.sin(j * 54 / (W / 40) * 0.8) + 14
        on = 0.55 + 0.45 * math.sin(gt * 5 + j * 1.7)
        c.set_source_rgba(*cols[j % 4], 0.35 * on); c.arc(x, y, 22, 0, 2 * math.pi); c.fill()
        c.set_source_rgba(*cols[j % 4], 0.6 + 0.4 * on); c.arc(x, y, 10, 0, 2 * math.pi); c.fill()
    c.restore()


def frame(c, gt, surf):
    i = max((j for j in ORDER if STARTS[j] <= gt + 1e-9), key=lambda j: STARTS[j])
    t = gt - STARTS[i]; d = DURS[i]
    c.set_source_rgb(*INK); c.paint()
    k = ORDER.index(i)
    if i in SWIPE and k > 0 and t < WIPE:
        p = ORDER[k - 1]
        paper_swipe(c, t, WIPE, lambda: SCENES[p](c, DURS[p] + t, DURS[p]), lambda: SCENES[i](c, t, d))
    else:
        SCENES[i](c, t, d)
    garland(c, gt)
    badge(c, gt)
    if i in MO:
        lt = t - (PRE if k == 0 else 0)
        if lt >= 0: captions(c, MO[i]["cap"], MO[i]["dur"], lt, speaker=MO[i].get("speaker"), words=MO[i].get("words"))


def events():
    s = STARTS[:]; s0_ = PRE
    ev = [("whoosh", s[k] - 0.05) for k in SWIPE if s[k] > 0]
    ev += [("pop", 0.05), ("ding", s0_ + wt(0, "job", 2.0))]
    ev += [("tick", s[1] + 0.1 + 0.12 * k) for k in range(8)] + [("ding", s[1] + wt(1, "finally", 2.3))]
    ev += [("pop", s[2] + 0.2 + 0.3 * k) for k in range(4)]
    ev += [("crack", s[3] + wt(3, "cut", 0.1)), ("clank", s[3] + wt(3, "craned", 0.8)), ("thunk", s[3] + wt(3, "flatbed", 1.6)), ("roar", s[3] + wt(3, "two", 2.4))]
    ev += [("buzz", s[4] + wt(4, "police", 1.0) - 0.1)]
    ev += [("pop", s[5] + 0.2 + 0.35 * k) for k in range(5)] + [("trombone", s[5] + wt(5, "sap", 1.5) + 0.05)]
    ev += [("pop", s[6] + 0.3), ("pop", s[6] + 0.5), ("pop", s[6] + 0.7)]
    ev += [("drill", s[7] + 0.2), ("clank", s[7] + wt(7, "steel", 1.4)), ("boom", s[7] + wt(7, "foot", 2.8))]
    ev += [("scratch", s[8] + wt(8, "piercing", 1.5) - 0.1)]
    ev += [("clank", s[9] + wt(9, "cables", 0.6) + 0.2 * k) for k in range(4)] + [("trombone", s[9] + wt(9, "wander", 2.4))]
    ev += [("ding", s[10] + 0.05)]
    ev += [("tick", s[11] + 0.08 * k) for k in range(8)] + [("pop", s[11] + wt(11, "five", 1.4)), ("boom", s[11] + wt(11, "nine", 2.9))]
    ev += [("pop", s[12] + 0.1), ("ding", s[12] + wt(12, "retirement", 1.0))]
    ev += [("drill", s[13] + 0.3), ("clank", s[13] + wt(13, "habitat", 1.6))]
    ev += [("thunk", s[14] + wt(14, "hired", 2.2)), ("applause", s[14] + wt(14, "hired", 2.2) + 0.1),
           ("pop", s[14] + wt(14, "follow", 3.0)), ("ding", s[14] + wt(14, "next", 4.9)), ("bubble", s[14] + wt(14, "painted", 6.3))]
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

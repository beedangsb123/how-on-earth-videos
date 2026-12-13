"""Video 026 — 7 WONDERS #7/7 (FINALE): the Great Wall of China (teased in 025: "the wall held together with sticky rice").
Posts Tue 15 Dec 2026 10:00 Sydney (US evening). SPICY #3 (Bidhan 2026-12-11: dating / fashion, cheeky never sexual).
"Parts of the Great Wall are glued together... with sticky rice!"
Facts: National Geographic + phys.org 2010 (Bingjian Zhang, Zhejiang University: lime mortar mixed with sticky-rice soup;
the rice's amylopectin keeps the calcium carbonate crystals small and compact; water resistant; used ~1,500 years; part of a
Ming tomb "so firm that a bulldozer could do nothing about it"); Ripley's (Ming-era Great Wall sections bound with slaked
lime + sweet rice flour); Wikipedia "Sticky rice mortar" (widespread in the Ming dynasty, incl. the Great Wall).
Careful wording: "PARTS of the Great Wall"; no "visible from space" myth; the tomb is only named, never shown or joked about.
Structure NEW: "COOKING SHOW" — CHEF LI (M, Eric) presents the recipe, MAYA the taster (F, Jessica) gets the punchlines.
NEW LOOK v23 "cooking show": show bug "COOKING WITH WALLS", a recipe card whose ingredients tick off on the spoken word,
a nutrition-facts label for the wall ("CARBS: YES"), a microscope split (lime alone: big crystals + gaps where water
drips in / lime + rice: tiny packed crystals, water beads off), a white flag out of a bulldozer, a jar-lid chat with the
reactor's ex, a 7/7 checklist and the WHAT IF teaser over the Burj Khalifa with a stair counter. NEW transition: a STEAM
WIPE (soft white puffs rise through the frame on each cut, never full white). Sound: new audio2 "spoon" + "timer".
No faces for the speakers: colour-coded captions + name tags. Music "eastasia" (China).
usage (work dir with meta.json, media/):  python render_026.py stills <prefix> t1 t2 ... | beats | full [a b out]"""
import cairo, json, math, os, sys, glob, subprocess
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine
from engine import *
from photo import Photo, to_ctx, blur, haze
from photo import finish as _finish
import flat

Image.MAX_IMAGE_PIXELS = None
INK = hexc("1A1410"); TOMATO = hexc("E8442E"); BUTTER = hexc("FFD166"); CREAM = hexc("FFF6E5"); MINT = hexc("3DDC97")
SKY = hexc("4CC3FF"); GREY = hexc("8A8F9C"); PINK = hexc("FF6FA8"); RICE = (1.0, 0.98, 0.92); JADE = hexc("1F8A70")
engine.CAP_ACCENT = BUTTER


def finish(a, t, **kw): return _finish(haze(a, t), t, **kw)


meta = json.load(open("meta.json"))
ORIG = [m.get("orig", i) for i, m in enumerate(meta)]
MO = {o: m for o, m in zip(ORIG, meta)}
NLINES = 8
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


HERO = Photo(M("pixabay_photo_8191166"), maxz=1.3)    # HI-MXWG / Pixabay (Great Wall + watchtower, bright)
WALK = Photo(M("pixabay_photo_5483516"), maxz=1.3)    # viarami / Pixabay (on the wall, Beijing)
MIST = Photo(M("pixabay_photo_3022907"), maxz=1.3)    # JLB1988 / Pixabay (wall over misty ridges)
SUNSET = Photo(M("pixabay_photo_7389299"), maxz=1.3)  # gdmoonkiller / Pixabay (wall at sunset)
STEAM = Photo(M("pixabay_photo_820012"), maxz=1.3)    # Republica / Pixabay (steaming pot)
POT = Photo(M("pixabay_photo_544071"), maxz=1.3)      # congerdesign / Pixabay (pot + wooden spoon)
DOZER = Photo(M("pixabay_photo_2195329"), maxz=1.3)   # dimitrisvetsikas1969 / Pixabay (bulldozer)
BURJ = Photo(M("pixabay_photo_1420494"), maxz=1.3)    # WildPixar / Pixabay (Burj Khalifa, portrait)
RICEB = M("pixabay_photo_67411")                      # mikuratv / Pixabay (bowl of rice)
JAR = M("pixabay_photo_1961538")                      # Daria-Yakovleva / Pixabay (glass jar with lid)

flat.use_speaker_colours(engine, {"M": ("CHEF LI", "the recipe", BUTTER), "F": ("MAYA", "taste tester", PINK)})
FIRST = {}
for _o in ORIG: FIRST.setdefault(MO[_o]["speaker"], _o)
_BL = {}


def blurred(key, photo, f=(0.5, 0.5), dim=0.55, z=1.0):
    if key not in _BL: _BL[key] = blur(_finish(photo.kb(0, z, z, f, f), 0), 16, dim)
    return _BL[key]


def bg(c, key, photo, t, f=(0.5, 0.5), dim=0.55, z=1.0):
    to_ctx(c, haze(blurred(key, photo, f, dim, z), t, amt=30).astype(np.uint8))


def ph(c, photo, t, d, z0=1.0, z1=1.12, f0=(0.5, 0.5), f1=(0.5, 0.5), vign=0.35):
    to_ctx(c, finish(photo.kb(min(1, max(0, t) / max(d, 0.1)), z0, z1, f0, f1), t, vign=vign))


stamp = flat.stamp


def pill(c, s, x, y, size, t, bgc=INK, fg=BUTTER, alpha=0.92):
    flat.pill(c, s, x, y, size, t, bgc=bgc, fg=fg, alpha=alpha)


# ---------------- look v23 "cooking show" graphics ----------------
def show_bug(c, gt):
    """series bug: a little chef-hat chip + 'COOKING WITH WALLS · 7 WONDERS · 7/7 FINALE'"""
    c.save(); c.translate(56, 280)
    c.set_source_rgba(*INK, 0.88); rrect(c, 0, 0, 760, 64, 32); c.fill()
    c.set_source_rgb(*TOMATO); rrect(c, 8, 8, 64, 48, 24); c.fill()
    c.set_source_rgb(*WHITE)   # tiny chef hat
    for dx in (-10, 0, 10): c.arc(40 + dx, 26 + (2 if dx else -2), 9, 0, 2 * math.pi); c.fill()
    c.rectangle(29, 28, 22, 14); c.fill()
    text(c, "COOKING WITH WALLS · 7 WONDERS · 7/7", 414, 43, 26, col=WHITE)
    c.restore()


def rice_rain(c, t, n=46, seed=11, y0=360, y1=1250, speed=(500, 900), settle=True):
    rng = np.random.default_rng(seed)
    for j in range(n):
        x0 = rng.uniform(50, W - 50); v = rng.uniform(*speed); ph_ = rng.uniform(0, 0.8)
        y = y0 + v * max(0, t - ph_ * 0.5)
        if y > y1:
            if not settle: continue
            y = y1 - (j % 6) * 7
        c.save(); c.translate(x0, y); c.rotate(j * 1.7 + t * 2); c.set_source_rgba(*RICE, 0.96)
        c.scale(1, 0.45); c.arc(0, 0, 12, 0, 2 * math.pi); c.fill(); c.restore()


def mortar_lens(c, x, y, r, t, gt):
    """magnifier over a brick joint: bricks with a white 'rice mortar' seam full of grains"""
    if t <= 0: return
    k = back(min(1, t / 0.35)); c.save(); c.translate(x, y); c.scale(k, k)
    c.set_source_rgba(0, 0, 0, 0.35); c.arc(10, 14, r + 18, 0, 2 * math.pi); c.fill()
    c.arc(0, 0, r, 0, 2 * math.pi); c.clip()
    c.set_source_rgb(*hexc("9C6B4E")); c.paint()
    rng = np.random.default_rng(3)
    for row in range(-4, 5):   # bricks
        off = 60 if row % 2 else 0
        for col in range(-4, 5):
            bx = col * 170 + off - 85; by = row * 80 - 36
            c.set_source_rgb(*lerpc(hexc("8E5A3E"), hexc("B07C5A"), rng.uniform(0, 1))); rrect(c, bx + 9, by + 9, 152, 62, 6); c.fill()
    c.set_source_rgb(*hexc("E9E2D0"))
    for row in range(-4, 5):   # mortar seams
        c.rectangle(-r, row * 80 - 36 - 4, 2 * r, 14); c.fill()
    for j in range(60):   # rice grains in the seams
        gx = rng.uniform(-r, r); gy = (rng.integers(-4, 5)) * 80 - 36 + 3
        c.save(); c.translate(gx, gy); c.rotate(rng.uniform(-0.4, 0.4)); c.scale(1, 0.45)
        c.set_source_rgb(*RICE); c.arc(0, 0, 9, 0, 2 * math.pi); c.fill(); c.restore()
    c.reset_clip()
    c.set_source_rgb(*hexc("2A2A30")); c.set_line_width(20); c.arc(0, 0, r, 0, 2 * math.pi); c.stroke()
    c.set_line_width(34); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(r * 0.72, r * 0.72); c.line_to(r * 1.25, r * 1.25); c.stroke()
    c.restore()


def heart(c, x, y, s, t, crack_k=0.0, glue_k=0.0):
    if t <= 0: return
    k = back(min(1, t / 0.3)); c.save(); c.translate(x, y); c.scale(s * k, s * k)
    for side in (-1, 1):
        off = side * 14 * crack_k
        c.save(); c.translate(off, 0)
        c.move_to(0, -40)
        if side < 0: c.curve_to(-20, -110, -150, -90, -120, 10); c.line_to(0, 120); c.line_to(-20, 40); c.line_to(10, -10); c.close_path()
        else: c.curve_to(20, -110, 150, -90, 120, 10); c.line_to(0, 120); c.line_to(-20, 40); c.line_to(10, -10); c.close_path()
        c.set_source_rgb(*PINK); c.fill_preserve(); c.set_source_rgb(*WHITE); c.set_line_width(5); c.stroke(); c.restore()
    if glue_k > 0:
        for j in range(int(7 * glue_k)):
            c.save(); c.translate(-6 + (j % 2) * 10, -30 + j * 20); c.rotate(0.6 * (j % 2 - 0.5)); c.scale(1, 0.45)
            c.set_source_rgb(*RICE); c.arc(0, 0, 13, 0, 2 * math.pi); c.fill(); c.restore()
    c.restore()


def recipe_card(c, x, y, t, items, title="MING DYNASTY MORTAR"):
    """index-card recipe: items = list of (text, tick_time)"""
    if t <= 0: return
    k = back(min(1, t / 0.35)); c.save(); c.translate(x, y); c.rotate(-0.03); c.scale(k, k)
    c.set_source_rgba(0, 0, 0, 0.35); rrect(c, -420 + 10, -170 + 14, 840, 420, 22); c.fill()
    c.set_source_rgb(*CREAM); rrect(c, -420, -170, 840, 420, 22); c.fill()
    c.set_source_rgba(*SKY, 0.35); c.set_line_width(3)
    for j in range(5): c.move_to(-390, -40 + j * 66); c.line_to(390, -40 + j * 66); c.stroke()
    c.set_source_rgb(*TOMATO); c.rectangle(-420, -170, 840, 14); c.fill()
    text(c, "RECIPE", -380, -105, 34, col=TOMATO, align="left"); text(c, title, -380, -62, 42, col=INK, align="left")
    for j, (s, tk) in enumerate(items):
        yy = 20 + j * 88
        c.set_source_rgb(*INK); c.set_line_width(5); rrect(c, -380, yy - 34, 44, 44, 8); c.stroke()
        if t > tk:
            q = eout(min(1, (t - tk) / 0.25)); c.set_source_rgb(*JADE); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.move_to(-372, yy - 12); c.line_to(-372 + 12 * q, yy - 12 + 14 * q)
            if q > 0.5: c.line_to(-372 + 12 + 26 * (q - 0.5) * 2, yy + 2 - 34 * (q - 0.5) * 2)
            c.stroke()
        text(c, s, -310, yy, 44, col=INK if t > tk else GREY, align="left")
    c.restore()


def nutrition(c, x, y, t, rows):
    """our own drawn 'nutrition facts' panel for the wall; rows = (label, value, show_time, highlight)"""
    if t <= 0: return
    k = back(min(1, t / 0.35)); c.save(); c.translate(x, y); c.rotate(0.03); c.scale(k, k)
    c.set_source_rgba(0, 0, 0, 0.35); rrect(c, -300 + 10, -260 + 14, 600, 560, 12); c.fill()
    c.set_source_rgb(*WHITE); rrect(c, -300, -260, 600, 560, 12); c.fill()
    c.set_source_rgb(*INK); c.set_line_width(6); rrect(c, -284, -244, 568, 528, 6); c.stroke()
    text(c, "Wall Facts", -260, -180, 60, col=INK, align="left")
    c.rectangle(-270, -160, 540, 14); c.fill()
    text(c, "Serving size: 1 wall", -260, -110, 32, col=INK, align="left")
    c.rectangle(-270, -90, 540, 6); c.fill()
    for j, (lab, val, st, hi) in enumerate(rows):
        if t < st: continue
        yy = -30 + j * 80
        if hi: c.set_source_rgba(*BUTTER, 0.8); c.rectangle(-272, yy - 46, 544, 66); c.fill()
        text(c, lab, -260, yy, 40, col=INK, align="left"); text(c, val, 260, yy, 40, col=TOMATO if hi else INK, align="right")
        c.set_source_rgb(*INK); c.rectangle(-270, yy + 22, 540, 3); c.fill()
    c.restore()


def crystals(c, x, y, r, t, packed, water_t, label):
    """microscope circle: lime crystals; packed=False -> big jagged blocks with gaps (water drips through),
    packed=True -> tiny tight crystals (water beads on top and rolls off)"""
    if t <= 0: return
    k = back(min(1, t / 0.35)); c.save(); c.translate(x, y); c.scale(k, k)
    c.set_source_rgba(0, 0, 0, 0.4); c.arc(8, 12, r + 14, 0, 2 * math.pi); c.fill()
    c.save(); c.arc(0, 0, r, 0, 2 * math.pi); c.clip()
    c.set_source_rgb(*hexc("12324A")); c.paint()
    rng = np.random.default_rng(5 if packed else 9)
    if packed:
        for j in range(420):
            px = rng.uniform(-r, r); py = rng.uniform(-r * 0.55, r)
            s_ = rng.uniform(7, 13); c.save(); c.translate(px, py); c.rotate(rng.uniform(0, 3))
            c.set_source_rgb(*lerpc(hexc("DCE7EE"), WHITE, rng.uniform(0, 1))); c.rectangle(-s_, -s_ * 0.7, 2 * s_, 1.4 * s_); c.fill(); c.restore()
        for j in range(26):   # amylopectin 'glue' strands (gold)
            px = rng.uniform(-r, r); py = rng.uniform(-r * 0.5, r)
            c.set_source_rgba(*BUTTER, 0.8); c.set_line_width(3); c.move_to(px, py); c.curve_to(px + 15, py - 10, px + 25, py + 10, px + 40, py); c.stroke()
    else:
        for j in range(26):
            px = rng.uniform(-r, r); py = rng.uniform(-r * 0.45, r); s_ = rng.uniform(26, 46)
            c.save(); c.translate(px, py); c.rotate(rng.uniform(0, 3)); c.set_source_rgb(*lerpc(hexc("C9D6DF"), WHITE, rng.uniform(0, 1)))
            c.move_to(-s_, -s_ * 0.4); c.line_to(0, -s_ * 0.8); c.line_to(s_, -s_ * 0.2); c.line_to(s_ * 0.6, s_ * 0.7); c.line_to(-s_ * 0.7, s_ * 0.5); c.close_path(); c.fill(); c.restore()
    tw = t - water_t   # water drops
    if tw > 0:
        for j in range(6):
            px = -r * 0.6 + j * r * 0.24; ph_ = (tw * 1.2 + j * 0.17) % 1.0
            if packed:   # bead on the surface and roll off sideways
                py = -r * 0.62 - 14 + min(ph_, 0.3) * 40; px += (max(0, ph_ - 0.3)) * (r * 1.4) * (1 if j > 2 else -1)
            else:        # fall straight through the gaps
                py = -r * 0.8 + ph_ * r * 1.9
            c.set_source_rgba(*SKY, 0.95); c.arc(px, py, 13, 0, 2 * math.pi); c.fill()
            c.move_to(px - 13, py); c.line_to(px, py - 24); c.line_to(px + 13, py); c.close_path(); c.fill()
    c.restore()
    c.set_source_rgb(*(JADE if packed else TOMATO)); c.set_line_width(14); c.arc(0, 0, r, 0, 2 * math.pi); c.stroke()
    c.restore()
    pill(c, label, x, y + r + 60, 36, t, bgc=JADE if packed else TOMATO, fg=WHITE)


def white_flag(c, x, y, t, gt):
    if t <= 0: return
    q = eout(min(1, t / 0.4)); c.save(); c.translate(x, y)
    c.set_source_rgb(*hexc("5A4632")); c.set_line_width(10); c.move_to(0, 0); c.line_to(0, -320 * q); c.stroke()
    if q > 0.6:
        wv = 12 * math.sin(gt * 9)
        c.set_source_rgb(*WHITE); c.move_to(0, -320 * q); c.curve_to(80, -340 * q + wv, 140, -300 * q - wv, 210, -320 * q + wv)
        c.line_to(210, -200 * q + wv); c.curve_to(140, -180 * q - wv, 80, -220 * q + wv, 0, -200 * q); c.close_path(); c.fill()
    c.restore()


def chat(c, x, y, t, msgs, who="ex (muted)"):
    if t <= 0: return
    k = back(min(1, t / 0.3)); c.save(); c.translate(x, y); c.scale(k, k)
    c.set_source_rgba(0, 0, 0, 0.35); rrect(c, -400 + 8, -40 + 12, 800, 330, 34); c.fill()
    c.set_source_rgba(0.99, 0.97, 0.98, 0.97); rrect(c, -400, -40, 800, 330, 34); c.fill()
    text(c, who, -370, 8, 30, col=GREY, align="left")
    for j, (s, mine, st) in enumerate(msgs):
        if t < st: continue
        kk = back(min(1, (t - st) / 0.25)); w = text_w(c, s, 34) + 50; yy = 80 + j * 90
        c.save(); c.translate(360 if mine else -360, yy); c.scale(kk, kk)
        x0 = -w if mine else 0
        c.set_source_rgb(*(PINK if mine else hexc("E7E3EA"))); rrect(c, x0, -32, w, 64, 32); c.fill()
        text(c, s, x0 + w / 2, 12, 34, col=WHITE if mine else INK); c.restore()
    c.restore()


def checklist(c, x, y, t, items, every=0.16):
    if t <= 0: return
    k = back(min(1, t / 0.3)); c.save(); c.translate(x, y); c.scale(k, k)
    c.set_source_rgba(*INK, 0.9); rrect(c, -330, -60, 660, 70 + 62 * len(items), 28); c.fill()
    for j, s in enumerate(items):
        yy = 6 + j * 62; on = t > 0.2 + j * every
        c.set_source_rgb(*(MINT if on else GREY)); rrect(c, -300, yy - 34, 40, 40, 8); c.fill()
        if on:
            c.set_source_rgb(*INK); c.set_line_width(7); c.move_to(-292, yy - 14); c.line_to(-282, yy - 4); c.line_to(-266, yy - 26); c.stroke()
        text(c, s, -240, yy, 36, col=WHITE if on else GREY, align="left")
    c.restore()


# ---------------- scenes ----------------
def s0(c, t, d):   # M "[excited] Parts of the Great Wall are glued together... with sticky rice!"
    ph(c, HERO, t, d, 1.0, 1.14, (0.62, 0.45), (0.66, 0.5), vign=0.2)
    TS = wt(0, "sticky", 2.7) + PRE - 0.15; TG = wt(0, "glued", 1.6) + PRE - 0.1
    s_ = back(min(1, (t + 0.4) / 0.3))   # hook text on frame 1 (thumbnail)
    c.save(); c.translate(W / 2, 480); c.scale(s_, s_); c.rotate(-0.03)
    text(c, "GREAT WALL GLUED", 0, -40, 86, col=WHITE, stroke=16)
    text(c, "WITH STICKY RICE?!", 0, 66, 92, col=BUTTER, stroke=16); c.restore()
    if t > 0.7: rice_rain(c, t - 0.7, n=40, y0=600, y1=1240)
    mortar_lens(c, 300, 930, 210, t - TG, t)
    if t > TS: stamp(c, "THE SECRET INGREDIENT", W / 2 + 90, 1160, t - TS, col=TOMATO, size=58, ang=0.03)
    show_bug(c, t)
    source_tag(c, "Photo: HI-MXWG / Pixabay · mortar joint drawn", t - 0.6, y=1268, size=20)


def s1(c, t, d):   # F "[laughs] Rice?! That's more than held my last relationship together."
    gt = STARTS[1] + t
    TR = wt(1, "relationship", 2.6) - 0.15; TM = wt(1, "more", 1.4) - 0.1
    bg(c, "mist", MIST, t, dim=0.8)
    flat.proof(c, RICEB, t + 3.0, W / 2, 720, 760, ang=-0.03)
    pill(c, "RICE?!", W / 2, 440, 70, t - 0.05, bgc=TOMATO, fg=WHITE)
    if t > TM:
        crk = min(1, (t - TM) / 0.4); glue = 0 if t < TR else min(1, (t - TR) / 0.5)
        heart(c, W / 2 + 290, 960, 1.15, t - TM, crack_k=crk * (1 - 0.8 * glue), glue_k=glue)
    if t > TR: stamp(c, "STRONGER THAN MY LAST RELATIONSHIP", W / 2, 1170, t - TR, col=PINK, size=46, ang=-0.04)
    show_bug(c, gt)
    source_tag(c, "Photos: mikuratv, JLB1988 / Pixabay", t - 0.3, y=1268, size=20)


def s2(c, t, d):   # M "Welcome back to the kitchen! Ming dynasty recipe: slaked lime... plus sticky rice soup."
    gt = STARTS[2] + t
    TK = wt(2, "kitchen", 1.0) - 0.1; TMg = wt(2, "ming", 1.9) - 0.15; TL = wt(2, "lime", 3.3); TSo = wt(2, "soup", 5.0)
    if t < TMg:
        ph(c, STEAM, t, TMg, 1.0, 1.1, (0.62, 0.45), (0.65, 0.4), vign=0.25)
        k = back(min(1, max(0, t - TK + 0.2) / 0.35))
        c.save(); c.translate(W / 2, 640); c.rotate(-0.04); c.scale(k, k)
        c.set_source_rgba(*TOMATO, 0.96); rrect(c, -440, -120, 880, 240, 40); c.fill()
        text(c, "COOKING", 0, -12, 96, col=WHITE); text(c, "WITH WALLS", 0, 78, 64, col=BUTTER); c.restore()
        src = "Photo: Republica / Pixabay"
    else:
        tt = t - TMg
        bg(c, "pot", POT, t, dim=0.75)
        flat.year_tag(c, "MING DYNASTY 1368–1644", tt, x=70, y=440)
        recipe_card(c, W / 2, 860, tt, [("SLAKED LIME", TL - TMg + 0.1), ("STICKY RICE SOUP", TSo - TMg - 0.3)])
        src = "Photo: congerdesign / Pixabay · recipe: Zhejiang University (2010)"
    show_bug(c, gt)
    source_tag(c, src, t - 0.3, y=1268, size=20)


def s3(c, t, d):   # F "[sarcastic] Oh good. A wall that needs carbs. Same."
    gt = STARTS[3] + t
    TC = wt(3, "carbs", 1.6) - 0.15; TS = wt(3, "same", 2.5) - 0.1
    ph(c, WALK, t, d, 1.15, 1.25, (0.35, 0.45), (0.33, 0.42), vign=0.25)
    nutrition(c, W / 2 + 150, 850, t - 0.15, [("Bricks", "lots", 0.2, False), ("Lime", "yes", 0.35, False),
                                             ("Carbs", "YES", TC, True)])
    if t > TS: stamp(c, "SAME.", 250, 1160, t - TS, col=PINK, size=110, ang=-0.08)
    show_bug(c, gt)
    source_tag(c, "Photo: viarami / Pixabay · label = a joke", t - 0.3, y=1268, size=20)


def s4(c, t, d):   # M "The rice starch keeps the lime's crystals tiny and packed tight. Water barely gets in."
    gt = STARTS[4] + t
    TT = wt(4, "tiny", 2.0) - 0.15; TP = wt(4, "packed", 2.6) - 0.1; TWa = wt(4, "water", 3.6) - 0.15
    bg(c, "hero", HERO, t, dim=0.7)
    pill(c, "UNDER THE MICROSCOPE", W / 2, 430, 50, t - 0.05, fg=SKY)
    crystals(c, W / 2 - 245, 760, 205, t - 0.25, False, TWa, "LIME ONLY")
    crystals(c, W / 2 + 245, 760, 205, t - TT, True, TWa, "LIME + RICE")
    if TP < t < TWa: pill(c, "TINY + PACKED TIGHT", W / 2, 1120, 52, t - TP, fg=BUTTER)
    if t > TWa: stamp(c, "WATER BARELY GETS IN", W / 2, 1160, t - TWa, col=JADE, size=58, ang=-0.03)
    show_bug(c, gt)
    source_tag(c, "Diagram (simplified) · Zhejiang University / National Geographic 2010", t - 0.3, y=1268, size=20)


def s5(c, t, d):   # M "Ming builders even used it on a tomb so solid... a bulldozer gave up."
    gt = STARTS[5] + t
    TB = wt(5, "bulldozer", 2.8) - 0.15; TG = wt(5, "gave", 3.6) - 0.1
    if t < TB:
        ph(c, SUNSET, t, TB, 1.0, 1.12, (0.5, 0.5), (0.55, 0.48), vign=0.25)
        pill(c, "SAME MORTAR, MING ERA", W / 2, 440, 50, t - 0.05, fg=BUTTER)
        pill(c, "SO SOLID...", W / 2, 1130, 60, t - wt(5, "solid", 2.2) + 0.1, bgc=TOMATO, fg=WHITE)
        src = "Photo: gdmoonkiller / Pixabay · National Geographic (2010)"
    else:
        tt = t - TB
        push = 1.0 + 0.25 * eout(min(1, tt / 0.5)); jolt = 14 * math.sin(tt * 55) * max(0, 1 - tt / 0.35)
        to_ctx(c, finish(DOZER.kb(0, push, push, (0.45, 0.55), (0.45, 0.55)), t, vign=0.25))
        c.save(); c.translate(jolt, 0)
        white_flag(c, 640, 1000, t - TG, gt)
        c.restore()
        pill(c, "BULLDOZER vs RICE", W / 2, 440, 54, tt, fg=BUTTER)
        if t > TG: stamp(c, "RICE 1 · BULLDOZER 0", W / 2, 1160, t - TG, col=INK, fg=BUTTER, size=62, ang=-0.04)
        src = "Photo: dimitrisvetsikas1969 / Pixabay · white flag drawn"
    show_bug(c, gt)
    source_tag(c, src, t - 0.3, y=1268, size=20)


def s6(c, t, d):   # F "[laughs] A bulldozer gave up? My ex gave up on a jar lid."
    gt = STARTS[6] + t
    TE = wt(6, "ex", 1.9) - 0.15; TJ = wt(6, "jar", 3.0) - 0.15
    bg(c, "dozer", DOZER, t, dim=0.6)
    flat.proof(c, JAR, t + 3.0, W / 2 - 230, 800, 470, ang=-0.05)
    if t > TE:
        chat(c, W / 2 + 60, 540, t - TE, [("can u open this?", True, 0.1), ("too tight. i'm out", False, max(0.5, TJ - TE))])
    if t > TJ:
        stamp(c, "GAVE UP ON A JAR LID", W / 2 + 60, 1160, t - TJ, col=PINK, size=60, ang=-0.05)
    show_bug(c, gt)
    source_tag(c, "Photos: Daria-Yakovleva, dimitrisvetsikas1969 / Pixabay", t - 0.3, y=1268, size=20)


def s7(c, t, d):   # F "That's all seven! Follow How On Earth... next, a brand-new series: what if you took the stairs up the Burj Khalifa?"
    gt = STARTS[7] + t
    TF = wt(7, "follow", 1.0) - 0.1; TN = wt(7, "next", 2.9) - 0.15; TW = wt(7, "what", 4.3) - 0.15; TSt = wt(7, "stairs", 5.4) - 0.15
    if t < TN:
        ph(c, SUNSET, t, TN, 1.05, 1.15, (0.5, 0.5), (0.45, 0.45), vign=0.2)
        checklist(c, W / 2, 470, t, ["Machu Picchu", "Chichén Itzá", "Colosseum", "Christ the Redeemer", "Taj Mahal", "Petra", "Great Wall"], every=0.1)
        if t > TF:
            k = back(min(1, (t - TF) / 0.35))
            c.save(); c.translate(W / 2, 1080); c.scale(k, k)
            c.set_source_rgba(*INK, 0.95); rrect(c, -430, -100, 860, 200, 30); c.fill()
            c.set_source_rgb(*TOMATO); rrect(c, -430, -100, 860, 18, 9); c.fill()
            text(c, "FOLLOW", 0, 6, 86, col=WHITE); text(c, "HOW ON EARTH", 0, 74, 46, col=BUTTER); c.restore()
        src = "Photo: gdmoonkiller / Pixabay"
    else:
        tt = t - TN
        ph(c, BURJ, tt, d - TN, 1.0, 1.15, (0.45, 0.65), (0.45, 0.35), vign=0.2)
        pill(c, "NEW SERIES", W / 2, 430, 52, tt, bgc=TOMATO, fg=WHITE)
        if t > TW:
            k = back(min(1, (t - TW) / 0.35)); c.save(); c.translate(W / 2, 600); c.scale(k, k); c.rotate(-0.03)
            text(c, "WHAT IF...?", 0, 30, 120, col=BUTTER, stroke=16); c.restore()
        if t > TSt:
            n = int(2909 * eout(min(1, (t - TSt) / 1.4)))
            c.save(); c.set_source_rgba(*INK, 0.9); rrect(c, W / 2 - 330, 1040, 660, 130, 30); c.fill(); c.restore()
            text(c, f"{n:,} STAIRS", W / 2, 1130, 76, col=WHITE)
        src = "Photo: WildPixar / Pixabay · Burj Khalifa, Dubai"
    show_bug(c, gt)
    source_tag(c, src, t - 0.3, y=1268, size=20)


def s_end(c, t, d):
    ph(c, HERO, t, d, 1.0, 1.05, (0.6, 0.5), (0.62, 0.48), vign=0.2)
    c.set_source_rgba(*INK, 0.25); c.paint()
    end_card_logo(c, t, W / 2, 560, 210, LOGO)
    k = back(min(1, (t + 0.4) / 0.35))
    c.save(); c.translate(W / 2, 990); c.scale(k, k)
    c.set_source_rgba(*INK, 0.95); rrect(c, -470, -120, 940, 250, 36); c.fill()
    c.set_source_rgb(*TOMATO); rrect(c, -470, 110, 940, 20, 10); c.fill()
    text(c, "FOLLOW HOW ON EARTH", 0, -15, 62, col=WHITE)
    text(c, "NEXT: WHAT IF #1 · 2,909 STAIRS", 0, 62, 38, col=BUTTER)
    c.restore()
    source_tag(c, "Photo: HI-MXWG / Pixabay", t - 0.3, y=1268, size=20)


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s_end]
assert len(SCENES) == len(STARTS), (len(SCENES), len(STARTS))
STEAMCUT = (1, 2, 3, 4, 5, 6, 7, 8)
SD = 0.32


def steam_wipe(c, t):
    """look v23 transition: soft white steam puffs rising up through the frame, fading fast (never full white)"""
    q = t / SD; a = 0.8 * (1 - q) ** 1.5
    rng = np.random.default_rng(21)
    for j in range(16):
        x = rng.uniform(-80, W + 80); y0 = rng.uniform(H * 0.55, H * 1.1); r = rng.uniform(180, 340)
        y = y0 - q * rng.uniform(700, 1100)
        g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, 1, 1, 1, a); g.add_color_stop_rgba(1, 1, 1, 1, 0)
        c.set_source(g); c.arc(x, y, r, 0, 2 * math.pi); c.fill()


def frame(c, gt, surf):
    i = max((j for j in ORDER if STARTS[j] <= gt + 1e-9), key=lambda j: STARTS[j])
    t = gt - STARTS[i]; d = DURS[i]
    c.set_source_rgb(*INK); c.paint()
    k = ORDER.index(i)
    SCENES[i](c, t, d)
    if i in STEAMCUT and k > 0 and t < SD: steam_wipe(c, t)
    badge(c, gt)
    if i in MO:
        lt = t - (PRE if k == 0 else 0)
        if lt >= 0:
            spk = MO[i].get("speaker")
            if FIRST.get(spk) == i: flat.name_tag(c, spk, lt + 0.2)
            captions(c, MO[i]["cap"], MO[i]["dur"], lt, speaker=spk, words=MO[i].get("words"))


def events():
    s = STARTS[:]; s0_ = PRE
    ev = [("whoosh", s[k] - 0.05) for k in (2, 5, 7) if s[k] > 0] + [("pop", s[k]) for k in (1, 3, 4, 6, 8)]
    ev += [("pop", 0.05), ("bubble", 0.7), ("ding", s0_ + wt(0, "glued", 1.6)), ("thunk", s0_ + wt(0, "sticky", 2.7))]
    ev += [("crack", s[1] + wt(1, "more", 1.4)), ("pop", s[1] + wt(1, "relationship", 2.6)), ("scratch", s[1] + wt(1, "together", 3.4) + 0.2)]
    ev += [("spoon", s[2] + wt(2, "kitchen", 1.0)), ("tick", s[2] + wt(2, "lime", 3.3) + 0.1), ("tick", s[2] + wt(2, "soup", 5.0) - 0.3), ("bubble", s[2] + wt(2, "soup", 5.0))]
    ev += [("pop", s[3] + 0.4), ("pop", s[3] + 0.55), ("ding", s[3] + wt(3, "carbs", 1.6)), ("thunk", s[3] + wt(3, "same", 2.5))]
    ev += [("pop", s[4] + 0.3), ("pop", s[4] + wt(4, "tiny", 2.0)), ("splash", s[4] + wt(4, "water", 3.6)), ("ding", s[4] + wt(4, "gets", 4.3))]
    ev += [("clank", s[5] + wt(5, "solid", 2.2)), ("boom", s[5] + wt(5, "bulldozer", 2.8)), ("trombone", s[5] + wt(5, "gave", 3.6) + 0.1)]
    ev += [("pop", s[6] + wt(6, "ex", 1.9)), ("pop", s[6] + wt(6, "jar", 3.0)), ("scratch", s[6] + wt(6, "lid", 3.4) + 0.2)]
    ev += [("tick", s[7] + 0.25 + 0.1 * j) for j in range(7)] + [("timer", s[7] + wt(7, "seven", 0.6)), ("pop", s[7] + wt(7, "follow", 1.0)),
           ("ding", s[7] + wt(7, "what", 4.3)), ("tick", s[7] + wt(7, "stairs", 5.4) + 0.4), ("tick", s[7] + wt(7, "stairs", 5.4) + 0.8)]
    ev += [("outro", s[8] + 0.2)]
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
        json.dump({"total": TOTAL, "events": [e for e in events() if 0 <= e[1] < TOTAL], "voice_offset": PRE, "music_style": "eastasia", "music_fade": 2.6}, open("events.json", "w"))
        a, b = (int(v) for v in sys.argv[2:4]) if len(sys.argv) > 3 else (0, int(math.ceil(TOTAL * FPS)))
        out = sys.argv[4] if len(sys.argv) > 4 else "video.mp4"
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for f in range(a, b):
            frame(c, f / FPS, surf); p.stdin.write(surf.get_data())
        p.stdin.close(); p.wait(); print("frames", a, b, "total", TOTAL)

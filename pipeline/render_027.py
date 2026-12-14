"""Video 027 — NEW SERIES "WHAT IF...?" #1: what if you took the stairs up the Burj Khalifa? (teased in 026)
Posts Wed 16 Dec 2026 10:00 Sydney (US evening; global icon). Bidhan 2026-12-12: what-ifs may run up to ~110 s (one cut on
all four platforms), one narrator + 3-4 short reactions. SPICY: the reactions are the climber's own dating life.
Facts: Wikipedia "Burj Khalifa" (2,909 stairs from the ground floor to floor 160; lifts up to 10 m/s);
burjkhalifa.ae observation decks (At the Top SKY = level 148, 555 m) + structures ("air-conditioned and pressurised refuge
areas are located every 25 floors"); Guinness World Records (25 Sep 2025: Dubai Civil Defence team in firefighter uniform
climbed the stairs of Burj Khalifa in 52 min 30.6 s). Teaser: History.com (Great Pyramid tallest for more than 3,800 years).
Structure (WHAT IF, PLAYBOOK 2026-12-12): frame-1 title with the question in yellow + series bug; a running HUD counter at
the top (FLOOR + STAIRS) and a tower gauge on the left with a climbing dot; the viewer's faceless traveller climbing drawn
steps; one drawn comparison per stage; arrival twist (walk back down) + follow + teaser; the end frame loops to frame 1.
NEW LOOK v24 "what if": HUD counter widget (reusable: hud()), tower gauge (gauge()), stair flight + traveller (climber()),
refuge sign, selfie frames, stair-race stopwatch, comparison bars. NEW transition: LIFT DOORS (two brushed-steel panels
slide almost shut and open again on every cut, never fully closed). Sound: new audio2 "steps" + "liftdoor".
No faces for the speakers: colour-coded captions + name tags (GUIDE / YOU). Music "arabic" (Dubai).
usage (work dir with meta.json, media/):  python render_027.py stills <prefix> t1 t2 ... | beats | full [a b out]"""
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
INK = hexc("101522"); SUN = hexc("FFC94A"); STEEL = hexc("C9D2DC"); TEAL = hexc("2EC4B6"); CORAL = hexc("FF5A5F")
PINK = hexc("FF6FA8"); MINT = hexc("3DDC97"); SKYB = hexc("4CC3FF"); GREY = hexc("8A8F9C")
engine.CAP_ACCENT = SUN


def finish(a, t, **kw): return _finish(haze(a, t), t, **kw)


meta = json.load(open("meta.json"))
ORIG = [m.get("orig", i) for i, m in enumerate(meta)]
MO = {o: m for o, m in zip(ORIG, meta)}
NLINES = 9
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
    fs = [f for f in sorted(glob.glob(f"media*/{prefix}*")) if os.path.getsize(f) > 100]
    return fs[0] if fs else None


HERO = Photo(M("pixabay_photo_1420494"), maxz=1.8)    # WildPixar (Burj Khalifa, portrait, bright)
UP = Photo(M("pixabay_photo_2196344"), maxz=1.6)      # mattpennells (looking up the Burj)
LIFT = Photo(M("pixabay_photo_939515"), maxz=1.3)     # nakataza02 (lift doors)
STAIR = Photo(M("pixabay_photo_1868378"), maxz=1.3)   # Pexels (stairwell)
SPIRAL = Photo(M("pixabay_photo_600468"), maxz=1.3)   # stokpic (spiral stairs)
CLOUD = Photo(M("pixabay_photo_5954096"), maxz=1.3)   # 20029132 (Dubai towers above the fog)
HIGH = Photo(M("pixabay_photo_7037835"), maxz=1.3)    # AlieniZed (Dubai skyline from high)
NIGHT = Photo(M("pixabay_photo_2212978"), maxz=1.3)   # JESHOOTS-com (Burj at night)
PYR = Photo(M("pixabay_photo_4796249"), maxz=1.3)     # Squirrel_photos (Giza pyramids)

flat.use_speaker_colours(engine, {"M": ("GUIDE", "what if...?", SUN), "F": ("YOU", "the climber", PINK)})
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


def pill(c, s, x, y, size, t, bgc=INK, fg=SUN, alpha=0.92):
    flat.pill(c, s, x, y, size, t, bgc=bgc, fg=fg, alpha=alpha)


# ---------------- floor schedule (drives the HUD + gauge) ----------------
def floor_at(gt):
    def ramp(i, a, b, t0, dt):
        return a + (b - a) * ease(min(1, max(0, gt - STARTS[i] - t0) / dt))
    if gt < STARTS[2]: return None
    if gt < STARTS[3]: return 1.0
    if gt < STARTS[4]: return ramp(3, 1, 25, 0.0, 0.5)
    if gt < STARTS[5]: return 25.0
    if gt < STARTS[6]: return ramp(5, 25, 148, 0.0, 1.2)
    if gt < STARTS[8]: return ramp(6, 148, 160, 0.0, 0.6)
    tw = wt(8, "walk", 1.8)
    if gt < STARTS[8] + wt(8, "follow", 3.0) - 0.1: return ramp(8, 160, 1, tw, 1.0)
    return None


def stairs_of(fl):
    if fl >= 159.5: return 2909
    return int(round(fl / 160 * 2909))


# ---------------- look v24 "what if" graphics ----------------
def series_bug(c, x=56, y=284):
    c.save(); c.translate(x, y)
    c.set_source_rgba(*INK, 0.88); rrect(c, 0, 0, 300, 60, 30); c.fill()
    c.set_source_rgb(*SUN); rrect(c, 6, 6, 128, 48, 24); c.fill()
    text(c, "WHAT IF", 70, 40, 28, col=INK); text(c, "#1", 196, 41, 30, col=WHITE); c.restore()


def hud(c, gt, fl, down=False):
    """running counter at the top: FLOOR / STAIRS, like a lift display (sits under the channel badge)"""
    x0, y0, w, h = W / 2 - 400 + 60, 280, 680, 108
    c.save()
    c.set_source_rgba(0, 0, 0, 0.35); rrect(c, x0 + 6, y0 + 8, w, h, 26); c.fill()
    c.set_source_rgba(*INK, 0.93); rrect(c, x0, y0, w, h, 26); c.fill()
    c.set_source_rgb(*SUN); c.set_line_width(4); rrect(c, x0 + 2, y0 + 2, w - 4, h - 4, 24); c.stroke()
    f = int(round(fl)); s = stairs_of(fl)
    text(c, "FLOOR", x0 + 40, y0 + 42, 24, col=STEEL, align="left")
    text(c, f"{f}", x0 + 40, y0 + 92, 52, col=WHITE, align="left")
    # direction triangle
    c.set_source_rgb(*(CORAL if down else MINT)); tx = x0 + 230; ty = y0 + 60
    if down: c.move_to(tx - 18, ty - 12); c.line_to(tx + 18, ty - 12); c.line_to(tx, ty + 16)
    else: c.move_to(tx - 18, ty + 12); c.line_to(tx + 18, ty + 12); c.line_to(tx, ty - 16)
    c.close_path(); c.fill()
    lab = "STAIRS LEFT" if down else "STAIRS"
    text(c, lab, x0 + 300, y0 + 42, 24, col=STEEL, align="left")
    pre = "" if s in (0, 2909) else "≈ "
    text(c, f"{pre}{s:,}" + ("" if down else " / 2,909"), x0 + 300, y0 + 92, 44, col=SUN, align="left")
    c.restore()


def gauge(c, fl, gt, ticks=0.0):
    """left-hand tower gauge: a stepped Burj silhouette with the climber's dot; optional refuge ticks every 25 floors"""
    x, y0, y1 = 92, 1180, 470
    c.save()
    c.set_source_rgba(*INK, 0.55); rrect(c, x - 52, y1 - 40, 104, y0 - y1 + 80, 30); c.fill()
    # silhouette: tapering steps + spire
    c.set_source_rgba(*STEEL, 0.9)
    steps = 7
    for j in range(steps):
        ya = y0 - (y0 - y1) * 0.78 * j / steps; yb = y0 - (y0 - y1) * 0.78 * (j + 1) / steps
        hw = 30 * (1 - j / steps) + 6
        c.rectangle(x - hw, yb, 2 * hw, ya - yb + 1); c.fill()
    c.move_to(x - 5, y0 - (y0 - y1) * 0.78); c.line_to(x, y1); c.line_to(x + 5, y0 - (y0 - y1) * 0.78); c.close_path(); c.fill()
    if ticks > 0:   # refuge floors every 25 floors (25..150)
        for j, flr in enumerate(range(25, 151, 25)):
            k = min(1, max(0, (ticks - j * 0.12) / 0.2))
            if k <= 0: continue
            yy = y0 - (y0 - y1) * 0.74 * flr / 160
            c.set_source_rgba(*MINT, k); rrect(c, x + 34, yy - 9, 38 * k, 18, 9); c.fill()
    if fl is not None:
        yy = y0 - (y0 - y1) * 0.74 * fl / 160
        g = cairo.RadialGradient(x, yy, 0, x, yy, 34); g.add_color_stop_rgba(0, *PINK, 0.8); g.add_color_stop_rgba(1, *PINK, 0)
        c.set_source(g); c.arc(x, yy, 34, 0, 2 * math.pi); c.fill()
        c.set_source_rgb(*WHITE); c.arc(x, yy, 13, 0, 2 * math.pi); c.fill()
        c.set_source_rgb(*PINK); c.arc(x, yy, 9, 0, 2 * math.pi); c.fill()
    c.restore()


def climber(c, x, y, t, s=1.15, walk=1.0, wave=0.0, sweat=0.0, n=6, look=0.0):
    """the viewer's faceless traveller on a short flight of drawn stairs (feet at the top of the flight)"""
    c.save()
    sw, sh = 70, 34
    for j in range(n):   # steps going up to the right, the climber stands on the step that scrolls
        xx = x - (n - 1 - j) * sw; yy = y + (n - 1 - j) * sh
        c.set_source_rgba(*STEEL, 0.92); c.rectangle(xx - sw / 2, yy, sw + 1, 200); c.fill()
        c.set_source_rgba(*INK, 0.25); c.rectangle(xx - sw / 2, yy, sw + 1, 6); c.fill()
    c.set_source_rgba(*SUN, 0.9); c.set_line_width(6)   # hand rail
    c.move_to(x - (n - 1) * sw - 30, y + (n - 1) * sh - 110); c.line_to(x + 50, y - 110); c.stroke()
    ph_ = (t * 2.2) % 1
    flat.person(c, x - 10 + 8 * ph_, y + 4 - 6 * math.sin(ph_ * math.pi), s, body=hexc("FF6FA8"), t=t, wave=wave, walk=walk, look=look, hat="cap")
    if sweat > 0:
        for j in range(3):
            q = (t * 1.4 + j * 0.33) % 1
            c.set_source_rgba(*SKYB, sweat * (1 - q)); cx = x + 20 + j * 14; cy = y - 190 * s + q * 60
            c.move_to(cx, cy - 12); c.curve_to(cx + 9, cy, cx + 6, cy + 9, cx, cy + 9); c.curve_to(cx - 6, cy + 9, cx - 9, cy, cx, cy - 12); c.fill()
    c.restore()


def title_card(c, t):
    """frame-1 title: two lines, the question part in yellow (PLAYBOOK WHAT IF rule 1)"""
    k = 1.0 if t <= 0.02 else 1.0 + 0.04 * math.sin(min(1, t / 0.4) * math.pi)
    c.save(); c.translate(W / 2, 560); c.scale(k, k); c.rotate(-0.025)
    c.set_source_rgba(*INK, 0.86); rrect(c, -470, -190, 940, 330, 40); c.fill()
    c.set_source_rgb(*SUN); rrect(c, -470, 122, 940, 18, 9); c.fill()
    text(c, "WHAT IF YOU TOOK", 0, -100, 72, col=WHITE)
    text(c, "THE STAIRS UP THE", 0, -12, 72, col=SUN)
    text(c, "BURJ KHALIFA?", 0, 82, 90, col=SUN, stroke=8)
    c.restore()


def big_count(c, n, x, y, t, label="STAIRS"):
    if t <= 0: return
    k = back(min(1, t / 0.3)); c.save(); c.translate(x, y); c.scale(k, k)
    c.set_source_rgba(*INK, 0.92); rrect(c, -360, -80, 720, 160, 36); c.fill()
    text(c, f"{n:,} {label}", 0, 26, 76, col=WHITE); c.restore()


def profile(c, x, y, t, tl, tlie):
    """our own dating-profile card for YOU (the Burj as the photo, never a person)"""
    if t <= 0: return
    k = back(min(1, t / 0.35)); w, h = 760, 760
    c.save(); c.translate(x, y); c.rotate(-0.03); c.scale(k, k)
    c.set_source_rgba(0, 0, 0, 0.35); rrect(c, -w / 2 + 12, -h / 2 + 18, w, h, 40); c.fill()
    c.set_source_rgb(*WHITE); rrect(c, -w / 2, -h / 2, w, h, 40); c.fill()
    c.save(); rrect(c, -w / 2 + 16, -h / 2 + 16, w - 32, 400, 30); c.clip()
    to_ctx_sub(c, HERO, -w / 2 + 16, -h / 2 + 16, w - 32, 400); c.restore()
    text(c, "YOU", -w / 2 + 40, -h / 2 + 490, 70, col=INK, align="left")
    text(c, "about to climb the Burj Khalifa", -w / 2 + 42, -h / 2 + 540, 28, col=GREY, align="left")
    if t > tl:
        kk = back(min(1, (t - tl) / 0.25)); c.save(); c.translate(-w / 2 + 230, -h / 2 + 640); c.scale(kk, kk)
        c.set_source_rgb(*hexc("FFE3EA")); rrect(c, -190, -34, 380, 68, 34); c.fill()
        text(c, "LOVES A CHALLENGE", 0, 12, 32, col=hexc("C2264B")); c.restore()
        bx, by = -w / 2 + 470, -h / 2 + 640   # tick -> cross
        lied = t > tlie
        c.set_source_rgb(*(CORAL if lied else MINT)); c.arc(bx, by, 34, 0, 2 * math.pi); c.fill()
        c.set_source_rgb(*WHITE); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND)
        if lied: c.move_to(bx - 13, by - 13); c.line_to(bx + 13, by + 13); c.move_to(bx + 13, by - 13); c.line_to(bx - 13, by + 13)
        else: c.move_to(bx - 14, by); c.line_to(bx - 4, by + 12); c.line_to(bx + 15, by - 12)
        c.stroke()
    c.restore()


_SUB = {}


def to_ctx_sub(c, photo, x, y, w, h):
    key = (id(photo), int(w), int(h))
    if key not in _SUB:
        a = _finish(photo.kb(0, 1.25, 1.25, (0.5, 0.35), (0.5, 0.35)), 0)
        im = Image.fromarray(a.astype(np.uint8)).convert("RGB")
        r = max(w / im.width, h / im.height); im = im.resize((int(im.width * r) + 1, int(im.height * r) + 1))
        ox = (im.width - int(w)) // 2; oy = (im.height - int(h)) // 3; im = im.crop((ox, oy, ox + int(w), oy + int(h)))
        arr = np.asarray(im); buf = np.zeros((arr.shape[0], arr.shape[1], 4), np.uint8)
        buf[..., 0] = arr[..., 2]; buf[..., 1] = arr[..., 1]; buf[..., 2] = arr[..., 0]; buf[..., 3] = 255
        buf = np.ascontiguousarray(buf)
        _SUB[key] = (buf, cairo.ImageSurface.create_for_data(memoryview(buf), cairo.FORMAT_ARGB32, arr.shape[1], arr.shape[0]))
    c.set_source_surface(_SUB[key][1], x, y); c.paint()


def refuge_sign(c, x, y, t, tac):
    if t <= 0: return
    k = back(min(1, t / 0.3)); c.save(); c.translate(x, y); c.scale(k, k); c.rotate(0.02)
    c.set_source_rgba(0, 0, 0, 0.35); rrect(c, -330 + 10, -120 + 14, 660, 240, 26); c.fill()
    c.set_source_rgb(*hexc("12A150")); rrect(c, -330, -120, 660, 240, 26); c.fill()
    c.set_source_rgb(*WHITE); c.set_line_width(6); rrect(c, -316, -106, 632, 212, 20); c.stroke()
    text(c, "REFUGE AREA", 0, -22, 70, col=WHITE)
    if t > tac:   # snowflake + AIR-CON
        cx, cy = -170, 62; c.set_line_width(6); c.set_line_cap(cairo.LINE_CAP_ROUND)
        for a in range(6):
            ang = a * math.pi / 3 + t * 0.8; c.move_to(cx, cy); c.line_to(cx + 30 * math.cos(ang), cy + 30 * math.sin(ang))
        c.stroke()
        text(c, "AIR-CON", 40, 80, 50, col=hexc("D7FFE6"))
    c.restore()


def selfie(c, x, y, t, ang, photo, f):
    """a phone held up taking a selfie of the view (screen = the real view; no people shown)"""
    if t <= 0: return
    k = back(min(1, t / 0.3)); w, h = 300, 540
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(k, k)
    c.set_source_rgba(0, 0, 0, 0.35); rrect(c, -w / 2 + 10, -h / 2 + 14, w, h, 40); c.fill()
    c.set_source_rgb(*INK); rrect(c, -w / 2, -h / 2, w, h, 40); c.fill()
    c.save(); rrect(c, -w / 2 + 14, -h / 2 + 14, w - 28, h - 28, 30); c.clip()
    to_ctx_sub(c, photo, -w / 2 + 14, -h / 2 + 14, w - 28, h - 28); c.restore()
    c.set_source_rgb(*WHITE); c.arc(0, h / 2 - 60, 30, 0, 2 * math.pi); c.set_line_width(6); c.stroke()
    if (t * 3) % 1 < 0.12:   # flash blink
        c.set_source_rgba(1, 1, 1, 0.6); rrect(c, -w / 2, -h / 2, w, h, 40); c.fill()
    c.restore()


def fire_card(c, x, y, t):
    """helmet icon + record card (Guinness, 2025)"""
    if t <= 0: return
    k = back(min(1, t / 0.3)); c.save(); c.translate(x, y); c.scale(k, k); c.rotate(-0.02)
    c.set_source_rgba(0, 0, 0, 0.35); rrect(c, -420 + 10, -110 + 14, 840, 220, 30); c.fill()
    c.set_source_rgba(*INK, 0.94); rrect(c, -420, -110, 840, 220, 30); c.fill()
    c.set_source_rgb(*CORAL); rrect(c, -420, -110, 18, 220, 9); c.fill()
    hx, hy = -300, 20   # helmet
    c.set_source_rgb(*CORAL); c.arc(hx, hy, 70, math.pi, 2 * math.pi); c.fill()
    c.rectangle(hx - 95, hy - 4, 190, 22); c.fill()
    c.set_source_rgb(*SUN); rrect(c, hx - 18, hy - 64, 36, 44, 8); c.fill()
    text(c, "DUBAI FIREFIGHTERS", 70, -20, 46, col=WHITE)
    text(c, "FULL GEAR · ALL THE STAIRS", 70, 40, 34, col=SUN)
    c.restore()


def race_clock(c, x, y, t, sec):
    """digital stopwatch counting to 52:30"""
    if t <= 0: return
    k = back(min(1, t / 0.3)); c.save(); c.translate(x, y); c.scale(k, k)
    stopwatch(c, -250, 0, 80, t, run=sec < 3150, col=SUN)
    c.set_source_rgba(*INK, 0.94); rrect(c, -140, -76, 420, 152, 30); c.fill()
    m, s = int(sec // 60), int(sec % 60)
    text(c, f"{m:02d}:{s:02d}", 70, 40, 96, col=WHITE)
    c.restore()


def bars(c, x, y, t, tb):
    """comparison bars: the stair race vs my last situationship (joke)"""
    if t <= 0: return
    c.save(); c.translate(x, y)
    c.set_source_rgba(*INK, 0.92); rrect(c, -460, -150, 920, 330, 34); c.fill()
    rows = (("STAIR RACE", 52.5, SUN, 0.0), ("MY LAST SITUATIONSHIP", 47, PINK, tb))
    for j, (lab, v, col, st) in enumerate(rows):
        if t < st: continue
        k = eout(min(1, (t - st) / 0.6)); yy = -80 + j * 150
        text(c, lab, -420, yy, 34, col=WHITE, align="left")
        c.set_source_rgb(*col); rrect(c, -420, yy + 18, 700 * v / 52.5 * k, 56, 28); c.fill()
        text(c, f"{int(v * k)} MIN", -420 + 700 * v / 52.5 * k + 20, yy + 62, 36, col=col, align="left")
    c.restore()


# ---------------- scenes ----------------
def s0(c, t, d):   # M "What if you took the stairs up the Burj Khalifa? All two thousand nine hundred and nine of them!"
    gt = t; tl = t - PRE
    TA = PRE + wt(0, "all", 2.7) - 0.1; TT = PRE + wt(0, "them", 5.1) - 0.1
    ph(c, HERO, t, d, 1.55, 1.12, (0.5, 0.14), (0.5, 0.62), vign=0.2)
    title_card(c, t)
    series_bug(c)
    climber(c, W / 2 + 200, 1150, t, s=1.0, walk=0.0, look=0.6, n=5)
    if t > TA:
        n = int(2909 * eout(min(1, (t - TA) / 1.6)))
        big_count(c, n, W / 2, 940, t - TA)
    if t > TT: stamp(c, "ALL OF THEM", W / 2 - 150, 1100, t - TT, col=CORAL, size=72, ang=-0.06)
    source_tag(c, "Photo: WildPixar / Pixabay · Burj Khalifa, Dubai", t - 0.4, y=1268, size=20)


def s1(c, t, d):   # F "[sarcastic] Love that. My dating profile says 'loves a challenge.' It lied."
    TP = wt(1, "dating", 1.1) - 0.2; TL = wt(1, "loves", 2.1) - 0.1; TI = wt(1, "lied", 4.4) - 0.15
    bg(c, "spiral", SPIRAL, t, dim=0.8)
    pill(c, "LOVE THAT.", W / 2, 440, 66, t - 0.1, bgc=PINK, fg=WHITE)
    profile(c, W / 2, 860, t - TP, TL - TP, TI - TP)
    if t > TI: stamp(c, "IT LIED", W / 2 + 120, 1150, t - TI, col=CORAL, size=100, ang=-0.08)
    series_bug(c)
    source_tag(c, "Photos: stokpic, WildPixar / Pixabay · profile = a joke", t - 0.3, y=1268, size=20)


def s2(c, t, d):   # M "Floor one. Next to you, the lifts zoom up at ten metres a second. You wave... and climb."
    gt = STARTS[2] + t
    TLf = wt(2, "lifts", 2.1) - 0.1; TTn = wt(2, "ten", 3.3) - 0.15; TWv = wt(2, "wave", 4.9) - 0.2; TC = wt(2, "climb", 5.8) - 0.15
    ph(c, LIFT, t, d, 1.05, 1.18, (0.5, 0.5), (0.55, 0.45), vign=0.25)
    if t > TLf:   # speed lines rushing up over the right door
        rng = np.random.default_rng(4)
        for j in range(14):
            xx = rng.uniform(640, 900); ln = rng.uniform(120, 300); yy = (rng.uniform(0, 1) * 1400 - (t - TLf) * 2600) % 1400 + 300
            c.set_source_rgba(1, 1, 1, 0.55); c.set_line_width(5); c.move_to(xx, yy); c.line_to(xx, yy + ln); c.stroke()
    if t > TTn:
        k = back(min(1, (t - TTn) / 0.3)); c.save(); c.translate(770, 640); c.scale(k, k)
        c.set_source_rgba(*INK, 0.92); rrect(c, -170, -90, 340, 180, 30); c.fill()
        c.set_source_rgb(*MINT); c.move_to(-130, 30); c.line_to(-90, -40); c.line_to(-50, 30); c.close_path(); c.fill()
        text(c, "10 m/s", 50, 22, 64, col=WHITE); c.restore()
    climber(c, 330, 1100, t, s=1.15, walk=0.0 if t < TC else 1.0, wave=1.0 if TWv < t < TC + 0.3 else 0.0)
    if t > TC: stamp(c, "...AND CLIMB", W / 2 + 140, 1170, t - TC, col=SUN, fg=INK, size=70, ang=-0.05)
    hud(c, gt, floor_at(gt)); gauge(c, floor_at(gt), gt)
    source_tag(c, "Photo: nakataza02 / Pixabay · lift speed: Wikipedia", t - 0.3, y=1268, size=20)


def s3(c, t, d):   # M "Floor twenty-five: a refuge room! Air-conditioned... and there's one every twenty-five floors."
    gt = STARTS[3] + t
    TR = wt(3, "refuge", 1.6) - 0.15; TA = wt(3, "air", 2.4) - 0.1; TE = wt(3, "every", 4.8) - 0.15
    ph(c, STAIR, t, d, 1.05, 1.2, (0.5, 0.5), (0.5, 0.42), vign=0.25)
    climber(c, 820, 1110, t, s=1.05, walk=1.0, sweat=0.4)
    refuge_sign(c, W / 2 + 40, 680, t - TR, TA - TR)
    if t > TE: pill(c, "ONE EVERY 25 FLOORS", W / 2 + 40, 900, 52, t - TE, fg=MINT)
    hud(c, gt, floor_at(gt)); gauge(c, floor_at(gt), gt, ticks=max(0, t - TE) * 1.5)
    source_tag(c, "Photo: Pexels / Pixabay · refuge areas: burjkhalifa.ae", t - 0.3, y=1268, size=20)


def s4(c, t, d):   # F "[sighs] Finally. A place that actually wants me to stay."
    gt = STARTS[4] + t
    TW = wt(4, "wants", 2.1) - 0.15; TS = wt(4, "stay", 2.85) - 0.1
    bg(c, "stair", STAIR, t, dim=0.7)
    refuge_sign(c, W / 2 + 40, 560, 1.0 + t, 0.0)
    pill(c, "FINALLY.", W / 2 + 40, 790, 64, t - 0.1, bgc=PINK, fg=WHITE)
    c.set_source_rgba(*STEEL, 0.92); rrect(c, W / 2 - 160, 1120, 400, 26, 10); c.fill()   # refuge floor
    flat.person(c, W / 2 + 40, 1120, 1.5, body=PINK, t=t, wave=1.0 if t > TW else 0.0, hat="cap")
    if t > TW:
        for j in range(5):   # little hearts floating up
            q = ((t - TW) * 0.9 + j * 0.2) % 1
            hx = W / 2 + 40 + 120 * math.sin(j * 2.1); hy = 1000 - q * 300
            c.save(); c.translate(hx, hy); c.scale(1.2, 1.2); c.set_source_rgba(*PINK, 1 - q)
            c.move_to(0, 10); c.curve_to(-26, -8, -12, -30, 0, -14); c.curve_to(12, -30, 26, -8, 0, 10); c.fill(); c.restore()
    if t > TS: stamp(c, "GREEN FLAG", W / 2 + 40, 1180, t - TS, col=hexc("12A150"), size=80, ang=-0.05)
    hud(c, gt, floor_at(gt)); gauge(c, floor_at(gt), gt, ticks=3)
    source_tag(c, "Photo: Pexels / Pixabay", t - 0.3, y=1268, size=20)


def s5(c, t, d):   # M "Floor one-forty-eight: the observation deck, five hundred and fifty-five metres up... where the lift people are taking selfies."
    gt = STARTS[5] + t
    TO = wt(5, "observation", 1.8) - 0.15; TF = wt(5, "five", 2.8) - 0.15; TL = wt(5, "lift", 6.1) - 0.2; TS = wt(5, "selfies", 7.4) - 0.1
    if t < TL:
        ph(c, CLOUD, t, TL, 1.0, 1.15, (0.55, 0.5), (0.62, 0.42), vign=0.25)
        pill(c, "LEVEL 148 · OBSERVATION DECK", W / 2 + 40, 470, 44, t - TO, fg=SKYB)
        if t > TF:
            k = back(min(1, (t - TF) / 0.3)); c.save(); c.translate(W / 2 + 40, 700); c.scale(k, k); c.rotate(-0.03)
            text(c, "555 m", 0, 40, 170, col=SUN, stroke=14); c.restore()
            text(c, "ABOVE THE GROUND", W / 2 + 40, 800, 40, col=WHITE, stroke=6)
        climber(c, 820, 1110, t, s=1.05, walk=1.0, sweat=1.0)
        src = "Photo: 20029132 / Pixabay · level 148 = 555 m: burjkhalifa.ae"
    else:
        tt = t - TL
        ph(c, HIGH, tt, d - TL, 1.0, 1.1, (0.5, 0.5), (0.5, 0.45), vign=0.25)
        pill(c, "THE LIFT PEOPLE", W / 2 + 40, 470, 56, tt, bgc=INK, fg=SUN)
        selfie(c, W / 2 - 120, 830, tt - 0.05, -0.12, HIGH, (0.5, 0.5))
        selfie(c, W / 2 + 230, 860, tt - 0.25, 0.1, CLOUD, (0.5, 0.5))
        if t > TS: stamp(c, "ALREADY TAKING SELFIES", W / 2 + 40, 1170, t - TS, col=CORAL, size=60, ang=-0.04)
        src = "Photos: AlieniZed, 20029132 / Pixabay"
    hud(c, gt, floor_at(gt)); gauge(c, floor_at(gt), gt)
    source_tag(c, src, t - 0.3, y=1268, size=20)


def s6(c, t, d):   # M "Floor one-sixty! Dubai firefighters raced up this tower in full gear... in fifty-two minutes."
    gt = STARTS[6] + t
    TD = wt(6, "dubai", 1.4) - 0.15; TFi = wt(6, "fifty", 5.0) - 0.2
    ph(c, UP, t, d, 1.0, 1.35, (0.5, 0.7), (0.5, 0.2), vign=0.25)
    if t < TD:
        stamp(c, "2,909 STAIRS · DONE", W / 2 + 40, 700, t - 0.3, col=MINT, fg=INK, size=70, ang=-0.04)
    else:
        fire_card(c, W / 2 + 40, 640, t - TD)
        if t > TFi - 0.6: race_clock(c, W / 2 + 120, 930, t - TFi + 0.6, min(3150, (t - TFi + 0.6) / 0.9 * 3150))
    hud(c, gt, floor_at(gt)); gauge(c, floor_at(gt), gt)
    source_tag(c, "Photo: mattpennells / Pixabay · record: Guinness World Records (2025)", t - 0.3, y=1268, size=20)


def s7(c, t, d):   # F "[surprised] Fifty-two minutes?! That's longer than my last situationship."
    gt = STARTS[7] + t
    TLg = wt(7, "longer", 1.9) - 0.15; TS = wt(7, "situationship", 2.7) - 0.1
    bg(c, "high", HIGH, t, dim=0.95)
    pill(c, "52 MINUTES?!", W / 2 + 40, 450, 70, t - 0.1, bgc=PINK, fg=WHITE)
    bars(c, W / 2 + 40, 760, t - 0.3, TLg - 0.3)
    if t > TS + 0.2: stamp(c, "LONGER THAN MY LAST SITUATIONSHIP", W / 2 + 40, 1150, t - TS - 0.2, col=PINK, size=46, ang=-0.04)
    hud(c, gt, 160.0); gauge(c, 160.0, gt)
    source_tag(c, "Photo: AlieniZed / Pixabay · bars = a joke", t - 0.3, y=1268, size=20)


def s8(c, t, d):   # M "Bad news... you still have to walk back down. Follow How On Earth! Next: the pyramid ... over 3,800 years."
    gt = STARTS[8] + t
    TW = wt(8, "walk", 1.8) - 0.15; TF = wt(8, "follow", 3.0) - 0.1; TN = wt(8, "next", 4.7) - 0.15
    TT = wt(8, "tallest", 6.8) - 0.15; TO = wt(8, "over", 8.2) - 0.15
    if t < TF:
        ph(c, UP, t, TF, 1.35, 1.0, (0.5, 0.2), (0.5, 0.7), vign=0.25)
        pill(c, "BAD NEWS...", W / 2 + 40, 470, 64, t - 0.1, bgc=CORAL, fg=WHITE)
        if t > TW: stamp(c, "NOW WALK BACK DOWN", W / 2 + 40, 700, t - TW, col=SUN, fg=INK, size=66, ang=0.04)
        fl = floor_at(gt)
        hud(c, gt, fl if fl is not None else 1, down=True); gauge(c, fl, gt)
        src = "Photo: mattpennells / Pixabay"
    elif t < TN:
        tt = t - TF
        ph(c, HERO, t, d, 1.15, 1.2, (0.5, 0.45), (0.5, 0.4), vign=0.2)
        k = back(min(1, tt / 0.35)); c.save(); c.translate(W / 2, 820); c.scale(k, k)
        c.set_source_rgba(*INK, 0.95); rrect(c, -430, -100, 860, 200, 30); c.fill()
        c.set_source_rgb(*SUN); rrect(c, -430, -100, 860, 18, 9); c.fill()
        text(c, "FOLLOW", 0, 6, 86, col=WHITE); text(c, "HOW ON EARTH", 0, 74, 46, col=SUN); c.restore()
        series_bug(c)
        src = "Photo: WildPixar / Pixabay"
    else:
        tt = t - TN
        ph(c, PYR, tt, d - TN, 1.25, 1.05, (0.36, 0.55), (0.4, 0.55), vign=0.2)
        pill(c, "NEXT: ANCIENT 7 WONDERS #1", W / 2, 440, 46, tt, bgc=CORAL, fg=WHITE)
        if t > TT:
            k = back(min(1, (t - TT) / 0.35)); c.save(); c.translate(W / 2, 640); c.scale(k, k); c.rotate(-0.03)
            text(c, "WORLD'S TALLEST", 0, 30, 92, col=SUN, stroke=12); c.restore()
        if t > TO:
            n = int(3800 * eout(min(1, (t - TO) / 1.3)))
            c.save(); c.set_source_rgba(*INK, 0.9); rrect(c, W / 2 - 380, 1040, 760, 130, 30); c.fill(); c.restore()
            text(c, f"FOR {n:,}+ YEARS", W / 2, 1130, 72, col=WHITE)
        src = "Photo: Squirrel_photos / Pixabay · Great Pyramid, Giza · History.com"
    source_tag(c, src, t - 0.3, y=1268, size=20)


def s_end(c, t, d):   # loops back to frame 1: the same Burj photo + title, plus follow + next
    ph(c, HERO, t, d, 1.5, 1.55, (0.5, 0.15), (0.5, 0.14), vign=0.2)
    title_card(c, 1.0)
    series_bug(c)
    k = back(min(1, (t + 0.4) / 0.35))
    c.save(); c.translate(W / 2, 1010); c.scale(k, k)
    c.set_source_rgba(*INK, 0.95); rrect(c, -470, -120, 940, 250, 36); c.fill()
    c.set_source_rgb(*SUN); rrect(c, -470, 110, 940, 20, 10); c.fill()
    text(c, "FOLLOW HOW ON EARTH", 0, -15, 62, col=WHITE)
    text(c, "NEXT: THE PYRAMID · TALLEST 3,800 YRS", 0, 62, 36, col=SUN)
    c.restore()
    source_tag(c, "Photo: WildPixar / Pixabay", t - 0.3, y=1268, size=20)


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s_end]
assert len(SCENES) == len(STARTS), (len(SCENES), len(STARTS))
DOORCUT = (1, 2, 3, 4, 5, 6, 7, 8, 9)
SD = 0.34


def lift_doors(c, t):
    """look v24 transition: brushed-steel lift doors slide in from both sides to a thin gap and open again"""
    q = t / SD; k = math.sin(min(1, q) * math.pi) ** 0.7; gap = 60
    wdoor = (W / 2 - gap / 2) * k * 0.94
    for side in (0, 1):
        x0 = 0 if side == 0 else W - wdoor
        g = cairo.LinearGradient(x0, 0, x0 + wdoor, 0)
        g.add_color_stop_rgb(0, *hexc("8E99A6")); g.add_color_stop_rgb(0.5, *hexc("DDE3EA")); g.add_color_stop_rgb(1, *hexc("9AA5B1"))
        c.set_source(g); c.rectangle(x0, 0, wdoor, H); c.fill()
        c.set_source_rgba(1, 1, 1, 0.08); c.set_line_width(2)
        for j in range(0, int(wdoor), 11):
            c.move_to(x0 + j, 0); c.line_to(x0 + j, H); c.stroke()
        rng = np.random.default_rng(7 + side)   # reflections + grain so the panel edges are never a flat band
        for j in range(9):
            yy = rng.uniform(0, H); hh = rng.uniform(60, 260)
            c.set_source_rgba(1, 1, 1, rng.uniform(0.08, 0.22)); c.rectangle(x0, yy, wdoor, hh); c.fill()
            c.set_source_rgba(0, 0, 0, rng.uniform(0.05, 0.15)); c.rectangle(x0, (yy + 700) % H, wdoor, hh * 0.6); c.fill()
        c.set_source_rgba(*INK, 0.5)
        for yy in range(120, H, 240): c.rectangle(x0, yy, wdoor, 6); c.fill()   # panel seams
        c.set_source_rgba(0, 0, 0, 0.25); edge = x0 + wdoor if side == 0 else x0
        c.rectangle(edge - 4, 0, 8, H); c.fill()


def frame(c, gt, surf):
    i = max((j for j in ORDER if STARTS[j] <= gt + 1e-9), key=lambda j: STARTS[j])
    t = gt - STARTS[i]; d = DURS[i]
    c.set_source_rgb(*INK); c.paint()
    k = ORDER.index(i)
    SCENES[i](c, t, d)
    if i in DOORCUT and k > 0 and t < SD: lift_doors(c, t)
    badge(c, gt)
    if i in MO:
        lt = t - (PRE if k == 0 else 0)
        if lt >= 0:
            spk = MO[i].get("speaker")
            if FIRST.get(spk) == i: flat.name_tag(c, spk, lt + 0.2)
            captions(c, MO[i]["cap"], MO[i]["dur"], lt, speaker=spk, words=MO[i].get("words"))


def events():
    s = STARTS[:]; s0_ = PRE
    ev = [("liftdoor", s[k] - 0.05) for k in (2, 5, 8)] + [("swipe", s[k]) for k in (1, 3, 4, 6, 7, 9)]
    ev += [("pop", 0.05), ("ding", s0_ + wt(0, "khalifa", 1.9))] + [("tick", s0_ + wt(0, "all", 2.7) + 0.12 * j) for j in range(12)]
    ev += [("thunk", s0_ + wt(0, "them", 5.1))]
    ev += [("pop", s[1] + wt(1, "dating", 1.1)), ("ding", s[1] + wt(1, "loves", 2.1)), ("scratch", s[1] + wt(1, "lied", 4.4))]
    ev += [("whoosh", s[2] + wt(2, "zoom", 2.3)), ("pop", s[2] + wt(2, "ten", 3.3)), ("steps", s[2] + wt(2, "climb", 5.8))]
    ev += [("steps", s[3] + 0.05), ("ding", s[3] + wt(3, "refuge", 1.6)), ("pop", s[3] + wt(3, "air", 2.4))] + [("tick", s[3] + wt(3, "every", 4.8) + 0.12 * j) for j in range(6)]
    ev += [("match", s[4] + wt(4, "wants", 2.1)), ("thunk", s[4] + wt(4, "stay", 2.85))]
    ev += [("steps", s[5] + 0.05), ("steps", s[5] + 1.0), ("boom", s[5] + wt(5, "five", 2.8)), ("flash", s[5] + wt(5, "lift", 6.1) + 0.1), ("flash", s[5] + wt(5, "taking", 7.1) - 0.1)]
    ev += [("ding", s[6] + 0.3), ("clank", s[6] + wt(6, "dubai", 1.4)), ("timer", s[6] + wt(6, "fifty", 5.0) - 0.35)]
    ev += [("pop", s[7] + 0.15), ("pop", s[7] + wt(7, "longer", 1.9)), ("trombone", s[7] + wt(7, "situationship", 2.7) + 0.5)]
    ev += [("thunk", s[8] + wt(8, "walk", 1.8)), ("steps", s[8] + wt(8, "walk", 1.8) + 0.2), ("pop", s[8] + wt(8, "follow", 3.0)),
           ("whoosh", s[8] + wt(8, "next", 4.7)), ("ding", s[8] + wt(8, "tallest", 6.8))] + [("tick", s[8] + wt(8, "over", 8.2) + 0.12 * j) for j in range(8)]
    ev += [("outro", s[9] + 0.2)]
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
        json.dump({"total": TOTAL, "events": [e for e in events() if 0 <= e[1] < TOTAL], "voice_offset": PRE, "music_style": "arabic", "music_fade": 2.6}, open("events.json", "w"))
        a, b = (int(v) for v in sys.argv[2:4]) if len(sys.argv) > 3 else (0, int(math.ceil(TOTAL * FPS)))
        out = sys.argv[4] if len(sys.argv) > 4 else "video.mp4"
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for f in range(a, b):
            frame(c, f / FPS, surf); p.stdin.write(surf.get_data())
        p.stdin.close(); p.wait(); print("frames", a, b, "total", TOTAL)

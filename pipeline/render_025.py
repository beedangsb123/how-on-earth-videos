"""Video 025 — 7 WONDERS #6/7: Petra's Treasury (Al-Khazneh), Jordan (teased in 024: "carved from the top down").
Posts Mon 14 Dec 2026 10:00 Sydney (US evening). SPICY (Bidhan 2026-12-11: fashion / dating, cheeky never sexual).
"They carved this whole building... from the top down!"
Facts: ASME "The Engineering Behind a World Wonder" (Glenn Corbett: the facades were carved from the top down — an initial
ledge cut in the rock, then ledge by ledge down to the bottom; pickaxes, chisels, hand axes; at least three to four years
for Al Khazneh); thehistoryofart.org (starting high, masons moved down with the rock still supporting their working face);
smarthistory / Lumen "Petra: rock-cut facades" (Treasury 38.77 m high, 24.9 m wide; probably a Nabataean royal tomb).
Respect: probably a tomb -> the spice sits on the facade's LOOK and the reactor's own life only; never the dead or faith.
Structure NEW: "RED-CARPET COMMENTARY" — JAY (M, Brian) is on the carpet, RUBY (F, Laura) at the fashion desk: "Live on the
red carpet", "Who is she wearing?", wardrobe malfunction, BEST DRESSED.
NEW LOOK v22 "red carpet": a LIVE red-carpet bug with a blinking dot, paparazzi flash bursts, a fashion label tag that
swings in ("THE CLIFF · one of one · hand-carved"), a greyed-out UNDO button being clicked, a CARVE-REVEAL (below a moving
chisel line the real facade is replaced by raw cliff rock taken from the same photo, so the building appears top-down),
ledge-by-ledge animation with a tiny faceless mason standing on the uncut rock, a BEST DRESSED rosette + a year counter,
a camera-flash transition (white burst + shutter). No faces for the speakers (PLAYBOOK 2026-12-06): colour-coded captions
+ name tags. Sound: new audio2 "flash" + "tink"; music "arabic" (Jordan).
usage (work dir with meta.json, media/):  python render_025.py stills <prefix> t1 t2 ... | beats | full [a b out]"""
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
INK = hexc("1C1216"); CARPET = hexc("C8102E"); ROSEG = hexc("F2A6A0"); GOLDY = hexc("FFD166"); SAND = hexc("E8B48A")
CREAM = hexc("FFF4E6"); MINT = hexc("3DDC97"); GREY = hexc("8A8F9C"); PINK = hexc("FF6FA8")
engine.CAP_ACCENT = GOLDY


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
    fs = [f for f in sorted(glob.glob(f"media*/{prefix}*")) if os.path.getsize(f) > 0]
    return fs[0] if fs else None


FACADE = Photo(M("pixabay_photo_4351361"), maxz=1.3)   # dimitrisvetsikas1969 / Pixabay (Treasury, full facade, portrait)
SIQ = Photo(M("pixabay_photo_4358577"), maxz=1.3)      # dimitrisvetsikas1969 / Pixabay (view from the Siq)
WIDE = Photo(M("pixabay_photo_4954551"), maxz=1.3)     # ChiemSeherin / Pixabay (Treasury in its cliff, people for scale)
RUGS = Photo(M("pixabay_photo_4971956"), maxz=1.3)     # ChiemSeherin / Pixabay (red rugs in front of the Treasury)
MONA = Photo(M("pixabay_photo_4982346"), maxz=1.3)     # ChiemSeherin / Pixabay (Ad Deir, the Monastery)
CANYON = Photo(M("pixabay_photo_10205003"), maxz=1.3)  # Złapane_Chwile / Pixabay (Siq walls)
MAKEUP = M("pixabay_photo_1761648")                    # kinkates / Pixabay (brushes, flat lay)
CHISEL = M("pixabay_photo_210385")                     # falco / Pixabay (mallet + chisels on stone)
WALL = Photo(M("pixabay_photo_3022907"), maxz=1.3)     # JLB1988 / Pixabay (Great Wall, teaser)

# facade box on 4351361 (photo fractions): left, top (urn), right, bottom (steps)
FX0, FY0, FX1, FY1 = 0.24, 0.17, 0.93, 0.96

flat.use_speaker_colours(engine, {"M": ("JAY", "on the red carpet", GOLDY), "F": ("RUBY", "fashion desk", PINK)})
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


def kb_map(photo, k, z0, z1, f0, f1):
    """where photo fractions land on screen for Photo.kb(k, ...) -> function (fx, fy) -> (x, y)"""
    e = ease(k); z = lerp(z0, z1, e); fx = lerp(f0[0], f1[0], e); fy = lerp(f0[1], f1[1], e)
    iw, ih = photo.im.width, photo.im.height; cw = W * photo.maxz / z; ch = H * photo.maxz / z
    cx = min(max(fx * iw, cw / 2), iw - cw / 2); cy = min(max(fy * ih, ch / 2), ih - ch / 2)
    return lambda u, v: ((u * iw - (cx - cw / 2)) * W / cw, (v * ih - (cy - ch / 2)) * H / ch)


# ---------------- carve reveal (the HOW, shown on the real photo) ----------------
_ROCK = {}


def rock_tex(h, w):
    """raw, uncarved cliff: the plain rock at the left edge of the same photo, stretched + a little fbm grain"""
    if (h, w) not in _ROCK:
        im = FACADE.im.crop((0, int(0.25 * FACADE.im.height), int(0.2 * FACADE.im.width), FACADE.im.height)).convert("RGB")
        im = im.resize((w, h), Image.BICUBIC)
        a = np.asarray(im).astype(np.float32)
        g = fbm(h // 4 + 1, w // 4 + 1, seed=7)
        g = np.kron(g, np.ones((4, 4)))[:h, :w]
        a *= (0.85 + 0.3 * g)[..., None]
        _ROCK[(h, w)] = np.clip(a, 0, 255)
    return _ROCK[(h, w)]


def carved_facade(t, k, z0, z1, f0, f1, cut_v, vign=0.25):
    """frame array of FACADE where everything of the facade box BELOW photo-fraction cut_v is still raw rock"""
    a = haze(FACADE.kb(k, z0, z1, f0, f1), t).astype(np.float32)
    mp = kb_map(FACADE, k, z0, z1, f0, f1)
    x0, ycut = mp(FX0, cut_v); x1, ybot = mp(FX1, FY1 + 0.04)
    x0 = int(max(0, x0)); x1 = int(min(W, x1)); ycut = int(max(0, ycut)); ybot = int(min(H, ybot))
    if x1 > x0 and ybot > ycut:
        r = rock_tex(H, W)
        # soft left/right feather so the raw rock melts into the real cliff
        xs = np.arange(x0, x1); fe = np.clip(np.minimum(xs - x0, x1 - xs) / 40.0, 0, 1)[None, :, None]
        a[ycut:ybot, x0:x1] = a[ycut:ybot, x0:x1] * (1 - fe) + r[ycut:ybot, x0:x1] * fe
    return _finish(a, t, vign=vign), mp


def chisel_line(c, x0, x1, y, t, col=GOLDY):
    c.save(); c.set_source_rgba(0, 0, 0, 0.4); c.set_line_width(14); c.move_to(x0, y + 4); c.line_to(x1, y + 4); c.stroke()
    c.set_source_rgb(*col); c.set_line_width(8); c.set_dash([26, 14], (t * 120) % 40); c.move_to(x0, y); c.line_to(x1, y); c.stroke()
    c.set_dash([]); c.restore()
    # sparks at the moving tip
    rng = np.random.default_rng(int(t * 30))
    xt = lerp(x0, x1, (math.sin(t * 2.2) + 1) / 2)
    for _ in range(7):
        a_ = rng.uniform(-math.pi, 0); L_ = rng.uniform(10, 40)
        c.set_source_rgba(1, 0.85, 0.5, 0.9); c.arc(xt + L_ * math.cos(a_), y + L_ * math.sin(a_), 3, 0, 2 * math.pi); c.fill()


# ---------------- shared graphics ----------------
stamp = flat.stamp


def pill(c, s, x, y, size, t, bgc=INK, fg=GOLDY, alpha=0.92):
    flat.pill(c, s, x, y, size, t, bgc=bgc, fg=fg, alpha=alpha)


def carpet_bug(c, gt):
    """series bug, red-carpet look: LIVE dot + 'RED CARPET · 7 WONDERS · 6/7 · PETRA'"""
    c.save(); c.translate(56, 280)
    c.set_source_rgba(*INK, 0.88); rrect(c, 0, 0, 700, 64, 32); c.fill()
    c.set_source_rgb(*CARPET); rrect(c, 8, 8, 150, 48, 24); c.fill()
    on = (gt * 1.4) % 1 < 0.65
    c.set_source_rgba(1, 1, 1, 1 if on else 0.35); c.arc(36, 32, 9, 0, 2 * math.pi); c.fill()
    text(c, "LIVE", 98, 42, 26, col=WHITE)
    text(c, "RED CARPET · 7 WONDERS · 6/7", 432, 43, 26, col=WHITE)
    c.restore()


def flashes(c, t, n=5, seed=1, y0=420, y1=1250, rate=2.2):
    """paparazzi flash bursts at random spots (soft white star + glow), a few per second"""
    rng = np.random.default_rng(seed)
    for j in range(n):
        ph_ = rng.uniform(0, 1); x = rng.uniform(80, W - 80); y = rng.uniform(y0, y1)
        q = (t * rate + ph_) % 1.6
        if q > 0.22: continue
        a = 1 - q / 0.22
        g = cairo.RadialGradient(x, y, 0, x, y, 170); g.add_color_stop_rgba(0, 1, 1, 1, 0.9 * a); g.add_color_stop_rgba(1, 1, 1, 1, 0)
        c.set_source(g); c.arc(x, y, 170, 0, 2 * math.pi); c.fill()
        c.set_source_rgba(1, 1, 1, a); c.set_line_width(4)
        for k in range(4):
            an = k * math.pi / 4; c.move_to(x - 70 * math.cos(an), y - 70 * math.sin(an)); c.line_to(x + 70 * math.cos(an), y + 70 * math.sin(an)); c.stroke()


def rope_posts(c, y, t):
    """red-carpet stanchions (brass posts + red velvet rope) along the bottom of the frame"""
    for k in range(4):
        x = 110 + k * 287
        c.set_source_rgb(*hexc("C9A227")); rrect(c, x - 9, y - 120, 18, 120, 6); c.fill()
        c.arc(x, y - 128, 16, 0, 2 * math.pi); c.fill()
        c.set_source_rgb(*hexc("8E6E12")); rrect(c, x - 34, y - 6, 68, 14, 6); c.fill()
        if k < 3:
            c.set_source_rgb(*hexc("8B0A1E")); c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.move_to(x + 12, y - 116); c.curve_to(x + 100, y - 40 + 6 * math.sin(t * 2 + k), x + 190, y - 40, x + 275, y - 116); c.stroke()


def mic_flag(c, x, y, t, ang=-0.5):
    """generic handheld reporter mic with our own cube flag 'HOE' (no real broadcaster)"""
    if t <= 0: return
    k = back(min(1, t / 0.3))
    c.save(); c.translate(x + (1 - k) * 300, y); c.rotate(ang)
    c.set_source_rgb(*hexc("222228")); rrect(c, -18, 0, 36, 260, 14); c.fill()
    c.set_source_rgb(*CARPET); rrect(c, -48, -10, 96, 80, 10); c.fill()
    text(c, "HOE", 0, 44, 30, col=WHITE)
    c.set_source_rgb(*hexc("3A3A44")); c.arc(0, -40, 46, 0, 2 * math.pi); c.fill()
    c.set_source_rgba(1, 1, 1, 0.15)
    for q in range(-3, 4): c.move_to(q * 12, -84); c.line_to(q * 12, 4); c.set_line_width(2); c.stroke()
    c.restore()


def label_tag(c, x, y, t, gt, lines):
    """fashion swing tag on a string: the 'designer label' of the look"""
    if t <= 0: return
    k = back(min(1, t / 0.35)); sw = 0.12 * math.sin(gt * 2.5) * math.exp(-max(0, t - 0.3))
    c.save(); c.translate(x, y); c.rotate(sw); c.scale(k, k)
    c.set_source_rgb(*CREAM); c.set_line_width(3); c.move_to(0, -150); c.line_to(0, -60); c.stroke()
    c.set_source_rgba(0, 0, 0, 0.35); rrect(c, -230 + 8, -60 + 12, 460, 330, 26); c.fill()
    c.set_source_rgb(*CREAM); rrect(c, -230, -60, 460, 330, 26); c.fill()
    c.set_source_rgb(*INK); c.arc(0, -25, 14, 0, 2 * math.pi); c.fill()
    for j, (s, sz, col) in enumerate(lines):
        if t > 0.25 + 0.3 * j: text(c, s, 0, 50 + j * 74, sz, col=col)
    c.restore()


def undo_button(c, x, y, t, clicks):
    """a greyed-out UNDO button that ignores every click (our own UI drawing)"""
    if t <= 0: return
    k = back(min(1, t / 0.3)); c.save(); c.translate(x, y); c.scale(k, k)
    press = any(0 <= t - ct < 0.15 for ct in clicks)
    s = 0.94 if press else 1.0; c.scale(s, s)
    c.set_source_rgba(0, 0, 0, 0.35); rrect(c, -230 + 8, -80 + 12, 460, 160, 40); c.fill()
    c.set_source_rgb(*hexc("D9D9DE")); rrect(c, -230, -80, 460, 160, 40); c.fill()
    c.set_source_rgb(*hexc("9A9AA3")); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.arc_negative(-120, 10, 40, -0.3, math.pi + 0.6); c.stroke()
    c.move_to(-175, -20); c.line_to(-162, 22); c.line_to(-125, 8); c.stroke()
    text(c, "UNDO", 50, 26, 70, col=hexc("9A9AA3"))
    c.restore()
    for ct in clicks:   # cursor tapping
        if t > ct - 0.25:
            q = min(1, (t - ct + 0.25) / 0.25); cx = lerp(x + 330, x + 80, eout(q)); cy = lerp(y + 230, y + 40, eout(q))
            c.save(); c.translate(cx, cy); c.set_source_rgb(*WHITE); c.move_to(0, 0); c.line_to(0, 70); c.line_to(18, 54); c.line_to(32, 86)
            c.line_to(44, 80); c.line_to(30, 50); c.line_to(54, 50); c.close_path(); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke(); c.restore()


def crack(c, x, y, t, s=1.0):
    if t <= 0: return
    k = eout(min(1, t / 0.25)); rng = np.random.default_rng(4)
    c.save(); c.set_source_rgba(0.15, 0.08, 0.05, 0.9); c.set_line_width(7 * s); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for br in range(4):
        px, py = x, y; an = -1.8 + br * 1.1
        for seg in range(6):
            if seg / 6 > k: break
            an += rng.uniform(-0.5, 0.5); L_ = rng.uniform(25, 50) * s
            c.move_to(px, py); px += L_ * math.cos(an); py += L_ * math.sin(an); c.line_to(px, py); c.stroke()
    c.restore()


def rosette(c, x, y, t, gt):
    """BEST DRESSED award rosette (our own design)"""
    if t <= 0: return
    k = back(min(1, t / 0.35)); c.save(); c.translate(x, y); c.rotate(-0.08 + 0.03 * math.sin(gt * 3)); c.scale(k, k)
    c.set_source_rgb(*CARPET)
    for sg in (-1, 1):
        c.move_to(sg * 30, 40); c.line_to(sg * 90, 260); c.line_to(sg * 45, 230); c.line_to(sg * 10, 270); c.line_to(sg * -10, 60); c.close_path(); c.fill()
    for j in range(24):
        an = j * 2 * math.pi / 24; c.set_source_rgb(*(GOLDY if j % 2 else hexc("E9B949")))
        c.move_to(0, 0); c.arc(0, 0, 175, an, an + 2 * math.pi / 24); c.close_path(); c.fill()
    c.set_source_rgb(*CREAM); c.arc(0, 0, 125, 0, 2 * math.pi); c.fill()
    text(c, "BEST", 0, -12, 64, col=CARPET); text(c, "DRESSED", 0, 56, 52, col=CARPET)
    c.restore()


def chat(c, x, y, t, msgs):
    """small chat card: list of (text, mine, start)"""
    if t <= 0: return
    k = back(min(1, t / 0.3)); c.save(); c.translate(x, y); c.scale(k, k)
    c.set_source_rgba(0, 0, 0, 0.35); rrect(c, -400 + 8, -40 + 12, 800, 320, 34); c.fill()
    c.set_source_rgba(0.99, 0.97, 0.98, 0.97); rrect(c, -400, -40, 800, 320, 34); c.fill()
    text(c, "ex (muted)", -370, 8, 30, col=GREY, align="left")
    for j, (s, mine, st) in enumerate(msgs):
        if t < st: continue
        kk = back(min(1, (t - st) / 0.25)); w = text_w(c, s, 34) + 50; yy = 80 + j * 90
        c.save(); c.translate(360 if mine else -360, yy); c.scale(kk, kk)
        x0 = -w if mine else 0
        c.set_source_rgb(*(PINK if mine else hexc("E7E3EA"))); rrect(c, x0, -32, w, 64, 32); c.fill()
        text(c, s, x0 + w / 2, 12, 34, col=WHITE if mine else INK); c.restore()
    c.restore()


# ---------------- scenes ----------------
def s0(c, t, d):   # M hook "They carved this whole building... from the top down!"
    k = min(1, max(0, t) / d)
    z0, z1, f0, f1 = 1.0, 1.08, (0.58, 0.55), (0.58, 0.5)
    # the facade "appears" from the top: the raw-rock line drops from the urn to the steps over the line
    # frame 1 = the finished facade (thumbnail + payoff); at 0.9 s it "rewinds" to raw rock and is carved top-down again
    REW = 0.9
    cut = FY1 + 0.05 if t < REW else lerp(FY0 + 0.03, FY1 + 0.03, ease(min(1, (t - REW) / max(1.0, d - REW - 0.3))))
    a, mp = carved_facade(t, k, z0, z1, f0, f1, cut, vign=0.2)
    to_ctx(c, a)
    x0, yc = mp(FX0, cut); x1, _ = mp(FX1, cut)
    if cut < FY1 + 0.02: chisel_line(c, x0, x1, yc, t)
    if REW <= t < REW + 0.22:   # rewind flash
        c.set_source_rgba(1, 1, 1, 0.7 * (1 - (t - REW) / 0.22)); c.paint()
    if REW < t < REW + 1.1: pill(c, "REWIND 2,000 YEARS", W / 2, 1150, 46, t - REW, bgc=CARPET, fg=WHITE)
    TD = wt(0, "down", 2.6) + PRE
    s_ = back(min(1, (t + 0.4) / 0.3))   # hook text on frame 1 (thumbnail)
    c.save(); c.translate(W / 2, 470); c.scale(s_, s_); c.rotate(-0.03)
    text(c, "CARVED FROM", 0, -40, 92, col=WHITE, stroke=16)
    text(c, "THE TOP DOWN?!", 0, 70, 104, col=GOLDY, stroke=16); c.restore()
    if t > TD - 0.2:   # big down arrow
        q = eout(min(1, (t - TD + 0.2) / 0.4))
        c.save(); c.set_source_rgb(*GOLDY); c.set_line_width(18); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(960, 620); c.line_to(960, 620 + 420 * q); c.stroke()
        c.move_to(910, 560 + 420 * q); c.line_to(960, 620 + 420 * q); c.line_to(1010, 560 + 420 * q); c.stroke(); c.restore()
    carpet_bug(c, t)
    source_tag(c, "Photo: dimitrisvetsikas1969 / Pixabay · carving shown as an animation", t - 0.6, y=1268, size=20)


def s1(c, t, d):   # F "[laughs] Top down? That's my makeup routine, not a building plan!"
    gt = STARTS[1] + t
    TM = wt(1, "makeup", 1.4) - 0.1; TB = wt(1, "building", 2.6) - 0.1
    bg(c, "wide", WIDE, t, dim=0.85)
    flat.proof(c, MAKEUP, t + 3.0, W / 2, 800, 860, ang=-0.03)
    # numbered top-down steps beside the brushes: 1 brows -> 2 eyes -> 3 cheeks -> 4 lips
    for j, s in enumerate(("1 BROWS", "2 EYES", "3 CHEEKS", "4 LIPS")):
        tt = t - TM - 0.12 * j
        if tt > 0: pill(c, s, W / 2 - 250 + (j % 2) * 500, 560 + j * 120, 38, tt, fg=PINK)
    if t > TM:
        c.save(); c.set_source_rgb(*PINK); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND)
        q = eout(min(1, (t - TM) / 0.6)); c.move_to(W / 2, 520); c.line_to(W / 2, 520 + 480 * q); c.stroke(); c.restore()
        pill(c, "MAKEUP: TOP DOWN", W / 2, 430, 50, t - TM, fg=PINK)
    if t > TB: stamp(c, "NOT A BUILDING PLAN", W / 2, 1150, t - TB, col=CARPET, size=64, ang=-0.04)
    carpet_bug(c, gt)
    source_tag(c, "Photos: kinkates, dimitrisvetsikas1969 / Pixabay", t - 0.3, y=1268, size=20)


def s2(c, t, d):   # M "Live on the red carpet: Petra's Treasury. Almost forty metres of rose-red sandstone."
    gt = STARTS[2] + t
    TT = wt(2, "treasury", 1.8) - 0.15; TF = wt(2, "forty", 2.9) - 0.15; TR = wt(2, "rose", 4.0) - 0.15
    if t < TF:
        ph(c, RUGS, t, TF, 1.0, 1.15, (0.45, 0.75), (0.45, 0.62), vign=0.25)
        flashes(c, t, n=6, seed=2, y0=380, y1=900)
        pill(c, "LIVE ON THE RED CARPET", W / 2, 440, 52, t - 0.05, bgc=CARPET, fg=WHITE)
        if t > TT: stamp(c, "PETRA'S TREASURY", W / 2, 1150, t - TT, col=INK, fg=GOLDY, size=72, ang=-0.03)
        src = "Photo: ChiemSeherin / Pixabay · Petra, Jordan"
    else:
        tt = t - TF; dd = max(0.5, d - TF)
        z0, z1, f0, f1 = 1.0, 1.0, (0.5, 0.55), (0.5, 0.55)
        ph(c, WIDE, tt, dd, 1.0, 1.06, (0.5, 0.6), (0.5, 0.55), vign=0.25)
        mp = kb_map(WIDE, min(1, tt / dd), 1.0, 1.06, (0.5, 0.6), (0.5, 0.55))
        _, ytop = mp(0.5, 0.29); _, ybot = mp(0.5, 0.95)
        q = eout(min(1, tt / 0.6)); x = 175
        c.save(); c.set_source_rgba(*INK, 0.85); rrect(c, x - 34, ytop - 10, 68, (ybot - ytop) * q + 20, 14); c.fill()
        c.set_source_rgb(*GOLDY)
        for j in range(11):
            yy = ybot - (ybot - ytop) * j / 10
            if yy < ybot - (ybot - ytop) * q: break
            c.rectangle(x - 26, yy - 3, 34 if j % 5 == 0 else 20, 6); c.fill()
        c.restore()
        if tt > 0.4: pill(c, "ALMOST 40 M", x + 230, ytop + 30, 50, tt - 0.4, fg=GOLDY)
        if t > TR: stamp(c, "ROSE-RED SANDSTONE", W / 2 + 60, 1150, t - TR, col=ROSEG, fg=INK, size=64, ang=0.03)
        src = "Photo: ChiemSeherin / Pixabay · 38.77 m (smarthistory)"
    carpet_bug(c, gt)
    source_tag(c, src, t - 0.3, y=1268, size=20)


def s3(c, t, d):   # F "Stunning. Who is she wearing?"
    gt = STARTS[3] + t
    TW = wt(3, "who", 0.8) - 0.1
    ph(c, FACADE, t, d, 1.15, 1.35, (0.55, 0.35), (0.56, 0.3), vign=0.25)
    flashes(c, t, n=7, seed=5, rate=2.8)
    rope_posts(c, 1260, gt)
    pill(c, "STUNNING", W / 2, 440, 60, t - 0.05, bgc=CARPET, fg=WHITE)
    mic_flag(c, 820, 900, t - TW + 0.1, ang=-0.45)
    if t > TW: stamp(c, "WHO IS SHE WEARING?", W / 2 - 40, 1120, t - TW, col=INK, fg=PINK, size=66, ang=-0.04)
    carpet_bug(c, gt)
    source_tag(c, "Photo: dimitrisvetsikas1969 / Pixabay", t - 0.3, y=1268, size=20)


def s4(c, t, d):   # M "The cliff. She's literally wearing the cliff. Hand-carved."
    gt = STARTS[4] + t
    TC = wt(4, "cliff", 0.4) - 0.1; TL = wt(4, "literally", 1.2) - 0.1; TH = wt(4, "hand", 3.0) - 0.15
    # zoom OUT from the facade to the whole cliff it is cut into
    k = min(1, t / max(0.5, d))
    to_ctx(c, finish(WIDE.kb(k, 1.6, 1.0, (0.5, 0.55), (0.5, 0.5)), t, vign=0.25))
    if t > TC:
        q = eout(min(1, (t - TC) / 0.5))
        c.save(); c.set_source_rgba(*GOLDY, 0.95); c.set_line_width(8); c.set_dash([20, 14])
        rrect(c, lerp(W / 2, 60, q), lerp(900, 380, q), lerp(0, W - 120, q), lerp(0, 1160, q), 30); c.stroke(); c.restore()
        pill(c, "THE CLIFF", W / 2, 440, 66, t - TC, fg=GOLDY)
    if t > TL:
        label_tag(c, W / 2 + 180, 880, t - TL, gt, [("THE CLIFF", 54, INK), ("one of one", 38, CARPET), ("hand-carved", 38, hexc("6A4A3A"))])
    if t > TH: stamp(c, "HAND-CARVED", W / 2 - 150, 1170, t - TH, col=CARPET, size=70, ang=-0.05)
    carpet_bug(c, gt)
    source_tag(c, "Photo: ChiemSeherin / Pixabay · cut into the living rock", t - 0.3, y=1268, size=20)


def s5(c, t, d):   # F "[sarcastic] No undo button? One bad chip and that's a wardrobe malfunction."
    gt = STARTS[5] + t
    TU = wt(5, "undo", 0.6) - 0.15; TC = wt(5, "chip", 1.9) - 0.1; TW = wt(5, "wardrobe", 2.9) - 0.15
    if t < TC:
        bg(c, "canyon", CANYON, t, dim=0.6)
        flat.proof(c, CHISEL, t + 3.0, W / 2, 1000, 760, ang=0.03)
        undo_button(c, W / 2, 640, t - TU + 0.1, clicks=[TU + 0.35, TU + 0.75, TU + 1.05])
        if t > TU + 0.5: pill(c, "NO UNDO BUTTON", W / 2, 440, 54, t - TU - 0.5, fg=PINK)
        src = "Photos: falco, Złapane_Chwile / Pixabay"
    else:
        tt = t - TC
        ph(c, FACADE, tt, max(0.5, d - TC), 1.35, 1.25, (0.45, 0.75), (0.45, 0.72), vign=0.25)
        shake = 10 * math.sin(tt * 60) * max(0, 1 - tt / 0.3)
        c.translate(shake, 0)
        crack(c, 560, 830, tt, s=1.6)
        pill(c, "ONE BAD CHIP...", W / 2, 440, 54, tt, fg=GOLDY)
        c.translate(-shake, 0)
        if t > TW: stamp(c, "WARDROBE MALFUNCTION", W / 2, 1150, t - TW, col=CARPET, size=62, ang=-0.04)
        src = "Photo: dimitrisvetsikas1969 / Pixabay · crack drawn (not real)"
    carpet_bug(c, gt)
    source_tag(c, src, t - 0.3, y=1268, size=20)


def s6(c, t, d):   # M "So they cut a ledge up top, stood on it, then worked down... ledge by ledge."
    gt = STARTS[6] + t
    TL = wt(6, "ledge", 0.8) - 0.1; TS = wt(6, "stood", 1.8) - 0.1; TW = wt(6, "worked", 2.8) - 0.1; TB = wt(6, "by", 4.3) - 0.2
    z0, z1, f0, f1 = 1.0, 1.0, (0.58, 0.55), (0.58, 0.55)
    # ledge steps: before TW the cut stays high (first ledge); after TW it steps down ledge by ledge
    LEDGES = [FY0 + 0.07 + j * (FY1 - FY0 - 0.04) / 5 for j in range(6)]
    if t < TW: n = 0
    else: n = min(5, int((t - TW) / max(0.3, (d - TW - 0.2) / 5)) + 1)
    cut = LEDGES[n]
    a, mp = carved_facade(t, 0, z0, z1, f0, f1, cut, vign=0.22)
    to_ctx(c, a)
    x0, yc = mp(FX0, cut); x1, _ = mp(FX1, cut)
    for j in range(1, n + 1):   # finished ledges marked
        _, yy = mp(FX0, LEDGES[j - 1])
        c.set_source_rgba(*GOLDY, 0.45); c.set_line_width(4); c.move_to(x0, yy); c.line_to(x1, yy); c.stroke()
        text(c, f"{j}", x0 - 40, yy + 14, 40, col=GOLDY, stroke=6)
    if t > TL: chisel_line(c, x0, x1, yc, gt)
    if t > TS:   # tiny faceless masons standing on the uncut rock
        for j, xx in enumerate((0.45, 0.62, 0.78)):
            px, _ = mp(xx, cut)
            flat.person(c, px, yc - 2, s=0.75, body=j, t=gt, hat="cap" if j == 1 else None)
        if t < TW + 0.6: pill(c, "STAND ON THE UNCUT ROCK", W / 2, 1000, 46, t - TS, fg=GOLDY)
    if TW + 0.6 < t < TB:
        pill(c, "LEDGE BY LEDGE", W / 2, 1175, 56, t - TW - 0.6, fg=GOLDY)
    if t > TB: stamp(c, "THE ROCK = THE SCAFFOLDING", W / 2, 1175, t - TB, col=INK, fg=GOLDY, size=56, ang=-0.03)
    carpet_bug(c, gt)
    source_tag(c, "Animation on photo: dimitrisvetsikas1969 / Pixabay · ASME (G. Corbett)", t - 0.3, y=1268, size=20)


def s7(c, t, d):   # F "Three to four years of carving, zero do-overs? Best dressed. My ex can't commit to a haircut."
    gt = STARTS[7] + t
    TZ = wt(7, "zero", 1.7) - 0.1; TB = wt(7, "best", 2.9) - 0.15; TE = wt(7, "ex", 4.3) - 0.15; TH = wt(7, "haircut", 5.3) - 0.15
    if t < TE:
        ph(c, FACADE, t, TE, 1.0, 1.1, (0.58, 0.55), (0.58, 0.5), vign=0.25)
        flashes(c, t, n=5, seed=9, rate=2.0)
        yrs = min(4, 1 + int(t / 0.35)) if t < TZ else 4
        lbl = "YEARS" if yrs > 1 else "YEAR"
        pill(c, f"3–4 YEARS" if t >= TZ else f"{yrs} {lbl}...", W / 2, 440, 60, t, fg=GOLDY)
        if t > TZ: pill(c, "0 DO-OVERS", W / 2, 560, 52, t - TZ, bgc=CARPET, fg=WHITE)
        if t > TB: rosette(c, W / 2, 900, t - TB, gt)
        src = "Photo: dimitrisvetsikas1969 / Pixabay · ASME estimate: 3–4 years"
    else:
        tt = t - TE
        bg(c, "mona", MONA, t, dim=0.55)
        rosette(c, 230, 560, 5.0, gt)
        chat(c, W / 2 + 40, 790, tt, [("trim or not?", False, 0.1), ("it's 1 cm", True, 0.45), ("i need a week", False, max(0.8, TH - TE))])
        if t > TH: stamp(c, "CAN'T COMMIT", W / 2, 1180, t - TH, col=CARPET, size=80, ang=-0.05)
        src = "Illustration · background: ChiemSeherin / Pixabay (Ad Deir)"
    carpet_bug(c, gt)
    source_tag(c, src, t - 0.3, y=1268, size=20)


def s8(c, t, d):   # F "Follow How On Earth so you don't miss number seven... the wall held together with sticky rice!"
    gt = STARTS[8] + t
    TN = wt(8, "number", 2.0) - 0.15; TS = wt(8, "sticky", 3.6) - 0.15
    if t < TN:
        ph(c, MONA, t, TN, 1.05, 1.15, (0.5, 0.55), (0.5, 0.5), vign=0.2)
        k = back(min(1, t / 0.35))
        c.save(); c.translate(W / 2, 700); c.scale(k, k)
        c.set_source_rgba(*INK, 0.95); rrect(c, -430, -120, 860, 240, 30); c.fill()
        c.set_source_rgb(*CARPET); rrect(c, -430, -120, 860, 20, 10); c.fill()
        text(c, "FOLLOW", 0, -6, 96, col=WHITE); text(c, "HOW ON EARTH", 0, 78, 52, col=GOLDY); c.restore()
        src = "Photo: ChiemSeherin / Pixabay (Ad Deir, Petra)"
    else:
        tt = t - TN
        ph(c, WALL, tt, d - TN, 1.0, 1.12, (0.55, 0.5), (0.6, 0.45), vign=0.25)
        pill(c, "NEXT: 7 WONDERS · 7/7", W / 2, 430, 56, tt, fg=GOLDY)
        if t > TS:   # rice grains raining onto the wall
            rng = np.random.default_rng(11)
            for j in range(40):
                x0 = rng.uniform(60, W - 60); v = rng.uniform(500, 900); ph_ = rng.uniform(0, 0.6)
                y = 380 + v * max(0, t - TS - ph_ * 0.5)
                if y > 1250: y = 1250 - (j % 5) * 6
                c.save(); c.translate(x0, y); c.rotate(j); c.set_source_rgba(1, 0.98, 0.92, 0.95)
                c.scale(1, 0.45); c.arc(0, 0, 11, 0, 2 * math.pi); c.fill(); c.restore()
            stamp(c, "GLUED WITH STICKY RICE?!", W / 2, 1150, t - TS, col=GOLDY, fg=INK, size=60, ang=0.03)
        src = "Photo: JLB1988 / Pixabay — Great Wall of China"
    carpet_bug(c, gt)
    source_tag(c, src, t - 0.3, y=1268, size=20)


def s_end(c, t, d):
    ph(c, FACADE, t, d, 1.0, 1.05, (0.58, 0.55), (0.58, 0.5), vign=0.2)
    c.set_source_rgba(*INK, 0.25); c.paint()
    end_card_logo(c, t, W / 2, 560, 210, LOGO)
    k = back(min(1, (t + 0.4) / 0.35))
    c.save(); c.translate(W / 2, 990); c.scale(k, k)
    c.set_source_rgba(*INK, 0.95); rrect(c, -470, -120, 940, 250, 36); c.fill()
    c.set_source_rgb(*CARPET); rrect(c, -470, 110, 940, 20, 10); c.fill()
    text(c, "FOLLOW HOW ON EARTH", 0, -15, 62, col=WHITE)
    text(c, "NEXT: 7 WONDERS 7/7 · STICKY-RICE WALL", 0, 62, 34, col=GOLDY)
    c.restore()
    source_tag(c, "Photo: dimitrisvetsikas1969 / Pixabay", t - 0.3, y=1268, size=20)


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s_end]
assert len(SCENES) == len(STARTS), (len(SCENES), len(STARTS))
FLASH = (1, 2, 3, 4, 5, 6, 7, 8, 9)   # camera-flash transition on every cut
FD = 0.26


def frame(c, gt, surf):
    i = max((j for j in ORDER if STARTS[j] <= gt + 1e-9), key=lambda j: STARTS[j])
    t = gt - STARTS[i]; d = DURS[i]
    c.set_source_rgb(*INK); c.paint()
    k = ORDER.index(i)
    SCENES[i](c, t, d)
    if i in FLASH and k > 0 and t < FD:   # look v22 transition: white flash burst that fades fast (never full white)
        a = 0.75 * (1 - t / FD) ** 2
        g = cairo.RadialGradient(W / 2, H * 0.42, 0, W / 2, H * 0.42, 1300)
        g.add_color_stop_rgba(0, 1, 1, 1, a); g.add_color_stop_rgba(1, 1, 0.95, 0.9, a * 0.5)
        c.set_source(g); c.paint()
    badge(c, gt)
    if i in MO:
        lt = t - (PRE if k == 0 else 0)
        if lt >= 0:
            spk = MO[i].get("speaker")
            if FIRST.get(spk) == i: flat.name_tag(c, spk, lt + 0.2)
            captions(c, MO[i]["cap"], MO[i]["dur"], lt, speaker=spk, words=MO[i].get("words"))


def events():
    s = STARTS[:]; s0_ = PRE
    ev = [("flash", s[k] - 0.02) for k in FLASH if s[k] > 0]
    ev += [("pop", 0.05), ("tink", 0.3), ("tink", s0_ + 1.3), ("thunk", s0_ + wt(0, "down", 2.6))]
    ev += [("pop", s[1] + wt(1, "makeup", 1.4) + 0.12 * j) for j in range(4)] + [("scratch", s[1] + wt(1, "building", 2.6))]
    ev += [("flash", s[2] + 0.6), ("flash", s[2] + 1.3), ("ding", s[2] + wt(2, "treasury", 1.8)), ("tick", s[2] + wt(2, "forty", 2.9) + 0.3), ("pop", s[2] + wt(2, "rose", 4.0))]
    ev += [("flash", s[3] + 0.5), ("pop", s[3] + wt(3, "who", 0.8))]
    ev += [("whoosh", s[4] + 0.15), ("ding", s[4] + wt(4, "literally", 1.2) + 0.3), ("thunk", s[4] + wt(4, "hand", 3.0))]
    ev += [("tick", s[5] + wt(5, "undo", 0.6) + 0.35 + d) for d in (0, 0.4, 0.7)] + [("crack", s[5] + wt(5, "chip", 1.9)), ("trombone", s[5] + wt(5, "malfunction", 3.6) + 0.3)]
    ev += [("tink", s[6] + wt(6, "ledge", 0.8)), ("pop", s[6] + wt(6, "stood", 1.8))] + [("tink", s[6] + wt(6, "worked", 2.8) + 0.45 * j) for j in range(4)] + [("thunk", s[6] + wt(6, "by", 4.3))]
    ev += [("tick", s[7] + 0.35 * j) for j in range(4)] + [("applause", s[7] + wt(7, "best", 2.9)), ("pop", s[7] + wt(7, "ex", 4.3)), ("scratch", s[7] + wt(7, "haircut", 5.3) + 0.3)]
    ev += [("pop", s[8] + 0.1), ("ding", s[8] + wt(8, "number", 2.0)), ("pop", s[8] + wt(8, "sticky", 3.6))]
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

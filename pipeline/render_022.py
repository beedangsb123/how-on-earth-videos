"""Video 022 — 7 WONDERS #3/7: the Colosseum, Rome (teased in 021: "the stadium with a roof run by sailors").
Posts Fri 11 Dec 2026 10:00 Sydney (US evening). "Welcome to the Colosseum! Today's roof... is run by sailors."
Facts: History.com "The Colosseum had a retractable roof... and sailors to run it" (velarium: over 200 masts in sockets
around the top; linen strips on ropes, pulleys and winches; sailors from the imperial fleet at Misenum (Edward Watts);
the opening in the middle let hot air escape -> breeze, "Roman air-conditioning" (Kristin Triff); it did not shade
everyone); Wikipedia "Velarium" (it is believed sailors of the Misenum fleet worked it; sockets and brackets for the
masts remain on the Colosseum; ventilation updraft). Said on screen as "historians think", "hundreds of masts".
Structure NEW: "STADIUM PA ANNOUNCEMENTS" — the stadium announcer MAX (M, Eric) reads matchday announcements ("Welcome
to...", "Please note:", "Ladies and gentlemen...", "raising the roof"); TESS (F, Laura), a fan stuck in the sun, owns the
sarcastic/relatable jokes (beach umbrella, "not mine" -> callback "Still not my seat", office thermostat, landlord deposit).
NEW LOOK v19 "matchday": LED scoreboard ticker along the top edge (amber dot-matrix), PA ANNOUNCEMENT bug, drawn top-down
velarium (masts -> ropes -> awning sectors unfurling around the open centre), side cross-section (shade vs sun, hot air
rising through the gap, breeze pulled in through the arches), the fan in the sun, office thermostat war, landlord deposit
text, jumbotron-sweep transition. No faces (PLAYBOOK 2026-12-06): colour-coded captions + name tags.
Sound: new audio2 "pachime" (PA announcement chime) + "winch" (rope ratchet), applause on "raising the roof".
usage (work dir with meta.json, media/):  python render_022.py stills <prefix> t1 t2 ... | beats | full [a b out]"""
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
INK = hexc("12141C"); AMBER = hexc("FFB020"); LED = hexc("FFC247"); GRN = hexc("1FA35C"); SKYB = hexc("5EC2FF")
RED = hexc("E5484D"); CREAM = hexc("F6E9CF"); RUST = hexc("C8553D"); SAND = hexc("E2C48F"); STONE = hexc("C9B79A")
DSTONE = hexc("8C7A62"); HOT = hexc("FF6B3D"); COOL = hexc("7FD8FF"); SUN = hexc("FFD23F"); PURP = hexc("6C4BFF")
engine.CAP_ACCENT = AMBER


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


HERO = Photo(M("pixabay_photo_9505446"), maxz=1.3)    # MARTINOPHUC / Pixabay (portrait, sunset)
WIDE = Photo(M("pixabay_photo_9505450"), maxz=1.3)    # MARTINOPHUC / Pixabay (landscape, sunset)
UPW = Photo(M("pixabay_photo_5773684"), maxz=1.3)     # Midicloriano / Pixabay (looking up at the top ring + brackets)
INSIDE = Photo(M("pixabay_photo_526244"), maxz=1.3)   # Ichigo121212 / Pixabay (inside, sunny)
INSIDE2 = Photo(M("pixabay_photo_4288115"), maxz=1.3) # randomwinner / Pixabay (inside, arena floor)
DAY = Photo(M("pixabay_photo_3550739"), maxz=1.3)     # Trimlack / Pixabay (exterior, blue sky)
PARASOL = Photo(M("pixabay_photo_7264179"), maxz=1.3) # Tho-Ge / Pixabay (broken beach umbrella)
CHRIST = Photo(M("pixabay_photo_1303951"), maxz=1.3)  # heibe / Pixabay (teaser: Christ the Redeemer above the clouds)
BOLT = Photo(M("pixabay_photo_2568381"), maxz=1.3)    # Felix-Mittermeier / Pixabay (teaser: lightning)

flat.use_speaker_colours(engine, {"M": ("MAX", "stadium announcer", AMBER), "F": ("TESS", "fan in the sun", SKYB)})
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


# ---------------- shared graphics (as 021) ----------------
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


def pill(c, s, x, y, size, t, bgc=INK, fg=AMBER, alpha=0.92):
    if t <= 0: return
    a = ease(t / 0.25); w = text_w(c, s, size) + 50
    if w > 1000: size *= 1000 / w; w = 1000
    c.set_source_rgba(*bgc, alpha * a); rrect(c, x - w / 2, y - size * 0.85, w, size * 1.4, size * 0.7); c.fill()
    text(c, s, x, y + size * 0.3, size, col=fg, alpha=a)


def notif(c, t, x, y, title, body, icon="$", icol=PURP):
    if t <= 0: return
    k = eout(min(1, t / 0.3)); yy = lerp(y - 300, y, k)
    c.save(); c.translate(x, yy)
    c.set_source_rgba(0, 0, 0, 0.35); rrect(c, -440 + 8, -100 + 12, 880, 230, 40); c.fill()
    c.set_source_rgba(0.97, 0.97, 0.99, 0.98); rrect(c, -440, -100, 880, 230, 40); c.fill()
    c.set_source_rgb(*icol); rrect(c, -410, -72, 70, 70, 18); c.fill(); text(c, icon, -375, -22, 48, col=WHITE)
    text(c, title, -320, -28, 36, col=INK, align="left")
    text(c, body[0], -410, 50, 32, col=hexc("3A3F4C"), align="left")
    if len(body) > 1: text(c, body[1], -410, 96, 30, col=hexc("6A6F7C"), align="left")
    c.restore()


# ---------------- matchday graphics (look v19) ----------------
TICK = "  WELCOME TO THE COLOSSEUM  ·  7 WONDERS 3/7  ·  TODAY'S ROOF: OPERATED BY SAILORS  ·  PLEASE NOTE: NOT EVERY SEAT IS SHADED  ·  ROMAN AIR-CON: ON  ·"


def led_text(c, s, x, y, size, col=LED, gt=0.0):
    """dot-matrix LED look: the text, then a dark grid over it"""
    text(c, s, x, y, size, col=col, align="left")


def scoreboard(c, gt):
    """LED scoreboard along the top edge: scrolling amber ticker + LIVE row with a 'crowd noise' meter (fills the top band)"""
    c.save()
    c.set_source_rgba(*INK, 0.95); c.rectangle(0, 0, W, 132); c.fill()
    tw = text_w(c, TICK, 30); x0 = -((gt * 130) % tw)
    for k in range(3): text(c, TICK, x0 + k * tw, 37, 30, col=LED, align="left")
    c.set_source_rgba(0, 0, 0, 0.55)   # LED dot grid over the ticker
    for x in range(0, W, 6): c.rectangle(x, 6, 2, 40)
    c.fill()
    for y in range(6, 46, 6): c.rectangle(0, y, W, 2)
    c.fill()
    c.set_source_rgb(*GRN); c.rectangle(0, 48, W, 4); c.fill()
    c.set_source_rgba(*RED, 0.55 + 0.45 * abs(math.sin(gt * 3))); c.arc(48, 92, 12, 0, 2 * math.pi); c.fill()
    text(c, "LIVE · MATCHDAY", 74, 103, 28, col=WHITE, align="left")
    text(c, "CROWD", 430, 103, 26, col=hexc("9AA0B0"), align="left")
    for j in range(36):   # crowd-noise meter
        x = 540 + j * 13; lv = 0.5 + 0.5 * math.sin(gt * 4.1 + j * 0.45) * math.sin(gt * 1.7 + j * 0.2)
        col = GRN if j < 22 else (AMBER if j < 30 else RED)
        c.set_source_rgba(*col, 0.95 if j / 36 < 0.35 + 0.6 * lv else 0.18); rrect(c, x, 80, 9, 26, 2); c.fill()
    c.restore()


def pa_bug(c, gt):
    c.save(); c.translate(56, 280)
    c.set_source_rgba(*INK, 0.88); rrect(c, 0, 0, 720, 64, 14); c.fill()
    c.set_source_rgb(*AMBER); rrect(c, 10, 10, 270, 44, 10); c.fill()
    megaphone(c, 38, 32, 0.32, INK)
    text(c, "PA ANNOUNCEMENT", 160, 42, 23, col=INK)
    text(c, "7 WONDERS · 3/7 · COLOSSEUM", 500, 43, 26, col=WHITE)
    c.restore()


def megaphone(c, x, y, s, col, t=-1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgb(*col)
    c.move_to(-50, -18); c.line_to(10, -50); c.line_to(10, 50); c.line_to(-50, 18); c.close_path(); c.fill()
    rrect(c, -70, -20, 24, 40, 6); c.fill()
    if t >= 0:
        c.set_line_width(9)
        for j in range(3):
            u = (t * 1.6 + j / 3) % 1; c.set_source_rgba(*col, 1 - u)
            c.arc(10, 0, 40 + 90 * u, -0.6, 0.6); c.stroke()
    c.restore()


def sailor_hat(c, x, y, s, t):
    if t <= 0: return
    k = back(min(1, t / 0.3)); c.save(); c.translate(x, y); c.scale(k * s, k * s); c.rotate(-0.12)
    c.set_source_rgba(0, 0, 0, 0.3); c.save(); c.scale(1, 0.35); c.arc(8, 40, 150, 0, 2 * math.pi); c.restore(); c.fill()
    c.set_source_rgb(1, 1, 1)
    c.move_to(-110, 0); c.curve_to(-110, -110, 110, -110, 110, 0); c.close_path(); c.fill()   # crown
    rrect(c, -150, -12, 300, 50, 25); c.fill()                                              # brim
    c.set_source_rgb(*hexc("1D3A7A")); rrect(c, -150, -6, 300, 18, 9); c.fill()            # band
    c.set_source_rgb(*hexc("C9D3E6")); c.set_line_width(4); c.move_to(-150, 38); c.line_to(150, 38); c.stroke()
    c.set_source_rgb(*hexc("1D3A7A")); text(c, "NAVY", 0, -40, 40, col=hexc("1D3A7A"))
    c.restore()


def anchor(c, x, y, s, t, col=WHITE):
    if t <= 0: return
    k = back(min(1, t / 0.3)); c.save(); c.translate(x, y); c.scale(k * s, k * s); c.rotate(0.15 * math.sin(t * 3))
    c.set_source_rgb(*col); c.set_line_width(16); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.arc(0, -110, 26, 0, 2 * math.pi); c.stroke()
    c.move_to(0, -84); c.line_to(0, 90); c.stroke(); c.move_to(-60, -40); c.line_to(60, -40); c.stroke()
    c.arc(0, 10, 90, 0.35, math.pi - 0.35); c.stroke()
    c.restore()


# top-down velarium -------------------------------------------------------------------------
CX, CY = W / 2, 880
ORX, ORY = 450, 330      # outer wall
IRX, IRY = 175, 115      # arena floor
GRX, GRY = 215, 150      # the open centre of the awning (rope ring)
NM = 40                  # masts drawn (history: "over 200"; simplified)


def oval_pt(rx, ry, a): return CX + rx * math.cos(a), CY + ry * math.sin(a)


def colosseum_top(c, t, k_mast=1.0, k_rope=1.0, k_awn=1.0, sailors=False, sun=False):
    """drawn top-down view: stone ring of seats + sand arena; masts around the top of the outer wall, ropes to the central
    ring, awning sectors filling in around the ring (k_awn 0..1), the centre left open"""
    c.save()
    c.set_source_rgba(0, 0, 0, 0.35); c.save(); c.translate(CX + 12, CY + 22); c.scale(ORX + 30, ORY + 30); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.fill()
    for j, (sx, col) in enumerate(((1.0, DSTONE), (0.93, STONE), (0.84, hexc("BBA585")), (0.74, STONE), (0.64, hexc("B49E7E")), (0.54, hexc("A38D6E")))):
        c.save(); c.translate(CX, CY); c.scale(ORX * sx, ORY * sx); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
        c.set_source_rgb(*col); c.fill()
    c.set_source_rgba(0, 0, 0, 0.18); c.set_line_width(3)   # seat rows
    for r in np.linspace(0.45, 0.98, 14):
        c.save(); c.translate(CX, CY); c.scale(ORX * r, ORY * r); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.stroke()
    c.save(); c.translate(CX, CY); c.scale(IRX, IRY); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.set_source_rgb(*SAND); c.fill()
    # awning sectors (between rope j and j+1), filled in order around the ring
    nfill = int(NM * k_awn + 1e-6)
    for j in range(NM):
        if j >= nfill and not (j == nfill and k_awn < 1): continue
        part = 1.0 if j < nfill else (NM * k_awn - nfill)
        if part <= 0: continue
        a0 = -math.pi / 2 + j * 2 * math.pi / NM; a1 = a0 + 2 * math.pi / NM
        o0 = oval_pt(ORX, ORY, a0); o1 = oval_pt(ORX, ORY, a1)
        g0 = oval_pt(GRX, GRY, a0); g1 = oval_pt(GRX, GRY, a1)
        # partial sector: the cloth slides in from the wall toward the centre
        i0 = (lerp(o0[0], g0[0], part), lerp(o0[1], g0[1], part)); i1 = (lerp(o1[0], g1[0], part), lerp(o1[1], g1[1], part))
        c.set_source_rgba(*(CREAM if j % 2 else hexc("E9C9A0")), 0.93)
        c.move_to(*o0); c.line_to(*o1); c.line_to(*i1); c.line_to(*i0); c.close_path(); c.fill()
    # ropes
    if k_rope > 0:
        c.set_source_rgba(*hexc("5A4632"), 0.9); c.set_line_width(3)
        for j in range(NM):
            a = -math.pi / 2 + j * 2 * math.pi / NM; o = oval_pt(ORX, ORY, a); g = oval_pt(GRX, GRY, a)
            kk = min(1, max(0, k_rope * 1.3 - j / NM * 0.3))
            if kk <= 0: continue
            c.move_to(*o); c.line_to(lerp(o[0], g[0], kk), lerp(o[1], g[1], kk)); c.stroke()
        if k_rope >= 1:
            c.set_line_width(5); c.save(); c.translate(CX, CY); c.scale(GRX, GRY); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.stroke()
    # masts (dark posts + little flags) around the outer wall
    for j in range(NM):
        if j / NM >= k_mast: continue
        a = -math.pi / 2 + j * 2 * math.pi / NM; x, y = oval_pt(ORX + 6, ORY + 6, a)
        c.set_source_rgb(*hexc("4A3624")); c.arc(x, y, 7, 0, 2 * math.pi); c.fill()
        c.set_source_rgb(*RUST); c.move_to(x, y); c.line_to(x + 16, y - 6); c.line_to(x, y - 12); c.close_path(); c.fill()
    if sailors:   # tiny navy crews hauling at the wall (dots in navy + white)
        for j in range(0, NM, 4):
            a = -math.pi / 2 + (j + 0.5) * 2 * math.pi / NM; x, y = oval_pt(ORX + 34, ORY + 30, a)
            bob = 3 * math.sin(t * 8 + j)
            c.set_source_rgb(*hexc("1D3A7A")); c.arc(x, y + bob, 9, 0, 2 * math.pi); c.fill()
            c.set_source_rgb(1, 1, 1); c.arc(x, y - 9 + bob, 6, 0, 2 * math.pi); c.fill()
    if sun:
        sun_icon(c, CX, CY, 46, t)
    c.restore()


def sun_icon(c, x, y, r, t, face=False):
    c.save(); c.translate(x, y); c.rotate(t * 0.6)
    c.set_source_rgb(*SUN); c.set_line_width(r * 0.22); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for j in range(10):
        a = j * math.pi / 5; c.move_to(r * 1.25 * math.cos(a), r * 1.25 * math.sin(a)); c.line_to(r * 1.7 * math.cos(a), r * 1.7 * math.sin(a)); c.stroke()
    c.arc(0, 0, r, 0, 2 * math.pi); c.fill(); c.restore()


# side cross-section ---------------------------------------------------------------------------
SX0, SX1, SFLOOR, STOP = 70, 1010, 1170, 650   # outer walls x, arena floor y, top of wall y
NT = 7


def tier_y(x):
    """seat surface height for x (stepped, rising from the arena edge to the outer wall)"""
    d = abs(x - W / 2); edge = 200
    if d < edge: return SFLOOR
    k = min(1, (d - edge) / (W / 2 - SX0 - edge)); step = math.floor(k * NT) / NT
    return SFLOOR - 40 - step * (SFLOOR - 40 - STOP - 30)


def section(c, t, gap=True, shade=True, heat=0.0, breeze=0.0, fan_x=None, sweat=0.0, awn=1.0):
    c.save()
    c.set_source_rgba(*INK, 0.72); rrect(c, 30, 430, W - 60, 820, 40); c.fill()
    # sky glow inside panel
    g = cairo.LinearGradient(0, 430, 0, 1250); g.add_color_stop_rgba(0, *SKYB, 0.35); g.add_color_stop_rgba(1, *SKYB, 0.0)
    c.set_source(g); rrect(c, 30, 430, W - 60, 820, 40); c.fill()
    # seats
    for side in (-1, 1):
        c.set_source_rgb(*STONE)
        c.move_to(W / 2 + side * 200, SFLOOR + 40)
        for q in range(NT + 1):
            x = W / 2 + side * (200 + q * (W / 2 - SX0 - 200) / NT)
            y = SFLOOR - 40 - q / NT * (SFLOOR - 40 - STOP - 30)
            c.line_to(x, c.get_current_point()[1]); c.line_to(x, y)
        c.line_to(W / 2 + side * (W / 2 - SX0), STOP); c.line_to(W / 2 + side * (W / 2 - SX0 + 40), STOP)
        c.line_to(W / 2 + side * (W / 2 - SX0 + 40), SFLOOR + 40); c.close_path(); c.fill()
        c.set_source_rgb(*DSTONE)   # arches in the outer wall
        for q in range(3):
            ax = W / 2 + side * (W / 2 - SX0 + 20); ay = SFLOOR - 80 - q * 150
            c.save(); c.translate(ax, ay); c.scale(0.5, 1); c.arc(0, 0, 30, math.pi, 2 * math.pi); c.line_to(30, 50); c.line_to(-30, 50); c.close_path(); c.restore(); c.fill()
    c.set_source_rgb(*SAND); c.rectangle(W / 2 - 200, SFLOOR, 400, 40); c.fill()
    # masts + awning
    mx = (SX0 + 18, SX1 - 18); top = STOP - 170; ring_x = (W / 2 - 170, W / 2 + 170); ring_y = STOP - 90
    c.set_source_rgb(*hexc("4A3624")); c.set_line_width(12)
    for x in mx: c.move_to(x, STOP); c.line_to(x, top); c.stroke()
    for side, (x, rx) in enumerate(zip(mx, ring_x)):
        ex = lerp(x, rx, awn); ey = lerp(top + 10, ring_y, awn)
        if shade and awn > 0.05:   # shade under the cloth: covers the upper seats on this side only
            c.save(); c.rectangle(0, STOP - 20, W, SFLOOR); c.clip()   # shadow only on the seats, not the sky
            c.set_source_rgba(0.05, 0.1, 0.25, 0.5)
            sx_ = SX0 + 40 if side == 0 else SX1 - 40
            lim = lerp(sx_, W / 2 + (-1 if side == 0 else 1) * 300, awn)
            c.move_to(x, top + 10); c.line_to(ex, ey); c.line_to(lim, SFLOOR - 200); c.line_to(sx_, STOP + 40); c.close_path(); c.fill(); c.restore()
        c.set_source_rgb(*CREAM); c.set_line_width(16); c.move_to(x, top + 10); c.line_to(ex, ey); c.stroke()
        c.set_source_rgb(*RUST); c.set_line_width(5); c.set_dash([22, 18]); c.move_to(x, top + 10); c.line_to(ex, ey); c.stroke(); c.set_dash([])
    if gap and awn > 0.9:
        c.set_source_rgba(*hexc("5A4632"), 0.9); c.set_line_width(3)   # rope across the open centre
        c.move_to(ring_x[0], ring_y); c.line_to(ring_x[1], ring_y); c.stroke()
        # sunbeam through the gap onto the lower seats + arena
        c.set_source_rgba(*SUN, 0.22)
        c.move_to(ring_x[0], ring_y); c.line_to(ring_x[1], ring_y); c.line_to(W / 2 + 330, SFLOOR); c.line_to(W / 2 - 330, SFLOOR); c.close_path(); c.fill()
    if heat > 0:   # hot air rising out of the gap
        for j in range(5):
            u = (heat * 0.6 + j / 5) % 1; x = W / 2 - 120 + j * 60; y0 = SFLOOR - 40 - u * 760
            c.set_source_rgba(*HOT, 0.95 * math.sin(math.pi * u)); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.move_to(x, y0 + 110)
            for q in range(6): c.line_to(x + 14 * math.sin(q * 1.4 + heat * 5), y0 + 110 - q * 22)
            c.stroke()
            c.move_to(x - 16, y0 + 8); c.line_to(x, y0 - 14); c.line_to(x + 16, y0 + 8); c.stroke()
    if breeze > 0:   # cool air pulled in through the arches and along the seats
        for side in (-1, 1):
            for j in range(3):
                u = (breeze * 0.5 + j / 3) % 1
                x = W / 2 + side * lerp(W / 2 - SX0 + 30, 220, u); y = lerp(SFLOOR - 120 - j * 120, SFLOOR - 80, u * 0.6)
                c.set_source_rgba(*COOL, 0.95 * math.sin(math.pi * u)); c.set_line_width(8)
                c.move_to(x + side * 70, y); c.curve_to(x + side * 40, y - 16, x + side * 20, y + 16, x, y); c.stroke()
                c.move_to(x + side * 14, y - 12); c.line_to(x, y); c.line_to(x + side * 14, y + 12); c.stroke()
    if fan_x is not None:
        fy = tier_y(fan_x)
        flat.person(c, fan_x, fy, s=0.85, body=SKYB, t=t, wave=0.0)
        if sweat > 0:
            for j in range(3):
                u = (sweat * 1.3 + j / 3) % 1
                c.set_source_rgba(*COOL, 1 - u); c.arc(fan_x + 26 + j * 6, fy - 140 + u * 60, 6, 0, 2 * math.pi); c.fill()
    c.restore()


def you_arrow(c, x, y, t, s="TESS (YOU)"):
    if t <= 0: return
    k = back(min(1, t / 0.3)); bob = 10 * math.sin(t * 6)
    c.save(); c.translate(x, y + bob); c.scale(k, k)
    c.set_source_rgb(*SKYB); c.move_to(-28, -60); c.line_to(28, -60); c.line_to(0, -10); c.close_path(); c.fill()
    w = text_w(c, s, 32) + 40; rrect(c, -w / 2, -120, w, 56, 20); c.fill()
    text(c, s, 0, -80, 32, col=INK); c.restore()


def thermostat(c, x, y, t, gt):
    """office thermostat dial with a needle that won't settle + two passive-aggressive sticky notes"""
    c.save(); c.translate(x, y)
    c.set_source_rgba(0, 0, 0, 0.35); c.arc(10, 16, 230, 0, 2 * math.pi); c.fill()
    g = cairo.RadialGradient(-60, -60, 20, 0, 0, 240); g.add_color_stop_rgb(0, *hexc("FAFAFA")); g.add_color_stop_rgb(1, *hexc("C9CCD4"))
    c.set_source(g); c.arc(0, 0, 230, 0, 2 * math.pi); c.fill()
    c.set_source_rgb(*hexc("2A2E3A")); c.arc(0, 0, 175, 0, 2 * math.pi); c.fill()
    for j in range(21):   # scale cold -> hot
        a = math.pi * 0.75 + j * math.pi * 1.5 / 20
        c.set_source_rgb(*lerpc(COOL, HOT, j / 20)); c.set_line_width(10)
        c.move_to(150 * math.cos(a), 150 * math.sin(a)); c.line_to(170 * math.cos(a), 170 * math.sin(a)); c.stroke()
    val = 0.5 + 0.45 * math.sin(gt * 5.3) * math.sin(gt * 1.9)
    a = math.pi * 0.75 + val * math.pi * 1.5
    c.set_source_rgb(*AMBER); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(0, 0); c.line_to(130 * math.cos(a), 130 * math.sin(a)); c.stroke()
    deg = int(lerp(64, 78, val)); text(c, f"{deg}°F", 0, 90, 58, col=WHITE)
    c.restore()


def sticky(c, s1, s2, x, y, t, ang, col=hexc("FFE66D")):
    if t <= 0: return
    k = back(min(1, t / 0.25)); c.save(); c.translate(x, y); c.rotate(ang); c.scale(k, k)
    c.set_source_rgba(0, 0, 0, 0.3); c.rectangle(-150 + 8, -110 + 10, 300, 220); c.fill()
    c.set_source_rgb(*col); c.rectangle(-150, -110, 300, 220); c.fill()
    text(c, s1, 0, -8, 40, col=INK); text(c, s2, 0, 50, 40, col=INK); c.restore()


def wall_holes(c, t, gt):
    """rings + labels on the corbels/sockets of the top ring in the up-shot photo"""
    pts = [(170, 760), (390, 700), (610, 690), (830, 735)]
    for j, (x, y) in enumerate(pts):
        if t - j * 0.18 > 0: ring_marker(c, x, y, t - j * 0.18, col=AMBER, r=34)


def lightning(c, t, x0=640, y0=420):
    """quick drawn bolt flash onto the statue (teaser)"""
    if not (0 <= t < 0.5): return
    a = 1 - t / 0.5
    c.set_source_rgba(1, 1, 1, 0.5 * a); c.paint()
    c.set_source_rgba(*hexc("E8F0FF"), a); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND)
    pts = [(x0 + 200, 150), (x0 + 120, 260), (x0 + 170, 280), (x0 + 60, 380), (x0, y0)]
    c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.stroke()


# ---------------- scenes ----------------
def s0(c, t, d):   # M hook "Welcome to the Colosseum! Today's roof... is run by sailors."
    gt = t
    ph(c, HERO, t, d, 1.0, 1.14, (0.5, 0.55), (0.5, 0.5), vign=0.2)
    TR = wt(0, "roof", 2.56) + PRE; TS = wt(0, "sailors", 3.9) + PRE
    s_ = back(min(1, (t + 0.4) / 0.3))   # hook on frame 1 (thumbnail)
    c.save(); c.translate(W / 2, 520); c.scale(s_, s_); c.rotate(-0.03)
    text(c, "THIS STADIUM'S ROOF", 0, -40, 74, col=WHITE, stroke=16)
    text(c, "WAS RUN BY SAILORS?!", 0, 62, 80, col=AMBER, stroke=16); c.restore()
    megaphone(c, 200, 760, 1.0, WHITE, t)
    if t > TR - 0.2:   # drawn awning stripes fan in over the top of the photo
        k = eout(min(1, (t - TR + 0.2) / 0.7))
        for j in range(9):
            a0 = math.pi + j * math.pi / 9; a1 = a0 + math.pi / 9
            cx, cy, R = W / 2, 1180, 980
            c.set_source_rgba(*(CREAM if j % 2 else RUST), 0.55 * k)
            c.move_to(cx + R * math.cos(a0), cy + R * 0.55 * math.sin(a0)); c.line_to(cx + R * math.cos(a1), cy + R * 0.55 * math.sin(a1))
            c.line_to(cx + lerp(R, 360, k) * math.cos(a1), cy + lerp(R, 360, k) * 0.55 * math.sin(a1))
            c.line_to(cx + lerp(R, 360, k) * math.cos(a0), cy + lerp(R, 360, k) * 0.55 * math.sin(a0)); c.close_path(); c.fill()
    sailor_hat(c, 800, 1040, 0.9, t - TS + 0.1)
    pa_bug(c, gt)
    source_tag(c, "Photo: MARTINOPHUC / Pixabay · Colosseum, Rome · History.com", t - 0.6, y=1268, size=20)


def s1(c, t, d):   # F "Sailors? We're nowhere near the sea."
    gt = STARTS[1] + t
    ph(c, WIDE, t, d, 1.2, 1.3, (0.5, 0.55), (0.5, 0.5))
    TN = wt(1, "nowhere", 1.38) - 0.1
    anchor(c, W / 2, 800, 1.3, t - 0.05)
    if t > TN: stamp(c, "NOWHERE NEAR THE SEA", W / 2, 1090, t - TN, col=SKYB, fg=INK, size=62, ang=-0.04)
    pa_bug(c, gt)
    source_tag(c, "Photo: MARTINOPHUC / Pixabay", t - 0.3, y=1268, size=20)


def s2(c, t, d):   # M "Historians think the Roman navy rigged it. Hundreds of masts, ropes... and one giant awning."
    gt = STARTS[2] + t
    TN = wt(2, "navy", 1.26) - 0.1; TM = wt(2, "masts", 3.24) - 0.25; TR = wt(2, "ropes", 3.87) - 0.1; TA = wt(2, "awning", 5.96) - 0.5
    bg(c, "day", DAY, t, dim=0.5)
    pill(c, "HOW IT WORKED (FROM ABOVE)", W / 2, 430, 46, t - 0.1, fg=AMBER)
    colosseum_top(c, gt, k_mast=max(0, (t - TM) / 0.5) if t > TM else 0, k_rope=max(0, (t - TR) / 0.7) if t > TR else 0,
                  k_awn=min(1, max(0, (t - TA) / 1.0)), sailors=t > TN)
    if TN < t < TM: stamp(c, "ROMAN NAVY CREW", W / 2, 880, t - TN, col=hexc("1D3A7A"), size=62, ang=0.03)
    if t > TM: pill(c, "HUNDREDS OF MASTS", W / 2, 1180, 40, t - TM, fg=WHITE, bgc=hexc("4A3624"))
    pa_bug(c, gt)
    source_tag(c, "Diagram simplified · History.com · Wikipedia 'Velarium' (sailors 'believed')", t - 0.3, y=1268, size=19)


def s3(c, t, d):   # F "[sarcastic] Cool. I can't even open a beach umbrella."
    gt = STARTS[3] + t
    TB = wt(3, "beach", 1.86) - 0.1
    ph(c, PARASOL, t, d, 1.3, 1.42, (0.42, 0.45), (0.4, 0.42), vign=0.3)
    stamp(c, "COOL.", W / 2, 520, t - 0.2, col=SKYB, fg=INK, size=100, ang=-0.05)
    if t > TB: stamp(c, "ME VS. ONE UMBRELLA", W / 2, 1120, t - TB, col=INK, fg=SKYB, size=62, ang=0.04)
    pa_bug(c, gt)
    source_tag(c, "Photo: Tho-Ge / Pixabay", t - 0.3, y=1268, size=20)


def s4(c, t, d):   # M "Please note: the awning does not shade every seat."
    gt = STARTS[4] + t
    TS = wt(4, "shade", 1.74) - 0.1
    ph(c, INSIDE, t, d, 1.25, 1.35, (0.5, 0.5), (0.48, 0.5))
    k = back(min(1, t / 0.3)); c.save(); c.translate(W / 2, 640); c.scale(k, k)
    c.set_source_rgba(*INK, 0.95); rrect(c, -440, -150, 880, 300, 30); c.fill()
    c.set_source_rgb(*AMBER); rrect(c, -440, -150, 880, 70, 30); c.fill(); c.rectangle(-440, -110, 880, 30); c.fill()
    text(c, "PLEASE NOTE", 0, -98, 48, col=INK)
    text(c, "The awning does NOT", 0, 10, 54, col=LED)
    text(c, "shade every seat.", 0, 90, 54, col=LED)
    c.restore()
    if t > TS: sun_icon(c, W / 2 + 320, 1030, 70, t)
    pa_bug(c, gt)
    source_tag(c, "Photo: Ichigo121212 / Pixabay · History.com: not every seat was shaded", t - 0.3, y=1268, size=20)


def s5(c, t, d):   # F "Let me guess... not mine."
    gt = STARTS[5] + t
    TN = wt(5, "not", 1.37) - 0.1
    bg(c, "inside", INSIDE, t, dim=0.45)
    section(c, gt, fan_x=W / 2 - 250, sweat=t)
    you_arrow(c, W / 2 - 250, SFLOOR - 250 - 80, t - 0.3)
    sun_icon(c, W / 2, 520, 55, gt)
    if t > TN: stamp(c, "NOT MINE.", W / 2 + 160, 1180, t - TN, col=SKYB, fg=INK, size=80, ang=-0.05)
    pa_bug(c, gt)
    source_tag(c, "Diagram simplified · background: Ichigo121212 / Pixabay", t - 0.3, y=1268, size=20)


def s6(c, t, d):   # M "The gap in the middle lets hot air rise out... and pulls a breeze through the stands."
    gt = STARTS[6] + t
    TH = wt(6, "hot", 1.02) - 0.1; TB = wt(6, "breeze", 3.36) - 0.3
    bg(c, "inside2", INSIDE2, t, dim=0.45)
    section(c, gt, heat=(t - TH) if t > TH else 0, breeze=(t - TB) if t > TB else 0)
    pill(c, "HOW IT COOLED", W / 2, 470, 46, t - 0.1, fg=AMBER)
    if t > TH: pill(c, "HOT AIR OUT", W / 2, 560, 40, t - TH, fg=HOT)
    if t > TB: pill(c, "BREEZE IN", W / 2 - 300, 1150, 38, t - TB, fg=COOL)
    if t > TB: pill(c, "BREEZE IN", W / 2 + 300, 1150, 38, t - TB - 0.1, fg=COOL)
    pa_bug(c, gt)
    source_tag(c, "Diagram simplified · History.com (K. Triff) · Wikipedia: ventilation updraft", t - 0.3, y=1268, size=19)


def s7(c, t, d):   # F "[laughs] Roman air-con! Meanwhile my office is still fighting over the thermostat."
    gt = STARTS[7] + t
    TM = wt(7, "meanwhile", 1.92) - 0.1; TF = wt(7, "fighting", 3.34) - 0.1
    if t < TM:
        ph(c, INSIDE2, t, TM, 1.15, 1.25, (0.5, 0.5), (0.5, 0.48))
        stamp(c, "ROMAN AIR-CON", W / 2, 820, t - 0.15, col=COOL, fg=INK, size=90, ang=-0.04)
        src = "Photo: randomwinner / Pixabay"
    else:
        bg(c, "day", DAY, t, dim=0.4)
        pill(c, "MEANWHILE, AT TESS'S OFFICE:", W / 2, 440, 42, t - TM, fg=SKYB)
        thermostat(c, W / 2, 800, t - TM, gt)
        if t > TF:
            sticky(c, "DO NOT", "TOUCH!!", 250, 1100, t - TF, -0.12)
            sticky(c, "WHO CHANGED", "IT AGAIN?", 820, 1080, t - TF - 0.25, 0.1, col=hexc("FF9EC7"))
        src = "Illustration · background: Trimlack / Pixabay"
    pa_bug(c, gt)
    source_tag(c, src, t - 0.3, y=1268, size=20)


def s8(c, t, d):   # M "The holes for the masts are still in the wall today."
    gt = STARTS[8] + t
    TH = wt(8, "holes", 0.24) - 0.05; TT = wt(8, "today", 2.28) - 0.2
    ph(c, UPW, t, d, 1.25, 1.38, (0.5, 0.35), (0.5, 0.32), vign=0.25)
    if t > TH: wall_holes(c, t - TH, gt)
    if t > TH + 0.3: pill(c, "MAST BRACKETS + SOCKETS (TOP RING)", W / 2, 470, 40, t - TH - 0.3, fg=AMBER)
    if t > TT: stamp(c, "STILL THERE TODAY", W / 2, 1120, t - TT, col=AMBER, fg=INK, size=66, ang=-0.04)
    pa_bug(c, gt)
    source_tag(c, "Photo: Midicloriano / Pixabay · Wikipedia 'Velarium': sockets and brackets remain", t - 0.3, y=1268, size=19)


def s9(c, t, d):   # F "Two thousand years of holes... and my landlord kept my deposit for one."
    gt = STARTS[9] + t
    TL = wt(9, "landlord", 2.62) - 0.2; TD = wt(9, "deposit", 3.72) - 0.1
    bg(c, "upw", UPW, t, dim=0.45)
    u = min(1, t / 1.0)
    text(c, f"{int(lerp(0, 2000, eout(u))):,} YEARS", W / 2, 560, 120, col=AMBER, stroke=14)
    text(c, "OF HOLES IN THE WALL", W / 2, 650, 50, col=WHITE, stroke=10)
    if t > TL: notif(c, t - TL, W / 2, 960, "Landlord", ["Deposit kept: 1 nail hole.", "Rules are rules :)"], icon="!", icol=RED)
    if t > TD + 0.4: stamp(c, "-$1,500", W / 2 + 250, 1170, t - TD - 0.4, col=RED, size=70, ang=0.06)
    pa_bug(c, gt)
    source_tag(c, "Illustration · background: Midicloriano / Pixabay", t - 0.3, y=1268, size=20)


def s10(c, t, d):  # M "Ladies and gentlemen... the sailors are now raising the roof!"
    gt = STARTS[10] + t
    TS = wt(10, "sailors", 1.48) - 0.2; TR = wt(10, "raising", 2.66) - 0.1
    bg(c, "wide", WIDE, t, dim=0.5)
    k = min(1, max(0, (t - TS) / max(0.8, d - TS - 0.4)))
    colosseum_top(c, gt, 1.0, 1.0, k_awn=k, sailors=True)
    megaphone(c, 180, 470, 0.9, AMBER, t)
    text(c, "LADIES AND GENTLEMEN...", W / 2 + 70, 490, 46, col=WHITE, stroke=8)
    if t > TR: stamp(c, "RAISING THE ROOF!", W / 2, 1220, t - TR, col=AMBER, fg=INK, size=72, ang=-0.03)
    pa_bug(c, gt)
    source_tag(c, "Diagram simplified · background: MARTINOPHUC / Pixabay", t - 0.3, y=1268, size=20)


def s11(c, t, d):  # F "[sighs] Still not my seat."
    gt = STARTS[11] + t
    TS = wt(11, "still", 0.91) - 0.1
    bg(c, "inside", INSIDE, t, dim=0.45)
    section(c, gt, fan_x=W / 2 - 250, sweat=t + 2)
    you_arrow(c, W / 2 - 250, SFLOOR - 250 - 80, 1.0 + t)
    sun_icon(c, W / 2, 520, 55 + 6 * math.sin(t * 4), gt)
    if t > TS: stamp(c, "STILL NOT MY SEAT", W / 2 + 120, 1180, t - TS, col=SKYB, fg=INK, size=70, ang=-0.05)
    pa_bug(c, gt)
    source_tag(c, "Diagram simplified · background: Ichigo121212 / Pixabay", t - 0.3, y=1268, size=20)


def s12(c, t, d):  # F "Follow How On Earth so you don't miss number four... the statue that gets struck by lightning every year!"
    gt = STARTS[12] + t
    TN = wt(12, "number", 2.02) - 0.15; TL = wt(12, "lightning", 4.56) - 0.1
    if t < TN:
        ph(c, HERO, t, TN, 1.05, 1.1, (0.5, 0.5), (0.5, 0.5), vign=0.2)
        k = back(min(1, t / 0.35))
        c.save(); c.translate(W / 2, 680); c.scale(k, k)
        c.set_source_rgba(*INK, 0.95); rrect(c, -430, -120, 860, 240, 30); c.fill()
        c.set_source_rgb(*AMBER); rrect(c, -430, -120, 860, 20, 10); c.fill()
        text(c, "FOLLOW", 0, -6, 96, col=WHITE); text(c, "HOW ON EARTH", 0, 78, 52, col=AMBER); c.restore()
        src = "Photo: MARTINOPHUC / Pixabay"
    else:
        tt = t - TN
        if t > TL and t < TL + 0.9:
            ph(c, BOLT, t - TL, 0.9, 1.25, 1.3, (0.6, 0.5), (0.6, 0.5)); src = "Photo: Felix-Mittermeier / Pixabay (lightning)"
        else:
            ph(c, CHRIST, tt, d - TN, 1.45, 1.6, (0.45, 0.4), (0.45, 0.35)); src = "Photo: heibe / Pixabay — Christ the Redeemer, Rio"
        pill(c, "NEXT: 7 WONDERS · 4/7", W / 2, 430, 56, tt, fg=AMBER)
        if t > TL:
            lightning(c, t - TL)
            stamp(c, "STRUCK BY LIGHTNING EVERY YEAR?!", W / 2, 1170, t - TL, col=AMBER, fg=INK, size=54, ang=0.03)
    pa_bug(c, gt)
    source_tag(c, src, t - 0.3, y=1268, size=20)


def s_end(c, t, d):
    ph(c, WIDE, t, d, 1.0, 1.05, (0.5, 0.5), (0.5, 0.5), vign=0.2)
    c.set_source_rgba(*INK, 0.25); c.paint()
    end_card_logo(c, t, W / 2, 560, 210, LOGO)
    k = back(min(1, (t + 0.4) / 0.35))
    c.save(); c.translate(W / 2, 990); c.scale(k, k)
    c.set_source_rgba(*INK, 0.95); rrect(c, -460, -120, 920, 250, 36); c.fill()
    c.set_source_rgb(*AMBER); rrect(c, -460, 110, 920, 20, 10); c.fill()
    text(c, "FOLLOW HOW ON EARTH", 0, -15, 62, col=WHITE)
    text(c, "NEXT: 7 WONDERS 4/7 · STRUCK BY LIGHTNING", 0, 62, 36, col=AMBER)
    c.restore()
    source_tag(c, "Photo: MARTINOPHUC / Pixabay", t - 0.3, y=1268, size=20)


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s_end]
assert len(SCENES) == len(STARTS), (len(SCENES), len(STARTS))
SWIPE = (2, 4, 6, 8, 10, 12, 13)   # jumbotron sweep on these cuts; others hard-cut on the beat
WIPE = 0.32


def jumbo_swipe(c, t, dur, draw_prev, draw_new):
    """a giant LED jumbotron panel sweeps across the frame — look v19 transition"""
    k = ease(t / dur)
    (draw_prev if k < 0.5 else draw_new)()
    x = lerp(-W * 1.6, W * 1.6, k)
    c.save(); c.translate(W / 2 + x, H / 2); c.rotate(-0.22)
    c.set_source_rgba(0, 0, 0, 0.35); rrect(c, -500 + 30, -1400, 1000, 2800, 50); c.fill()
    c.set_source_rgb(*INK); rrect(c, -500, -1400, 1000, 2800, 50); c.fill()
    c.set_source_rgb(*AMBER); c.set_line_width(14); rrect(c, -480, -1380, 960, 2760, 40); c.stroke()
    for yy in range(-1300, 1300, 36):   # LED dots
        for xx in range(-440, 440, 36):
            on = ((xx // 36 + yy // 36) % 5) == 0
            c.set_source_rgba(*(LED if on else hexc("2A2E3A"))); c.arc(xx, yy, 11, 0, 2 * math.pi); c.fill()
    c.restore()


def frame(c, gt, surf):
    i = max((j for j in ORDER if STARTS[j] <= gt + 1e-9), key=lambda j: STARTS[j])
    t = gt - STARTS[i]; d = DURS[i]
    c.set_source_rgb(*INK); c.paint()
    k = ORDER.index(i)
    if i in SWIPE and k > 0 and t < WIPE:
        p = ORDER[k - 1]
        jumbo_swipe(c, t, WIPE, lambda: SCENES[p](c, DURS[p] + t, DURS[p]), lambda: SCENES[i](c, t, d))
    else:
        SCENES[i](c, t, d)
    scoreboard(c, gt)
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
    ev += [("pachime", 0.05), ("pop", s0_ + wt(0, "roof", 2.56)), ("ding", s0_ + wt(0, "sailors", 3.9))]
    ev += [("thunk", s[1] + 0.1), ("trombone", s[1] + wt(1, "sea", 2.22) + 0.25)]
    ev += [("pop", s[2] + wt(2, "navy", 1.26))] + [("tick", s[2] + wt(2, "masts", 3.24) - 0.25 + 0.06 * k) for k in range(8)]
    ev += [("winch", s[2] + wt(2, "ropes", 3.87)), ("thunk", s[2] + wt(2, "awning", 5.96))]
    ev += [("pop", s[3] + 0.2), ("scratch", s[3] + wt(3, "umbrella", 2.1) + 0.3)]
    ev += [("pachime", s[4] + 0.02), ("ding", s[4] + wt(4, "shade", 1.74))]
    ev += [("pop", s[5] + 0.3), ("thunk", s[5] + wt(5, "not", 1.37))]
    ev += [("pop", s[6] + wt(6, "hot", 1.02)), ("ding", s[6] + wt(6, "breeze", 3.36))]
    ev += [("pop", s[7] + 0.15), ("scratch", s[7] + wt(7, "meanwhile", 1.92) - 0.1), ("buzz", s[7] + wt(7, "fighting", 3.34))]
    ev += [("pop", s[8] + wt(8, "holes", 0.24) + 0.18 * k) for k in range(4)] + [("thunk", s[8] + wt(8, "today", 2.28))]
    ev += [("tick", s[9] + 0.08 * k) for k in range(10)] + [("ding", s[9] + wt(9, "landlord", 2.62)), ("trombone", s[9] + wt(9, "one", 4.4) + 0.2)]
    ev += [("pachime", s[10] + 0.02), ("winch", s[10] + wt(10, "sailors", 1.48)), ("applause", s[10] + wt(10, "roof", 3.44))]
    ev += [("thunk", s[11] + wt(11, "still", 0.91))]
    ev += [("pop", s[12] + 0.1), ("ding", s[12] + wt(12, "number", 2.02)), ("thunder", s[12] + wt(12, "lightning", 4.56) - 0.1)]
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
        json.dump({"total": TOTAL, "events": [e for e in events() if 0 <= e[1] < TOTAL], "voice_offset": PRE, "music_style": "default", "music_fade": 2.6}, open("events.json", "w"))
        a, b = (int(v) for v in sys.argv[2:4]) if len(sys.argv) > 3 else (0, int(math.ceil(TOTAL * FPS)))
        out = sys.argv[4] if len(sys.argv) > 4 else "video.mp4"
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for f in range(a, b):
            frame(c, f / FPS, surf); p.stdin.write(surf.get_data())
        p.stdin.close(); p.wait(); print("frames", a, b, "total", TOTAL)

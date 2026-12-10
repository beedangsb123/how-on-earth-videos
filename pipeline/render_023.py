"""Video 023 — 7 WONDERS #4/7: Christ the Redeemer, Rio (teased in 022: "the statue that gets struck by lightning every year").
Posts Sat 12 Dec 2026 10:00 Sydney (US evening). "Good evening! This year's forecast for Rio's giant statue... three to
five lightning strikes."
Facts: Smithsonian Smart News 2014 (Brazil's National Institute for Space Research: an average of three to five mostly
harmless strikes each year; several lightning rods in place; a strike broke off a piece of the right thumb; the church keeps
a stash of the original soapstone for repairs); Wikipedia "Christ the Redeemer (statue)" (30 m statue on the 700 m Corcovado;
reinforced concrete + soapstone; lightning rods in the head and arms; 17 Jan 2014 strike dislodged a finger on the right
hand); Atlas Obscura "Restoring Christ the Redeemer" (triangular soapstone tiles fixed/sewn on strips of fabric then applied;
rope-access techs rappel down the 100-ft statue; the tunnel into the arm is only accessible by crawling).
Respect: the jokes are about lightning, the repair job and the reporter's own life — never about religion or the figure.
Structure NEW: "WEATHER FORECAST" (forecaster DAN in the studio (M, Brian) + field reporter KAT live on the mountain (F, Sarah)):
"Good evening", "this year's forecast", "seven-day outlook", "how's it up there?", "live from the mountain".
NEW LOOK v20 "storm watch": weather-channel lower band along the top edge (scrolling STORM WATCH ticker + temperature /
strike-count row), STORM WATCH bug, radar sweep with lightning cells, drawn lightning rods + strikes on a cut-out of the
statue, 2014 date tag + fingertip ring, rope-access photo -> drawn cross-section of the arm with a crawling tech in the
tunnel, sewing-machine stitching of triangle tiles onto a cloth strip, spare-stone crates, 7-day forecast strip of bolts,
LIVE box with the reporter's hair standing up, teaser Taj Mahal with the minarets tilting outward.
No faces (PLAYBOOK 2026-12-06): colour-coded captions + name tags; the reporter is a tiny faceless flat character.
Sound: new audio2 "zap" (arc into a rod) + "sew" (sewing machine), thunder on strikes, music "weather".
usage (work dir with meta.json, media/):  python render_023.py stills <prefix> t1 t2 ... | beats | full [a b out]"""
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
INK = hexc("0E1424"); STORM = hexc("7C5CFF"); BOLTC = hexc("EAF2FF"); ELEC = hexc("5CE1FF"); YEL = hexc("FFD43B")
RED = hexc("E5484D"); GRN = hexc("2BD67B"); ORANGE = hexc("FF8A3D"); CREAM = hexc("F4EBDD"); SOAP = hexc("B8BFB0")
CLOTH = hexc("D9C7A3"); PINK = hexc("FF7AB6")
engine.CAP_ACCENT = YEL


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


STORMY = Photo(M("pixabay_photo_10118013"), maxz=1.3)   # dpaolaphoto / Pixabay (statue under a stormy sky, portrait)
PEAK = Photo(M("pixabay_photo_4809011"), maxz=1.3)      # guertzen / Pixabay (statue on the peak, bay behind)
MOUNT = Photo(M("pixabay_photo_4566312"), maxz=1.3)     # LhcCoutinho / Pixabay (Corcovado above the city)
BLUE = Photo(M("pixabay_photo_3993598"), maxz=1.3)      # ajs1980518 / Pixabay (statue, blue sky)
UP = Photo(M("pixabay_photo_1541151"), maxz=1.3)        # fabiowanderley / Pixabay (looking up, arms out)
CLOUDS = Photo(M("pixabay_photo_1303951"), maxz=1.3)    # heibe / Pixabay (statue above the clouds)
BOLT = Photo(M("pixabay_photo_2568381"), maxz=1.3)      # Felix-Mittermeier / Pixabay (lightning)
BAY = Photo(M("pixabay_photo_1625550"), maxz=1.3)       # RonBerg / Pixabay (lightning over water at night)
ROPES = Photo(M("pixabay_photo_6532214"), maxz=1.3)     # 3345557 / Pixabay (rope-access workers on a wall)
BELT = Photo(M("pixabay_photo_64390"), maxz=1.3)        # Hans / Pixabay (empty baggage carousel)
REMOTE = Photo(M("pixabay_photo_932273"), maxz=1.3)     # tookapic / Pixabay (TV remotes)
TAJ2 = Photo(M("pixabay_photo_5519945"), maxz=1.3)       # RuthiesArtCreations / Pixabay (teaser background: Taj Mahal)
# teaser card: wiganparky0 / Pixabay photo 866692 shown whole (flat.proof) so both minarets are visible
CITYSTORM = Photo(M("pixabay_photo_1368797"), maxz=1.3)  # Boboshow / Pixabay (lightning over a city skyline)

# rods diagram: the whole statue as a framed real photo (ajs1980518 / Pixabay 3993598, flat.proof, 1000 px wide, centred at
# (540, 880)); rod tips placed on the photo. (2026-12-10: an isolated-PNG cut-out from Pixabay came as a JPEG full of
# smears in the "transparent" area -> not usable; a framed real photo is cleaner.)
PW, PCX, PCY = 1000, W / 2, 880; PH_ = PW * 854 / 1280; PL, PT = PCX - PW / 2, PCY - PH_ / 2
HEAD = (PL + 0.5 * PW, PT + 0.19 * PH_)
LHAND = (PL + 0.256 * PW, PT + 0.315 * PH_)
RHAND = (PL + 0.744 * PW, PT + 0.315 * PH_)

flat.use_speaker_colours(engine, {"M": ("DAN", "forecaster", YEL), "F": ("KAT", "live on the mountain", PINK)})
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


# ---------------- shared graphics ----------------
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


def pill(c, s, x, y, size, t, bgc=INK, fg=YEL, alpha=0.92):
    if t <= 0: return
    a = ease(t / 0.25); w = text_w(c, s, size) + 50
    if w > 1000: size *= 1000 / w; w = 1000
    c.set_source_rgba(*bgc, alpha * a); rrect(c, x - w / 2, y - size * 0.85, w, size * 1.4, size * 0.7); c.fill()
    text(c, s, x, y + size * 0.3, size, col=fg, alpha=a)


def notif(c, t, x, y, title, body, icon="!", icol=STORM):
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


def bolt_path(c, x0, y0, x1, y1, seed=0, jag=60, n=9):
    rng = np.random.default_rng(seed); pts = [(x0, y0)]
    for j in range(1, n):
        u = j / n; pts.append((lerp(x0, x1, u) + rng.uniform(-jag, jag), lerp(y0, y1, u) + rng.uniform(-jag * 0.3, jag * 0.3)))
    pts.append((x1, y1)); return pts


def bolt(c, x0, y0, x1, y1, t, seed=0, dur=0.45, width=12, flash=True, jag=60):
    """drawn lightning strike: white core + electric glow, flickers, fades over dur"""
    if not (0 <= t < dur): return
    a = (1 - t / dur) * (0.6 + 0.4 * (int(t * 40) % 2))
    if flash and t < 0.12: c.set_source_rgba(1, 1, 1, 0.45 * (1 - t / 0.12)); c.paint()
    pts = bolt_path(c, x0, y0, x1, y1, seed, jag)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for wdt, col, al in ((width * 3.2, ELEC, 0.25), (width * 1.8, ELEC, 0.5), (width, BOLTC, 1.0)):
        c.set_source_rgba(*col, al * a); c.set_line_width(wdt)
        c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.stroke()


def bolt_icon(c, x, y, s, col=YEL, alpha=1.0):
    c.save(); c.translate(x, y); c.scale(s, s); c.set_source_rgba(*col, alpha)
    c.move_to(10, -50); c.line_to(-22, 6); c.line_to(0, 6); c.line_to(-10, 50); c.line_to(24, -8); c.line_to(2, -8); c.line_to(14, -50)
    c.close_path(); c.fill(); c.restore()


def cloud_icon(c, x, y, s, col=hexc("C9D2E3")):
    c.save(); c.translate(x, y); c.scale(s, s); c.set_source_rgb(*col)
    for dx, dy, r in ((-28, 6, 24), (0, -10, 32), (30, 6, 24)): c.arc(dx, dy, r, 0, 2 * math.pi); c.fill()
    rrect(c, -52, 0, 104, 30, 15); c.fill(); c.restore()


# ---------------- storm-watch graphics (look v20) ----------------
TICK = "  STORM WATCH  ·  CORCOVADO, RIO DE JANEIRO  ·  7 WONDERS 4/7  ·  FORECAST: 3 TO 5 LIGHTNING STRIKES A YEAR  ·  LIGHTNING RODS: ON DUTY  ·  SPARE STONE: IN STOCK  ·"


def weather_band(c, gt):
    """weather-channel band along the top edge: scrolling ticker + a row of city temps and a strike counter"""
    c.save()
    g = cairo.LinearGradient(0, 0, 0, 132); g.add_color_stop_rgb(0, *hexc("1A2550")); g.add_color_stop_rgb(1, *INK)
    c.set_source(g); c.rectangle(0, 0, W, 132); c.fill()
    c.set_source_rgb(*YEL); c.rectangle(0, 0, 200, 50); c.fill(); text(c, "ALERT", 100, 37, 28, col=INK)
    tw = text_w(c, TICK, 28); x0 = 200 - ((gt * 120) % tw)
    c.save(); c.rectangle(200, 0, W - 200, 50); c.clip()
    for k in range(3): text(c, TICK, x0 + k * tw, 36, 28, col=WHITE, align="left")
    c.restore()
    c.set_source_rgb(*STORM); c.rectangle(0, 50, W, 4); c.fill()
    items = [("RIO", "27°C"), ("CORCOVADO", "21°C"), ("STRIKES/YR", "3-5")]
    for j, (a, b) in enumerate(items):
        x = 40 + j * 340
        bolt_icon(c, x + 14, 94, 0.42, YEL if j == 2 else hexc("8FA0C8"))
        text(c, a, x + 44, 104, 24, col=hexc("9AA6C8"), align="left"); text(c, b, x + 44 + text_w(c, a, 24) + 14, 106, 30, col=WHITE, align="left")
    c.restore()


def storm_bug(c, gt):
    c.save(); c.translate(56, 280)
    c.set_source_rgba(*INK, 0.88); rrect(c, 0, 0, 720, 64, 14); c.fill()
    c.set_source_rgb(*STORM); rrect(c, 10, 10, 260, 44, 10); c.fill()
    bolt_icon(c, 36, 32, 0.34, YEL if int(gt * 2) % 2 else WHITE)
    text(c, "STORM WATCH", 160, 42, 24, col=WHITE)
    text(c, "7 WONDERS · 4/7 · RIO", 495, 43, 26, col=WHITE)
    c.restore()


def radar(c, gt, cx=W / 2, cy=880, r=470, a=0.55):
    """radar sweep with drifting lightning cells (purely decorative weather look)"""
    c.save()
    c.set_source_rgba(*INK, 0.55 * a / 0.55); c.arc(cx, cy, r, 0, 2 * math.pi); c.fill()
    c.set_source_rgba(*GRN, 0.35); c.set_line_width(2)
    for rr in (r * 0.33, r * 0.66, r): c.arc(cx, cy, rr, 0, 2 * math.pi); c.stroke()
    c.move_to(cx - r, cy); c.line_to(cx + r, cy); c.stroke(); c.move_to(cx, cy - r); c.line_to(cx, cy + r); c.stroke()
    rng = np.random.default_rng(4)
    for j in range(9):
        ang = rng.uniform(0, 2 * math.pi) + gt * 0.05; rr = rng.uniform(0.2, 0.9) * r; s = rng.uniform(40, 90)
        x, y = cx + rr * math.cos(ang), cy + rr * math.sin(ang)
        for k, col in enumerate((GRN, YEL, RED)):
            c.set_source_rgba(*col, 0.35 + 0.1 * k); c.arc(x, y, s * (1 - 0.3 * k), 0, 2 * math.pi); c.fill()
    sw = gt * 2.0
    for k in range(20):
        c.set_source_rgba(*GRN, 0.25 * (1 - k / 20)); c.move_to(cx, cy)
        c.arc(cx, cy, r, sw - (k + 1) * 0.04, sw - k * 0.04); c.close_path(); c.fill()
    c.restore()


def rod(c, x, y, t, h=70, up=(0, -1)):
    """drawn lightning rod: thin mast with a ball tip, pops in"""
    if t <= 0: return
    k = back(min(1, t / 0.3)); c.save(); c.translate(x, y)
    c.set_source_rgb(*hexc("2C3446")); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(0, 0); c.line_to(up[0] * h * k, up[1] * h * k); c.stroke()
    c.set_source_rgb(*YEL); c.set_line_width(6); c.move_to(0, 0); c.line_to(up[0] * h * k, up[1] * h * k); c.stroke()
    c.arc(up[0] * h * k, up[1] * h * k, 12 * k, 0, 2 * math.pi); c.fill(); c.restore()


def ground_path(c, t, pts):
    """glowing 'current to ground' line down through the statue"""
    if t <= 0: return
    k = min(1, t / 0.6)
    neon_path(c, pts, k, col=ELEC, width=8, t=t)


def arm_section(c, t, gt, crawl=0.0):
    """cross-section of one arm: concrete shell, tiled skin, a low tunnel inside with a crawling tech (tiny, faceless)"""
    c.save()
    c.set_source_rgba(*INK, 0.75); rrect(c, 40, 520, W - 80, 620, 40); c.fill()
    # the arm: long tapered slab with a tile skin and a tunnel
    x0, x1, yc = 110, 980, 820
    def arm(th):
        c.move_to(x0, yc - th); c.line_to(x1, yc - th * 0.55); c.line_to(x1, yc + th * 0.55); c.line_to(x0, yc + th); c.close_path()
    arm(170); c.set_source_rgb(*SOAP); c.fill()
    rng = np.random.default_rng(3); c.set_source_rgba(0, 0, 0, 0.15); c.set_line_width(2)   # triangle tile pattern on the skin
    for x in range(x0, x1, 34):
        for side in (-1, 1):
            th = lerp(170, 93, (x - x0) / (x1 - x0)); y = yc + side * th
            c.move_to(x, y); c.line_to(x + 17, y - side * 20); c.line_to(x + 34, y); c.stroke()
    arm(140); c.set_source_rgb(*hexc("8D8A80")); c.fill()          # concrete shell
    arm(70); c.set_source_rgb(*hexc("2A2622")); c.fill()          # the tunnel
    text(c, "CONCRETE", 300, yc - 95, 30, col=WHITE); text(c, "SOAPSTONE SKIN (OUTSIDE)", 560, yc - 190, 30, col=WHITE)
    # crawling tech: tiny faceless figure on all fours with a headlamp
    if crawl > 0:
        u = min(1, crawl / 3.0); x = lerp(150, 760, eout(u)); bob = 4 * math.sin(gt * 10)
        c.set_source_rgb(*ORANGE); rrect(c, x - 36, yc - 18 + bob, 72, 26, 10); c.fill()
        c.set_source_rgb(*flat.SKIN[1]); c.arc(x + 48, yc - 10 + bob, 16, 0, 2 * math.pi); c.fill()
        c.set_source_rgb(*YEL); c.arc(x + 48, yc - 26 + bob, 16, math.pi, 2 * math.pi); c.fill()
        c.set_source_rgba(*YEL, 0.35); c.move_to(x + 60, yc - 20 + bob); c.line_to(x + 260, yc - 50); c.line_to(x + 260, yc + 30); c.close_path(); c.fill()
        c.set_source_rgb(*INK); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND)
        for dx, ph_ in ((-28, 0), (-10, 1.5), (20, 3), (34, 4.5)):
            sw = 8 * math.sin(gt * 10 + ph_); c.move_to(x + dx, yc + 6 + bob); c.line_to(x + dx + sw, yc + 32); c.stroke()
    c.restore()


def tiles_cloth(c, t, gt, k_sew=1.0):
    """triangle soapstone tiles stitched onto a cloth strip; the needle runs along the strip"""
    c.save(); y0 = 600
    c.set_source_rgba(*INK, 0.72); rrect(c, 40, 470, W - 80, 560, 40); c.fill()
    c.set_source_rgb(*CLOTH); rrect(c, 80, y0, W - 160, 300, 16); c.fill()
    c.set_source_rgba(0, 0, 0, 0.12)
    for x in range(80, W - 80, 14): c.rectangle(x, y0, 2, 300)
    c.fill()
    n = 12; tw = (W - 200) / (n + 0.5)
    for j in range(n * 2):
        u = j / (n * 2)
        if u > k_sew: break
        x = 100 + (j // 2) * tw + (tw / 2 if j % 2 else 0); up = j % 2 == 0
        shade = 0.85 + 0.15 * ((j * 37) % 7) / 7
        c.set_source_rgb(*(v * shade for v in SOAP))
        if up: c.move_to(x, y0 + 270); c.line_to(x + tw / 2, y0 + 40); c.line_to(x + tw, y0 + 270)
        else: c.move_to(x, y0 + 40); c.line_to(x + tw / 2, y0 + 270); c.line_to(x + tw, y0 + 40)
        c.close_path(); c.fill()
    # stitches + needle
    c.set_source_rgb(*RED); c.set_line_width(4); c.set_dash([16, 10])
    xs = 100 + k_sew * (W - 200)
    c.move_to(100, y0 + 285); c.line_to(xs, y0 + 285); c.stroke(); c.set_dash([])
    if k_sew < 1:
        ny = y0 + 240 + 40 * abs(math.sin(gt * 22))
        c.set_source_rgb(*hexc("D0D6E0")); c.set_line_width(6); c.move_to(xs, y0 - 60); c.line_to(xs, ny); c.stroke()
    c.restore()


def crates(c, t, gt):
    """church stash of spare soapstone: three crates of tiles with a SPARES label"""
    for j in range(3):
        tt = t - j * 0.15
        if tt <= 0: continue
        k = back(min(1, tt / 0.3)); x = 230 + j * 310; y = 1080
        c.save(); c.translate(x, y); c.scale(k, k)
        c.set_source_rgba(0, 0, 0, 0.35); rrect(c, -130 + 8, -100 + 10, 260, 200, 14); c.fill()
        c.set_source_rgb(*hexc("A87745")); rrect(c, -130, -100, 260, 200, 14); c.fill()
        c.set_source_rgb(*hexc("7C5430")); c.set_line_width(8)
        for yy in (-40, 20): c.move_to(-130, yy); c.line_to(130, yy); c.stroke()
        for q in range(5):
            c.set_source_rgb(*SOAP); xx = -100 + q * 45
            c.move_to(xx, -100); c.line_to(xx + 20, -140); c.line_to(xx + 40, -100); c.close_path(); c.fill()
        text(c, "SPARES", 0, 72, 34, col=CREAM); c.restore()


def forecast7(c, t, gt):
    days = ["SAT", "SUN", "MON", "TUE", "WED", "THU", "FRI"]
    c.save(); c.set_source_rgba(*INK, 0.85); rrect(c, 40, 560, W - 80, 420, 36); c.fill()
    c.set_source_rgb(*STORM); rrect(c, 40, 560, W - 80, 80, 36); c.fill(); c.rectangle(40, 600, W - 80, 40); c.fill()
    text(c, "7-DAY OUTLOOK · CORCOVADO", W / 2, 616, 40, col=WHITE)
    for j, d in enumerate(days):
        tt = t - 0.08 * j
        if tt <= 0: continue
        k = back(min(1, tt / 0.25)); x = 110 + j * 143
        c.save(); c.translate(x, 800); c.scale(k, k)
        text(c, d, 0, -90, 30, col=hexc("AEB8D6"))
        cloud_icon(c, 0, -10, 0.75); bolt_icon(c, 4, 50, 0.6, YEL if (int(gt * 3) + j) % 3 else WHITE)
        text(c, "90%", 0, 140, 30, col=WHITE); c.restore()
    c.restore()


def live_box(c, t, gt, hair=0.0):
    """LIVE window: the reporter (tiny faceless flat character) on the mountain, hair standing up with sparks"""
    k = back(min(1, t / 0.3)); c.save(); c.translate(W / 2, 830); c.scale(k, k)
    c.set_source_rgba(0, 0, 0, 0.4); rrect(c, -440 + 10, -330 + 14, 880, 640, 30); c.fill()
    c.set_source_rgb(*WHITE); rrect(c, -440, -330, 880, 640, 30); c.fill()
    c.save(); rrect(c, -428, -318, 856, 616, 24); c.clip()
    to_ctx_sub(c, gt)
    flat.person(c, 0, 250, s=2.2, body=PINK, t=gt)
    if hair > 0:   # hair standing straight up: spiky strands + sparks
        hy = 250 - 136 * 2.2; c.set_source_rgb(*hexc("5A3A22")); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND)
        for j in range(13):
            a = -math.pi / 2 + (j - 6) * 0.17; L0 = 52; L1 = 52 + min(1, hair / 0.4) * (60 + 10 * math.sin(gt * 30 + j))
            c.move_to(L0 * math.cos(a), hy + L0 * math.sin(a)); c.line_to(L1 * math.cos(a), hy + L1 * math.sin(a)); c.stroke()
        for j in range(5):
            u = (gt * 3 + j / 5) % 1; a = -math.pi / 2 + (j - 2) * 0.5
            c.set_source_rgba(*ELEC, 1 - u); c.arc((120 + 60 * u) * math.cos(a), hy + (120 + 60 * u) * math.sin(a), 7, 0, 2 * math.pi); c.fill()
    c.restore()
    c.set_source_rgb(*RED); rrect(c, -420, -310, 150, 54, 12); c.fill(); text(c, "LIVE", -345, -270, 34, col=WHITE)
    c.set_source_rgba(*INK, 0.9); rrect(c, -428, 220, 856, 78, 0); c.fill()
    text(c, "KAT · LIVE FROM CORCOVADO, 700 M UP", 0, 272, 30, col=YEL)
    c.restore()


_LIVEBG = {}


def to_ctx_sub(c, gt):
    """photo inside the LIVE box (clouds around the summit), cached at box size"""
    if "a" not in _LIVEBG:
        a = _finish(CLOUDS.kb(0, 1.6, 1.6, (0.5, 0.42), (0.5, 0.42)), 0)
        im = Image.fromarray(a).resize((880, 1564)).crop((0, 400, 880, 1040))
        arr = np.asarray(im, np.uint8); argb = np.zeros((arr.shape[0], arr.shape[1], 4), np.uint8)
        argb[..., 0] = arr[..., 2]; argb[..., 1] = arr[..., 1]; argb[..., 2] = arr[..., 0]; argb[..., 3] = 255
        _LIVEBG["buf"] = bytearray(argb.tobytes())
        _LIVEBG["a"] = cairo.ImageSurface.create_for_data(_LIVEBG["buf"], cairo.FORMAT_ARGB32, arr.shape[1], arr.shape[0], arr.shape[1] * 4)
    c.set_source_surface(_LIVEBG["a"], -440 - 10 * math.sin(gt * 0.3), -330); c.paint()


def ruler(c, x, y0, y1, t, label):
    if t <= 0: return
    k = eout(min(1, t / 0.5)); y = lerp(y1, y0, k)
    c.set_source_rgb(*YEL); c.set_line_width(8); c.move_to(x, y1); c.line_to(x, y); c.stroke()
    for yy in np.linspace(y1, y, 9): c.move_to(x - 18, yy); c.line_to(x + 18, yy); c.stroke()
    pill(c, label, x, y - 50, 44, t - 0.3, fg=YEL)


# ---------------- scenes ----------------
def s0(c, t, d):   # M hook "Good evening! This year's forecast for Rio's giant statue... three to five lightning strikes."
    gt = t
    ph(c, STORMY, t, d, 1.0, 1.12, (0.5, 0.3), (0.5, 0.27), vign=0.2)
    TL = wt(0, "lightning", 4.1) + PRE; TT = wt(0, "three", 3.3) + PRE
    for j, off in enumerate((0.0, 0.7, 1.5)):   # flicker of strikes on "lightning strikes"
        bolt(c, 760 - 90 * j, 130, 520 + 30 * j, 560, t - TL - off + 0.15, seed=11 + j, dur=0.5)
    s_ = back(min(1, (t + 0.4) / 0.3))   # hook text on frame 1 (thumbnail)
    c.save(); c.translate(W / 2, 470); c.scale(s_, s_); c.rotate(-0.03)
    text(c, "THIS STATUE GETS HIT", 0, -40, 76, col=WHITE, stroke=16)
    text(c, "BY LIGHTNING?!", 0, 66, 96, col=YEL, stroke=16); c.restore()
    if t > TT:
        k = back(min(1, (t - TT) / 0.3)); c.save(); c.translate(W / 2, 1170); c.scale(k, k)
        c.set_source_rgba(*INK, 0.9); rrect(c, -330, -70, 660, 140, 30); c.fill()
        bolt_icon(c, -250, 0, 0.9, YEL); text(c, "3-5 A YEAR", 40, 28, 76, col=WHITE); c.restore()
    storm_bug(c, gt)
    source_tag(c, "Photo: dpaolaphoto / Pixabay · Smithsonian (Brazil's space institute)", t - 0.6, y=1268, size=20)


def s1(c, t, d):   # F "Every year? And nobody thought to... build it lower?"
    gt = STARTS[1] + t
    ph(c, PEAK, t, d, 1.25, 1.05, (0.42, 0.38), (0.45, 0.45))
    TB = wt(1, "build", 2.2) - 0.1
    stamp(c, "EVERY YEAR?", W / 2, 520, t - 0.1, col=PINK, fg=INK, size=86, ang=-0.05)
    if t > TB:
        stamp(c, "BUILD IT... LOWER?", W / 2, 1120, t - TB, col=INK, fg=PINK, size=70, ang=0.04)
    storm_bug(c, gt)
    source_tag(c, "Photo: guertzen / Pixabay", t - 0.3, y=1268, size=20)


def s2(c, t, d):   # M "It's on a mountain. Lightning rods in the head and arms make most strikes harmless."
    gt = STARTS[2] + t
    TL = wt(2, "lightning", 1.25) - 0.15; TH = wt(2, "head", 2.2); TA = wt(2, "arms", 2.7); TM = wt(2, "harmless", 3.9) - 0.2
    if t < TL:
        ph(c, MOUNT, t, TL, 1.0, 1.25, (0.33, 0.35), (0.34, 0.3))
        ruler(c, 860, 420, 1080, t - 0.1, "700 M UP")
        src = "Photo: LhcCoutinho / Pixabay · Corcovado, Rio"
    else:
        tt = t - TL
        bg(c, "storm", BOLT, t, dim=0.5)
        radar(c, gt, cy=880, r=500)
        flat.proof(c, M("pixabay_photo_3993598"), tt + 3.0, PCX, PCY, PW, ang=0.0)
        rod(c, *HEAD, t - TH + 0.2, h=90)
        rod(c, *LHAND, t - TA + 0.2, h=70, up=(-0.5, -0.86))
        rod(c, *RHAND, t - TA + 0.1, h=70, up=(0.5, -0.86))
        pill(c, "LIGHTNING RODS", W / 2, 440, 50, tt, fg=YEL)
        for j, (tgt, up) in enumerate(((HEAD, 90), (RHAND, 70), (LHAND, 70))):
            hit = t - (TH + 0.3 + 0.45 * j)
            bx, by = tgt[0], tgt[1] - up * 0.86
            bolt(c, bx + 160 - 120 * j, 140, bx, by, hit, seed=30 + j, dur=0.4, width=9, flash=j == 0)
        if t > TM:
            ground_path(c, t - TM, [HEAD, (W / 2, 900), (W / 2, 1230)])
            stamp(c, "MOSTLY HARMLESS", W / 2, 1180, t - TM, col=GRN, fg=INK, size=70, ang=-0.03)
        src = "Rods drawn · photo: ajs1980518 / Pixabay · Wikipedia: rods in head + arms"
    storm_bug(c, gt)
    source_tag(c, src, t - 0.3, y=1268, size=19)


def s3(c, t, d):   # F "[sarcastic] Most. That's what my airline says about my luggage."
    gt = STARTS[3] + t
    TA = wt(3, "airline", 1.1) - 0.1
    ph(c, BELT, t, d, 1.2, 1.35, (0.5, 0.5), (0.45, 0.55), vign=0.3)
    stamp(c, "MOST.", W / 2, 520, t - 0.1, col=PINK, fg=INK, size=110, ang=-0.05)
    if t > TA: notif(c, t - TA, W / 2, 900, "Your airline", ["Most of your bags have arrived!", "Bags found: 1 of 2"], icon="?", icol=hexc("3B82F6"))
    storm_bug(c, gt)
    source_tag(c, "Photo: Hans / Pixabay", t - 0.3, y=1268, size=20)


def s4(c, t, d):   # M "In twenty fourteen, one strike knocked off a fingertip."
    gt = STARTS[4] + t
    TS = wt(4, "strike", 1.2) - 0.1; TF = wt(4, "fingertip", 2.3) - 0.1
    ph(c, BLUE, t, d, 1.15, 1.5, (0.5, 0.45), (0.27, 0.45), vign=0.25)
    c.set_source_rgba(*INK, 0.25); c.paint()
    flat.year_tag(c, "17 JAN 2014", t - 0.05, x=70, y=470)
    hx, hy = 505, 565   # viewer's left = the statue's RIGHT hand (frame ends zoomed toward it)
    if t > TS:
        bolt(c, hx + 140, 140, hx, hy, t - TS, seed=7, dur=0.55, width=12)
    if t > TF:
        ring_marker(c, hx, hy, t - TF, col=YEL, r=34)
        stamp(c, "FINGERTIP: GONE", W / 2 + 80, 1140, t - TF, col=RED, size=70, ang=-0.04)
    storm_bug(c, gt)
    source_tag(c, "Photo: ajs1980518 / Pixabay · Wikipedia; Smithsonian (right hand)", t - 0.3, y=1268, size=20)


def s5(c, t, d):   # F "Ouch! So who fixes a hundred-foot statue?"
    gt = STARTS[5] + t
    TH = wt(5, "hundred", 1.3) - 0.1
    ph(c, UP, t, d, 1.3, 1.1, (0.5, 0.75), (0.5, 0.6))
    stamp(c, "OUCH!", W / 2, 520, t - 0.05, col=PINK, fg=INK, size=110, ang=0.05)
    if t > TH: ruler(c, 900, 640, 1200, t - TH, "100 FT")
    if t > TH + 0.5: stamp(c, "WHO FIXES THIS?", W / 2 - 60, 1130, t - TH - 0.5, col=INK, fg=PINK, size=64, ang=-0.03)
    storm_bug(c, gt)
    source_tag(c, "Photo: fabiowanderley / Pixabay", t - 0.3, y=1268, size=20)


def s6(c, t, d):   # M "Climbers. They rope down the outside... and crawl through a tunnel in the arms."
    gt = STARTS[6] + t
    TC = wt(6, "crawl", 2.6) - 0.3
    if t < TC:
        ph(c, ROPES, t, TC, 1.25, 1.4, (0.45, 0.4), (0.42, 0.5), vign=0.3)
        stamp(c, "ROPE ACCESS CREW", W / 2, 520, t - 0.1, col=YEL, fg=INK, size=70, ang=-0.04)
        src = "Photo: 3345557 / Pixabay (rope-access work, not on the statue)"
    else:
        tt = t - TC
        bg(c, "up", UP, t, dim=0.45)
        pill(c, "INSIDE THE ARM", W / 2, 440, 50, tt, fg=YEL)
        arm_section(c, tt, gt, crawl=tt)
        if tt > 0.6: pill(c, "CRAWL-ONLY TUNNEL", W / 2, 1080, 42, tt - 0.6, fg=ORANGE)
        src = "Diagram simplified · Atlas Obscura: 'only accessible by crawling'"
    storm_bug(c, gt)
    source_tag(c, src, t - 0.3, y=1268, size=19)


def s7(c, t, d):   # F "I won't even crawl under my desk for a phone charger."
    gt = STARTS[7] + t
    TC = wt(7, "charger", 2.2) - 0.2
    bg(c, "peak", PEAK, t, dim=0.55)
    c.save()   # drawn desk with a charger cable dangling under it
    c.set_source_rgb(*hexc("A0714A")); rrect(c, 120, 640, 840, 60, 10); c.fill()
    c.set_source_rgb(*hexc("7E5634")); c.rectangle(160, 700, 40, 420); c.fill(); c.rectangle(880, 700, 40, 420); c.fill()
    c.set_source_rgb(*hexc("2B2F3A")); rrect(c, 380, 520, 320, 120, 12); c.fill()   # laptop
    c.set_source_rgb(*WHITE); c.set_line_width(7); c.move_to(640, 700)
    sw = 20 * math.sin(gt * 2); c.curve_to(660 + sw, 850, 520 - sw, 900, 560, 1080); c.stroke()
    c.set_source_rgb(*WHITE); rrect(c, 540, 1080, 40, 60, 8); c.fill()
    c.restore()
    if t > 0.3: pill(c, "THE CHARGER: DOWN THERE", W / 2, 440, 44, t - 0.3, fg=PINK)
    if t > TC: stamp(c, "NOPE.", W / 2 + 180, 900, t - TC, col=PINK, fg=INK, size=110, ang=-0.08)
    storm_bug(c, gt)
    source_tag(c, "Illustration · background: guertzen / Pixabay", t - 0.3, y=1268, size=20)


def s8(c, t, d):   # M "Its skin? Tiny soapstone triangles, sewn onto cloth. And the church keeps a stash of spares."
    gt = STARTS[8] + t
    TT = wt(8, "triangles", 1.6) - 0.2; TS = wt(8, "sewn", 2.6) - 0.1; TC = wt(8, "church", 4.4) - 0.2
    if t < TC:
        if t < TT:
            ph(c, BLUE, t, TT, 1.5, 1.7, (0.5, 0.42), (0.5, 0.38), vign=0.25)
            stamp(c, "ITS SKIN?", W / 2, 520, t - 0.1, col=YEL, fg=INK, size=90, ang=-0.04)
            src = "Photo: ajs1980518 / Pixabay"
        else:
            bg(c, "blue", BLUE, t, dim=0.45)
            k = min(1, max(0, (t - TS) / max(0.8, TC - TS - 0.3))) if t > TS else 0.0
            tiles_cloth(c, t - TT, gt, k_sew=max(0.12, k))
            pill(c, "SOAPSTONE TRIANGLES", W / 2, 440, 50, t - TT, fg=YEL)
            if t > TS: pill(c, "SEWN ONTO CLOTH STRIPS", W / 2, 1110, 42, t - TS, fg=WHITE, bgc=hexc("8A2C2C"))
            src = "Diagram simplified · Atlas Obscura (restorers)"
    else:
        tt = t - TC
        bg(c, "clouds", CLOUDS, t, dim=0.5)
        pill(c, "THE CHURCH'S STASH", W / 2, 440, 50, tt, fg=YEL)
        crates(c, tt, gt)
        text(c, "ORIGINAL SOAPSTONE", W / 2, 760, 58, col=WHITE, stroke=10)
        text(c, "KEPT FOR REPAIRS", W / 2, 840, 48, col=YEL, stroke=10)
        src = "Illustration · Smithsonian: a stash of the original soapstone"
    storm_bug(c, gt)
    source_tag(c, src, t - 0.3, y=1268, size=20)


def s9(c, t, d):   # F "Spares? I can't even keep spare batteries for the remote."
    gt = STARTS[9] + t
    TB = wt(9, "batteries", 1.7) - 0.2
    bg(c, "peak", PEAK, t, dim=0.55)
    flat.proof(c, M("pixabay_photo_932273"), t, W / 2, 800, 960, ang=-0.03)
    stamp(c, "SPARES?", W / 2, 520, t - 0.05, col=PINK, fg=INK, size=100, ang=-0.05)
    if t > TB: notif(c, t - TB, W / 2, 920, "TV Remote", ["Battery low. Again.", "Spare batteries found: 0"], icon="!", icol=RED)
    storm_bug(c, gt)
    source_tag(c, "Photos: tookapic, guertzen / Pixabay", t - 0.3, y=1268, size=20)


def s10(c, t, d):  # M "Seven-day outlook: more storms. Kat, how's it up there?"
    gt = STARTS[10] + t
    TK = wt(10, "kat", 2.2) - 0.1
    if t < TK:
        bg(c, "city", CITYSTORM, t, dim=0.5)
        forecast7(c, t, gt)
        if t > 1.0: stamp(c, "MORE STORMS", W / 2, 1120, t - 1.0, col=STORM, size=72, ang=-0.03)
        src = "Illustration · background: Boboshow / Pixabay"
    else:
        bg(c, "clouds", CLOUDS, t, dim=0.5)
        live_box(c, t - TK, gt, hair=0.0)
        pill(c, "LET'S GO LIVE", W / 2, 440, 50, t - TK, fg=YEL)
        src = "Illustration · background: heibe / Pixabay"
    storm_bug(c, gt)
    source_tag(c, src, t - 0.3, y=1268, size=20)


def s11(c, t, d):  # F "[laughs] Live from the mountain... my hair is standing straight up!"
    gt = STARTS[11] + t
    TH = wt(11, "hair", 2.76) - 0.1
    bg(c, "clouds", CLOUDS, t, dim=0.5)
    live_box(c, 1.0 + t, gt, hair=(t - TH) if t > TH else 0.0)
    if t > TH: stamp(c, "HAIR: STANDING UP", W / 2, 1185, t - TH, col=PINK, fg=INK, size=58, ang=-0.04)
    bolt(c, 900, 130, 980, 420, (t % 1.6) - 1.1, seed=int(t / 1.6) + 50, dur=0.35, width=8, flash=False)
    storm_bug(c, gt)
    source_tag(c, "Illustration · background: heibe / Pixabay", t - 0.3, y=1268, size=20)


def minaret_arrows(c, t):
    """teaser: arrows showing the Taj Mahal's minarets leaning OUTWARD (positions on the wiganparky0 photo crop)"""
    if t <= 0: return
    for x, sgn in ((168, -1), (912, 1)):
        k = eout(min(1, t / 0.5)); c.set_source_rgb(*YEL); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(x, 880); c.line_to(x + sgn * 60 * k, 880 - 330 * k); c.stroke()
        hx, hy = x + sgn * 60 * k, 880 - 330 * k
        c.move_to(hx + sgn * 34, hy + 10); c.line_to(hx, hy); c.line_to(hx - sgn * 10, hy + 34); c.stroke()


def s12(c, t, d):  # F "Follow How On Earth so you don't miss number five... the towers built to fall the other way!"
    gt = STARTS[12] + t
    TN = wt(12, "number", 1.9) - 0.15; TF = wt(12, "fall", 3.9) - 0.15
    if t < TN:
        ph(c, CLOUDS, t, TN, 1.05, 1.12, (0.5, 0.45), (0.5, 0.42), vign=0.2)
        k = back(min(1, t / 0.35))
        c.save(); c.translate(W / 2, 680); c.scale(k, k)
        c.set_source_rgba(*INK, 0.95); rrect(c, -430, -120, 860, 240, 30); c.fill()
        c.set_source_rgb(*YEL); rrect(c, -430, -120, 860, 20, 10); c.fill()
        text(c, "FOLLOW", 0, -6, 96, col=WHITE); text(c, "HOW ON EARTH", 0, 78, 52, col=YEL); c.restore()
        src = "Photo: heibe / Pixabay"
    else:
        tt = t - TN
        bg(c, "taj2", TAJ2, t, dim=0.5)
        flat.proof(c, M("pixabay_photo_866692"), tt, W / 2, 800, 980, ang=0.0)
        pill(c, "NEXT: 7 WONDERS · 5/7", W / 2, 430, 56, tt, fg=YEL)
        if t > TF:
            minaret_arrows(c, t - TF)
            stamp(c, "BUILT TO FALL AWAY?!", W / 2, 1170, t - TF, col=YEL, fg=INK, size=62, ang=0.03)
        src = "Photos: wiganparky0, RuthiesArtCreations / Pixabay — Taj Mahal"
    storm_bug(c, gt)
    source_tag(c, src, t - 0.3, y=1268, size=20)


def s_end(c, t, d):
    ph(c, CLOUDS, t, d, 1.0, 1.05, (0.5, 0.5), (0.5, 0.5), vign=0.2)
    c.set_source_rgba(*INK, 0.25); c.paint()
    end_card_logo(c, t, W / 2, 560, 210, LOGO)
    k = back(min(1, (t + 0.4) / 0.35))
    c.save(); c.translate(W / 2, 990); c.scale(k, k)
    c.set_source_rgba(*INK, 0.95); rrect(c, -460, -120, 920, 250, 36); c.fill()
    c.set_source_rgb(*YEL); rrect(c, -460, 110, 920, 20, 10); c.fill()
    text(c, "FOLLOW HOW ON EARTH", 0, -15, 62, col=WHITE)
    text(c, "NEXT: 7 WONDERS 5/7 · BUILT TO FALL AWAY", 0, 62, 36, col=YEL)
    c.restore()
    source_tag(c, "Photo: heibe / Pixabay", t - 0.3, y=1268, size=20)


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s_end]
assert len(SCENES) == len(STARTS), (len(SCENES), len(STARTS))
SWIPE = (2, 4, 6, 8, 10, 12, 13)   # lightning-flash wipe on these cuts; others hard-cut on the beat
WIPE = 0.3


def flash_wipe(c, t, dur, draw_prev, draw_new):
    """look v20 transition: a jagged bolt tears diagonally across the frame with a white flash; the new scene behind it"""
    k = ease(t / dur)
    (draw_prev if k < 0.5 else draw_new)()
    a = 1 - abs(k - 0.5) * 2
    c.set_source_rgba(1, 1, 1, 0.55 * a); c.paint()
    bolt(c, W * 0.95, -40, W * 0.05, H + 40, 0.12 + 0.2 * (1 - a), seed=int(t * 100) % 5 + 90, dur=0.5, width=22, flash=False, jag=120)


def frame(c, gt, surf):
    i = max((j for j in ORDER if STARTS[j] <= gt + 1e-9), key=lambda j: STARTS[j])
    t = gt - STARTS[i]; d = DURS[i]
    c.set_source_rgb(*INK); c.paint()
    k = ORDER.index(i)
    if i in SWIPE and k > 0 and t < WIPE:
        p = ORDER[k - 1]
        flash_wipe(c, t, WIPE, lambda: SCENES[p](c, DURS[p] + t, DURS[p]), lambda: SCENES[i](c, t, d))
    else:
        SCENES[i](c, t, d)
    weather_band(c, gt)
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
    ev += [("ding", 0.05), ("thunder", s0_ + wt(0, "lightning", 4.1) - 0.1), ("zap", s0_ + wt(0, "lightning", 4.1) + 0.05), ("pop", s0_ + wt(0, "three", 3.3))]
    ev += [("pop", s[1] + 0.1), ("thunk", s[1] + wt(1, "build", 2.2))]
    ev += [("tick", s[2] + 0.1 + 0.07 * k) for k in range(6)]
    ev += [("pop", s[2] + wt(2, "head", 2.2)), ("pop", s[2] + wt(2, "arms", 2.7))]
    ev += [("zap", s[2] + wt(2, "head", 2.2) + 0.3 + 0.45 * j) for j in range(3)] + [("ding", s[2] + wt(2, "harmless", 3.9))]
    ev += [("pop", s[3] + 0.1), ("ding", s[3] + wt(3, "airline", 1.1)), ("trombone", s[3] + wt(3, "luggage", 2.2) + 0.2)]
    ev += [("thunder", s[4] + wt(4, "strike", 1.2) - 0.1), ("zap", s[4] + wt(4, "strike", 1.2)), ("thunk", s[4] + wt(4, "fingertip", 2.3))]
    ev += [("pop", s[5] + 0.05)] + [("tick", s[5] + wt(5, "hundred", 1.3) + 0.06 * k) for k in range(8)]
    ev += [("thunk", s[6] + 0.1), ("winch", s[6] + wt(6, "rope", 1.0)), ("pop", s[6] + wt(6, "crawl", 2.6))]
    ev += [("pop", s[7] + 0.3), ("scratch", s[7] + wt(7, "charger", 2.2))]
    ev += [("pop", s[8] + 0.1), ("sew", s[8] + wt(8, "sewn", 2.6)), ("sew", s[8] + wt(8, "sewn", 2.6) + 0.9)]
    ev += [("clank", s[8] + wt(8, "church", 4.4) + 0.15 * k) for k in range(3)]
    ev += [("pop", s[9] + 0.05), ("buzz", s[9] + wt(9, "batteries", 1.7))]
    ev += [("tick", s[10] + 0.1 + 0.08 * k) for k in range(7)] + [("thunder", s[10] + 1.0), ("ding", s[10] + wt(10, "kat", 2.2))]
    ev += [("zap", s[11] + wt(11, "hair", 2.76)), ("buzz", s[11] + wt(11, "standing", 3.28))]
    ev += [("pop", s[12] + 0.1), ("ding", s[12] + wt(12, "number", 1.9)), ("thunk", s[12] + wt(12, "fall", 3.9))]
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
        json.dump({"total": TOTAL, "events": [e for e in events() if 0 <= e[1] < TOTAL], "voice_offset": PRE, "music_style": "weather", "music_fade": 2.6}, open("events.json", "w"))
        a, b = (int(v) for v in sys.argv[2:4]) if len(sys.argv) > 3 else (0, int(math.ceil(TOTAL * FPS)))
        out = sys.argv[4] if len(sys.argv) > 4 else "video.mp4"
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for f in range(a, b):
            frame(c, f / FPS, surf); p.stdin.write(surf.get_data())
        p.stdin.close(); p.wait(); print("frames", a, b, "total", TOTAL)

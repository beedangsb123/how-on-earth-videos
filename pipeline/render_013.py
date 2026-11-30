"""Video 013 — Kathmandu Valley + Chobhar Gorge (owner request, Bidhan 2026-11-26). Posts Wed 2 Dec 2026 00:30 Sydney
(= 7:15 pm Nepal / 7 pm India, PLAYBOOK rule 7 South Asia slot).
"This whole city sits on the bottom of an old lake." How: Paleo-Kathmandu Lake existed for ~1 million years (up to ~200 m
deep in places); tectonic events lowered it in stages (~48 ka, ~38 ka) and the last water was gone by ~12,000 years ago
(Sakai et al. 2016, Earth Planets Space 68:31; Nepali Times 2010). Legend (Swayambhu Purana): Manjushri cut the gorge at
Chobhar with his sword to reach a lotus on the lake (told respectfully, no jokes about it). Taudaha = remnant pool; legend
of the serpent king Karkotak; locals don't fish there (Wikipedia, Taudaha Lake).
Structure NEW: estate-agent tour — cheerful agent (Yamini, F) sells "lake view" property in a valley whose lake moved
out; sceptical buyer (Ananta, M) owns the punchlines; deadpan "Wonder review" verdict; follow + teaser of 014.
NEW LOOK v10 "property app" (different from 012's weather broadcast):
 - listing(): white rounded property card with photo, price-tag style title, star row, "*lake not included" footnote
 - tag_sign(): swinging FOR SALE / MOVED OUT sign (drawn)
 - lake_overlay(): animated water (teal, ripples, shoreline foam) flooding the REAL ISS photo of the valley via a depth
   field (media2/lakefield.png: hand-drawn valley floor blurred + brightness) -> the lake fills and drains in stages
 - gauge(): side water-level gauge with metre ticks; loading-bar gag ("DRAINING... 99.9%")
 - swipe(): app-style horizontal card swipe between scenes (rounded edge + shadow), coral accent
 - the lake as a drawn blue blob character with a suitcase, walking out of frame (original cartoon)
Media: credits_013.txt. usage (work dir with meta.json, media/, media2/, clip_*/):
  python render_013.py stills <prefix> t1 t2 ...   |   python render_013.py full [a b out.mp4]"""
import cairo, json, math, os, sys, glob, subprocess
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine
from engine import *
from photo import Photo, to_ctx, blur, haze
from photo import finish as _finish
from clips import Clip

Image.MAX_IMAGE_PIXELS = None
CORAL = hexc("FF6B5B"); TEAL = hexc("2EC4B6"); INK = hexc("14213D"); PAPER = hexc("FBF8F2"); WATER = hexc("1E8FB8")
YEL = hexc("FFD166"); GREEN = hexc("06D6A0"); NAVYG = hexc("0E1A3A")
engine.CAP_ACCENT = hexc("FFB703")


def finish(a, t, **kw):
    return _finish(haze(a, t), t, **kw)


meta = json.load(open("meta.json"))
STARTS = []; _t = 0
for m in meta: STARTS.append(_t); _t += m["dur"]
DURS = [m["dur"] for m in meta]
END = 2.5
STARTS.append(_t); DURS.append(END)
TOTAL = _t + END


def wt(i, key, default):
    for w in meta[i]["words"]:
        if w[0].lower().strip(".,!?'\":").startswith(key.lower()): return w[1]
    return default


LOGO = cairo.ImageSurface.create_from_png(os.path.join(os.path.dirname(os.path.abspath(__file__)), "logo.png"))


def M(prefix):
    fs = [f for f in sorted(glob.glob(f"media*/{prefix}*")) if os.path.getsize(f) > 0]
    return fs[0] if fs else None


def P(prefix, **kw):
    f = M(prefix); return Photo(f, **kw) if f else None


ISS = P("Kathmandu__Nepal", maxz=1.7)            # ISS Expedition 25 crew (PD)
FIELD = P("lakefield", maxz=1.7)                 # derived depth field, same geometry as ISS
PAN1 = P("Panoramic_view_of_Kathmandu_Valley_from_the_Chandragiri_Cable_Car__1_", maxz=1.4)   # Saddam Hussain Ansari, CC BY 4.0
PAN10 = P("Panoramic_view_of_Kathmandu_Valley_from_the_Chandragiri_Cable_Car__10_", maxz=1.4)  # same author
GORGE = P("Bagmati_river__Chobar", maxz=1.3)     # Shadow Ayush, CC BY-SA 4.0
TAU = P("View_of_Taudaha_Lake", maxz=1.4)        # Bhuwan Maharjan, CC BY-SA 4.0
TAUS = P("Taudaha_at_sunrise", maxz=1.4)         # Shadow Ayush, CC BY-SA 4.0
SWAY = P("Swayambhunath-view-from-Kirtipur", maxz=1.3)   # Herr-Schlauschlau, CC BY 3.0
DRAIN = Clip("clip_drain"); DUCK = Clip("clip_duck"); LOTUS = Clip("clip_lotus"); DRONE = Clip("clip_drone"); PLANE = Clip("clip_plane")
_BL = {}


def blurred(key, photo, f=(0.5, 0.5), dim=0.6, z=1.0):
    if key not in _BL: _BL[key] = blur(_finish(photo.kb(0, z, z, f, f), 0), 14, dim)
    return _BL[key]


def bg(c, key, photo, t, f=(0.5, 0.5), dim=0.6, z=1.0):
    to_ctx(c, haze(blurred(key, photo, f, dim, z), t, amt=30).astype(np.uint8))


def clipframe(clip, t, speed=1.0, vign=0.3):
    return finish(clip.at(t, speed).astype(np.float32), t, vign=vign)


# ---------------- stickers ----------------
def stamp(c, s, x, y, t, col=CORAL, size=110, ang=-0.08):
    if t <= 0: return
    k = min(1, t / 0.16); sc = lerp(1.6, 1.0, eout(k))
    w = text_w(c, s, size) + 80
    if w > 980: size *= 980 / w; w = 980
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(sc, sc)
    h = size * 1.3
    c.set_source_rgba(*INK, 0.7 * k); rrect(c, -w / 2, -h / 2, w, h, 20); c.fill()
    c.set_source_rgba(*col, k); c.set_line_width(12); rrect(c, -w / 2, -h / 2, w, h, 20); c.stroke()
    text(c, s, 0, size * 0.36, size, col=col, alpha=k); c.restore()


def pill(c, s, x, y, size, t, bgc=INK, fg=YEL, alpha=0.9):
    if t <= 0: return
    a = ease(t / 0.25); w = text_w(c, s, size) + 50
    if w > 1000: size *= 1000 / w; w = 1000
    c.set_source_rgba(*bgc, alpha * a); rrect(c, x - w / 2, y - size * 0.85, w, size * 1.4, size * 0.7); c.fill()
    text(c, s, x, y + size * 0.3, size, col=fg, alpha=a)


def star(c, x, y, r, fill=1.0, col=YEL, alpha=1):
    c.save(); c.translate(x, y); c.move_to(0, -r)
    for k in range(1, 10):
        rr = r if k % 2 == 0 else r * 0.45; a = -math.pi / 2 + k * math.pi / 5
        c.line_to(rr * math.cos(a), rr * math.sin(a))
    c.close_path(); c.set_source_rgba(*col, alpha * fill); c.fill_preserve()
    c.set_source_rgba(*INK, alpha); c.set_line_width(4); c.stroke(); c.restore()


def stars(c, x, y, n_on, t0, t, r=48, gap=112):
    for j in range(5):
        tt = t - t0 - j * 0.12
        if tt <= 0: continue
        s_ = back(min(1, tt / 0.25))
        star(c, x + (j - 2) * gap, y, r * s_, fill=1.0 if j < n_on else 0.15)


def tag(c, who, role, t, x=70, y=1235, col=CORAL):
    """name tag (property-app chip): coloured role + white name"""
    if t <= 0: return
    k = eout(t / 0.3); x0 = x - (1 - k) * 600
    rw = text_w(c, role, 30) + 40; nw = text_w(c, who, 40) + 44
    c.set_source_rgba(*col, k); rrect(c, x0, y - 44, rw, 66, 33); c.fill()
    text(c, role, x0 + rw / 2, y + 0, 30, col=WHITE, alpha=k)
    c.set_source_rgba(*PAPER, 0.96 * k); rrect(c, x0 + rw - 20, y - 44, nw + 20, 66, 33); c.fill()
    c.set_source_rgba(*col, k); rrect(c, x0, y - 44, rw, 66, 33); c.fill()
    text(c, role, x0 + rw / 2, y + 0, 30, col=WHITE, alpha=k)
    text(c, who, x0 + rw + nw / 2 - 4, y + 2, 40, col=INK, alpha=k)


def AGENT(c, t): tag(c, "MAYA", "AGENT", t, col=CORAL)
def BUYER(c, t): tag(c, "DEV", "BUYER", t, col=TEAL)


def sign(c, s, x, y, t, col=CORAL, size=70, sub=None):
    """swinging estate-agent sign on a post (drawn)"""
    if t <= 0: return
    k = back(min(1, t / 0.35)); sw = 0.12 * math.sin(t * 5) * math.exp(-t * 1.2)
    w = max(text_w(c, s, size), text_w(c, sub or "", 34)) + 90; h = size * 1.5 + (50 if sub else 0)
    c.save(); c.translate(x, y); c.scale(k, k)
    c.set_source_rgb(*hexc("6B4F3A")); c.rectangle(-w / 2 - 30, -40, 22, h + 360); c.fill()
    c.rectangle(-w / 2 - 30, -40, w + 60, 18); c.fill()
    c.translate(0, -22); c.rotate(sw)
    c.set_source_rgb(*hexc("444")[:3] if False else (0.3, 0.3, 0.3)); c.set_line_width(4)
    for sx in (-w / 2 + 30, w / 2 - 30): c.move_to(sx, 0); c.line_to(sx, 40); c.stroke()
    c.set_source_rgba(0, 0, 0, 0.3); rrect(c, -w / 2 + 8, 48, w, h, 16); c.fill()
    c.set_source_rgb(*PAPER); rrect(c, -w / 2, 40, w, h, 16); c.fill()
    c.set_source_rgb(*col); c.set_line_width(10); rrect(c, -w / 2 + 10, 50, w - 20, h - 20, 12); c.stroke()
    text(c, s, 0, 40 + size * 1.05, size, col=col)
    if sub: text(c, sub, 0, 40 + size * 1.05 + 56, 34, col=INK)
    c.restore()


def listing(c, photo, k, t, title, price, x=W / 2, y=760, w=900, h=900, f0=(0.5, 0.5), f1=(0.5, 0.55), foot=None, nstars=5, ts=0.5):
    """property-app listing card with a real photo"""
    if t <= 0: return
    a = eout(min(1, t / 0.35)); yy = y + (1 - a) * 300
    c.save(); c.set_source_rgba(0, 0, 0, 0.35 * a); rrect(c, x - w / 2 + 10, yy - h / 2 + 18, w, h, 40); c.fill()
    c.set_source_rgba(*PAPER, a); rrect(c, x - w / 2, yy - h / 2, w, h, 40); c.fill()
    ph = h * 0.62; px, py = x - w / 2 + 24, yy - h / 2 + 24; pw = w - 48
    img = photo.kb(k, 1.0, 1.12, f0, f1)
    sub = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).resize((int(pw), int(pw * H / W)))
    arr = np.asarray(sub, np.float32); off = int((arr.shape[0] - ph) / 2); arr = arr[off:off + int(ph)]
    s = to_surface(arr / 255)
    c.save(); rrect(c, px, py, pw, ph, 28); c.clip(); c.set_source_surface(s, px, py); c.paint_with_alpha(a); c.restore()
    text(c, title, x - w / 2 + 40, py + ph + 78, 54, col=INK, align="left", alpha=a)
    pw2 = text_w(c, price, 38) + 40
    c.set_source_rgba(*CORAL, a); rrect(c, x - w / 2 + 40, py + ph + 108, pw2, 62, 31); c.fill()
    text(c, price, x - w / 2 + 40 + pw2 / 2, py + ph + 152, 38, col=WHITE, alpha=a)
    stars(c, x + w / 2 - 260, py + ph + 140, nstars, ts, t, r=30, gap=64)
    if foot: text(c, foot, x - w / 2 + 40, yy + h / 2 - 34, 34, col=CORAL, align="left", alpha=a)
    c.restore()


def lake_char(c, x, y, s, t, suitcase=True, alpha=1):
    """the lake as a cartoon: blue wobbly blob with eyes + smile, carrying a suitcase (original drawing)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    wob = math.sin(t * 9) * 6
    c.set_source_rgba(0, 0, 0, 0.25 * alpha); c.save(); c.scale(1.4, 0.3); c.arc(0, 560, 120, 0, 2 * math.pi); c.restore(); c.fill()
    g = cairo.RadialGradient(-40, -60, 20, 0, 0, 190); g.add_color_stop_rgba(0, 0.55, 0.85, 1, alpha); g.add_color_stop_rgba(1, 0.08, 0.45, 0.75, alpha)
    c.set_source(g)
    c.move_to(-150, 120)
    c.curve_to(-190, -40 + wob, -100, -170, 0, -175 - wob); c.curve_to(110, -170, 190, -40 - wob, 150, 120)
    c.curve_to(110, 175, -110, 175, -150, 120); c.close_path(); c.fill()
    c.set_source_rgba(1, 1, 1, 0.35 * alpha); c.save(); c.scale(1, 0.6); c.arc(-60, -150, 34, 0, 2 * math.pi); c.restore(); c.fill()
    for sx in (-45, 45):
        c.set_source_rgba(1, 1, 1, alpha); c.arc(sx, -30, 26, 0, 2 * math.pi); c.fill()
        c.set_source_rgba(*INK, alpha); c.arc(sx + 8, -26, 12, 0, 2 * math.pi); c.fill()
    c.set_source_rgba(*INK, alpha); c.set_line_width(8); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.arc(0, 30, 45, 0.2 * math.pi, 0.8 * math.pi); c.stroke()
    # legs walking
    for j, sx in enumerate((-60, 60)):
        ph = math.sin(t * 10 + j * math.pi) * 30
        c.move_to(sx, 160); c.line_to(sx + ph, 240); c.stroke()
    if suitcase:
        c.move_to(150, 40); c.line_to(210, 90); c.stroke()
        c.set_source_rgba(*CORAL, alpha); rrect(c, 180, 90, 130, 100, 14); c.fill()
        c.set_source_rgba(*INK, alpha); c.set_line_width(6); rrect(c, 220, 72, 50, 24, 8); c.stroke()
        c.set_source_rgba(*YEL, alpha); c.rectangle(180, 130, 130, 12); c.fill()
    c.set_line_cap(cairo.LINE_CAP_BUTT); c.restore()


def fish(c, x, y, s, t, col=YEL, alpha=1):
    c.save(); c.translate(x, y + 8 * math.sin(t * 4)); c.scale(s, s)
    c.set_source_rgba(*col, alpha); c.save(); c.scale(1.6, 1); c.arc(0, 0, 40, 0, 2 * math.pi); c.restore(); c.fill()
    w_ = 0.3 * math.sin(t * 9)
    c.move_to(55, 0); c.line_to(110, -40 + 20 * w_); c.line_to(110, 40 + 20 * w_); c.close_path(); c.fill()
    c.set_source_rgba(*INK, alpha); c.arc(-35, -8, 7, 0, 2 * math.pi); c.fill()
    c.restore()


def no_sign(c, x, y, r, t, alpha=1):
    if t <= 0: return
    s_ = back(min(1, t / 0.3)); r *= s_
    c.set_source_rgba(1, 1, 1, 0.85 * alpha); c.arc(x, y, r, 0, 2 * math.pi); c.fill()
    fish(c, x, y, r / 140, t, col=hexc("3A86FF"), alpha=alpha)
    c.set_source_rgba(*CORAL, alpha); c.set_line_width(r * 0.16); c.arc(x, y, r * 0.92, 0, 2 * math.pi); c.stroke()
    c.move_to(x - r * 0.65, y - r * 0.65); c.line_to(x + r * 0.65, y + r * 0.65); c.stroke()


def loading(c, x, y, w, frac, label, t, col=TEAL):
    if t <= 0: return
    a = ease(t / 0.25)
    c.set_source_rgba(*INK, 0.9 * a); rrect(c, x - w / 2 - 20, y - 110, w + 40, 200, 30); c.fill()
    text(c, label, x, y - 40, 46, col=WHITE, alpha=a)
    c.set_source_rgba(1, 1, 1, 0.2 * a); rrect(c, x - w / 2, y, w, 50, 25); c.fill()
    c.set_source_rgba(*col, a); rrect(c, x - w / 2, y, max(50, w * frac), 50, 25); c.fill()


# ---------------- lake on the real ISS photo ----------------
_FLD = {}


def lake_map(c, t, k, z0, z1, f0, f1, level=1.0, show=True):
    a = ISS.kb(k, z0, z1, f0, f1)
    if level > -0.5:
        key = (round(k, 3), z0, z1, f0, f1)
        if key not in _FLD:
            if len(_FLD) > 6: _FLD.clear()
            _FLD[key] = FIELD.kb(k, z0, z1, f0, f1)[..., 0] / 255
        F = _FLD[key]
        thr = (1 - level) * 0.92 + 0.06
        m = np.clip((F - thr) / 0.05, 0, 1)
        if m.any():
            yy, xx = np.mgrid[0:H:4, 0:W:4]
            rip = 0.5 + 0.5 * np.sin(xx * 0.035 + t * 2.2 + np.sin(yy * 0.02 + t) * 2) * np.sin(yy * 0.05 - t * 1.6)
            rip = np.kron(rip, np.ones((4, 4)))[:H, :W]
            deep = np.clip((F - thr) / 0.25, 0, 1)
            wc = (np.array([30, 143, 184], np.float32)[None, None] * (1 - deep[..., None] * 0.45)
                  + np.array([10, 40, 80], np.float32)[None, None] * deep[..., None] * 0.45)
            wc = wc + rip[..., None] * 26 + 0.18 * a
            edge = np.clip(1 - np.abs(F - thr - 0.025) / 0.02, 0, 1) * 0.6   # foam line at the shore
            wc = wc * (1 - edge[..., None]) + 235 * edge[..., None]
            al = (m * (0.62 + 0.2 * deep))[..., None]   # city texture ghosts through ("this city sits on the bottom")
            a = a * (1 - al) + wc * al
    if show: to_ctx(c, finish(a, t, vign=0.25))
    return a


def gauge(c, x, y, h, level, t, label="LAKE LEVEL"):
    """vertical water-level gauge 0..200 m"""
    if t <= 0: return
    a = ease(t / 0.3)
    c.set_source_rgba(*INK, 0.85 * a); rrect(c, x - 70, y - h - 70, 140, h + 140, 30); c.fill()
    c.set_source_rgba(1, 1, 1, 0.15 * a); rrect(c, x - 30, y - h, 60, h, 20); c.fill()
    lv = max(0, min(1, level))
    g = cairo.LinearGradient(0, y - h, 0, y); g.add_color_stop_rgba(0, 0.3, 0.8, 1, a); g.add_color_stop_rgba(1, 0.05, 0.35, 0.65, a)
    c.set_source(g); rrect(c, x - 30, y - h * lv, 60, max(8, h * lv), 20); c.fill()
    for j in range(5):
        yy = y - h * j / 4; c.set_source_rgba(1, 1, 1, 0.8 * a); c.set_line_width(3); c.move_to(x + 34, yy); c.line_to(x + 52, yy); c.stroke()
    text(c, f"{int(round(200 * lv))} m", x, y + 52, 34, col=YEL, alpha=a)
    text(c, label, x, y - h - 24, 22, col=WHITE, alpha=a)


def bumblebee_bridge(c, x, y, s, t, alpha=1):
    """generic suspension bridge silhouette painted in black + yellow stripes (original drawing, teaser for 014)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    def striped(path):
        c.save(); path(); c.clip()
        for j in range(-20, 21):
            c.set_source_rgba(*(YEL if j % 2 else (0.08, 0.08, 0.08)), alpha); c.move_to(j * 40, -400); c.line_to(j * 40 + 40, -400); c.line_to(j * 40 - 160, 200); c.line_to(j * 40 - 200, 200); c.close_path(); c.fill()
        c.restore()
    for tx in (-220, 220):
        striped(lambda tx=tx: c.rectangle(tx - 22, -330, 44, 420))
    striped(lambda: c.rectangle(-480, 40, 960, 34))
    c.set_source_rgba(0.1, 0.1, 0.1, alpha); c.set_line_width(8)
    c.move_to(-480, 20); c.curve_to(-350, -150, -260, -300, -220, -320); c.curve_to(-80, -60, 80, -60, 220, -320); c.curve_to(260, -300, 350, -150, 480, 20); c.stroke()
    c.restore()


def swipe(c, t, dur, draw_prev, draw_new):
    """app-style card swipe: old scene slides left, new slides in from the right with a rounded edge + shadow"""
    k = eout(t / dur); off = W * k
    c.save(); c.translate(-off * 0.35, 0); draw_prev(); c.restore()
    c.set_source_rgba(0, 0, 0, 0.35 * (1 - k)); c.paint()
    c.save(); x0 = W - off
    c.set_source_rgba(0, 0, 0, 0.45); rrect(c, x0 - 30, -60, W + 120, H + 120, 60); c.fill()
    rrect(c, x0, -40, W + 80, H + 80, 60); c.clip(); c.translate(x0, 0); draw_new(); c.restore()


# ---------------- scenes ----------------
HK = dict(z0=1.0, z1=1.12, f0=(0.47, 0.47), f1=(0.47, 0.5))


def s0(c, t, d):   # F hook "This whole city sits on the bottom of an old lake."
    k = min(1, t / 6)
    TB = wt(0, "bottom", 1.7)
    lvl = 1.0 if t < TB else 1.0 - 0.0 * t
    lake_map(c, t, k, **HK, level=lvl)
    s_ = back(min(1, (t + 0.5) / 0.3))
    c.save(); c.translate(W / 2, 470); c.scale(s_, s_); c.rotate(-0.03)
    text(c, "THIS CITY WAS", 0, -40, 92, col=WHITE, stroke=16)
    text(c, "A LAKE?!", 0, 90, 150, col=hexc("7FDBFF"), stroke=18); c.restore()
    pill(c, "KATHMANDU VALLEY, NEPAL", W / 2, 1160, 44, t + 0.6, fg=YEL)
    source_tag(c, "ISS photo: NASA (PD) · lake: illustration", t - 0.4, y=1340, size=20)


def s1(c, t, d):   # M "Nice. So... where's the lake?"
    a = PAN1.kb(min(1, t / d), 1.05, 1.18, (0.55, 0.6), (0.5, 0.62)); to_ctx(c, finish(a, t, vign=0.25))
    TW = wt(1, "where", 1.0) - 0.1
    for j, (qx, qy) in enumerate(((240, 700), (820, 640), (560, 880))):
        tt = t - TW - j * 0.15
        if tt > 0:
            s_ = back(min(1, tt / 0.25)); c.save(); c.translate(qx, qy + 10 * math.sin(t * 5 + j)); c.scale(s_, s_)
            text(c, "?", 0, 0, 170, col=hexc("7FDBFF"), stroke=14); c.restore()
    if t > TW + 0.3: stamp(c, "WHERE'S THE LAKE?", W / 2, 460, t - TW - 0.3, col=TEAL, size=84)
    BUYER(c, t + 0.6)
    source_tag(c, "Photo: Saddam Hussain Ansari / CC BY 4.0", t - 0.3, y=1340, size=20)


def s2(c, t, d):   # F "[laughs] It moved out! Kathmandu Valley: lake view... minus the lake."
    TM = wt(2, "moved", 0.5); TK = wt(2, "kathmandu", 1.6) - 0.1; TV = wt(2, "view", 2.8); TL = wt(2, "minus", 3.6)
    if t < TK:
        bg(c, "pan10", PAN10, t, (0.5, 0.55), dim=0.75, z=1.0)
        x = lerp(W / 2, W + 300, ease((t - TM) / max(0.6, TK - TM)))
        lake_char(c, x, 900, 1.3, t)
        stamp(c, "MOVED OUT!", W / 2, 470, t - TM, col=CORAL, size=110)
    else:
        bg(c, "pan10", PAN10, t, (0.5, 0.55), dim=0.55, z=1.0)
        tt = t - TK
        listing(c, PAN10, min(1, tt / 3), tt, "Kathmandu Valley", "LAKE VIEW*", y=800, f0=(0.5, 0.5), f1=(0.52, 0.55),
                foot="*lake not included" if t > TL else None, ts=0.3)
        if t > TL: stamp(c, "MINUS THE LAKE", W / 2, 330 + 80, t - TL, col=CORAL, size=70, ang=0.05)
    AGENT(c, t + 0.6)
    source_tag(c, "Photo: Saddam Hussain Ansari / CC BY 4.0", t - 0.3, y=1340, size=20)


def s3(c, t, d):   # F "For a million years, this valley was a lake. Two hundred metres deep!"
    TMi = wt(3, "million", 0.3); TLk = wt(3, "lake", 2.3) - 0.2; T2 = wt(3, "two", 2.9) - 0.1
    fill = ease((t - TLk + 0.6) / 1.0)
    lake_map(c, t, min(1, t / d), 1.1, 1.0, (0.47, 0.47), (0.47, 0.47), level=-0.2 + 1.2 * fill)
    if t > TMi - 0.1: pill(c, "1,000,000 YEARS", W / 2, 420, 76, t - TMi + 0.1, fg=YEL)
    if t > T2: gauge(c, 900, 1050, 380, ease((t - T2) / 1.0), t - T2)
    if t > T2: pill(c, counter(t - T2, 0, 200, 1.0) + " m DEEP", 420, 900, 70, t - T2, fg=hexc("7FDBFF"))
    source_tag(c, "Sakai et al. 2016 · Nepali Times · lake: illustration", t - 0.3, y=1340, size=20)


def counter(t, v0, v1, dur, fmt="{:,}"):
    return fmt.format(int(round(lerp(v0, v1, eout(t / dur))))) if t > 0 else fmt.format(v0)


def s4(c, t, d):   # M "So what happened? Somebody pulled the plug?"
    to_ctx(c, clipframe(DRAIN, t + 0.3))
    TP = wt(4, "pulled", 1.0) - 0.05
    if t > TP: stamp(c, "PULLED THE PLUG?", W / 2, 470, t - TP, col=TEAL, size=86, ang=0.05)
    BUYER(c, t + 1)
    source_tag(c, "Video: Life-Of-Vids / Pixabay", t - 0.3, y=1340, size=20)


def s5(c, t, d):   # F "Kind of! The ground shifted, and it drained in stages. The last drop left twelve thousand years ago."
    TG = wt(5, "ground", 0.8); TS = wt(5, "stages", 2.6); TLd = wt(5, "last", 3.6); TT = wt(5, "twelve", 4.4) - 0.1
    # three stages: 1.0 -> 0.7 -> 0.4 -> -0.3
    st = [(TG, 1.0, 0.72), (TS - 0.3, 0.72, 0.42), (TLd, 0.42, -0.35)]
    lvl = 1.0
    for t0, a0, a1 in st:
        if t > t0: lvl = lerp(a0, a1, ease((t - t0) / 0.8))
    shake = 6 * math.sin(t * 60) * max(0, 1 - abs(t - TG - 0.2) / 0.4)
    c.save(); c.translate(shake, 0)
    lake_map(c, t, min(1, t / d), 1.0, 1.1, (0.46, 0.5), (0.44, 0.56), level=lvl); c.restore()
    gauge(c, 900, 1050, 380, max(0, lvl), t + 1)
    for j, (t0, _, _) in enumerate(st):
        if t > t0: pill(c, f"STAGE {j + 1}", 230, 760 + j * 120, 46, t - t0, fg=hexc("7FDBFF"))
    if t > TT: pill(c, counter(t - TT, 0, 12000, 1.0) + " YEARS AGO", W / 2, 420, 72, t - TT, fg=YEL)
    elif t > TG: pill(c, "THE GROUND SHIFTED", W / 2, 420, 64, t - TG, fg=CORAL)
    source_tag(c, "Sakai et al. 2016: lowered in stages, gone by ~12,000 yrs ago", t - 0.3, y=1340, size=20)


def s6(c, t, d):   # M "Twelve thousand years to empty one bath? That's a slow drain."
    to_ctx(c, clipframe(DUCK, t))
    TS = wt(6, "slow", 2.8) - 0.1
    loading(c, W / 2, 760, 760, min(0.999, 0.9 + 0.1 * (1 - math.exp(-t))), "DRAINING... 99.9%", t + 0.4)
    if t > TS: stamp(c, "SLOWEST DRAIN EVER", W / 2, 1060, t - TS, col=CORAL, size=74, ang=-0.05)
    BUYER(c, t + 1)
    source_tag(c, "Video: overjupiter / Pixabay", t - 0.3, y=1340, size=20)


def s7(c, t, d):   # F "Legend tells it faster: Manjushri cut the gorge at Chobhar with his sword, to reach a lotus."
    TLo = wt(7, "lotus", 5.4) - 0.3; TC = wt(7, "chobhar", 3.0) - 0.1; TMj = wt(7, "manjushri", 1.6) - 0.1
    if t < TLo:
        a = GORGE.kb(min(1, t / TLo), 1.0, 1.15, (0.45, 0.65), (0.4, 0.5)); to_ctx(c, finish(a, t, vign=0.3))
        c.set_source_rgba(1, 0.85, 0.5, 0.12); c.paint()   # warm "story" light, no gags here
        pill(c, "THE LEGEND", W / 2, 400, 64, t + 0.3, bgc=hexc("3A2A10"), fg=YEL)
        if t > TMj: pill(c, "MANJUSHRI CUT THE GORGE", W / 2, 520, 52, t - TMj, bgc=hexc("3A2A10"), fg=WHITE)
        if t > TC: pill(c, "CHOBHAR GORGE · BAGMATI RIVER", W / 2, 1150, 40, t - TC, fg=hexc("7FDBFF"))
        source_tag(c, "Swayambhu Purana (legend) · photo: Shadow Ayush / CC BY-SA 4.0", t - 0.3, y=1340, size=19)
    else:
        tt = t - TLo; to_ctx(c, clipframe(LOTUS, tt + 0.5))
        c.set_source_rgba(1, 0.85, 0.5, 0.1); c.paint()
        pill(c, "...TO REACH A LOTUS", W / 2, 420, 60, tt, bgc=hexc("3A2A10"), fg=YEL)
        source_tag(c, "Video: TiênSinh / Pixabay", tt - 0.3, y=1340, size=20)
    AGENT(c, t + 1)


def s8(c, t, d):   # M "[whispers] Okay... that beats my plumbing theory."
    a = SWAY.kb(min(1, t / d), 1.0, 1.1, (0.5, 0.45), (0.5, 0.42)); to_ctx(c, finish(a, t, vign=0.3))
    TB = wt(8, "beats", 1.0) - 0.1
    pill(c, "SWAYAMBHU: WHERE THE LOTUS RESTED", W / 2, 1150, 38, t + 0.2, fg=YEL)
    if t > TB:   # buyer's "plumbing theory" card gets crossed out
        s_ = back(min(1, (t - TB) / 0.3)); c.save(); c.translate(W / 2, 560); c.rotate(-0.06); c.scale(s_, s_)
        c.set_source_rgba(*PAPER, 0.95); rrect(c, -330, -90, 660, 180, 24); c.fill()
        text(c, "MY PLUMBING THEORY", 0, 18, 50, col=INK)
        k = ease((t - TB - 0.35) / 0.3); c.set_source_rgba(*CORAL, 1); c.set_line_width(14)
        c.move_to(-310, 0); c.line_to(-310 + 620 * k, 0); c.stroke(); c.restore()
    BUYER(c, t + 1)
    source_tag(c, "Photo: Herr-Schlauschlau / CC BY 3.0 (Swayambhu from Kirtipur)", t - 0.3, y=1340, size=19)


def s9(c, t, d):   # F "One piece is left: Taudaha. Legend says the serpent king lives there... so nobody fishes in it."
    TT = wt(9, "taudaha", 1.3) - 0.1; TLg = wt(9, "legend", 2.4) - 0.1; TN = wt(9, "nobody", 5.0) - 0.1
    k = min(1, t / d)
    a = TAU.kb(k, 1.0, 1.35, (0.5, 0.55), (0.45, 0.5)); to_ctx(c, finish(a, t, vign=0.25))
    if t > TT:
        x, y = W * 0.44, H * 0.47
        c.set_source_rgba(*hexc("7FDBFF"), 0.95); c.set_line_width(7); c.arc(x, y, 150 + 10 * math.sin(t * 5), 0, 2 * math.pi); c.stroke()
        pill(c, "TAUDAHA: THE LAST PIECE", W / 2, 420, 64, t - TT, fg=hexc("7FDBFF"))
    if t > TLg: pill(c, "LEGEND: THE SERPENT KING'S HOME", W / 2, 540, 44, t - TLg, bgc=hexc("3A2A10"), fg=YEL)
    if t > TN: no_sign(c, 820, 1020, 130, t - TN)
    AGENT(c, t + 1)
    source_tag(c, "Photo: Bhuwan Maharjan / CC BY-SA 4.0", t - 0.3, y=1340, size=20)


def s10(c, t, d):  # M "[whispers] Noted. Nobody touch the fish."
    a = TAUS.kb(min(1, t / d), 1.05, 1.15, (0.45, 0.6), (0.5, 0.62)); to_ctx(c, finish(a, t, vign=0.3))
    stamp(c, "NOTED.", W / 2, 470, t - 0.05, col=TEAL, size=120, ang=-0.06)
    TF = wt(10, "fish", 1.8) - 0.1
    if t > TF: fish(c, lerp(W + 150, 700, ease((t - TF) / 0.5)), 900, 1.2, t)
    if t > TF + 0.3: no_sign(c, 300, 900, 120, t - TF - 0.3)
    BUYER(c, t + 1)
    source_tag(c, "Photo: Shadow Ayush / CC BY-SA 4.0", t - 0.3, y=1340, size=20)


def s11(c, t, d):  # M "[deadpan] Wonder review: Kathmandu Valley. Five stars. Lake not included."
    to_ctx(c, clipframe(PLANE, t))
    c.set_source_rgba(*NAVYG, 0.25); c.paint()
    c.set_source_rgba(*PAPER, 0.96); rrect(c, 100, 330, 880, 560, 40); c.fill()
    c.set_source_rgba(*CORAL, 1); rrect(c, 100, 330, 880, 110, 40); c.fill(); c.rectangle(100, 400, 880, 40); c.fill()
    text(c, "WONDER REVIEW", W / 2, 408, 60, col=WHITE)
    TK = wt(11, "kathmandu", 1.3) - 0.1; TF = wt(11, "five", 2.3) - 0.1; TL = wt(11, "lake", 3.1) - 0.1
    if t > TK: text(c, "Kathmandu Valley", W / 2, 540, 64, col=INK, alpha=ease((t - TK) / 0.2))
    stars(c, W / 2, 660, 5, TF, t, r=52, gap=124)
    if t > TL: stamp(c, "LAKE NOT INCLUDED", W / 2, 820, t - TL, col=CORAL, size=60, ang=-0.04)
    BUYER(c, t + 1)
    source_tag(c, "Video: Amshuwu / Pixabay (landing in Kathmandu Valley)", t - 0.3, y=1340, size=20)


def s12(c, t, d):  # F "Follow How On Earth for more... next: the bridge the Navy wanted painted like a bumblebee!"
    to_ctx(c, clipframe(DRONE, t))
    TF = wt(12, "follow", 0.1) - 0.05; TN = wt(12, "next", 2.5) - 0.1; TB = wt(12, "bumblebee", 5.2) - 0.3
    if t > TF: sign(c, "FOLLOW", W / 2, 360, t - TF, col=CORAL, size=90, sub="HOW ON EARTH")
    if t > TN:
        pill(c, "NEXT:", W / 2, 860, 56, t - TN, fg=YEL)
        a_ = ease((t - TN) / 0.3)
        c.set_source_rgba(*INK, 0.6 * a_); rrect(c, 120, 930, 840, 330, 30); c.fill()
        bumblebee_bridge(c, W / 2, 1180, 0.75 * back(min(1, (t - TN) / 0.4)), t)
    if t > TB: stamp(c, "BUZZ?!", 840, 980, t - TB, col=YEL, size=64, ang=0.1)
    source_tag(c, "Video: tobgroups / Pixabay · bridge: illustration", t - 0.3, y=1340, size=20)


def s_end(c, t, d):
    lake_map(c, t + 4, 1.0, 1.0, 1.0, (0.47, 0.47), (0.47, 0.47), level=1.0)
    c.set_source_rgba(*NAVYG, 0.35); c.paint()
    end_card_logo(c, t, W / 2, 620, 220, LOGO)
    sign(c, "FOLLOW HOW ON EARTH", W / 2, 1000, t + 0.5, col=CORAL, size=62, sub="NEXT: THE BUMBLEBEE BRIDGE")


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s_end]
assert len(SCENES) == len(STARTS), (len(SCENES), len(STARTS))
NO_SWIPE = (8, 10)
SW = 0.3


def frame(c, gt, surf):
    i = max(j for j in range(len(STARTS)) if STARTS[j] <= gt + 1e-9)
    t = gt - STARTS[i]; d = DURS[i]
    c.set_source_rgb(*NAVYG); c.paint()
    if i > 0 and i not in NO_SWIPE and t < SW:
        swipe(c, t, SW, lambda: SCENES[i - 1](c, DURS[i - 1] + t, DURS[i - 1]), lambda: SCENES[i](c, t, d))
    else:
        SCENES[i](c, t, d)
    badge(c, gt)
    if i < len(meta):
        captions(c, meta[i]["cap"], meta[i]["dur"], t, speaker=meta[i].get("speaker"), words=meta[i].get("words"))


def events():
    s = STARTS
    ev = [("boom", 0.05), ("bubble", 0.3), ("pop", 0.1)]
    ev += [("whoosh", x - 0.05) for k, x in enumerate(s[1:], 1) if k not in NO_SWIPE and k % 2 == 1]
    ev += [("pop", s[1] + wt(1, "where", 1.0) + k * 0.15) for k in range(3)] + [("thunk", s[1] + wt(1, "where", 1.0) + 0.3)]
    ev += [("ding", s[2] + wt(2, "moved", 0.5)), ("pop", s[2] + wt(2, "kathmandu", 1.6)), ("trombone", s[2] + wt(2, "minus", 3.6))]
    ev += [("bubble", s[3] + wt(3, "lake", 2.3) - 0.5), ("tick", s[3] + wt(3, "two", 2.9))] + [("tick", s[3] + wt(3, "two", 2.9) + 0.1 * k) for k in range(1, 8)]
    ev += [("scratch", s[4] + 0.05), ("thunk", s[4] + wt(4, "pulled", 1.0))]
    ev += [("boom", s[5] + wt(5, "ground", 0.8)), ("bubble", s[5] + wt(5, "stages", 2.6)), ("bubble", s[5] + wt(5, "last", 3.6))]
    ev += [("tick", s[5] + wt(5, "twelve", 4.4) + 0.1 * k) for k in range(8)]
    ev += [("pop", s[6] + 0.1), ("trombone", s[6] + wt(6, "slow", 2.8))]
    ev += [("ding", s[7] + 0.2), ("ding", s[7] + wt(7, "lotus", 5.4) - 0.3)]
    ev += [("pop", s[8] + wt(8, "beats", 1.0)), ("scratch", s[8] + wt(8, "beats", 1.0) + 0.35)]
    ev += [("pop", s[9] + wt(9, "taudaha", 1.3)), ("ding", s[9] + wt(9, "legend", 2.4)), ("thunk", s[9] + wt(9, "nobody", 5.0))]
    ev += [("thunk", s[10] + 0.05), ("splash", s[10] + wt(10, "fish", 1.8))]
    ev += [("pop", s[11] + wt(11, "five", 2.3) + 0.12 * k) for k in range(5)] + [("thunk", s[11] + wt(11, "lake", 3.1))]
    ev += [("pop", s[12] + wt(12, "follow", 0.1)), ("ding", s[12] + wt(12, "next", 2.5)), ("buzz", s[12] + wt(12, "bumblebee", 5.2) - 0.2)]
    ev += [("outro", s[13] - 0.1), ("pop", s[13] + 0.4)]
    return ev


if __name__ == "__main__":
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    if sys.argv[1] == "stills":
        for x in sys.argv[3:]:
            frame(c, float(x), surf); surf.write_to_png(f"{sys.argv[2]}_{x}.png")
    elif sys.argv[1] == "beats":
        for i in range(len(STARTS)): print(i, round(STARTS[i], 2), round(DURS[i], 2), meta[i]["cap"] if i < len(meta) else "END")
    else:
        json.dump({"total": TOTAL, "events": events(), "music_style": "sufi", "music_fade": 2.4}, open("events.json", "w"))
        a, b = (int(v) for v in sys.argv[2:4]) if len(sys.argv) > 3 else (0, int(math.ceil(TOTAL * FPS)))
        out = sys.argv[4] if len(sys.argv) > 4 else "video.mp4"
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for f in range(a, b):
            frame(c, f / FPS, surf); p.stdin.write(surf.get_data())
        p.stdin.close(); p.wait(); print("frames", a, b, "total", TOTAL)

"""Video 014 — Golden Gate Bridge: why it's orange (teased at the end of 013). Posts Thu 3 Dec 2026 10:00 Sydney.
"The Navy wanted this bridge painted like a bumblebee." Facts: goldengate.org ("Painting the Bridge": the Navy's black and
yellow stripes for visibility; painted continuously, end-to-end is a myth; 28 painters + 5 painter laborers), goldengate.org
"Color / Art Deco styling" (steel coated with a red lead primer; Morrow specified International Orange because it blended
with the hills and contrasted with ocean and sky), NPR 2011 "The Golden Gate Bridge's accidental color" (Morrow noticed the
reddish-orange primer; ~30 painters; end-to-end myth), HISTORY "6 things" (Morrow preferred the primer to carbon black and
steel gray).
Structure NEW: "Bridge Makeover" show — bright host (Laura, F) presents the 1930s colour options; the BRIDGE itself (Brian,
M, deadpan) answers back with a drawn cartoon face on its tower and owns the punchlines (wasp, filing cabinet, pajamas
callback, reviews itself). Follow + teaser of 015 (Kariba Dam News).
NEW LOOK v11 "makeover show" (different from 013's property app):
 - recolor(): the REAL bridge in a real photo is repainted live — orange pixels -> black/yellow bumblebee stripes or plain
   grey, keeping the photo's light and shadow (hue mask), with a brush-sweep reveal
 - bridge_face(): cartoon eyes (deadpan lids) + mouth on the tower top, blinks, pajama night-cap gag
 - swatch(): paint-chip cards (colour + name + code) fanning in like a paint deck; picker(): eyedropper sampling the hills
 - brush_wipe(): International-Orange paint-roller stroke transition (replaces swipe / whip)
 - rust spots that pop up and get painted over (whack-a-mole), progress bar gag, makeover title plate with sparkles
Media: credits_014.txt. usage (work dir with meta.json, media/, clip_*/):
  python render_014.py stills <prefix> t1 t2 ...   |   python render_014.py full [a b out.mp4]"""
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
IO = hexc("E8492A"); BEE = hexc("FFC81E"); INK = hexc("16161D"); CREAM = hexc("FFF6E6"); PINK = hexc("FF5FA2")
TEALC = hexc("21C7B4"); NAVYG = hexc("101A33"); GREYS = hexc("8A9099")
engine.CAP_ACCENT = hexc("FF9A3C")


def finish(a, t, **kw):
    return _finish(haze(a, t), t, **kw)


meta = json.load(open("meta.json"))
STARTS = []; _t = 0
for m in meta: STARTS.append(_t); _t += m["dur"]
DURS = [m["dur"] for m in meta]
END = 2.8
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


FOGV = P("pixabay_photo_10467918", maxz=1.3)     # r-q / Pixabay — vertical, tower in fog
RAB = P("San_Francisco__CA__USA___Golden_Gate_Bridge_--_2022_--_3022", maxz=1.3)   # Dietmar Rabich, CC BY-SA 4.0
SUNSET = P("pixabay_photo_4271360", maxz=1.4)     # crispy-fotografie / Pixabay — hills + bridge at dusk
FENCE = P("pixabay_photo_7008147", maxz=1.3)      # komissaralex / Pixabay
TOWER = P("Golden_Gate_Bridge__top_of_South_Tower", maxz=1.4)   # Jet Lowe, HAER (PD)
BUILD = P("Golden_Gate_Bridge__San_Francisco__Verenigde_Staten", maxz=1.25)   # Rijksmuseum CC0 (1930s, under construction)
AERIAL = P("Aerial_Photograph_of_the_Golden_Gate_Bridge_being", maxz=1.4)     # NARA (PD), under construction
NAVY = P("California__BB44_", maxz=1.4)           # NARA (PD), battleship USS California 1936
CARRIERS = P("US_Navy_aircraft_carriers", maxz=1.4)   # U.S. Navy (PD), Nov 1936
TRUSS = P("Golden_Gate_Bridge_trusses__HAER", maxz=1.4)   # Jet Lowe, HAER (PD)
RUST = P("pixabay_photo_3397227", maxz=1.3)       # garten-gg / Pixabay
WASP = P("pixabay_photo_3595688", maxz=1.3)       # ClickerHappy / Pixabay
DRAWER = P("pixabay_photo_8907986", maxz=1.3)     # danieltibi / Pixabay
ROLLER = P("pixabay_photo_924144", maxz=1.3)      # StockSnap / Pixabay
FOG = Clip("clip_fog"); SHIP = Clip("clip_ship"); WIDE = Clip("clip_wide"); WIDE2 = Clip("clip_wide2")
_BL = {}


def blurred(key, photo, f=(0.5, 0.5), dim=0.6, z=1.0):
    if key not in _BL: _BL[key] = blur(_finish(photo.kb(0, z, z, f, f), 0), 14, dim)
    return _BL[key]


def bg(c, key, photo, t, f=(0.5, 0.5), dim=0.6, z=1.0):
    to_ctx(c, haze(blurred(key, photo, f, dim, z), t, amt=30).astype(np.uint8))


def clipframe(clip, t, speed=1.0, vign=0.3):
    return finish(clip.at(t, speed).astype(np.float32), t, vign=vign)


# ---------------- the live repaint of the real bridge ----------------
_YY, _XX = np.mgrid[0:H, 0:W].astype(np.float32)


def orange_mask(a):
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    m = np.clip((r - 1.15 * g - 4) / 18, 0, 1) * np.clip((r - 1.1 * b - 4) / 18, 0, 1) * np.clip((r - 30) / 25, 0, 1)
    return m


def recolor(a, mode, k=1.0, sweep=None, t=0.0):
    """mode 'bee' = black/yellow diagonal stripes, 'grey' = plain grey steel. k = amount; sweep = x position of a brush
    edge (pixels left of it are repainted) or None for the whole frame"""
    if k <= 0: return a
    m = orange_mask(a) * k
    if sweep is not None:
        m = m * np.clip((sweep - _XX + 0.15 * _YY * 0 ) / 60, 0, 1)
    lum = (a.mean(2) / 150.0)[..., None]
    if mode == "bee":
        st = (np.floor((_XX + _YY * 0.8 + t * 0) / 46) % 2)[..., None]
        col = st * np.array([255, 200, 20], np.float32) + (1 - st) * np.array([30, 28, 26], np.float32)
        new = col * np.clip(lum * 1.4, 0.45, 1.25)
    else:
        new = np.array([128, 133, 140], np.float32) * np.clip(lum, 0.4, 1.3)
    return a * (1 - m[..., None]) + new * m[..., None]


# ---------------- stickers ----------------
def stamp(c, s, x, y, t, col=IO, size=110, ang=-0.08):
    if t <= 0: return
    k = min(1, t / 0.16); sc = lerp(1.6, 1.0, eout(k))
    w = text_w(c, s, size) + 80
    if w > 980: size *= 980 / w; w = 980
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(sc, sc)
    h = size * 1.3
    c.set_source_rgba(*INK, 0.72 * k); rrect(c, -w / 2, -h / 2, w, h, 20); c.fill()
    c.set_source_rgba(*col, k); c.set_line_width(12); rrect(c, -w / 2, -h / 2, w, h, 20); c.stroke()
    text(c, s, 0, size * 0.36, size, col=col, alpha=k); c.restore()


def pill(c, s, x, y, size, t, bgc=INK, fg=BEE, alpha=0.9):
    if t <= 0: return
    a = ease(t / 0.25); w = text_w(c, s, size) + 50
    if w > 1000: size *= 1000 / w; w = 1000
    c.set_source_rgba(*bgc, alpha * a); rrect(c, x - w / 2, y - size * 0.85, w, size * 1.4, size * 0.7); c.fill()
    text(c, s, x, y + size * 0.3, size, col=fg, alpha=a)


def star(c, x, y, r, fill=1.0, col=BEE, alpha=1):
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


def swatch(c, x, y, t, col, name, code, ang=0.0, w=300, h=420, stripes=False, alpha=1):
    """paint-chip card: colour block + name + code"""
    if t <= 0: return
    k = back(min(1, t / 0.3))
    c.save(); c.translate(x, y); c.rotate(ang * k); c.scale(k, k)
    c.set_source_rgba(0, 0, 0, 0.35 * alpha); rrect(c, -w / 2 + 10, -h / 2 + 14, w, h, 22); c.fill()
    c.set_source_rgba(*CREAM, alpha); rrect(c, -w / 2, -h / 2, w, h, 22); c.fill()
    c.save(); rrect(c, -w / 2 + 18, -h / 2 + 18, w - 36, h * 0.62, 14); c.clip()
    if stripes:
        for j in range(-12, 12):
            c.set_source_rgba(*(BEE if j % 2 else INK), alpha)
            c.move_to(j * 40, -h); c.line_to(j * 40 + 40, -h); c.line_to(j * 40 + 40 - h * 1.2, h); c.line_to(j * 40 - h * 1.2, h); c.close_path(); c.fill()
    else:
        c.set_source_rgba(*col, alpha); c.paint()
    c.restore()
    text(c, name, 0, h * 0.27, 34, col=INK, alpha=alpha)
    text(c, code, 0, h * 0.27 + 44, 24, col=GREYS, alpha=alpha)
    c.restore()


def cross(c, x, y, r, t, col=IO):
    if t <= 0: return
    k = ease(t / 0.25); c.set_source_rgba(*col, 1); c.set_line_width(22); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(x - r, y - r); c.line_to(x - r + 2 * r * min(1, k * 2), y - r + 2 * r * min(1, k * 2)); c.stroke()
    if k > 0.5:
        kk = (k - 0.5) * 2; c.move_to(x + r, y - r); c.line_to(x + r - 2 * r * kk, y - r + 2 * r * kk); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_BUTT)


def bridge_face(c, x, y, s, t, mood="deadpan", cap=False, blush=False, alpha=1):
    """cartoon face drawn onto the real tower (original drawing): two eyes with heavy deadpan lids, small mouth"""
    c.save(); c.translate(x, y); c.scale(s, s)
    blink = 1.0 if (t % 3.1) > 0.12 else 0.1
    for sx in (-60, 60):
        c.set_source_rgba(1, 1, 1, alpha); c.save(); c.scale(1, blink); c.arc(sx, 0, 40, 0, 2 * math.pi); c.restore(); c.fill()
        c.set_source_rgba(*INK, alpha); c.set_line_width(6); c.save(); c.scale(1, blink); c.arc(sx, 0, 40, 0, 2 * math.pi); c.restore(); c.stroke()
        if blink > 0.5:
            c.arc(sx + 6, 8, 15, 0, 2 * math.pi); c.fill()
            lid = {"deadpan": 0.55, "smug": 0.4, "wide": 0.05}[mood]
            c.set_source_rgba(*IO, alpha)   # lid in bridge colour
            c.rectangle(sx - 44, -44, 88, 88 * lid); c.fill()
            c.set_source_rgba(*INK, alpha); c.move_to(sx - 44, -44 + 88 * lid); c.line_to(sx + 44, -44 + 88 * lid); c.stroke()
    c.set_source_rgba(*INK, alpha); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if mood == "smug":
        c.move_to(-40, 95); c.curve_to(-10, 115, 20, 110, 45, 85); c.stroke()
    elif mood == "wide":
        c.arc(0, 100, 24, 0, 2 * math.pi); c.fill()
    else:
        c.move_to(-35, 100); c.line_to(35, 100); c.stroke()
    if blush:
        c.set_source_rgba(*PINK, 0.55 * alpha)
        for sx in (-95, 95): c.save(); c.translate(sx, 60); c.scale(1.4, 0.8); c.arc(0, 0, 20, 0, 2 * math.pi); c.restore(); c.fill()
    if cap:   # striped pajama night-cap with a pom-pom
        c.save(); c.translate(0, -70)
        c.move_to(-110, 0); c.curve_to(-60, -150, 80, -210, 170, -120); c.line_to(110, 0); c.close_path()
        c.save(); c.clip()
        for j in range(-8, 8):
            c.set_source_rgba(*(CREAM if j % 2 else (0.35, 0.55, 0.95)), alpha); c.rectangle(-200, j * 30, 500, 15); c.fill()
        c.restore()
        c.set_source_rgba(*CREAM, alpha); c.arc(175, -125, 26, 0, 2 * math.pi); c.fill()
        c.set_source_rgba(*CREAM, alpha); rrect(c, -125, -20, 250, 40, 20); c.fill()
        c.restore()
    c.set_line_cap(cairo.LINE_CAP_BUTT); c.restore()


def speech(c, s, x, y, t, size=46, tail=(0, 1)):
    if t <= 0: return
    k = back(min(1, t / 0.25)); w = text_w(c, s, size) + 60; h = size * 1.7
    c.save(); c.translate(x, y); c.scale(k, k)
    c.set_source_rgba(1, 1, 1, 0.96); rrect(c, -w / 2, -h / 2, w, h, h / 2); c.fill()
    c.move_to(-20 + tail[0] * 40, h / 2 - 4); c.line_to(tail[0] * 90, h / 2 + 50); c.line_to(30 + tail[0] * 40, h / 2 - 4); c.fill()
    text(c, s, 0, size * 0.35, size, col=INK); c.restore()


def tag(c, who, role, t, x=70, y=1235, col=IO):
    if t <= 0: return
    k = eout(t / 0.3); x0 = x - (1 - k) * 600
    rw = text_w(c, role, 30) + 40; nw = text_w(c, who, 40) + 44
    c.set_source_rgba(*CREAM, 0.96 * k); rrect(c, x0 + rw - 20, y - 44, nw + 20, 66, 33); c.fill()
    c.set_source_rgba(*col, k); rrect(c, x0, y - 44, rw, 66, 33); c.fill()
    text(c, role, x0 + rw / 2, y + 0, 30, col=WHITE, alpha=k)
    text(c, who, x0 + rw + nw / 2 - 4, y + 2, 40, col=INK, alpha=k)


def HOST(c, t): tag(c, "LAURA", "HOST", t, col=PINK)
def BRIDGE(c, t): tag(c, "THE BRIDGE", "GUEST", t, col=IO)


def sparkles(c, t, n=9, seed=3, col=BEE):
    rng = np.random.default_rng(seed)
    for j in range(n):
        x, y, ph = rng.uniform(80, W - 80), rng.uniform(260, 1150), rng.uniform(0, 6)
        s_ = max(0, math.sin(t * 4 + ph)) * 26
        if s_ < 2: continue
        c.set_source_rgba(*col, 0.9); c.move_to(x, y - s_); c.line_to(x + s_ * 0.25, y - s_ * 0.25); c.line_to(x + s_, y)
        c.line_to(x + s_ * 0.25, y + s_ * 0.25); c.line_to(x, y + s_); c.line_to(x - s_ * 0.25, y + s_ * 0.25); c.line_to(x - s_, y)
        c.line_to(x - s_ * 0.25, y - s_ * 0.25); c.close_path(); c.fill()


def show_plate(c, t, x=W / 2, y=520):
    """'BRIDGE MAKEOVER' TV-show title plate"""
    if t <= 0: return
    k = back(min(1, t / 0.35))
    c.save(); c.translate(x, y); c.rotate(-0.04); c.scale(k, k)
    c.set_source_rgba(0, 0, 0, 0.35); rrect(c, -430, -150, 880, 320, 40); c.fill()
    g = cairo.LinearGradient(0, -160, 0, 160); g.add_color_stop_rgb(0, *PINK); g.add_color_stop_rgb(1, *IO)
    c.set_source(g); rrect(c, -440, -165, 880, 320, 40); c.fill()
    c.set_source_rgba(*CREAM, 1); c.set_line_width(8); rrect(c, -420, -145, 840, 280, 30); c.stroke()
    text(c, "BRIDGE", 0, -40, 110, col=CREAM, stroke=8)
    text(c, "MAKEOVER", 0, 80, 110, col=BEE, stroke=8)
    pill(c, "1930s EDITION", 0, 205, 44, t - 0.3, bgc=INK, fg=CREAM)
    c.restore()


def roller(c, x, y, s, alpha=1):
    """drawn paint roller (original)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgba(*IO, alpha); rrect(c, -90, -40, 180, 80, 30); c.fill()
    c.set_source_rgba(1, 1, 1, 0.25 * alpha); rrect(c, -80, -32, 160, 20, 10); c.fill()
    c.set_source_rgba(*INK, alpha); c.set_line_width(12); c.move_to(90, 0); c.line_to(120, 0); c.line_to(120, 90); c.line_to(0, 110); c.line_to(0, 220); c.stroke()
    c.set_source_rgba(*BEE, alpha); rrect(c, -18, 210, 36, 120, 14); c.fill()
    c.restore()


def paint_streaks(c, y0, y1, seed=5):
    """roller texture inside the paint stroke (keeps the frame edges textured: no flat band)"""
    rng = np.random.default_rng(seed)
    for j in range(40):
        x = rng.uniform(0, W); w = rng.uniform(6, 30); a = rng.uniform(0.08, 0.25)
        c.set_source_rgba(*(INK if j % 3 else CREAM), a); c.rectangle(x, min(y0, y1), w, abs(y1 - y0)); c.fill()


def brush_wipe(c, t, dur, draw_prev, draw_new):
    """International-Orange paint-roller stroke sweeps down; the new scene is revealed behind the paint"""
    k = ease(t / dur)
    if k < 0.5:
        draw_prev()
        y = lerp(-300, H + 300, k * 2)
        c.set_source_rgba(*IO, 1)
        c.move_to(0, -10); c.line_to(W, -10); c.line_to(W, y)
        for j in range(12, -1, -1): c.line_to(j * W / 12, y + 40 * math.sin(j * 1.7) + 30)
        c.close_path(); c.fill(); paint_streaks(c, -10, y)
        roller(c, W * 0.5, y + 60, 2.2)
    else:
        draw_new()
        y = lerp(-300, H + 300, (k - 0.5) * 2)
        c.set_source_rgba(*IO, 1)
        c.move_to(0, H + 10); c.line_to(W, H + 10); c.line_to(W, y)
        for j in range(12, -1, -1): c.line_to(j * W / 12, y - 40 * math.sin(j * 1.3) - 30)
        c.close_path(); c.fill(); paint_streaks(c, y, H + 10)


def counter(t, v0, v1, dur, fmt="{:,}"):
    return fmt.format(int(round(lerp(v0, v1, eout(t / dur))))) if t > 0 else fmt.format(v0)


# ---------------- scenes ----------------
RF = (0.4, 0.42)


def rab(k, z0=1.0, z1=1.1):
    return RAB.kb(k, z0, z1, RF, RF)


def rab_pt(sx, sy, z, ref_z=1.05):
    """screen point measured on rab() at zoom ref_z -> same image point on screen at zoom z (follows Photo.kb maths)"""
    iw, ih = RAB.im.width, RAB.im.height
    def box(zz):
        cw = W * RAB.maxz / zz; ch = H * RAB.maxz / zz
        cx = min(max(RF[0] * iw, cw / 2), iw - cw / 2); cy = min(max(RF[1] * ih, ch / 2), ih - ch / 2)
        return cx - cw / 2, cy - ch / 2, cw, ch
    x0, y0, cw, ch = box(ref_z); px, py = x0 + sx / W * cw, y0 + sy / H * ch
    x1, y1, cw1, ch1 = box(z)
    return (px - x1) / cw1 * W, (py - y1) / ch1 * H


FACE = (472, 760)   # on the south tower, measured on a rab(…) still at zoom 1.05


def face_on(c, z, t, s=0.95, **kw):
    x, y = rab_pt(*FACE, z); bridge_face(c, x, y, s * z / 1.05, t, **kw); return x, y


def s0(c, t, d):   # F hook "The Navy wanted this bridge painted like a bumblebee."
    a = recolor(rab(min(1, t / 4), 1.0, 1.05), "bee", 1.0)
    to_ctx(c, finish(a, t, vign=0.25))
    s_ = back(min(1, (t + 0.5) / 0.3))
    c.save(); c.translate(W / 2, 420); c.scale(s_, s_); c.rotate(-0.03)
    text(c, "THE NAVY WANTED", 0, -40, 84, col=WHITE, stroke=16)
    text(c, "A BUMBLEBEE?!", 0, 90, 128, col=BEE, stroke=18); c.restore()
    TN = wt(0, "navy", 0.2)
    swatch(c, 880, 930, t - TN - 0.6, BEE, "BUMBLEBEE", "NAVY REQUEST", ang=0.12, w=230, h=310, stripes=True)
    pill(c, "GOLDEN GATE BRIDGE", W / 2, 1180, 44, t + 0.6, fg=CREAM)
    source_tag(c, "Photo: Dietmar Rabich / CC BY-SA 4.0 · stripes: illustration", t - 0.4, y=1340, size=20)


def s1(c, t, d):   # M "[sighs] Black and yellow stripes. I'd look like a giant wasp."
    TG = wt(1, "giant", 2.2) - 0.15
    if t < TG:
        k = min(1, t / 3); z = lerp(1.25, 1.32, ease(k))
        a = recolor(rab(k, 1.25, 1.32), "bee", 1.0)
        to_ctx(c, finish(a, t, vign=0.25))
        fx, fy = face_on(c, z, t, mood="deadpan")
        speech(c, "*sigh*", fx + 250, fy - 190, t - 0.05, size=44, tail=(-1, 1))
        pill(c, "BLACK + YELLOW STRIPES", W / 2, 1160, 48, t - wt(1, "black", 0.1), fg=BEE)
    else:
        tt = t - TG
        a = WASP.kb(min(1, tt / 2), 1.1, 1.3, (0.4, 0.45), (0.33, 0.45)); to_ctx(c, finish(a, t, vign=0.25))
        stamp(c, "GIANT WASP", W / 2, 470, tt, col=BEE, size=120, ang=0.05)
        source_tag(c, "Photo: ClickerHappy / Pixabay", tt - 0.3, y=1340, size=20)
    BRIDGE(c, t + 0.6)


def s2(c, t, d):   # F "Welcome to Bridge Makeover, 1930s edition! Stripes help ships spot you in fog."
    TS = wt(2, "stripes", 3.9) - 0.15
    if t < TS:
        a = BUILD.kb(min(1, t / TS), 1.6, 1.7, (0.5, 0.24), (0.5, 0.22)); to_ctx(c, finish(a, t, vign=0.3, archival=False))
        c.set_source_rgba(*NAVYG, 0.25); c.paint()
        show_plate(c, t - wt(2, "bridge", 0.8) + 0.2, y=560)
        sparkles(c, t)
        source_tag(c, "Photo: Rijksmuseum (CC0), 1930s, bridge under construction", t - 0.3, y=1340, size=20)
    else:
        tt = t - TS
        to_ctx(c, clipframe(FOG, tt + 0.3))
        pill(c, "SHIPS + FOG", W / 2, 420, 70, tt, fg=CREAM)
        if t > wt(2, "spot", 4.6): pill(c, "= SEE THE STRIPES", W / 2, 540, 56, t - wt(2, "spot", 4.6), fg=BEE)
        source_tag(c, "Video: Nature-Stock-Footage / Pixabay", tt - 0.3, y=1340, size=20)
    HOST(c, t + 0.6)


def s3(c, t, d):   # M "[sarcastic] Great. What's option two?"
    a = recolor(rab(0, 1.3, 1.3), "bee", 1.0); to_ctx(c, finish(a, t, vign=0.3))
    c.set_source_rgba(*NAVYG, 0.25); c.paint()
    fx, fy = face_on(c, 1.3, t, mood="deadpan")
    speech(c, "GREAT.", fx + 250, fy - 190, t - 0.05, size=48, tail=(-1, 1))
    swatch(c, 830, 1060, t, BEE, "OPTION 1", "STRIPES", ang=-0.1, stripes=True, w=250, h=350)
    cross(c, 830, 1010, 90, t - 0.35)
    TO = wt(3, "option", 1.0) - 0.1
    pill(c, "OPTION TWO?", W / 2, 400, 70, t - TO, fg=BEE)
    BRIDGE(c, t + 1)
    source_tag(c, "Photo: Dietmar Rabich / CC BY-SA 4.0", t - 0.3, y=1340, size=20)


def s4(c, t, d):   # F "Plain grey steel!"
    k = ease(t / 0.6)
    a = recolor(rab(0, 1.3, 1.3), "grey", 1.0, sweep=lerp(-100, W + 200, k))
    to_ctx(c, finish(a, t, vign=0.3))
    if k < 1: roller(c, lerp(-100, W + 200, k), 900, 1.4)
    swatch(c, 760, 1040, t - 0.2, GREYS, "OPTION 2", "PLAIN GREY", ang=0.08)
    HOST(c, t + 1)
    source_tag(c, "Photo: Dietmar Rabich / CC BY-SA 4.0 · grey: illustration", t - 0.3, y=1340, size=20)


def s5(c, t, d):   # M "[deadpan] I'm a bridge, not a filing cabinet."
    TF = wt(5, "filing", 1.7) - 0.25
    if t < TF:
        a = recolor(rab(0, 1.3, 1.3), "grey", 1.0); to_ctx(c, finish(a, t, vign=0.3))
        fx, fy = face_on(c, 1.3, t, mood="deadpan")
        speech(c, "I'M A BRIDGE.", fx + 250, fy - 190, t - 0.1, size=44, tail=(-1, 1))
        source_tag(c, "Photo: Dietmar Rabich / CC BY-SA 4.0", t - 0.3, y=1340, size=20)
    else:
        tt = t - TF
        a = DRAWER.kb(min(1, tt / 2), 1.1, 1.25, (0.45, 0.6), (0.45, 0.62)); to_ctx(c, finish(a, t, vign=0.25))
        stamp(c, "NOT A FILING CABINET", W / 2, 470, tt, col=IO, size=74, ang=-0.05)
        source_tag(c, "Photo: danieltibi / Pixabay", tt - 0.3, y=1340, size=20)
    BRIDGE(c, t + 1)


def s6(c, t, d):   # F "Then your steel arrived wearing a reddish-orange primer. Basically... pajamas."
    TR = wt(6, "reddish", 1.9) - 0.2; TB = wt(6, "basically", 3.27) - 0.1; TP = wt(6, "pajamas", 4.1) - 0.2
    if t < TB:
        a = TRUSS.kb(min(1, t / TB), 1.0, 1.15, (0.35, 0.5), (0.45, 0.5))
        if t > TR:   # the grey archival steel takes on the primer colour, left to right
            kx = lerp(-100, W + 300, ease((t - TR) / 0.8))
            lum = a.mean(2, keepdims=True)
            prim = lum * np.array([1.25, 0.55, 0.32], np.float32)
            m = np.clip((kx - _XX) / 80, 0, 1)[..., None] * 0.85
            a = a * (1 - m) + prim * m
        to_ctx(c, finish(a, t, vign=0.3))
        pill(c, "1930s STEEL ARRIVES", W / 2, 400, 60, t + 0.2, fg=CREAM)
        if t > TR: swatch(c, 800, 1030, t - TR, hexc("B5462B"), "RED LEAD PRIMER", "UNDERCOAT", ang=0.08)
        source_tag(c, "Photo: Jet Lowe, HAER (PD) · primer tint: illustration", t - 0.3, y=1340, size=20)
    else:
        tt = t - TB
        a = rab(0, 1.3, 1.3); to_ctx(c, finish(a, t, vign=0.3))
        face_on(c, 1.3, t, mood="wide" if t < TP else "deadpan", cap=t > TP, blush=t > TP)
        if t > TP: stamp(c, "PAJAMAS", W / 2, 1050, t - TP, col=PINK, size=110, ang=0.06)
        source_tag(c, "Photo: Dietmar Rabich / CC BY-SA 4.0", tt - 0.3, y=1340, size=20)
    HOST(c, t + 1)


def s7(c, t, d):   # F "Architect Irving Morrow loved it. It matches the hills, and pops against the sea and sky."
    TH = wt(7, "hills", 3.0) - 0.2; TP = wt(7, "pops", 3.7) - 0.15; TL = wt(7, "loved", 1.1) - 0.1
    a = SUNSET.kb(min(1, t / d), 1.0, 1.12, (0.5, 0.55), (0.55, 0.55)); to_ctx(c, finish(a, t, vign=0.25))
    pill(c, "ARCHITECT IRVING MORROW", W / 2, 380, 52, t + 0.2, fg=CREAM)
    if t > TL: stamp(c, "KEEP IT!", W / 2, 500, t - TL, col=IO, size=90, ang=-0.05)
    if t > TH:   # eyedropper samples the hills -> swatch
        k = ease((t - TH) / 0.5)
        x, y = lerp(W + 100, 260, k), lerp(600, 900, k)
        c.set_source_rgba(*INK, 1); c.set_line_width(14); c.move_to(x, y); c.line_to(x + 120, y - 120); c.stroke()
        c.set_source_rgba(*CREAM, 1); c.arc(x + 140, y - 140, 34, 0, 2 * math.pi); c.fill()
        c.set_source_rgba(*IO, 1); c.arc(x, y, 14, 0, 2 * math.pi); c.fill()
        pill(c, "MATCHES THE HILLS", 300, 1000, 40, t - TH - 0.3, fg=BEE)
    if t > TP:
        swatch(c, 800, 980, t - TP, IO, "INT'L ORANGE", "SEA + SKY POP", ang=0.1)
    HOST(c, t + 1)
    source_tag(c, "Photo: crispy-fotografie / Pixabay", t - 0.3, y=1340, size=20)


def s8(c, t, d):   # M "[laughs] So my famous look... is my pajamas."
    k = min(1, t / d); a = rab(k, 1.3, 1.4); to_ctx(c, finish(a, t, vign=0.3))
    TP = wt(8, "pajamas", 2.4) - 0.2
    fx, fy = face_on(c, lerp(1.3, 1.4, ease(k)), t, mood="smug", cap=True, blush=t > TP)
    speech(c, "HA!", fx + 250, fy - 190, t - 0.05, size=56, tail=(-1, 1))
    pill(c, "MY FAMOUS LOOK...", W / 2, 1000, 60, t - wt(8, "famous", 0.2), fg=CREAM)
    if t > TP: stamp(c, "= MY PAJAMAS", W / 2, 1130, t - TP, col=PINK, size=80, ang=0.04)
    BRIDGE(c, t + 1)
    source_tag(c, "Photo: Dietmar Rabich / CC BY-SA 4.0", t - 0.3, y=1340, size=20)


def s9(c, t, d):   # F "International Orange! And nearly thirty painters keep touching it up."
    TN = wt(9, "nearly", 2.28) - 0.1
    a = TOWER.kb(min(1, t / d), 1.0, 1.15, (0.5, 0.5), (0.5, 0.42)); to_ctx(c, finish(a, t, vign=0.25))
    pill(c, "INTERNATIONAL ORANGE", W / 2, 400, 66, t + 0.2, bgc=IO, fg=CREAM)
    if t > TN:
        n = int(counter(t - TN, 0, 30, 0.9))
        pill(c, f"~{n} PAINTERS", W / 2, 540, 76, t - TN, fg=BEE)
        for j in range(min(n, 30) // 3):
            x = 150 + (j % 5) * 195; y = 820 + (j // 5) * 250
            roller(c, x, y, 0.55 * back(min(1, (t - TN - j * 0.06) / 0.25)) if t - TN - j * 0.06 > 0 else 0.001)
    HOST(c, t + 1)
    source_tag(c, "Photo: Jet Lowe, HAER (PD) · goldengate.org: 28 painters + 5 laborers", t - 0.3, y=1340, size=19)


def s10(c, t, d):  # M "[curious] End to end, every year?"
    to_ctx(c, clipframe(WIDE, t + 0.5))
    k = min(1, t / 1.6)
    c.set_source_rgba(*INK, 0.85); rrect(c, 120, 820, 840, 170, 30); c.fill()
    text(c, "REPAINT END TO END", W / 2, 880, 44, col=WHITE)
    c.set_source_rgba(1, 1, 1, 0.2); rrect(c, 160, 910, 760, 46, 23); c.fill()
    c.set_source_rgba(*IO, 1); rrect(c, 160, 910, max(46, 760 * k), 46, 23); c.fill()
    text(c, f"{int(k * 100)}%", W / 2, 950, 34, col=CREAM)
    if t > wt(10, "every", 1.18) - 0.1: pill(c, "EVERY YEAR?", W / 2, 420, 76, t - wt(10, "every", 1.18) + 0.1, fg=BEE)
    BRIDGE(c, t + 1)
    source_tag(c, "Video: jdwork / Pixabay", t - 0.3, y=1340, size=20)


def s11(c, t, d):  # F "Myth! They just chase the rust, all year round."
    TC = wt(11, "chase", 1.06) - 0.1
    a = RUST.kb(min(1, t / d), 1.0, 1.15, (0.5, 0.5), (0.55, 0.45)); to_ctx(c, finish(a, t, vign=0.25))
    stamp(c, "MYTH!", W / 2, 440, t - 0.05, col=IO, size=140, ang=-0.07)
    if t > TC:   # rust spots pop up and get painted over
        rng = np.random.default_rng(11)
        for j in range(7):
            x, y = rng.uniform(170, 910), rng.uniform(700, 1180); t0 = TC + j * 0.22
            if t < t0: continue
            tt = t - t0
            if tt < 0.35:
                c.set_source_rgba(*BEE, 1); c.set_line_width(8); c.arc(x, y, 60 * back(min(1, tt / 0.2)), 0, 2 * math.pi); c.stroke()
            else:
                c.set_source_rgba(*IO, 1); c.arc(x, y, 62, 0, 2 * math.pi); c.fill()
                c.set_source_rgba(1, 1, 1, 0.3); c.arc(x - 18, y - 18, 16, 0, 2 * math.pi); c.fill()
        pill(c, "SPOT THE RUST. PAINT IT. REPEAT.", W / 2, 600, 44, t - TC, fg=CREAM)
    HOST(c, t + 1)
    source_tag(c, "Photo: garten-gg / Pixabay · goldengate.org: painted continuously", t - 0.3, y=1340, size=19)


def s12(c, t, d):  # M "[deadpan] Wonder review: me. Five stars. Stripes... zero."
    to_ctx(c, clipframe(WIDE2, t))
    c.set_source_rgba(*NAVYG, 0.25); c.paint()
    c.set_source_rgba(*CREAM, 0.96); rrect(c, 100, 330, 880, 600, 40); c.fill()
    c.set_source_rgba(*IO, 1); rrect(c, 100, 330, 880, 110, 40); c.fill(); c.rectangle(100, 400, 880, 40); c.fill()
    text(c, "WONDER REVIEW", W / 2, 408, 60, col=WHITE)
    TM = wt(12, "me", 1.2) - 0.1; TF = wt(12, "five", 1.42) - 0.1; TS = wt(12, "stripes", 2.97) - 0.1; TZ = wt(12, "zero", 3.83) - 0.1
    if t > TM: text(c, "Golden Gate Bridge (by itself)", W / 2, 530, 44, col=INK, alpha=ease((t - TM) / 0.2))
    stars(c, W / 2, 640, 5, TF, t, r=52, gap=124)
    if t > TS:
        swatch(c, 320, 800, t - TS, BEE, "STRIPES", "", w=180, h=200, stripes=True)
    if t > TZ: stamp(c, "0 / 10", 690, 790, t - TZ, col=IO, size=80, ang=-0.06)
    BRIDGE(c, t + 1)
    source_tag(c, "Video: jdwork / Pixabay", t - 0.3, y=1340, size=20)


def dam_hole(c, x, y, s, t, alpha=1):
    """original drawing: a concrete arch dam with water pouring over, and a deep hole dug under the waterfall (teaser 015)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgba(0.16, 0.35, 0.55, alpha); c.rectangle(-420, -260, 300, 160); c.fill()   # reservoir
    c.set_source_rgba(0.75, 0.74, 0.7, alpha); c.move_to(-130, -280); c.line_to(-60, -280); c.line_to(20, 40); c.line_to(-130, 40); c.close_path(); c.fill()
    c.set_source_rgba(0.45, 0.32, 0.22, alpha); c.rectangle(-420, 40, 840, 260); c.fill()     # rock
    # the hole
    c.set_source_rgba(0.08, 0.12, 0.2, alpha); c.move_to(60, 40); c.curve_to(80, 260, 300, 260, 320, 40); c.close_path(); c.fill()
    # waterfall
    for j in range(6):
        ph = (t * 3 + j * 0.4) % 1
        c.set_source_rgba(0.6, 0.85, 1, alpha * 0.8); c.set_line_width(14)
        c.move_to(-60 + j * 6, -270); c.curve_to(80, -250, 150, -100, 170 + j * 10, 60 + 120 * ph); c.stroke()
    c.set_source_rgba(*BEE, alpha); c.set_line_width(6); c.set_dash([16, 10])
    c.move_to(350, 40); c.line_to(350, 220); c.stroke(); c.set_dash([])
    text(c, "80 m", 395, 150, 40, col=BEE, alpha=alpha)
    c.restore()


def s13(c, t, d):  # F "Follow How On Earth for more... next: the dam that dug itself an eighty-metre hole!"
    to_ctx(c, clipframe(WIDE, t + 3.5))
    TN = wt(13, "next", 2.0) - 0.1; TH = wt(13, "hole", 4.7) - 0.3
    if t > 0.05:
        k = back(min(1, t / 0.35))
        c.save(); c.translate(W / 2, 420); c.scale(k, k)
        c.set_source_rgba(*IO, 0.95); rrect(c, -420, -110, 840, 220, 40); c.fill()
        text(c, "FOLLOW", 0, -10, 96, col=CREAM); text(c, "HOW ON EARTH", 0, 70, 50, col=BEE); c.restore()
    if t > TN:
        pill(c, "NEXT:", W / 2, 720, 56, t - TN, fg=BEE)
        a_ = ease((t - TN) / 0.3)
        c.set_source_rgba(*INK, 0.7 * a_); rrect(c, 110, 790, 860, 420, 30); c.fill()
        dam_hole(c, W / 2, 980, 0.95 * back(min(1, (t - TN) / 0.4)), t)
    if t > TH: stamp(c, "A HOLE?!", 800, 860, t - TH, col=BEE, size=60, ang=0.1)
    source_tag(c, "Video: jdwork / Pixabay · dam: illustration", t - 0.3, y=1340, size=20)


def s_end(c, t, d):
    a = recolor(rab(1.0, 1.0, 1.0), "bee", 0.0); to_ctx(c, finish(a, t + 3, vign=0.3))
    c.set_source_rgba(*NAVYG, 0.4); c.paint()
    end_card_logo(c, t, W / 2, 600, 220, LOGO)
    k = back(min(1, (t + 0.4) / 0.35))
    c.save(); c.translate(W / 2, 1010); c.scale(k, k)
    c.set_source_rgba(*CREAM, 0.97); rrect(c, -440, -120, 880, 250, 36); c.fill()
    c.set_source_rgba(*IO, 1); c.set_line_width(10); rrect(c, -425, -105, 850, 220, 28); c.stroke()
    text(c, "FOLLOW HOW ON EARTH", 0, -15, 62, col=IO)
    text(c, "NEXT: THE DAM'S 80-METRE HOLE", 0, 62, 40, col=INK)
    c.restore()


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s_end]
assert len(SCENES) == len(STARTS), (len(SCENES), len(STARTS))
NO_WIPE = (4, 9, 11, 14)     # 4 has its own roller sweep; 9/11/end cut hard on the punch
WIPE = 0.34


def frame(c, gt, surf):
    i = max(j for j in range(len(STARTS)) if STARTS[j] <= gt + 1e-9)
    t = gt - STARTS[i]; d = DURS[i]
    c.set_source_rgb(*NAVYG); c.paint()
    if i > 0 and i not in NO_WIPE and i % 2 == 0 and t < WIPE:   # paint-roller wipe on every other cut
        brush_wipe(c, t, WIPE, lambda: SCENES[i - 1](c, DURS[i - 1] + t, DURS[i - 1]), lambda: SCENES[i](c, t, d))
    else:
        SCENES[i](c, t, d)
    badge(c, gt)
    if i < len(meta):
        captions(c, meta[i]["cap"], meta[i]["dur"], t, speaker=meta[i].get("speaker"), words=meta[i].get("words"))


def events():
    s = STARTS
    ev = [("boom", 0.05), ("buzz", wt(0, "bumblebee", 2.2) - 0.1), ("pop", 0.1)]
    ev += [("whoosh", x - 0.05) for k, x in enumerate(s[1:], 1) if k % 2 == 0 and k not in NO_WIPE]
    ev += [("pop", s[1] + 0.1), ("buzz", s[1] + wt(1, "giant", 2.2)), ("thunk", s[1] + wt(1, "wasp", 2.5))]
    ev += [("ding", s[2] + wt(2, "bridge", 0.8)), ("pop", s[2] + wt(2, "stripes", 3.9))]
    ev += [("pop", s[3] + 0.1), ("thunk", s[3] + 0.4)]
    ev += [("whoosh", s[4] + 0.05), ("pop", s[4] + 0.3)]
    ev += [("scratch", s[5] + wt(5, "filing", 1.7) - 0.25), ("thunk", s[5] + wt(5, "filing", 1.7))]
    ev += [("pop", s[6] + wt(6, "reddish", 1.9)), ("trombone", s[6] + wt(6, "pajamas", 4.1) - 0.1)]
    ev += [("ding", s[7] + wt(7, "loved", 1.1)), ("pop", s[7] + wt(7, "hills", 3.0)), ("pop", s[7] + wt(7, "pops", 3.7))]
    ev += [("pop", s[8] + wt(8, "pajamas", 2.4))]
    ev += [("ding", s[9] + 0.1)] + [("tick", s[9] + wt(9, "nearly", 2.28) + 0.09 * k) for k in range(9)]
    ev += [("tick", s[10] + 0.2 + 0.15 * k) for k in range(8)]
    ev += [("thunk", s[11] + 0.05)] + [("pop", s[11] + wt(11, "chase", 1.06) + 0.22 * k + 0.35) for k in range(7)]
    ev += [("pop", s[12] + wt(12, "five", 1.42) + 0.12 * k) for k in range(5)] + [("trombone", s[12] + wt(12, "zero", 3.83) - 0.1)]
    ev += [("pop", s[13] + 0.05), ("ding", s[13] + wt(13, "next", 2.0)), ("boom", s[13] + wt(13, "hole", 4.7) - 0.2)]
    ev += [("outro", s[14] - 0.1), ("pop", s[14] + 0.4)]
    return ev


if __name__ == "__main__":
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    if sys.argv[1] == "stills":
        for x in sys.argv[3:]:
            frame(c, float(x), surf); surf.write_to_png(f"{sys.argv[2]}_{x}.png")
    elif sys.argv[1] == "beats":
        for i in range(len(STARTS)): print(i, round(STARTS[i], 2), round(DURS[i], 2), meta[i]["cap"] if i < len(meta) else "END")
    else:
        json.dump({"total": TOTAL, "events": events(), "music_style": "swing", "music_fade": 2.6}, open("events.json", "w"))
        a, b = (int(v) for v in sys.argv[2:4]) if len(sys.argv) > 3 else (0, int(math.ceil(TOTAL * FPS)))
        out = sys.argv[4] if len(sys.argv) > 4 else "video.mp4"
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for f in range(a, b):
            frame(c, f / FPS, surf); p.stdin.write(surf.get_data())
        p.stdin.close(); p.wait(); print("frames", a, b, "total", TOTAL)

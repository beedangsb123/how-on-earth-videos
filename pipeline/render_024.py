"""Video 024 — 7 WONDERS #5/7: the Taj Mahal, Agra (teased in 023: "the towers built to fall the other way").
Posts Sun 13 Dec 2026 10:00 Sydney (US evening). FIRST SPICY VIDEO (Bidhan 2026-12-11: dating / fashion / title parodies,
cheeky never sexual). "These towers are crooked... on purpose!"
Facts: Smithsonian "Eight secrets of the Taj Mahal" (the minarets look upright but lean outward, so in a disaster like an
earthquake they would crumble away from the main crypt; the monument appears to shrink as you walk toward it from the gate;
built 1632-1647); Mental Floss "15 facts" (architect Ustad Ahmad Lahauri tilted the towers slightly so they would fall away
from the rest of the Taj).
Respect: the spice sits on the building's look and the reactor's OWN dating life — never on Shah Jahan, Mumtaz, the deceased
or faith; the tomb is only named as the thing the towers protect.
Structure NEW: "SWIPE-RIGHT REVIEW" — fact-first hook, then a friend (DEV, M, Eric) pitches the Taj like a dating-app match
to MIA (F, Jessica), whose love life supplies the jokes; ends on a profile card -> swipe right -> MATCHED.
NEW LOOK v21 "swipe right": coral/rose UI, a match-card bug, a full-bleed zoom on the real minaret with a plumb line vs its
outward tilt, a fashion swatch strip "FIFTY SHADES OF WHITE MARBLE" (our own title parody, plain Poppins type), a spirit
level, all four minarets on the real photo with outward arrows + a ghost tower toppling AWAY from the dome, a chat with a
"Seen" ex, a gate walk where the Taj shrinks, a heart that shrinks as it gets closer, a profile card built word by word,
a card-swipe transition (the old scene is flicked off like a profile card), MATCHED screen with heart confetti.
No faces (PLAYBOOK 2026-12-06): colour-coded captions + name tags. Sound: new audio2 "match" + "swipe"; music "sufi".
usage (work dir with meta.json, media/):  python render_024.py stills <prefix> t1 t2 ... | beats | full [a b out]"""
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
INK = hexc("1A1420"); CORAL = hexc("FF5A7A"); ROSE = hexc("FFB3C4"); GOLDY = hexc("FFD166"); MINT = hexc("3DDC97")
MARBLE = hexc("F4F1EC"); SKYB = hexc("4FA3FF"); RED = hexc("E5484D"); GREY = hexc("8A8F9C")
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


FRONT = Photo(M("pixabay_photo_866692"), maxz=1.3)    # wiganparky0 / Pixabay (whole front, all 4 minarets)
REFL = Photo(M("pixabay_photo_5519945"), maxz=1.3)    # RuthiesArtCreations / Pixabay (portrait, reflection pool)
SUNSET = Photo(M("pixabay_photo_4051753"), maxz=1.3)  # enjoytheworld / Pixabay (sunset, big minarets)
TREES = Photo(M("pixabay_photo_4109110"), maxz=1.3)   # Ma_Frank / Pixabay
GATE = Photo(M("pixabay_photo_383033"), maxz=1.3)     # sarangib / Pixabay (the great gate, Darwaza-i-Rauza)
POOL = Photo(M("pixabay_photo_4608641"), maxz=1.3)    # BituDas / Pixabay (from the gate axis, pool + gardens)
MIST = Photo(M("pixabay_photo_368"), maxz=1.3)        # Simon / Pixabay (misty sunrise)
RIVER = Photo(M("pixabay_photo_6698669"), maxz=1.3)   # UlisesRomero / Pixabay (from Mehtab Bagh)
MARB = Photo(M("pixabay_photo_4700915"), maxz=1.3)    # 194qq / Pixabay (white marble texture)
PETRA = Photo(M("pixabay_photo_4351361"), maxz=1.3)   # dimitrisvetsikas1969 / Pixabay (Petra Treasury, teaser)

# real minaret positions on wiganparky0 866692 (fractions of the photo): x, top y, base y
MIN = [(0.128, 0.235, 0.72), (0.217, 0.37, 0.72), (0.768, 0.37, 0.72), (0.857, 0.235, 0.72)]
DOME = (0.49, 0.30)

flat.use_speaker_colours(engine, {"M": ("DEV", "the matchmaker", GOLDY), "F": ("MIA", "swiping", CORAL)})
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


# ---------------- shared graphics ----------------
stamp = flat.stamp


def pill(c, s, x, y, size, t, bgc=INK, fg=GOLDY, alpha=0.92):
    flat.pill(c, s, x, y, size, t, bgc=bgc, fg=fg, alpha=alpha)


def heart(c, x, y, s, col=CORAL, alpha=1.0):
    c.save(); c.translate(x, y); c.scale(s, s); c.set_source_rgba(*col, alpha)
    c.move_to(0, 30); c.curve_to(-60, -10, -40, -60, 0, -30); c.curve_to(40, -60, 60, -10, 0, 30); c.close_path(); c.fill(); c.restore()


def flag_icon(c, x, y, s, col=RED):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgb(*hexc("3A3A44")); c.rectangle(-4, -50, 8, 100); c.fill()
    c.set_source_rgb(*col); c.move_to(4, -50); c.curve_to(30, -60, 40, -36, 64, -44); c.line_to(64, -6); c.curve_to(40, 2, 30, -22, 4, -12); c.close_path(); c.fill()
    c.restore()


def match_bug(c, gt):
    """series bug in the dating-app look: rounded card with a heart, '7 WONDERS · 5/7 · AGRA'"""
    c.save(); c.translate(56, 280)
    c.set_source_rgba(*INK, 0.88); rrect(c, 0, 0, 640, 64, 32); c.fill()
    g = cairo.LinearGradient(10, 0, 250, 0); g.add_color_stop_rgb(0, *CORAL); g.add_color_stop_rgb(1, *hexc("FF8A5B"))
    c.set_source(g); rrect(c, 8, 8, 240, 48, 24); c.fill()
    heart(c, 40, 34, 0.32 + 0.03 * math.sin(gt * 6), col=WHITE)
    text(c, "SWIPE CHECK", 150, 42, 24, col=WHITE)
    text(c, "7 WONDERS · 5/7 · AGRA", 445, 43, 26, col=WHITE)
    c.restore()


def notif(c, t, x, y, title, body, icon="!", icol=CORAL):
    if t <= 0: return
    k = eout(min(1, t / 0.3)); yy = lerp(y - 300, y, k)
    c.save(); c.translate(x, yy)
    c.set_source_rgba(0, 0, 0, 0.35); rrect(c, -440 + 8, -100 + 12, 880, 230, 40); c.fill()
    c.set_source_rgba(0.98, 0.97, 0.98, 0.98); rrect(c, -440, -100, 880, 230, 40); c.fill()
    c.set_source_rgb(*icol); rrect(c, -410, -72, 70, 70, 18); c.fill()
    if icon == "heart": heart(c, -375, -34, 0.5, col=WHITE)
    else: text(c, icon, -375, -22, 48, col=WHITE)
    text(c, title, -320, -28, 36, col=INK, align="left")
    text(c, body[0], -410, 50, 32, col=hexc("3A3F4C"), align="left")
    if len(body) > 1: text(c, body[1], -410, 96, 30, col=hexc("6A6F7C"), align="left")
    c.restore()


def plumb(c, x, y0, y1, t, tilt=34, col=GOLDY):
    """dashed white plumb line straight down + a gold line along the tower's (exaggerated) outward lean"""
    if t <= 0: return
    k = eout(min(1, t / 0.45))
    c.save(); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_source_rgba(1, 1, 1, 0.95); c.set_line_width(6); c.set_dash([22, 16])
    c.move_to(x, y1); c.line_to(x, lerp(y1, y0, k)); c.stroke(); c.set_dash([])
    if t > 0.3:
        k2 = eout(min(1, (t - 0.3) / 0.45))
        c.set_source_rgba(0, 0, 0, 0.35); c.set_line_width(16); c.move_to(x, y1); c.line_to(x + tilt * k2, lerp(y1, y0, k2)); c.stroke()
        c.set_source_rgb(*col); c.set_line_width(10); c.move_to(x, y1); c.line_to(x + tilt * k2, lerp(y1, y0, k2)); c.stroke()
        # angle arc between the two lines
        r = 150; a0 = -math.pi / 2; a1 = a0 + math.atan2(tilt, y1 - y0) * k2
        c.set_line_width(5); c.arc(x, y1, r, min(a0, a1), max(a0, a1)); c.stroke()
    c.restore()


def outward_arrows(c, pts, t, size=1.0):
    """arrows from each minaret top pointing away from the dome (pts: list of (x, y, dir))"""
    if t <= 0: return
    k = eout(min(1, t / 0.45))
    c.save(); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for x, y, sg in pts:
        L = 90 * size * k; x1 = x + sg * L; y1 = y - 0.25 * L
        for wdt, col in ((16, (0, 0, 0)), (9, GOLDY)):
            c.set_source_rgba(*col, 0.4 if col == (0, 0, 0) else 1); c.set_line_width(wdt)
            c.move_to(x, y); c.line_to(x1, y1); c.stroke()
            c.move_to(x1 - sg * 26, y1 - 16); c.line_to(x1, y1); c.line_to(x1 - sg * 18, y1 + 24); c.stroke()
    c.restore()


def ghost_tower(c, bx, by, h, w, ang, alpha=0.85):
    """drawn minaret silhouette (marble white, 3 balconies, chhatri cap) rotated about its base by ang (rad, + = right)"""
    c.save(); c.translate(bx, by); c.rotate(ang)
    c.set_source_rgba(*MARBLE, alpha); c.move_to(-w / 2, 0); c.line_to(-w * 0.4, -h); c.line_to(w * 0.4, -h); c.line_to(w / 2, 0); c.close_path(); c.fill()
    c.set_source_rgba(0.55, 0.55, 0.6, alpha)
    for u in (0.3, 0.6, 0.88): rrect(c, -w * 0.62, -h * u - 6, w * 1.24, 12, 5); c.fill()
    c.set_source_rgba(*MARBLE, alpha); c.arc(0, -h - w * 0.35, w * 0.42, math.pi, 2 * math.pi); c.fill()
    c.set_source_rgba(0.3, 0.3, 0.35, alpha * 0.6); c.set_line_width(3)
    c.move_to(-w / 2, 0); c.line_to(-w * 0.4, -h); c.line_to(w * 0.4, -h); c.line_to(w / 2, 0); c.stroke()
    c.restore()


def swatches(c, t, gt):
    """fashion paint-chip strip: five whites, each a 'shade' of marble"""
    names = ["IVORY", "PEARL", "MILK", "SNOW", "MAKRANA"]
    cols = ["F6EFE1", "EEEAE4", "FBFAF6", "F2F5F8", "E9E4DA"]
    for j, (nm, cl) in enumerate(zip(names, cols)):
        tt = t - 0.09 * j
        if tt <= 0: continue
        k = back(min(1, tt / 0.3)); x = 140 + j * 200; y = 860 + 18 * math.sin(gt * 2 + j)
        c.save(); c.translate(x, y); c.rotate(-0.06 + 0.03 * j); c.scale(k, k)
        c.set_source_rgba(0, 0, 0, 0.3); rrect(c, -82 + 6, -150 + 10, 164, 300, 14); c.fill()
        c.set_source_rgb(*WHITE); rrect(c, -82, -150, 164, 300, 14); c.fill()
        c.set_source_rgb(*hexc(cl)); rrect(c, -70, -138, 140, 200, 8); c.fill()
        c.set_source_rgba(0, 0, 0, 0.06)
        for q in range(4): c.move_to(-70, -120 + q * 50); c.curve_to(-20, -100 + q * 40, 20, -140 + q * 50, 70, -110 + q * 45); c.set_line_width(2); c.stroke()
        text(c, nm, 0, 100, 24, col=INK); text(c, f"No. {j + 1}", 0, 132, 20, col=GREY)
        c.restore()


def spirit_level(c, x, y, t, gt, off=1.0):
    if t <= 0: return
    k = back(min(1, t / 0.3)); c.save(); c.translate(x, y); c.scale(k, k); c.rotate(-0.04)
    c.set_source_rgba(0, 0, 0, 0.35); rrect(c, -330 + 8, -60 + 10, 660, 120, 24); c.fill()
    c.set_source_rgb(*GOLDY); rrect(c, -330, -60, 660, 120, 24); c.fill()
    c.set_source_rgb(*hexc("C9F2D2")); rrect(c, -160, -32, 320, 64, 32); c.fill()
    c.set_source_rgb(*INK); c.set_line_width(4)
    for xx in (-40, 40): c.move_to(xx, -32); c.line_to(xx, 32); c.stroke()
    bx = lerp(0, 110, eout(min(1, t / 0.8)) * off) + 4 * math.sin(gt * 9)
    c.set_source_rgba(1, 1, 1, 0.95); c.arc(bx, 0, 24, 0, 2 * math.pi); c.fill()
    text(c, "NOT LEVEL", -250, 14, 30, col=INK); text(c, "EVER", 250, 14, 30, col=INK)
    c.restore()


def phone(c, x, y, w, h, t):
    """generic phone frame (our own drawing — no real app's UI); returns the screen rect"""
    k = back(min(1, t / 0.3)) if t < 0.3 else 1.0
    c.save(); c.translate(x, y); c.scale(k, k)
    c.set_source_rgba(0, 0, 0, 0.4); rrect(c, -w / 2 + 12, -h / 2 + 16, w, h, 60); c.fill()
    c.set_source_rgb(*hexc("15131A")); rrect(c, -w / 2, -h / 2, w, h, 60); c.fill()
    c.set_source_rgb(*hexc("FDF7F9")); rrect(c, -w / 2 + 18, -h / 2 + 18, w - 36, h - 36, 46); c.fill()
    c.set_source_rgb(*hexc("15131A")); rrect(c, -60, -h / 2 + 30, 120, 26, 13); c.fill()
    c.restore()
    return k


def bubble(c, s, x, y, t, mine=True, size=36):
    if t <= 0: return
    k = back(min(1, t / 0.25)); w = text_w(c, s, size) + 60; h = size * 1.9
    c.save(); c.translate(x, y); c.scale(k, k)
    x0 = -w if mine else 0
    c.set_source_rgb(*(CORAL if mine else hexc("E7E3EA"))); rrect(c, x0, -h / 2, w, h, h / 2); c.fill()
    text(c, s, x0 + w / 2, size * 0.35, size, col=WHITE if mine else INK)
    c.restore()


def profile_card(c, t, gt, x=W / 2, y=860, ang=0.0, dx=0.0, fill=(1, 1, 1, 1), bio=()):
    """dating-profile card (our own design): the real portrait photo, name, bio chips, X / heart buttons"""
    w, h = 820, 1000
    c.save(); c.translate(x + dx, y); c.rotate(ang)
    c.set_source_rgba(0, 0, 0, 0.35); rrect(c, -w / 2 + 12, -h / 2 + 18, w, h, 44); c.fill()
    c.set_source_rgb(*WHITE); rrect(c, -w / 2, -h / 2, w, h, 44); c.fill()
    c.save(); rrect(c, -w / 2 + 16, -h / 2 + 16, w - 32, h - 230, 32); c.clip()
    c.set_source_surface(_card_photo(w - 32, h - 230), -w / 2 + 16, -h / 2 + 16); c.paint()
    g = cairo.LinearGradient(0, h / 2 - 520, 0, h / 2 - 214); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.75)
    c.set_source(g); c.rectangle(-w / 2, h / 2 - 520, w, 310); c.fill(); c.restore()
    text(c, "TAJ", -w / 2 + 50, h / 2 - 300, 86, col=WHITE, align="left")
    text(c, "AGRA, INDIA · 7 WONDERS 5/7", -w / 2 + 52, h / 2 - 248, 28, col=hexc("FFE3EA"), align="left")
    xx = -w / 2 + 30; yy = h / 2 - 170
    for j, (s, tt) in enumerate(bio):
        if tt <= 0: continue
        k = back(min(1, tt / 0.25)); bw = text_w(c, s, 30) + 40
        if xx + bw > w / 2 - 20: xx = -w / 2 + 30; yy += 62
        c.save(); c.translate(xx + bw / 2, yy); c.scale(k, k)
        c.set_source_rgb(*hexc("FFE3EA")); rrect(c, -bw / 2, -24, bw, 48, 24); c.fill()
        text(c, s, 0, 11, 30, col=hexc("C2264B")); c.restore()
        xx += bw + 14
    for bx, col, kind in ((-150, GREY, "x"), (150, CORAL, "heart")):
        c.set_source_rgb(*WHITE); c.arc(bx, h / 2 + 10, 62, 0, 2 * math.pi); c.fill()
        c.set_source_rgb(*col); c.set_line_width(6); c.arc(bx, h / 2 + 10, 62, 0, 2 * math.pi); c.stroke()
        if kind == "x":
            c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.move_to(bx - 22, h / 2 - 12); c.line_to(bx + 22, h / 2 + 32); c.move_to(bx + 22, h / 2 - 12); c.line_to(bx - 22, h / 2 + 32); c.stroke()
        else: heart(c, bx, h / 2 + 14, 0.7, col=CORAL)
    c.restore()


_CP = {}


def _card_photo(w, h):
    key = (w, h)
    if key not in _CP:
        im = Image.open(M("pixabay_photo_5519945")).convert("RGB")
        r = max(w / im.width, h / im.height); im = im.resize((int(im.width * r) + 1, int(im.height * r) + 1), Image.LANCZOS)
        ox = (im.width - w) // 2; oy = int((im.height - h) * 0.35); im = im.crop((ox, oy, ox + int(w), oy + int(h)))
        a = np.asarray(im); buf = np.zeros((a.shape[0], a.shape[1], 4), np.uint8)
        buf[..., 0] = a[..., 2]; buf[..., 1] = a[..., 1]; buf[..., 2] = a[..., 0]; buf[..., 3] = 255
        buf = np.ascontiguousarray(buf)
        _CP[key] = (buf, cairo.ImageSurface.create_for_data(memoryview(buf), cairo.FORMAT_ARGB32, a.shape[1], a.shape[0]))
    return _CP[key][1]


def confetti(c, t, n=26, seed=3):
    rng = np.random.default_rng(seed)
    for j in range(n):
        x0 = rng.uniform(80, W - 80); vy = rng.uniform(260, 520); s = rng.uniform(0.25, 0.6); ph_ = rng.uniform(0, 6)
        y = 300 + vy * t - 60 * math.sin(ph_); x = x0 + 40 * math.sin(t * 3 + ph_)
        if y > 1300: continue
        heart(c, x, y, s, col=(CORAL, ROSE, GOLDY, WHITE)[j % 4], alpha=max(0, 1 - t / 3))


# ---------------- scenes ----------------
FX = lambda u, v: None


def s0(c, t, d):   # M hook "These towers are crooked... on purpose!"
    z0, z1, f0, f1 = 1.0, 1.1, (0.80, 0.47), (0.82, 0.45)
    k = min(1, max(0, t) / d)
    to_ctx(c, finish(FRONT.kb(k, z0, z1, f0, f1), t, vign=0.2))
    mp = kb_map(FRONT, k, z0, z1, f0, f1)
    x, ytop = mp(MIN[3][0], MIN[3][1]); _, ybase = mp(MIN[3][0], MIN[3][2])
    plumb(c, x, ytop - 20, ybase, t - 0.25, tilt=46)
    TP = wt(0, "purpose", 2.0) + PRE
    s_ = back(min(1, (t + 0.4) / 0.3))   # hook text on frame 1 (thumbnail)
    c.save(); c.translate(W / 2, 470); c.scale(s_, s_); c.rotate(-0.03)
    text(c, "THESE TOWERS", 0, -40, 84, col=WHITE, stroke=16)
    text(c, "ARE CROOKED?!", 0, 66, 100, col=GOLDY, stroke=16); c.restore()
    if t > TP: stamp(c, "ON PURPOSE", W / 2 - 120, 1130, t - TP, col=CORAL, size=92, ang=-0.05)
    match_bug(c, t)
    source_tag(c, "Photo: wiganparky0 / Pixabay · lean exaggerated for clarity", t - 0.6, y=1268, size=20)


def s1(c, t, d):   # F "[surprised] Fifty shades of white marble... and it can't stand up straight?"
    gt = STARTS[1] + t
    TS = wt(1, "stand", 3.0) - 0.15
    if t < TS:
        bg(c, "sunset", SUNSET, t, f=(0.5, 0.5), dim=0.75)
        c.save(); rrect(c, 50, 380, W - 100, 700, 40); c.clip(); to_ctx(c, finish(MARB.kb(min(1, t / TS), 1.0, 1.15, (0.3, 0.5), (0.4, 0.5)), t, vign=0.1)); c.restore()
        k = back(min(1, t / 0.3)); c.save(); c.translate(W / 2, 520); c.scale(k, k); c.rotate(-0.03)
        c.set_source_rgba(*INK, 0.92); rrect(c, -440, -110, 880, 220, 28); c.fill()
        text(c, "FIFTY SHADES OF", 0, -18, 64, col=WHITE); text(c, "WHITE MARBLE", 0, 72, 84, col=ROSE); c.restore()
        swatches(c, t - 0.4, gt)
        src = "Photo: 194qq / Pixabay · title parody, our own design"
    else:
        tt = t - TS
        ph(c, SUNSET, tt, d - TS, 1.15, 1.3, (0.9, 0.45), (0.9, 0.4), vign=0.25)
        stamp(c, "CAN'T STAND UP STRAIGHT?", W / 2, 520, tt, col=CORAL, size=58, ang=0.04)
        spirit_level(c, W / 2, 1110, tt - 0.25, gt)
        src = "Photo: enjoytheworld / Pixabay"
    match_bug(c, gt)
    source_tag(c, src, t - 0.3, y=1268, size=20)


def card_geom(w=1040, y=820):
    h = w * 825 / 1280
    return w, h, (W / 2 - w / 2, y - h / 2)


def s2(c, t, d):   # M "All four lean slightly outward. So if one falls, it falls away from the dome."
    gt = STARTS[2] + t
    TL = wt(2, "lean", 0.8) - 0.1; TF = wt(2, "falls", 2.9) - 0.1; TM = wt(2, "away", 4.3) - 0.1
    bg(c, "refl", REFL, t, dim=0.5)
    w, h, (x0, y0) = card_geom()
    flat.proof(c, M("pixabay_photo_866692"), t + 3.0, W / 2, 820, w, ang=0.0)
    P = lambda u, v: (x0 + u * w, y0 + v * h)
    if t > TL:
        pts = []
        for j, (u, vt, vb) in enumerate(MIN):
            x, y = P(u, vt); pts.append((x, y, -1 if u < DOME[0] else 1))
        outward_arrows(c, pts, t - TL, size=0.8)
        pill(c, "ALL 4 LEAN OUTWARD", W / 2, 440, 54, t - TL, fg=GOLDY)
    if t > TF:   # ghost of the front-right tower toppling AWAY from the dome
        bx, by = P(MIN[3][0], MIN[3][2]); _, ty = P(MIN[3][0], MIN[3][1])
        k = min(1, (t - TF) / 0.9); ang = 1.25 * k ** 2
        c.save(); rrect(c, x0 - 40, 0, w + 200, y0 + h + 300, 0); c.clip()
        ghost_tower(c, bx, by, by - ty, 46, ang, alpha=0.9)
        c.restore()
        bx2, by2 = P(MIN[0][0], MIN[0][2]); _, ty2 = P(MIN[0][0], MIN[0][1])
        ghost_tower(c, bx2, by2, by2 - ty2, 46, -1.25 * k ** 2, alpha=0.55)
    if t > TM:
        stamp(c, "FALLS AWAY FROM THE DOME", W / 2, 1180, t - TM, col=MINT, fg=INK, size=60, ang=-0.03)
    match_bug(c, gt)
    source_tag(c, "Photo: wiganparky0 / Pixabay · Smithsonian; Mental Floss", t - 0.3, y=1268, size=20)


def s3(c, t, d):   # F "[sarcastic] Leaning away when things get serious. Same energy as my ex."
    gt = STARTS[3] + t
    TS = wt(3, "serious", 1.6) - 0.1; TE = wt(3, "same", 2.6) - 0.1; TX = wt(3, "ex", 3.6) - 0.1
    bg(c, "trees", TREES, t, dim=0.5)
    phone(c, W / 2, 840, 700, 900, t)
    text(c, "ex (do not text)", W / 2, 492, 34, col=INK)
    c.set_source_rgba(0, 0, 0, 0.1); c.rectangle(W / 2 - 330, 515, 660, 3); c.fill()
    bubble(c, "so... what are we?", W / 2 + 310, 600, t - 0.2, mine=True)
    if t > TS: text(c, "Seen 11:42 pm", W / 2 + 300, 680, 24, col=GREY, align="right")
    if t > TS + 0.3:   # the reply bubble leans away (rotates) like the minaret
        k = min(1, (t - TS - 0.3) / 0.6)
        c.save(); c.translate(W / 2 - 300, 800); c.rotate(-0.35 * eout(k)); bubble(c, "typing...", 0, 0, 1.0, mine=False); c.restore()
    if t > TE:
        flag_icon(c, W / 2 + 230, 1050, 1.1)
        stamp(c, "SAME ENERGY", W / 2 - 60, 1100, t - TE, col=RED, size=76, ang=-0.05)
    if t > TX: pill(c, "LEANS AWAY WHEN IT GETS SERIOUS", W / 2, 430, 38, t - TX, fg=ROSE)
    match_bug(c, gt)
    source_tag(c, "Illustration · background: Ma_Frank / Pixabay", t - 0.3, y=1268, size=20)


def s4(c, t, d):   # M "Then the illusion. Walk toward it from the gate... it seems to shrink."
    gt = STARTS[4] + t
    TG = wt(4, "gate", 2.3) - 0.2; TS = wt(4, "shrink", 3.3) - 0.25
    if t < TG:
        ph(c, GATE, t, TG, 1.0, 1.3, (0.5, 0.5), (0.53, 0.5), vign=0.25)
        stamp(c, "THE ILLUSION", W / 2, 520, t - 0.1, col=GOLDY, fg=INK, size=86, ang=-0.04)
        src = "Photo: sarangib / Pixabay · the great gate"
    else:
        tt = t - TG; dd = max(0.5, d - TG)
        # walking toward it: camera moves forward (bob), but the Taj in the frame shrinks (zoom OUT)
        k = min(1, tt / dd); bob = 6 * math.sin(tt * 9)
        to_ctx(c, finish(POOL.kb(k, 1.6, 1.0, (0.5, 0.35), (0.5, 0.5)), t, vign=0.25))
        c.translate(0, bob)
        pill(c, "WALK CLOSER...", W / 2, 440, 54, tt, fg=GOLDY)
        if t > TS:
            stamp(c, "IT SHRINKS?!", W / 2, 1150, t - TS, col=CORAL, size=92, ang=0.04)
            kk = eout(min(1, (t - TS) / 0.5))
            for sg in (-1, 1):   # inward arrows = shrinking
                c.set_source_rgb(*GOLDY); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND)
                xo = W / 2 + sg * lerp(460, 330, kk); c.move_to(xo, 760); c.line_to(xo - sg * 80, 760); c.stroke()
                c.move_to(xo - sg * 50, 730); c.line_to(xo - sg * 80, 760); c.line_to(xo - sg * 50, 790); c.stroke()
        c.translate(0, -bob)
        src = "Photo: BituDas / Pixabay · Smithsonian (the optical trick)"
    match_bug(c, gt)
    source_tag(c, src, t - 0.3, y=1268, size=20)


def s5(c, t, d):   # F "The closer you get, the less you get? That's my last situationship."
    gt = STARTS[5] + t
    TS = wt(5, "situationship", 3.0) - 0.15; TL = wt(5, "less", 1.4) - 0.1
    bg(c, "mist", MIST, t, dim=0.75)
    # a heart coming toward the camera that gets SMALLER the closer it gets
    k = min(1, t / max(0.5, TS)); y = lerp(760, 1000, k); s = lerp(5.0, 0.8, eout(k))
    heart(c, W / 2, y, s, col=CORAL, alpha=0.95)
    pill(c, "CLOSER", W / 2 - 260, 470, 44, t - 0.1, fg=ROSE); pill(c, "= LESS", W / 2 + 230, 470, 44, t - TL, fg=GOLDY)
    if t > TS:
        notif(c, t - TS, W / 2, 900, "situationship", ["'let's not put a label on it'", "sent 3 days later"], icon="heart", icol=CORAL)
        stamp(c, "SITUATIONSHIP", W / 2, 1180, t - TS - 0.2, col=INK, fg=ROSE, size=74, ang=-0.04)
    match_bug(c, gt)
    source_tag(c, "Illustration · background: Simon / Pixabay", t - 0.3, y=1268, size=20)


BIO_KEYS = (("TALL", "tall"), ("WHITE MARBLE", "white"), ("KEEPS A SAFE DISTANCE", "keeps"))


def s6(c, t, d):   # M "So... tall, white marble, keeps a safe distance. Swipe right?"
    gt = STARTS[6] + t
    TR = wt(6, "swipe", 3.7) - 0.1
    bg(c, "refl", REFL, t, dim=0.5)
    bio = [(s, t - (wt(6, kw, 1.0 + j) - 0.1)) for j, (s, kw) in enumerate(BIO_KEYS)]
    k = back(min(1, t / 0.35)) * 0.78
    c.save(); c.translate(W / 2, 790); c.scale(k, k); c.translate(-W / 2, -860)
    profile_card(c, t, gt, bio=bio, ang=0.02 * math.sin(gt * 1.5)); c.restore()
    if t > TR: pill(c, "SWIPE RIGHT?", W / 2, 440, 60, t - TR, fg=ROSE)
    match_bug(c, gt)
    source_tag(c, "Card: our design · photo: RuthiesArtCreations / Pixabay", t - 0.3, y=1268, size=20)


def s7(c, t, d):   # F "[laughs] Swipe right! Finally, someone with a plan for when things fall apart."
    gt = STARTS[7] + t
    TP = wt(7, "plan", 2.6) - 0.15
    if t < 0.55:   # the card is swiped right
        bg(c, "refl", REFL, t, dim=0.5)
        k = ease(t / 0.55)
        bio = [(s, 5.0) for s, _ in BIO_KEYS]
        c.save(); c.translate(W / 2, 790); c.scale(0.78, 0.78); c.translate(-W / 2, -860)
        profile_card(c, t, gt, bio=bio, dx=1100 * k, ang=0.35 * k); c.restore()
        c.set_source_rgba(*MINT, 0.9 * k); c.set_line_width(14); rrect(c, 120, 380, 360, 130, 20); c.stroke()
        text(c, "LIKE", 300, 475, 80, col=MINT, alpha=k)
    else:
        tt = t - 0.55
        bg(c, "sunset", SUNSET, t, f=(0.5, 0.5), dim=0.75)
        g = cairo.LinearGradient(0, 0, W, H); g.add_color_stop_rgba(0, *CORAL, 0.55); g.add_color_stop_rgba(1, *hexc("FF9A5B"), 0.45)
        c.set_source(g); c.paint()
        confetti(c, tt)
        kk = back(min(1, tt / 0.35)); c.save(); c.translate(W / 2, 560); c.scale(kk, kk); c.rotate(-0.04)
        text(c, "YOU MATCHED!", 0, 0, 110, col=WHITE, stroke=12); c.restore()
        flat.proof(c, M("pixabay_photo_866692"), tt, W / 2, 860, 760, ang=0.03)
        w = 760; h = w * 825 / 1280; x0 = W / 2 - w / 2; y0 = 860 - h / 2
        if t > TP:
            pts = [(x0 + u * w, y0 + vt * h, -1 if u < DOME[0] else 1) for u, vt, vb in MIN]
            outward_arrows(c, pts, t - TP, size=0.6)
            stamp(c, "HAS A PLAN", W / 2, 1170, t - TP, col=INK, fg=GOLDY, size=80, ang=-0.04)
    match_bug(c, gt)
    source_tag(c, "Illustration · photo: wiganparky0 / Pixabay", t - 0.3, y=1268, size=20)


_OV = {}


def to_ctx_overlay(c, t):
    """soft marble texture over the match screen so the edges are never a flat colour (edge-band check)"""
    if "a" not in _OV:
        a = _finish(MARB.kb(0, 1.0, 1.0), 0).astype(np.float32)
        _OV["a"] = a
    a = haze(_OV["a"], t, amt=30)
    s = engine.to_surface(a / 255); c.set_source_surface(s, 0, 0); c.paint_with_alpha(0.22)


def s8(c, t, d):   # F "Follow How On Earth so you don't miss number six... carved from the top down!"
    gt = STARTS[8] + t
    TN = wt(8, "number", 2.0) - 0.15; TC = wt(8, "carved", 3.4) - 0.15
    if t < TN:
        ph(c, RIVER, t, TN, 1.05, 1.15, (0.62, 0.5), (0.6, 0.45), vign=0.2)
        k = back(min(1, t / 0.35))
        c.save(); c.translate(W / 2, 680); c.scale(k, k)
        c.set_source_rgba(*INK, 0.95); rrect(c, -430, -120, 860, 240, 30); c.fill()
        c.set_source_rgb(*CORAL); rrect(c, -430, -120, 860, 20, 10); c.fill()
        text(c, "FOLLOW", 0, -6, 96, col=WHITE); text(c, "HOW ON EARTH", 0, 78, 52, col=GOLDY); c.restore()
        src = "Photo: UlisesRomero / Pixabay"
    else:
        tt = t - TN
        ph(c, PETRA, tt, d - TN, 1.0, 1.12, (0.5, 0.4), (0.5, 0.3), vign=0.25)
        pill(c, "NEXT: 7 WONDERS · 6/7", W / 2, 430, 56, tt, fg=GOLDY)
        if t > TC:   # chisel line moving DOWN the facade, ledge by ledge
            k = min(1, (t - TC) / 1.6)
            for j in range(5):
                yy = 560 + j * 120
                if k * 5 < j: break
                c.set_source_rgba(*GOLDY, 0.9); c.set_line_width(6); c.set_dash([18, 12])
                c.move_to(200, yy); c.line_to(880, yy); c.stroke(); c.set_dash([])
            c.set_source_rgb(*GOLDY); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.move_to(950, 540); c.line_to(950, 540 + 520 * eout(k)); c.stroke()
            c.move_to(920, 1030 - 520 * (1 - eout(k))); c.line_to(950, 1060 - 520 * (1 - eout(k))); c.line_to(980, 1030 - 520 * (1 - eout(k))); c.stroke()
            stamp(c, "CARVED TOP-DOWN?!", W / 2, 1170, t - TC, col=GOLDY, fg=INK, size=66, ang=0.03)
        src = "Photo: dimitrisvetsikas1969 / Pixabay — Petra, Jordan"
    match_bug(c, gt)
    source_tag(c, src, t - 0.3, y=1268, size=20)


def s_end(c, t, d):
    ph(c, REFL, t, d, 1.0, 1.05, (0.5, 0.5), (0.5, 0.5), vign=0.2)
    c.set_source_rgba(*INK, 0.25); c.paint()
    end_card_logo(c, t, W / 2, 560, 210, LOGO)
    k = back(min(1, (t + 0.4) / 0.35))
    c.save(); c.translate(W / 2, 990); c.scale(k, k)
    c.set_source_rgba(*INK, 0.95); rrect(c, -460, -120, 920, 250, 36); c.fill()
    c.set_source_rgb(*CORAL); rrect(c, -460, 110, 920, 20, 10); c.fill()
    text(c, "FOLLOW HOW ON EARTH", 0, -15, 62, col=WHITE)
    text(c, "NEXT: 7 WONDERS 6/7 · CARVED TOP-DOWN", 0, 62, 36, col=GOLDY)
    c.restore()
    source_tag(c, "Photo: RuthiesArtCreations / Pixabay", t - 0.3, y=1268, size=20)


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s_end]
assert len(SCENES) == len(STARTS), (len(SCENES), len(STARTS))
SWIPE = (2, 3, 5, 6, 8, 9)   # card-swipe transition on these cuts; others hard-cut on the beat
WIPE = 0.32
_OFF = {}


def card_swipe(c, t, dur, draw_prev, draw_new):
    """look v21 transition: the old scene is flicked off to the right like a profile card (rotating, shrinking a bit),
    revealing the new scene underneath; a coral 'LIKE' edge glow on the leaving card"""
    draw_new()
    if "s" not in _OFF:
        _OFF["s"] = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    oc = cairo.Context(_OFF["s"]); draw_prev(oc)
    k = ease(t / dur)
    c.save(); c.translate(W / 2 + 1250 * k, H / 2 + 120 * k); c.rotate(0.45 * k); c.scale(1 - 0.12 * k, 1 - 0.12 * k)
    c.set_source_rgba(0, 0, 0, 0.35); rrect(c, -W / 2 + 20, -H / 2 + 30, W, H, 60 * k); c.fill()
    c.save(); rrect(c, -W / 2, -H / 2, W, H, 60 * k); c.clip(); c.set_source_surface(_OFF["s"], -W / 2, -H / 2); c.paint(); c.restore()
    c.set_source_rgba(*CORAL, 0.8 * k); c.set_line_width(18); rrect(c, -W / 2, -H / 2, W, H, 60 * k); c.stroke()
    c.restore()


def frame(c, gt, surf):
    i = max((j for j in ORDER if STARTS[j] <= gt + 1e-9), key=lambda j: STARTS[j])
    t = gt - STARTS[i]; d = DURS[i]
    c.set_source_rgb(*INK); c.paint()
    k = ORDER.index(i)
    if i in SWIPE and k > 0 and t < WIPE:
        p = ORDER[k - 1]
        card_swipe(c, t, WIPE, lambda cc: SCENES[p](cc, DURS[p] + t, DURS[p]), lambda: SCENES[i](c, t, d))
    else:
        SCENES[i](c, t, d)
    badge(c, gt)
    if i in MO:
        lt = t - (PRE if k == 0 else 0)
        if lt >= 0:
            spk = MO[i].get("speaker")
            if FIRST.get(spk) == i: flat.name_tag(c, spk, lt + 0.2)
            captions(c, MO[i]["cap"], MO[i]["dur"], lt, speaker=spk, words=MO[i].get("words"))


def events():
    s = STARTS[:]; s0_ = PRE
    ev = [("swipe", s[k]) for k in SWIPE if s[k] > 0]
    ev += [("pop", 0.05), ("tick", s0_ + 0.3), ("tick", s0_ + 0.6), ("thunk", s0_ + wt(0, "purpose", 2.0))]
    ev += [("pop", s[1] + 0.1 + 0.09 * j) for j in range(5)] + [("scratch", s[1] + wt(1, "stand", 3.0))]
    ev += [("pop", s[2] + wt(2, "lean", 0.8)), ("whoosh", s[2] + wt(2, "falls", 2.9) + 0.2), ("thunk", s[2] + wt(2, "falls", 2.9) + 0.75), ("ding", s[2] + wt(2, "dome", 5.0) + 0.45)]
    ev += [("pop", s[3] + wt(3, "serious", 1.6) - 0.5), ("tick", s[3] + wt(3, "serious", 1.6)), ("trombone", s[3] + wt(3, "ex", 3.6) + 0.15)]
    ev += [("thunk", s[4] + 0.1), ("tick", s[4] + wt(4, "gate", 2.3)), ("pop", s[4] + wt(4, "shrink", 3.3))]
    ev += [("pop", s[5] + 0.1), ("pop", s[5] + wt(5, "less", 1.4)), ("ding", s[5] + wt(5, "situationship", 3.0)), ("scratch", s[5] + wt(5, "situationship", 3.0) + 0.6)]
    ev += [("pop", s[6] + wt(6, kw, 1.0 + j)) for j, (_, kw) in enumerate(BIO_KEYS)] + [("tick", s[6] + wt(6, "swipe", 3.7))]
    ev += [("match", s[7] + 0.55), ("pop", s[7] + wt(7, "plan", 2.6))]
    ev += [("pop", s[8] + 0.1), ("ding", s[8] + wt(8, "number", 2.0)), ("thunk", s[8] + wt(8, "carved", 3.4))]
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
        json.dump({"total": TOTAL, "events": [e for e in events() if 0 <= e[1] < TOTAL], "voice_offset": PRE, "music_style": "sufi", "music_fade": 2.6}, open("events.json", "w"))
        a, b = (int(v) for v in sys.argv[2:4]) if len(sys.argv) > 3 else (0, int(math.ceil(TOTAL * FPS)))
        out = sys.argv[4] if len(sys.argv) > 4 else "video.mp4"
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for f in range(a, b):
            frame(c, f / FPS, surf); p.stdin.write(surf.get_data())
        p.stdin.close(); p.wait(); print("frames", a, b, "total", TOTAL)

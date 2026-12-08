"""Video 021 — 7 WONDERS #2/7: Chichen Itza, El Castillo (teased in 020: "the pyramid that chirps when you clap").
Posts Thu 10 Dec 2026 10:00 Sydney (US evening). "Hi. I clapped at your pyramid... and it chirped back at me."
Facts: Nature news 2004-12-14 "Mayan pyramid echoes ancient bird" (a handclap at the base of the staircase echoes back as
a chirp like the quetzal's; noticed by acoustic engineer David Lubman 1998; Nico Declercq: the height and spacing of the
steps act like an acoustic filter; maybe not designed on purpose); Britannica "What's inside the pyramid at Chichen Itza?"
(91 steps on each of the four sides + the temple on top = 365; a pyramid-temple found inside in the 1930s, and a third,
older one found by imaging); Live Science 2016 (pyramid within a pyramid within a pyramid, ERT scan).
Structure NEW: "CUSTOMER SUPPORT CALL" — caller SAM (M) complains that the pyramid chirped back at him; cheerful agent
MIA (F) explains it's "a known feature" (support-call beats: "Chichen Itza support", "known feature", "Anything else?",
"Please rate your call"); Sam owns the sarcastic/relatable jokes (smart speaker, family group chat, free trials, garage).
NEW LOOK v18 "help desk": CALL IN PROGRESS bar + call timer + live waveform + "your call is important to us" ticker along
the top edge, SUPPORT TICKET bug, drawn side-profile echo diagram (clap -> one echo per step -> chirp waveform), smart
speaker, phone group chat flooding to 91 replies, 91 x 4 + 1 = 365 counter, free-trial notification, x-ray of the nested
pyramids, nested garage boxes, 5-star call rating, ticket-swipe transition. No faces (PLAYBOOK 2026-12-06): colour-coded
captions + name tags. Sound: audio2 "clap" + "stairchirp" (physically modelled echo off 91 steps, added today).
usage (work dir with meta.json, media/):  python render_021.py stills <prefix> t1 t2 ... | beats | full [a b out]"""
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
INK = hexc("141826"); TEAL = hexc("19C3B1"); MINT = hexc("3EE6C8"); CORAL = hexc("FF8A5B"); PURP = hexc("6C4BFF")
RED = hexc("E5484D"); GRN = hexc("3FB950"); SKY = hexc("5EC2FF"); CREAM = hexc("FFF4DC"); GOLDS = hexc("FFC93C")
STONE = hexc("BDB2A0"); DSTONE = hexc("7C7262")
engine.CAP_ACCENT = MINT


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


HERO = Photo(M("pixabay_photo_1093924"), maxz=1.3)     # jarmoluk / Pixabay (close-up of the staircase)
WIDE = Photo(M("pixabay_photo_3774303"), maxz=1.3)     # Makalu / Pixabay
EAST = Photo(M("Chichen-Itza-Castillo"), maxz=1.3)     # Bjorn Christian Torrissen, CC BY-SA 3.0 (Commons)
SUNSET = Photo(M("pixabay_photo_5744558"), maxz=1.3)   # Jose_pachecoph / Pixabay
SIDE = Photo(M("pixabay_photo_931742"), maxz=1.3)      # aladecuervo / Pixabay
CLOUDY = Photo(M("pixabay_photo_2826190"), maxz=1.3)   # VViktor / Pixabay
QUETZ = Photo(M("pixabay_photo_2139297"), maxz=1.3)    # Nicman / Pixabay (resplendent quetzal)
FRONT = Photo(M("pixabay_photo_1039512"), maxz=1.3)    # guy_dugas / Pixabay
COLOS = Photo(M("pixabay_photo_9505450"), maxz=1.3)    # MARTINOPHUC / Pixabay (teaser: Colosseum)

flat.use_speaker_colours(engine, {"F": ("MIA", "support agent", MINT), "M": ("SAM", "caller", CORAL)})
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


# ---------------- help-desk graphics ----------------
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


def pill(c, s, x, y, size, t, bgc=INK, fg=MINT, alpha=0.92):
    if t <= 0: return
    a = ease(t / 0.25); w = text_w(c, s, size) + 50
    if w > 1000: size *= 1000 / w; w = 1000
    c.set_source_rgba(*bgc, alpha * a); rrect(c, x - w / 2, y - size * 0.85, w, size * 1.4, size * 0.7); c.fill()
    text(c, s, x, y + size * 0.3, size, col=fg, alpha=a)


TICK = "  YOUR CALL IS IMPORTANT TO US  ·  TICKET #021  ·  7 WONDERS 2/7  ·  ISSUE: PYRAMID CHIRPS BACK  ·  STATUS: KNOWN FEATURE  ·  PLEASE HOLD  ·"


def callbar(c, gt):
    """CALL IN PROGRESS bar + timer + live waveform + scrolling hold message along the top edge (fills the top band)"""
    c.save()
    c.set_source_rgba(*INK, 0.94); c.rectangle(0, 0, W, 128); c.fill()
    g = cairo.LinearGradient(0, 0, W, 0); g.add_color_stop_rgb(0, *TEAL); g.add_color_stop_rgb(1, *PURP)
    c.set_source(g); c.rectangle(0, 0, W, 44); c.fill()
    c.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(27)
    tw = c.text_extents(TICK).x_advance; x0 = -((gt * 120) % tw)
    c.set_source_rgb(1, 1, 1)
    for k in range(3): c.move_to(x0 + k * tw, 32); c.show_text(TICK)
    # call status row
    c.set_source_rgba(*GRN, 0.6 + 0.4 * abs(math.sin(gt * 3))); c.arc(52, 86, 13, 0, 2 * math.pi); c.fill()
    text(c, "CALL IN PROGRESS", 80, 97, 28, col=WHITE, align="left")
    s = int(gt + 12); text(c, f"{s // 60:02d}:{s % 60:02d}", 470, 97, 30, col=MINT, align="left")
    # waveform
    for j in range(46):
        x = 590 + j * 10; hh = 6 + 26 * abs(math.sin(gt * 9 + j * 0.7) * math.sin(gt * 2.3 + j * 0.31))
        c.set_source_rgba(*MINT, 0.9); rrect(c, x, 86 - hh / 2, 6, hh, 3); c.fill()
    c.restore()


def ticket_bug(c, gt):
    c.save(); c.translate(56, 280)
    c.set_source_rgba(*INK, 0.88); rrect(c, 0, 0, 690, 64, 14); c.fill()
    c.set_source_rgb(*MINT); rrect(c, 10, 10, 250, 44, 10); c.fill()
    text(c, "SUPPORT TICKET", 135, 42, 24, col=INK)
    text(c, "7 WONDERS · 2/7 · CHICHÉN ITZÁ", 475, 43, 25, col=WHITE)
    c.restore()


def star(c, x, y, r, fill_k, col=GOLDS):
    def path():
        for j in range(10):
            a = -math.pi / 2 + j * math.pi / 5; rr = r if j % 2 == 0 else r * 0.45
            (c.move_to if j == 0 else c.line_to)(x + rr * math.cos(a), y + rr * math.sin(a))
        c.close_path()
    c.set_source_rgba(1, 1, 1, 0.25); path(); c.fill()
    if fill_k > 0:
        c.save(); c.translate(x, y); s = back(min(1, fill_k / 0.25)); c.scale(s, s); c.translate(-x, -y)
        c.set_source_rgb(*col); path(); c.fill(); c.restore()
    c.set_source_rgb(*INK); c.set_line_width(5); path(); c.stroke()


def hands(c, x, y, s, t):
    """two flat hands clapping (closed at t = 0 +/- 0.08 s); burst lines on impact"""
    gap = min(1, abs(t) / 0.25) * 60
    c.save(); c.translate(x, y); c.scale(s, s)
    skin = hexc("F2C9A0"); shade = hexc("D9A97E")
    for sgn in (-1, 1):
        c.save(); c.translate(sgn * (gap + 50), 0); c.rotate(sgn * 0.22)
        c.set_source_rgba(0, 0, 0, 0.3); rrect(c, -52 + 8, -40 + 10, 104, 130, 40); c.fill()
        c.set_source_rgb(*skin); rrect(c, -52, -40, 104, 130, 40); c.fill()                 # palm
        for f in range(4):                                                                   # fingers
            fx = -50 + f * 26; fl = (92, 108, 104, 84)[f]
            rrect(c, fx, -40 - fl + 20, 24, fl, 12); c.fill()
        c.save(); c.translate(-sgn * 48, 20); c.rotate(-sgn * 0.7); rrect(c, -14, -60, 28, 70, 14); c.fill(); c.restore()   # thumb
        c.set_source_rgb(*shade); c.set_line_width(3)
        for f in range(1, 4): c.move_to(-50 + f * 26 - 1, -30); c.line_to(-50 + f * 26 - 1, -70); c.stroke()
        c.set_source_rgb(*CORAL); rrect(c, -46, 84, 92, 70, 10); c.fill()                   # sleeve
        c.restore()
    if 0 <= t < 0.45:
        u = t / 0.45
        c.set_source_rgba(*GOLDS, 1 - u); c.set_line_width(8)
        for j in range(8):
            a = j * math.pi / 4; r0 = 90 + 60 * u
            c.move_to(r0 * math.cos(a), r0 * math.sin(a) - 20); c.line_to((r0 + 50) * math.cos(a), (r0 + 50) * math.sin(a) - 20); c.stroke()
    c.restore()


def notes(c, t, x, y, n=5, col=MINT):
    """little drawn music notes flying out (the chirp)"""
    for j in range(n):
        u = (t * 0.8 + j / n) % 1
        px = x + (j - n / 2) * 70 + 120 * u * (1 if j % 2 else -1); py = y - 260 * u
        c.save(); c.translate(px, py); c.rotate(-0.2 + 0.4 * math.sin(t * 5 + j))
        c.set_source_rgba(*col, 1 - u)
        c.save(); c.scale(1.3, 1); c.arc(0, 0, 16, 0, 2 * math.pi); c.restore(); c.fill()
        c.rectangle(16, -58, 7, 58); c.fill(); c.move_to(23, -58); c.curve_to(45, -50, 45, -30, 34, -20); c.set_line_width(6); c.stroke()
        c.restore()


def chirp_waves(c, t, x, y, col=MINT):
    for j in range(4):
        u = (t * 1.2 + j * 0.25) % 1
        c.set_source_rgba(*col, 0.9 * (1 - u)); c.set_line_width(8)
        c.arc(x, y, 60 + 220 * u, -0.9, 0.9); c.stroke(); c.arc(x, y, 60 + 220 * u, math.pi - 0.9, math.pi + 0.9); c.stroke()


NSTEP = 13


def stairs(c, t, gt, chirp_t=-1.0, x0=200, y0=1180, sx=58, sy=48):
    """side-profile echo diagram: a clapper at the left, the staircase rising right; the clap's wavefront reaches each
    step in turn and each step sends back its own little echo (flash + return arc)"""
    # panel
    c.set_source_rgba(*INK, 0.78); rrect(c, 40, 470, W - 80, 760, 40); c.fill()
    # steps
    for i in range(NSTEP):
        x = x0 + 120 + i * sx; y = y0 - i * sy
        c.set_source_rgb(*(STONE if i % 2 else hexc("D4CAB7"))); c.rectangle(x, y - sy, W - 60 - x, sy); c.fill()
    c.set_source_rgb(*DSTONE); c.rectangle(x0 + 120, y0, W - 60 - x0 - 120, 24); c.fill()
    # ground
    c.set_source_rgb(*hexc("6FA35A")); c.rectangle(60, y0, x0 + 80, 24); c.fill()
    flat.person(c, x0 - 40, y0, s=1.15, body=2, t=gt, wave=0.0)
    if t <= 0: return
    speed = 900.0   # px/s (slowed-down sound, for the eye)
    R = t * speed
    cx, cy = x0 - 20, y0 - 110
    if R < 1400:
        c.set_source_rgba(*GOLDS, max(0, 0.9 - R / 1600)); c.set_line_width(7)
        c.arc(cx, cy, R, -1.4, 0.4); c.stroke()
    for i in range(NSTEP):
        sx_ = x0 + 120 + i * sx; sy_ = y0 - i * sy - sy / 2
        d = math.hypot(sx_ - cx, sy_ - cy); th = d / speed
        if t > th:
            u = (t - th)
            if u < 0.35:   # step flash
                c.set_source_rgba(*MINT, 1 - u / 0.35); rrect(c, sx_ - 4, sy_ - sy / 2 - 4, sx + 8, sy + 8, 8); c.fill()
            rr = u * speed
            if 0 < rr < d:   # return arc travelling back to the listener
                c.set_source_rgba(*MINT, 0.85 * (1 - rr / d)); c.set_line_width(4)
                ang = math.atan2(cy - sy_, cx - sx_)
                c.arc(sx_, sy_, rr, ang - 0.35, ang + 0.35); c.stroke()
    if chirp_t > 0:   # waveform: the echoes arriving closer and closer together = a chirp
        k = min(1, chirp_t / 0.6)
        c.save(); c.translate(110, 600)
        c.set_source_rgba(1, 1, 1, 0.95); rrect(c, 0, -70, 860, 140, 24); c.fill()
        c.set_source_rgb(*PURP); c.set_line_width(4)
        xs = 20.0; j = 0
        while xs < 20 + 820 * k:
            hgt = 50 * (1 - j / 40)
            c.move_to(xs, 0); c.line_to(xs, -hgt); c.line_to(xs + 3, hgt); c.line_to(xs + 6, 0); c.stroke()
            xs += 34 * math.exp(-j / 18) + 8; j += 1
        c.restore()
        text(c, "ECHO, ECHO, ECHO... = CHIRP", W / 2, 720, 40, col=WHITE, stroke=8, alpha=k)


def speaker_dev(c, x, y, t, gt):
    """drawn smart speaker (generic cylinder, no brand) with a confused light ring"""
    c.save(); c.translate(x, y)
    c.set_source_rgba(0, 0, 0, 0.35); c.save(); c.scale(1, 0.3); c.arc(10, 1150, 190, 0, 2 * math.pi); c.restore(); c.fill()
    g = cairo.LinearGradient(-150, 0, 150, 0); g.add_color_stop_rgb(0, *hexc("2A2F3D")); g.add_color_stop_rgb(0.5, *hexc("4A5062")); g.add_color_stop_rgb(1, *hexc("2A2F3D"))
    c.set_source(g); rrect(c, -150, -40, 300, 380, 60); c.fill()
    for q in range(9):
        for p in range(10):
            c.set_source_rgba(0, 0, 0, 0.35); c.arc(-110 + p * 24, 60 + q * 28, 5, 0, 2 * math.pi); c.fill()
    c.set_source_rgb(*hexc("1C2030")); c.save(); c.scale(1, 0.28); c.arc(0, -140, 150, 0, 2 * math.pi); c.restore(); c.fill()
    for j in range(12):   # spinning "thinking" ring
        a = j * math.pi / 6 + gt * 4
        c.set_source_rgba(*SKY, 0.25 + 0.75 * ((j + int(gt * 12)) % 12) / 12)
        c.save(); c.scale(1, 0.28); c.arc(130 * math.cos(a), -140 + 130 * math.sin(a), 14, 0, 2 * math.pi); c.restore(); c.fill()
    c.restore()


def bubble(c, s, x, y, t, col=(0.96, 0.96, 0.98), fg=INK, size=44, tail="left"):
    if t <= 0: return
    k = back(min(1, t / 0.25)); w = text_w(c, s, size) + 70
    if w > 900: size *= 900 / w; w = 900
    c.save(); c.translate(x, y); c.scale(k, k)
    c.set_source_rgba(0, 0, 0, 0.3); rrect(c, -w / 2 + 6, -size + 8, w, size * 2, size); c.fill()
    c.set_source_rgb(*col); rrect(c, -w / 2, -size, w, size * 2, size); c.fill()
    tx = -w / 2 + 40 if tail == "left" else w / 2 - 40
    c.move_to(tx - 16, size - 4); c.line_to(tx + (-30 if tail == "left" else 30), size + 34); c.line_to(tx + 16, size - 4); c.close_path(); c.fill()
    text(c, s, 0, size * 0.36, size, col=fg); c.restore()


def phone(c, t, gt, x=W / 2, y=830, n_msgs=0, count=0):
    """phone with a family group chat flooding with replies"""
    c.save(); c.translate(x, y)
    c.set_source_rgba(0, 0, 0, 0.4); rrect(c, -300 + 14, -560 + 18, 600, 1120, 70); c.fill()
    c.set_source_rgb(*hexc("1B1E28")); rrect(c, -300, -560, 600, 1120, 70); c.fill()
    c.set_source_rgb(*hexc("ECE5DD")); rrect(c, -272, -520, 544, 1040, 48); c.fill()
    c.set_source_rgb(*TEAL); rrect(c, -272, -520, 544, 120, 48); c.fill(); c.rectangle(-272, -460, 544, 60); c.fill()
    text(c, "FAMILY GROUP", 0, -448, 40, col=WHITE)
    c.save(); rrect(c, -272, -400, 544, 920, 0); c.clip()
    # my message at the top
    c.set_source_rgb(*hexc("D9FDD3")); rrect(c, 20, -370, 230, 76, 24); c.fill()
    text(c, "*claps*", 135, -320, 34, col=INK)
    msgs = ["lol", "what?", "who clapped", "??", "again!", "haha", "echo", "wait what", "ok", "send pic", "lol", "LOL"]
    for j in range(min(n_msgs, 24)):
        s = msgs[j % (len(msgs) - 1)]
        yy = -270 + j * 72 - max(0, n_msgs - 11) * 72
        if yy < -300: continue
        c.set_source_rgb(1, 1, 1); rrect(c, -250, yy, 60 + 22 * len(s), 60, 20); c.fill()
        text(c, s, -220, yy + 42, 30, col=INK, align="left")
    c.restore()
    c.restore()
    if count > 0:
        k = back(min(1, count / 8)); c.save(); c.translate(x + 230, y - 470); c.scale(k, k)
        c.set_source_rgb(*RED); c.arc(0, 0, 80, 0, 2 * math.pi); c.fill()
        text(c, str(int(count)), 0, 20, 62, col=WHITE); c.restore()


def notif(c, t, x, y, title, body):
    if t <= 0: return
    k = eout(min(1, t / 0.3)); yy = lerp(y - 300, y, k)
    c.save(); c.translate(x, yy)
    c.set_source_rgba(0, 0, 0, 0.35); rrect(c, -440 + 8, -100 + 12, 880, 220, 40); c.fill()
    c.set_source_rgba(0.97, 0.97, 0.99, 0.98); rrect(c, -440, -100, 880, 220, 40); c.fill()
    c.set_source_rgb(*PURP); rrect(c, -410, -72, 70, 70, 18); c.fill(); text(c, "$", -375, -22, 48, col=WHITE)
    text(c, title, -320, -28, 34, col=INK, align="left")
    text(c, body[0], -410, 46, 31, col=hexc("4A4F5C"), align="left")
    if len(body) > 1: text(c, body[1], -410, 90, 31, col=hexc("4A4F5C"), align="left")
    c.restore()


def calendar(c, x, y, s, t, big="365", small="DAYS TRACKED"):
    if t <= 0: return
    k = back(min(1, t / 0.3)); c.save(); c.translate(x, y); c.scale(k * s, k * s); c.rotate(0.04)
    c.set_source_rgba(0, 0, 0, 0.35); rrect(c, -180 + 10, -170 + 14, 360, 360, 30); c.fill()
    c.set_source_rgb(1, 1, 1); rrect(c, -180, -170, 360, 360, 30); c.fill()
    c.set_source_rgb(*RED); rrect(c, -180, -170, 360, 100, 30); c.fill(); c.rectangle(-180, -110, 360, 40); c.fill()
    text(c, "MAYA YEAR", 0, -100, 40, col=WHITE)
    text(c, big, 0, 80, 130, col=INK); text(c, small, 0, 150, 32, col=hexc("555A66"))
    c.restore()


def nested(c, t, cx=W / 2, base=1160, w=900, h=560, stages=(1.0, 0.0, 0.0)):
    """x-ray outlines of stepped pyramids nested inside each other (the 1930s find and the 2016 scan)"""
    cols = [MINT, GOLDS, CORAL]
    for j, sc in enumerate((1.0, 0.68, 0.42)):
        k = stages[j]
        if k <= 0: continue
        ww = w * sc; hh = h * sc; n = 9 if j < 2 else 6; tw = ww * 0.24; st = (ww - tw) / 2 / n
        c.set_source_rgba(*cols[j], 0.95 * min(1, k)); c.set_line_width(7 if j == 0 else 6)
        if j > 0: c.set_dash([18, 10])
        x = cx - ww / 2; y = base; c.move_to(x, y)
        for q in range(n): y -= hh / n; c.line_to(x, y); x += st; c.line_to(x, y)
        x = cx + tw / 2; c.line_to(x, y)
        for q in range(n): y += hh / n; c.line_to(x, y); x += st; c.line_to(x, y)
        c.close_path(); c.stroke(); c.set_dash([])
        c.rectangle(cx - ww * 0.08, base - hh - hh * 0.14, ww * 0.16, hh * 0.14); c.stroke()   # temple on top


def box(c, x, y, s, t, col=hexc("C99A5B"), lid=0.0, label=None):
    if t <= 0: return
    k = back(min(1, t / 0.3)); c.save(); c.translate(x, y); c.scale(k * s, k * s)
    c.set_source_rgba(0, 0, 0, 0.35); c.rectangle(-150 + 10, -110 + 14, 300, 230); c.fill()
    c.set_source_rgb(*col); c.rectangle(-150, -110, 300, 230); c.fill()
    c.set_source_rgba(0, 0, 0, 0.15); c.rectangle(-150, -110, 300, 40); c.fill()
    c.set_source_rgb(*hexc("E8D7B5")); c.rectangle(-30, -110, 60, 230); c.fill()    # tape
    # lid flaps opening (hinged on the top edge, folding outward + up)
    for sgn in (-1, 1):
        a = lid * 1.1
        c.set_source_rgb(*hexc("B4884C"))
        c.move_to(sgn * 150, -110); c.line_to(0, -110)
        c.line_to(sgn * (150 * (1 - math.cos(a)) * 0 + 40 * math.sin(a)) , -110 - 120 * math.sin(a))
        c.line_to(sgn * (150 + 60 * math.sin(a)), -110 - 120 * math.sin(a)); c.close_path(); c.fill()
    if label: text(c, label, 0, 60, 40, col=INK)
    c.restore()


def velarium(c, t, cx=W / 2, cy=620):
    """sketch of the sailors' awning ropes over the arena (teaser only)"""
    k = eout(min(1, t / 0.6))
    c.set_source_rgba(1, 1, 1, 0.85); c.set_line_width(4)
    for j in range(18):
        a = math.pi + j * math.pi / 17
        x0 = cx + 620 * math.cos(a); y0 = cy + 140 * math.sin(a) + 40
        c.move_to(x0, y0); c.line_to(lerp(x0, cx + 180 * math.cos(a), k), lerp(y0, cy + 50 * math.sin(a) + 80, k)); c.stroke()


# ---------------- scenes ----------------
def s0(c, t, d):   # M hook "Hi. I clapped at your pyramid... and it chirped back at me."
    gt = t
    ph(c, HERO, t, d, 1.0, 1.15, (0.45, 0.55), (0.42, 0.62), vign=0.2)
    TC = wt(0, "clapped", 0.6) + PRE; TH = wt(0, "chirped", 2.2) + PRE
    s_ = back(min(1, (t + 0.4) / 0.3))   # hook on frame 1 (thumbnail)
    c.save(); c.translate(W / 2, 540); c.scale(s_, s_); c.rotate(-0.03)
    text(c, "THIS PYRAMID CHIRPS", 0, -40, 76, col=WHITE, stroke=16)
    text(c, "WHEN YOU CLAP?!", 0, 66, 90, col=MINT, stroke=16); c.restore()
    hands(c, 260, 1060, 1.0, t - TC)
    if t > TC + 0.1:
        chirp_waves(c, t - TC - 0.1, 620, 900)
    if t > TH - 0.2: notes(c, t - TH + 0.2, 640, 860)
    ticket_bug(c, gt)
    source_tag(c, "Photo: jarmoluk / Pixabay · El Castillo, Chichén Itzá, Mexico · Nature (2004)", t - 0.6, y=1268, size=19)


def s1(c, t, d):   # F "Chichen Itza support! Yep, that's a known feature."
    gt = STARTS[1] + t
    ph(c, WIDE, t, d, 1.15, 1.25, (0.5, 0.5), (0.5, 0.46))
    TK = wt(1, "known", 2.0) - 0.1
    c.save(); k = back(min(1, t / 0.3)); c.translate(W / 2, 760); c.scale(k, k); c.rotate(-0.02)
    c.set_source_rgba(0, 0, 0, 0.35); rrect(c, -430 + 10, -230 + 14, 860, 420, 36); c.fill()
    c.set_source_rgb(1, 1, 1); rrect(c, -430, -230, 860, 420, 36); c.fill()
    c.set_source_rgb(*TEAL); rrect(c, -430, -230, 860, 100, 36); c.fill(); c.rectangle(-430, -170, 860, 40); c.fill()
    text(c, "SUPPORT TICKET #021", 0, -162, 44, col=WHITE)
    text(c, "Caller: Sam", -380, -60, 36, col=hexc("555A66"), align="left")
    text(c, "Issue: I clapped. It chirped.", -380, 0, 40, col=INK, align="left")
    text(c, "Status:", -380, 110, 40, col=INK, align="left")
    c.restore()
    if t > TK: stamp(c, "KNOWN FEATURE", W / 2 + 90, 870, t - TK, col=GRN, size=64, ang=-0.05)
    ticket_bug(c, gt)
    source_tag(c, "Photo: Makalu / Pixabay", t - 0.3, y=1268, size=20)


def s2(c, t, d):   # M "[sarcastic] Great. My smart speaker can't even hear me."
    gt = STARTS[2] + t
    TS = wt(2, "smart", 1.4) - 0.1; TE = wt(2, "hear", 2.4) - 0.1
    bg(c, "front", FRONT, t, dim=0.45)
    stamp(c, "GREAT.", W / 2, 470, t - 0.15, col=CORAL, size=90, ang=-0.05)
    if t > TS: speaker_dev(c, W / 2 - 170, 740, t - TS, gt)
    if t > TS + 0.2: bubble(c, "Sorry, I didn't", W / 2 + 160, 640, t - TS - 0.2, size=40, tail="left")
    if t > TS + 0.2: bubble(c, "catch that.", W / 2 + 200, 760, t - TS - 0.35, size=40, tail="left")
    if t > TE: stamp(c, "CAN'T EVEN HEAR ME", W / 2, 1180, t - TE, col=INK, fg=CORAL, size=60, ang=0.04)
    ticket_bug(c, gt)
    source_tag(c, "Illustration · background: guy_dugas / Pixabay", t - 0.3, y=1268, size=20)


def s3(c, t, d):   # F "Your clap bounces off each step, one after another... the echoes stack into a chirp."
    gt = STARTS[3] + t
    TC = wt(3, "clap", 0.3) - 0.05; TCH = wt(3, "chirp", 4.6) - 0.15
    bg(c, "hero", HERO, t, dim=0.5)
    pill(c, "HOW IT WORKS", W / 2, 420, 50, t - 0.1, fg=MINT)
    stairs(c, t - TC, gt, chirp_t=t - TCH + 0.6 if t > TCH - 0.6 else -1)
    if t > TCH: stamp(c, "= A CHIRP!", W / 2 + 200, 1110, t - TCH, col=PURP, size=70, ang=0.05)
    ticket_bug(c, gt)
    source_tag(c, "Diagram simplified · Nature (2004): step height + spacing filter the echo (N. Declercq)", t - 0.3, y=1268, size=19)


def s4(c, t, d):   # M "One clap, ninety-one replies. Like my family group chat."
    gt = STARTS[4] + t
    TR = wt(4, "ninety", 0.8) - 0.1; TF = wt(4, "family", 2.4) - 0.1
    bg(c, "cloudy", CLOUDY, t, dim=0.45)
    n = int(max(0, t - TR) * 9); cnt = min(91, max(0, (t - TR) * 60))
    phone(c, t, gt, W / 2, 830, n_msgs=n, count=cnt)
    if t > TF: stamp(c, "91 REPLIES", W / 2, 1180, t - TF, col=RED, size=70, ang=-0.04)
    ticket_bug(c, gt)
    source_tag(c, "Illustration · background: VViktor / Pixabay", t - 0.3, y=1268, size=20)


def s5(c, t, d):   # F "Some say it sounds like the quetzal bird. Nobody knows if that's on purpose."
    gt = STARTS[5] + t
    TQ = wt(5, "quetzal", 1.4) - 0.1; TN = wt(5, "nobody", 2.6) - 0.1
    ph(c, QUETZ, t, d, 1.05, 1.18, (0.5, 0.42), (0.5, 0.38), vign=0.3)
    if t > TQ: pill(c, "THE QUETZAL (A SACRED BIRD)", W / 2, 470, 46, t - TQ, fg=MINT)
    if t > TQ + 0.2: notes(c, t, 600, 820, n=4)
    if t > TN:
        stamp(c, "ON PURPOSE?", W / 2, 1020, t - TN, col=INK, fg=WHITE, size=80, ang=-0.04)
        stamp(c, "NOBODY KNOWS", W / 2 + 60, 1150, t - TN - 0.35, col=PURP, size=60, ang=0.05)
    ticket_bug(c, gt)
    source_tag(c, "Photo: Nicman / Pixabay (resplendent quetzal) · Nature (2004)", t - 0.3, y=1268, size=20)


def s6(c, t, d):   # F "Ninety-one steps a side, plus the temple... three hundred sixty-five. One for every day."
    gt = STARTS[6] + t
    TT = wt(6, "temple", 2.0) - 0.1; T3 = wt(6, "three", 3.0) - 0.1; TD = wt(6, "every", 4.6) - 0.1
    ph(c, SIDE, t, d, 1.05, 1.2, (0.5, 0.55), (0.5, 0.45))
    c.set_source_rgba(*INK, 0.25); c.paint()
    k = back(min(1, t / 0.3))
    c.save(); c.translate(W / 2, 560); c.scale(k, k)
    c.set_source_rgba(*INK, 0.9); rrect(c, -460, -110, 920, 220, 36); c.fill()
    s = "91 × 4 SIDES"
    if t > TT: s = "91 × 4 + 1 TEMPLE"
    text(c, s, 0, 30, 76, col=WHITE)
    c.restore()
    if t > T3:
        u = min(1, (t - T3) / 0.8)
        text(c, f"= {int(lerp(300, 365, eout(u)))}", W / 2, 840, 170, col=MINT, stroke=16)
    if t > TD: calendar(c, W / 2 + 230, 1080, 0.75, t - TD, big="365", small="ONE PER DAY")
    ticket_bug(c, gt)
    source_tag(c, "Photo: aladecuervo / Pixabay · Britannica: 91 steps a side + temple = 365", t - 0.3, y=1268, size=20)


def s7(c, t, d):   # M "[deadpan] It tracks a whole year. I can't even track my free trials."
    gt = STARTS[7] + t
    TF = wt(7, "free", 2.4) - 0.2
    bg(c, "side", SIDE, t, dim=0.45)
    calendar(c, W / 2, 640, 1.0, t - 0.1, big="365", small="DAYS TRACKED")
    if t > TF:
        notif(c, t - TF, W / 2, 1010, "Free trial ended", ["You were charged $14.99.", "(3 weeks ago)"])
    ticket_bug(c, gt)
    source_tag(c, "Illustration · background: aladecuervo / Pixabay", t - 0.3, y=1268, size=20)


def s8(c, t, d):   # F "And inside it? Another pyramid. And inside that... another one."
    gt = STARTS[8] + t
    TA = wt(8, "another", 1.0) - 0.1; TB = wt(8, "that", 2.6) - 0.05; TC = wt(8, "one", 3.8) - 0.25
    ph(c, EAST, t, d, 1.15, 1.25, (0.45, 0.6), (0.45, 0.62))
    c.set_source_rgba(0.02, 0.08, 0.16, min(0.55, t * 1.5)); c.paint()
    nested(c, t, base=1180, w=920, h=560, stages=(min(1, t / 0.4), (t - TA) / 0.4, (t - TC) / 0.4))
    if t > TA: pill(c, "1930s: ONE INSIDE", W / 2, 460, 46, t - TA, fg=GOLDS)
    if t > TC: pill(c, "2016 SCAN: AND ANOTHER", W / 2, 560, 46, t - TC, fg=CORAL)
    ticket_bug(c, gt)
    source_tag(c, "Photo: B. C. Tørrissen / CC BY-SA 3.0 · x-ray drawn · Britannica, Live Science (2016)", t - 0.3, y=1268, size=19)


def s9(c, t, d):   # M "Just like my garage. Boxes... inside boxes."
    gt = STARTS[9] + t
    TB = wt(9, "boxes", 1.4) - 0.1; TI = wt(9, "inside", 2.4) - 0.1
    bg(c, "east", EAST, t, dim=0.4)
    box(c, W / 2, 960, 1.9, t - 0.05, lid=min(1, max(0, (t - TB) / 0.4)))
    if t > TB: box(c, W / 2, 930, 1.2, t - TB - 0.2, col=hexc("B98A4E"), lid=min(1, max(0, (t - TI) / 0.4)))
    if t > TI: box(c, W / 2, 915, 0.65, t - TI - 0.1, col=hexc("A87B42"), label="???")
    pill(c, "MEANWHILE, IN SAM'S GARAGE:", W / 2, 430, 44, t, fg=CORAL)
    if t > TI + 0.3: stamp(c, "BOXES INSIDE BOXES", W / 2, 1190, t - TI - 0.3, col=INK, fg=CORAL, size=60, ang=-0.04)
    ticket_bug(c, gt)
    source_tag(c, "Illustration · background: B. C. Tørrissen / CC BY-SA 3.0", t - 0.3, y=1268, size=20)


def rating(c, t, filled_t):
    k = back(min(1, t / 0.3))
    c.save(); c.translate(W / 2, 760); c.scale(k, k)
    c.set_source_rgba(0, 0, 0, 0.35); rrect(c, -440 + 10, -200 + 14, 880, 400, 40); c.fill()
    c.set_source_rgb(1, 1, 1); rrect(c, -440, -200, 880, 400, 40); c.fill()
    text(c, "HOW WAS YOUR CALL?", 0, -100, 52, col=INK)
    for j in range(5): star(c, -320 + j * 160, 50, 64, filled_t - j * 0.12)
    text(c, "Chichén Itzá Support", 0, 160, 32, col=hexc("6A6F7C"))
    c.restore()


def s10(c, t, d):  # F "[laughs] Anything else? Please rate your call!"
    gt = STARTS[10] + t
    TR = wt(10, "rate", 1.6) - 0.2
    ph(c, SUNSET, t, d, 1.1, 1.18, (0.5, 0.5), (0.5, 0.46))
    if t < TR: bubble(c, "Anything else?", W / 2, 700, t, col=MINT, size=60, tail="right")
    else: rating(c, t - TR, -1)
    ticket_bug(c, gt)
    source_tag(c, "Photo: Jose_pachecoph / Pixabay", t - 0.3, y=1268, size=20)


def s11(c, t, d):  # M "Five stars. Would clap again."
    gt = STARTS[11] + t
    TF = wt(11, "five", 0.1); TC = wt(11, "clap", 1.3) - 0.05
    ph(c, SUNSET, DURS[10] + t, DURS[10] + d, 1.1, 1.18, (0.5, 0.5), (0.5, 0.46))
    rating(c, 1.0, t - TF)
    if t > TC:
        hands(c, W / 2, 1110, 0.8, t - TC - 0.1)
        stamp(c, "WOULD CLAP AGAIN", W / 2, 470, t - TC, col=CORAL, size=70, ang=0.04)
    ticket_bug(c, gt)
    source_tag(c, "Photo: Jose_pachecoph / Pixabay", t - 0.3, y=1268, size=20)


def s12(c, t, d):  # F "Follow How On Earth so you don't miss number three... the stadium with a roof run by sailors!"
    gt = STARTS[12] + t
    TN = wt(12, "number", 2.0) - 0.15; TS = wt(12, "stadium", 3.3) - 0.15; TR = wt(12, "roof", 4.2) - 0.15
    if t < TN:
        ph(c, HERO, t, TN, 1.05, 1.1, (0.45, 0.55), (0.45, 0.55), vign=0.2)
        k = back(min(1, t / 0.35))
        c.save(); c.translate(W / 2, 680); c.scale(k, k)
        c.set_source_rgba(*INK, 0.95); rrect(c, -430, -120, 860, 240, 30); c.fill()
        c.set_source_rgb(*MINT); rrect(c, -430, -120, 860, 20, 10); c.fill()
        text(c, "FOLLOW", 0, -6, 96, col=WHITE); text(c, "HOW ON EARTH", 0, 78, 52, col=MINT); c.restore()
        src = "Photo: jarmoluk / Pixabay"
    else:
        tt = t - TN
        ph(c, COLOS, tt, d - TN, 1.25, 1.35, (0.5, 0.55), (0.5, 0.5))
        pill(c, "NEXT: 7 WONDERS · 3/7", W / 2, 430, 56, tt, fg=MINT)
        if t > TR:
            velarium(c, t - TR)
            stamp(c, "A ROOF RUN BY SAILORS?!", W / 2, 1100, t - TR, col=MINT, fg=INK, size=62, ang=0.03)
        src = "Photo: MARTINOPHUC / Pixabay — Colosseum, Rome"
    ticket_bug(c, gt)
    source_tag(c, src, t - 0.3, y=1268, size=20)


def s_end(c, t, d):
    ph(c, WIDE, t, d, 1.0, 1.05, (0.5, 0.5), (0.5, 0.5), vign=0.2)
    c.set_source_rgba(*INK, 0.25); c.paint()
    end_card_logo(c, t, W / 2, 560, 210, LOGO)
    k = back(min(1, (t + 0.4) / 0.35))
    c.save(); c.translate(W / 2, 990); c.scale(k, k)
    c.set_source_rgba(*INK, 0.95); rrect(c, -460, -120, 920, 250, 36); c.fill()
    c.set_source_rgb(*MINT); rrect(c, -460, 110, 920, 20, 10); c.fill()
    text(c, "FOLLOW HOW ON EARTH", 0, -15, 62, col=WHITE)
    text(c, "NEXT: 7 WONDERS 3/7 · A ROOF RUN BY SAILORS", 0, 62, 34, col=MINT)
    c.restore()
    source_tag(c, "Photo: Makalu / Pixabay", t - 0.3, y=1268, size=20)


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s_end]
assert len(SCENES) == len(STARTS), (len(SCENES), len(STARTS))
SWIPE = (1, 3, 5, 6, 8, 10, 12, 13)   # ticket swipe on these cuts; others hard-cut on the beat
WIPE = 0.32


def ticket_swipe(c, t, dur, draw_prev, draw_new):
    """a giant teal support-ticket card sweeps across the frame — look v18 transition"""
    k = ease(t / dur)
    (draw_prev if k < 0.5 else draw_new)()
    x = lerp(-W * 1.6, W * 1.6, k)
    c.save(); c.translate(W / 2 + x, H / 2); c.rotate(-0.25)
    c.set_source_rgba(0, 0, 0, 0.35); rrect(c, -480 + 30, -1400, 960, 2800, 60); c.fill()
    g = cairo.LinearGradient(-480, 0, 480, 0); g.add_color_stop_rgb(0, *TEAL); g.add_color_stop_rgb(1, *PURP)
    c.set_source(g); rrect(c, -480, -1400, 960, 2800, 60); c.fill()
    c.set_source_rgba(1, 1, 1, 0.9)
    for j in range(-14, 15):   # perforation dots + chat lines
        c.arc(-420, j * 100, 14, 0, 2 * math.pi); c.fill()
        rrect(c, -340, j * 100 - 14, 300 + 200 * ((j * 7) % 3) / 2, 28, 14); c.fill()
    c.restore()


def frame(c, gt, surf):
    i = max((j for j in ORDER if STARTS[j] <= gt + 1e-9), key=lambda j: STARTS[j])
    t = gt - STARTS[i]; d = DURS[i]
    c.set_source_rgb(*INK); c.paint()
    k = ORDER.index(i)
    if i in SWIPE and k > 0 and t < WIPE:
        p = ORDER[k - 1]
        ticket_swipe(c, t, WIPE, lambda: SCENES[p](c, DURS[p] + t, DURS[p]), lambda: SCENES[i](c, t, d))
    else:
        SCENES[i](c, t, d)
    callbar(c, gt)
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
    ev += [("pop", 0.1), ("stairchirp", s0_ + wt(0, "clapped", 0.6)), ("ding", s0_ + wt(0, "chirped", 2.2) + 0.5)]
    ev += [("pop", s[1] + 0.1), ("thunk", s[1] + wt(1, "known", 2.0))]
    ev += [("pop", s[2] + 0.2), ("bubble", s[2] + wt(2, "smart", 1.4) + 0.2), ("trombone", s[2] + wt(2, "hear", 2.4) + 0.2)]
    ev += [("pop", s[3] + 0.1), ("stairchirp", s[3] + wt(3, "clap", 0.3)), ("ding", s[3] + wt(3, "chirp", 4.6))]
    ev += [("pop", s[4] + wt(4, "ninety", 0.8) + 0.11 * k) for k in range(8)] + [("scratch", s[4] + wt(4, "family", 2.4) - 0.1)]
    ev += [("ding", s[5] + wt(5, "quetzal", 1.4)), ("thunk", s[5] + wt(5, "nobody", 2.6))]
    ev += [("tick", s[6] + wt(6, "three", 3.0) + 0.08 * k) for k in range(10)] + [("ding", s[6] + wt(6, "three", 3.0) + 0.85), ("thunk", s[6] + wt(6, "every", 4.6))]
    ev += [("pop", s[7] + 0.1), ("ding", s[7] + wt(7, "free", 2.4) - 0.2), ("trombone", s[7] + wt(7, "trials", 3.0) + 0.3)]
    ev += [("boom", s[8] + wt(8, "another", 1.0)), ("boom", s[8] + wt(8, "one", 3.8) - 0.2)]
    ev += [("thunk", s[9] + 0.1), ("pop", s[9] + wt(9, "boxes", 1.4)), ("pop", s[9] + wt(9, "inside", 2.4)), ("scratch", s[9] + wt(9, "inside", 2.4) + 0.4)]
    ev += [("pop", s[10] + 0.1), ("ding", s[10] + wt(10, "rate", 1.6) - 0.2)]
    ev += [("tick", s[11] + wt(11, "five", 0.1) + 0.12 * k) for k in range(5)] + [("stairchirp", s[11] + wt(11, "clap", 1.3)), ("applause", s[11] + wt(11, "again", 1.5) + 0.2)]
    ev += [("pop", s[12] + 0.1), ("ding", s[12] + wt(12, "number", 2.0)), ("thunk", s[12] + wt(12, "roof", 4.2))]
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
        json.dump({"total": TOTAL, "events": [e for e in events() if 0 <= e[1] < TOTAL], "voice_offset": PRE, "music_style": "latin", "music_fade": 2.6}, open("events.json", "w"))
        a, b = (int(v) for v in sys.argv[2:4]) if len(sys.argv) > 3 else (0, int(math.ceil(TOTAL * FPS)))
        out = sys.argv[4] if len(sys.argv) > 4 else "video.mp4"
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for f in range(a, b):
            frame(c, f / FPS, surf); p.stdin.write(surf.get_data())
        p.stdin.close(); p.wait(); print("frames", a, b, "total", TOTAL)

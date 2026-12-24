"""Video 037 — WHAT IF #6: what if you walked down the Grand Canyon... back in time? (teased in 036, "the canyon with zero
dinosaurs"). Posts Sat 26 Dec 2026 10:00 Sydney. ONE cut. Narrator GEORGE (British, eleven_v4) + LAURA (American, reactions).
RELATABLE running gag: the dating-app guy who "has layers" -> photos promised more -> left footprints and never came back
(ghosting) -> the billion-year gap he won't talk about -> getting back out = every situationship.
Facts: see script_037.json note (NPS park statistics / numeric ages / fossils / 2020 footprint release; NSF + AZGS gap).
NEW LOOK v34 "time machine": real Pixabay drone footage + photos of the canyon, a YEARS-AGO odometer that rolls back as you
descend, a measured rock column (NPS ages; thicknesses simplified) with a traveller pin walking down it and the Great
Unconformity opening as a torn-out gap, dating-profile cards, a drawn trackway on sandstone (labelled: drawing), a
ghosting chat, a 'his timeline' card with a redacted billion years, switchback climb-out meter.
NEW transition: STRATA WIPE (coloured rock bands slide across the cut in alternating directions).
No faces: colour-coded captions + name tags. Havasupai/Hopi lands nearby: landscape only, nothing personified.
usage (work dir with meta.json, media/):  python render_037.py stills <prefix> t1 t2 ... | beats | full [a b out]"""
import cairo, json, math, os, sys, glob, subprocess
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine
from engine import *
from photo import Photo, to_ctx, blur, haze
from photo import finish as _finish
from clips import extract, Clip
import flat

Image.MAX_IMAGE_PIXELS = None
INK = hexc("1C1410"); SUN = hexc("FFC94A"); RUST = hexc("C4562E"); CLAY = hexc("E08A4F"); SAGE = hexc("8FB08A")
PINK = hexc("FF6FA8"); SKY = hexc("6EC3F0"); CREAM = hexc("FFF4E2"); GREY = hexc("8A8079"); REDF = hexc("E2332E")
SCHIST = hexc("3B3440"); LIME = hexc("D9C28A")
engine.CAP_ACCENT = SUN


def finish(a, t, **kw): return _finish(haze(a, t), t, **kw)


meta = json.load(open("meta.json")); NL = len(meta); assert NL == 11
PRE, END = 0.2, 2.5
STARTS, DURS = [], []; _t = PRE
for m in meta: STARTS.append(_t); DURS.append(m["dur"]); _t += m["dur"]
STARTS.append(_t); DURS.append(END); TOTAL = _t + END
STARTS[0] = 0.0; DURS[0] += PRE


def wt(i, key, nth=0):
    k = 0
    for w in meta[i]["words"]:
        x = w[0].lower().strip(".,!?'\":")
        if x == key.lower() or (len(key) > 2 and x.startswith(key.lower())):
            if k == nth: return w[1]
            k += 1
    raise KeyError(f"wt: line {i} has no word {key!r} (nth {nth})")


def M(p): return [f for f in sorted(glob.glob(f"media/{p}*")) if os.path.isfile(f) and os.path.getsize(f) > 100][0]


AER0 = Clip(extract(M("aerial"), 0.0, 6.4, "clip_aer0", crop=(1312, 0, 1215, 2160)))     # 62036 / Pixabay
AER1 = Clip(extract(M("aerial"), 14.0, 7.2, "clip_aer1", crop=(1312, 0, 1215, 2160)))
RIM2 = Photo(M("rim2"), maxz=1.25)          # DomCarver 1083745
STRATA = Photo(M("strata"), maxz=1.25)      # sarangib 1037089 (Grand Canyon West)
RIVER = Photo(M("river"), maxz=1.2)         # 6248913 2681533 (Colorado River, inner gorge)
SAND = Photo(M("sandstone"), maxz=1.2)      # Norm_Bosworth 467714 (sandstone texture, NOT Grand Canyon)
RIM = Photo(M("rim."), maxz=1.25)           # NWimagesbySabrinaE 5946657
ART = Photo(M("artemis"), maxz=1.2)         # LoggaWiggler 61086 (Ephesus)
TREX = M("trex")                            # whitejillm 447801 (museum skeleton)
pill, stamp = flat.pill, flat.stamp

flat.use_speaker_colours(engine, {"M": ("GEORGE", "time traveller", SUN), "F": ("LAURA", "still on the apps", PINK)})
FIRST = {}
for _o, m in enumerate(meta): FIRST.setdefault(m["speaker"], _o)


def ph(c, photo, t, d, z0=1.0, z1=1.12, f0=(0.5, 0.5), f1=(0.5, 0.5), vign=0.25, dim=1.0):
    k = min(1, max(0, t) / max(d, 0.1)); a = photo.kb(k, z0, z1, f0, f1)
    if dim != 1.0: a = a * dim
    to_ctx(c, finish(a, t, vign=vign))


def clip(c, cl, t, vign=0.2, speed=1.0): to_ctx(c, finish(cl.at(t, speed).astype(np.float32), t, vign=vign))


def series_bug(c, x=56, y=284):
    c.save(); c.translate(x, y); c.set_source_rgba(*INK, 0.9); rrect(c, 0, 0, 300, 60, 30); c.fill()
    c.set_source_rgb(*SUN); rrect(c, 6, 6, 180, 48, 24); c.fill()
    text(c, "WHAT IF", 96, 41, 34, col=INK); text(c, "#6", 240, 42, 34, col=WHITE); c.restore()


def card(c, x, y, w, h, t, ang=0.0, col=WHITE, r=34):
    if t <= 0: return False
    k = back(min(1, t / 0.3)); c.save(); c.translate(x, y); c.rotate(ang); c.scale(k, k)
    c.set_source_rgba(0, 0, 0, 0.35); rrect(c, -w / 2 + 10, -h / 2 + 14, w, h, r); c.fill()
    c.set_source_rgb(*col); rrect(c, -w / 2, -h / 2, w, h, r); c.fill(); return True


def odo(c, years, t, depth=None, sub="YEARS AGO", y=452):
    """the time machine: an odometer of years, digits roll as the number changes"""
    if not card(c, W / 2 - 20, y, 860, 176, t, col=INK): return
    text(c, sub, -395, -34, 32, col=CREAM, align="left")
    if depth: text(c, depth, 395, -34, 32, col=CLAY, align="right")
    s = f"{int(years):,}"; size = min(84, 84 * 790 / max(1, text_w(c, s, 84)))
    text(c, s, -395, 56, size, col=SUN, align="left")
    c.set_source_rgba(1, 1, 1, 0.08)
    for j in range(5): c.rectangle(-410, -10 + j * 16, 820, 2); c.fill()
    c.restore()


def roll(a, b, k): return lerp(a, b, ease(max(0, min(1, k))))


# ---------- measured rock column (NPS ages; layer thicknesses simplified) ----------
LAYERS = [("KAIBAB", "270 MILLION", LIME, 0.16), ("SUPAI · MANAKACHA", "313 MILLION", RUST, 0.22),
          ("REDWALL", "", hexc("B3482F"), 0.14), ("TAPEATS", "508 MILLION", hexc("8C6A4A"), 0.12),
          ("GAP", "", None, 0.12), ("VISHNU BASEMENT", "1,840 MILLION", SCHIST, 0.24)]


def column(c, t, x, y, w, h, pin=0.0, gap=0.0, hi=None):
    """pin = 0..1 position of the traveller down the column; gap = 0..1 how far the missing slab is torn open"""
    if not card(c, x, y, w, h, t, col=INK, r=26): return
    top = -h / 2 + 70; usable = h - 110; yy = top
    text(c, "THE ROCK LAYERS", 0, -h / 2 + 52, 34, col=CREAM)
    for name, age, col, f in LAYERS:
        hh = usable * f
        if col is None:   # the Great Unconformity: a torn-out slab
            q = ease(gap)
            c.save(); c.set_source_rgba(1, 1, 1, 0.05 + 0.1 * q); c.rectangle(-w / 2 + 30, yy, w - 60, hh); c.fill()
            c.set_source_rgba(*REDF, 0.2 + 0.8 * q); c.set_line_width(5); c.set_dash([18, 12])
            c.rectangle(-w / 2 + 34, yy + 4, w - 68, hh - 8); c.stroke(); c.set_dash([])
            if q > 0.05: text(c, "1 BILLION+ YEARS: MISSING", 0, yy + hh / 2 + 14, 38 * min(1, q * 2), col=REDF, alpha=min(1, q * 2))
            c.restore()
        else:
            g = cairo.LinearGradient(0, yy, 0, yy + hh); g.add_color_stop_rgb(0, *[min(1, v * 1.08) for v in col]); g.add_color_stop_rgb(1, *[v * 0.85 for v in col])
            c.set_source(g); c.rectangle(-w / 2 + 30, yy, w - 60, hh); c.fill()
            c.set_source_rgba(0, 0, 0, 0.16)
            for j in range(int(hh // 14)): c.rectangle(-w / 2 + 30, yy + j * 14 + 6, w - 60, 2); c.fill()
            a = 1.0 if (hi is None or hi == name) else 0.45
            text(c, name, -w / 2 + 48, yy + hh / 2 + 4, 30, col=WHITE, align="left", stroke=6, alpha=a)
            if age: text(c, age, w / 2 - 48, yy + hh / 2 + 4, 30, col=SUN, align="right", stroke=6, alpha=a)
        yy += hh
    py = top + usable * max(0, min(1, pin))
    c.set_source_rgb(*PINK); c.move_to(-w / 2 + 6, py); c.line_to(-w / 2 + 30, py - 16); c.line_to(-w / 2 + 30, py + 16); c.close_path(); c.fill()
    c.restore()


def src(c, s): source_tag(c, s, 1, y=1268, size=20)


def title(c, t):
    ribbon(c, "WHAT IF YOU WALKED DOWN", W / 2, 420, 74, t, bg=INK, fg=WHITE)
    ribbon(c, "THE GRAND CANYON?", W / 2, 545, 96, t, bg=SUN, fg=INK)


def phone(c, x, y, t, ang=0.0, w=700, h=860):
    """drawn generic dating-app card (no real app name/logo/UI)"""
    if not card(c, x, y, w, h, t, ang=ang, col=CREAM, r=48): return False
    c.set_source_rgb(*PINK); rrect(c, -w / 2, -h / 2, w, 100, 48); c.fill(); c.rectangle(-w / 2, -h / 2 + 50, w, 50); c.fill()
    text(c, "MATCHES", 0, -h / 2 + 66, 44, col=WHITE); return True


# ---------------- scenes ----------------
def s0(c, t, d):   # M "Walk one mile down the Grand Canyon... and you travel back nearly two billion years."
    TM = PRE + wt(0, "mile") - 0.1; TT = PRE + wt(0, "travel") - 0.15; TB = PRE + wt(0, "billion") - 0.1
    clip(c, AER0, t)
    if t < TT: title(c, 1 + t)
    else:
        odo(c, roll(0, 1_800_000_000, (t - TT) / (TB - TT + 0.4)), t - TT, depth="1 MILE DOWN")
        if t > TB: stamp(c, "NEARLY 2 BILLION YEARS BACK", W / 2, 1150, t - TB, col=RUST, size=60, ang=-0.04)
    if TM < t < TT: pill(c, "1 MILE DEEP (AVERAGE)", W / 2, 1150, 58, t - TM, bgc=INK, fg=WHITE)
    series_bug(c); src(c, "Video: BilalAhmedQureshi / Pixabay · NPS: avg depth 1 mile, oldest rock ~1.84 bn yrs")


def s1(c, t, d):   # F "So it's got layers. Every guy on my apps says that."
    TL = wt(1, "layers") - 0.12; TE = wt(1, "every") - 0.1; TS = wt(1, "says") - 0.1
    ph(c, STRATA, t, d, 1.05, 1.2, (0.55, 0.55), (0.5, 0.6), vign=0.35)
    if phone(c, W / 2 - 10, 800, t + 0.15, ang=-0.015):
        rows = (("GRAND CANYON", "\"I've got layers\"", 0.0), ("JAKE, 29", "\"I've got layers\"", TE), ("TOM, 31", "\"so many layers\"", TE + 0.35), ("BEN, 27", "\"layers. deep guy.\"", TE + 0.7))
        for j, (n_, bio, st) in enumerate(rows):
            if t < st: continue
            yy = -270 + j * 150; q = ease((t - st) / 0.2)
            c.set_source_rgba(*(CLAY if j == 0 else hexc("E9D9C6")), q); c.arc(-270, yy, 52, 0, 2 * math.pi); c.fill()
            text(c, n_[0], -270, yy + 18, 50, col=WHITE if j == 0 else PINK, alpha=q)
            text(c, n_, -190, yy - 8, 40, col=INK, align="left", alpha=q); text(c, bio, -190, yy + 44, 36, col=GREY, align="left", alpha=q)
        c.restore()
    if t > TL and t < TE: pill(c, "LAYERS", W / 2, 1210, 70, t - TL, bgc=CLAY, fg=WHITE)
    if t > TS: stamp(c, "HEARD IT BEFORE", W / 2, 1140, t - TS, col=PINK, size=84, ang=-0.05)
    series_bug(c); src(c, "Profiles = a joke · Photo: sarangib / Pixabay")


def s2(c, t, d):   # M "The top layer is two hundred and seventy million years old. Older than the dinosaurs."
    TT = wt(2, "top") - 0.1; TM = wt(2, "million") - 0.1; TO = wt(2, "older") - 0.1
    ph(c, RIM2, t, d, 1.0, 1.15, (0.5, 0.45), (0.55, 0.55), vign=0.3)
    odo(c, roll(1_800_000_000, 270_000_000, (t - TT) / 0.6) if t > TT else 1_800_000_000, 1, depth="THE TOP")
    column(c, t - TT + 0.3, W / 2, 920, 820, 600, pin=0.08, hi="KAIBAB")
    if t > TO: stamp(c, "OLDER THAN THE DINOSAURS", W / 2, 1140, t - TO, col=RUST, size=66, ang=-0.04)
    series_bug(c); src(c, "NPS: Kaibab ~270 million yrs, older than any dinosaur · Photo: DomCarver / Pixabay")


def s3(c, t, d):   # F "So, zero dinosaurs. The photos promised way more."
    TZ = wt(3, "zero") - 0.12; TP = wt(3, "photos") - 0.12; TW = wt(3, "way") - 0.1
    ph(c, RIM, t, d, 1.05, 1.18, (0.5, 0.5), (0.46, 0.45), vign=0.4, dim=0.7)
    if t < TP:
        odo(c, 0, t + 1, sub="DINOSAURS FOUND", depth="GRAND CANYON")
        if t > TZ: stamp(c, "ZERO", W / 2, 900, t - TZ, col=RUST, size=200, ang=-0.06)
    else:
        tt = t - TP
        flat.proof(c, TREX, tt, W / 2 - 150, 760, 560, ang=-0.06)
        if tt > 0.05: pill(c, "IN THE PHOTOS", W / 2 - 150, 470, 46, tt, bgc=PINK)
        if t > TW:
            if card(c, W / 2 + 200, 1030, 520, 300, t - TW, ang=0.05, col=CREAM):
                text(c, "IN REAL LIFE", 0, -70, 44, col=GREY); text(c, "0 DINOSAURS", 0, 40, 70, col=RUST); c.restore()
    series_bug(c); src(c, "NPS: no dinosaur fossils · Museum photo, not Grand Canyon: whitejillm / Pixabay")


def foot(c, x, y, s, ang, a=1.0):
    """a small four-toed reptile-style print (drawing)"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    c.set_source_rgba(0.18, 0.08, 0.04, 0.75 * a); c.save(); c.scale(1, 1.25); c.arc(0, 0, 20, 0, 2 * math.pi); c.restore(); c.fill()
    for k in range(4):
        q = -0.9 + k * 0.6; c.arc(34 * math.sin(q), -30 - 10 * math.cos(q), 8, 0, 2 * math.pi); c.fill()
    c.restore()


def track(c, t, x0, y0, x1, y1, n, step, t0=0.0):
    for j in range(n):
        st = t0 + j * step
        if t < st: break
        q = j / max(1, n - 1); x = lerp(x0, x1, q) + (24 if j % 2 else -24); y = lerp(y0, y1, q)
        foot(c, x, y, 1.1, math.atan2(x1 - x0, -(y1 - y0)), ease((t - st) / 0.15))


def s4(c, t, d):   # M "Further down, someone's footprints... three hundred and thirteen million years old, right by the trail."
    TS = wt(4, "someone's") - 0.1; TT = wt(4, "three") - 0.1; TR = wt(4, "right") - 0.1
    ph(c, SAND, t, d, 1.0, 1.12, (0.4, 0.5), (0.5, 0.5), vign=0.35, dim=0.85)
    odo(c, roll(270_000_000, 313_000_000, (t - TT) / 1.4) if t > TT else 270_000_000, 1, depth="FURTHER DOWN")
    if t > TS: track(c, t, 300, 1250, 760, 640, 9, 0.28, TS)
    if t > TT + 0.6: stamp(c, "313 MILLION YEARS OLD", W / 2, 1140, t - TT - 0.6, col=RUST, size=70, ang=-0.04)
    if t > TR: pill(c, "BRIGHT ANGEL TRAIL", W / 2, 1035, 50, t - TR, bgc=INK, fg=WHITE)
    series_bug(c); src(c, "NPS 2020: 313-million-yr-old tracks by Bright Angel Trail · drawing, not the real tracks")


def chat(c, t, rows, y=780):
    if not card(c, W / 2 - 20, y, 840, 640, t + 0.1, ang=-0.012, col=CREAM): return
    c.set_source_rgb(*hexc("E9DCC9")); rrect(c, -420, -320, 840, 110, 34); c.fill(); c.rectangle(-420, -260, 840, 50); c.fill()
    text(c, "FOOTPRINT GUY", 0, -248, 46, col=INK)
    yy = -170
    for s_, st, me in rows:
        if t < st: continue
        k = back(min(1, (t - st) / 0.2)); w = min(760, text_w(c, s_, 44) + 70); x = 390 - w if me else -390
        c.save(); c.translate(x + w / 2, yy + 46); c.scale(k, k); c.set_source_rgb(*(PINK if me else hexc("FFFFFF"))); rrect(c, -w / 2, -42, w, 84, 38); c.fill()
        text(c, s_, 0, 15, 44, col=WHITE if me else INK); c.restore(); yy += 118
    c.restore()


def s5(c, t, d):   # F "Left footprints and never came back? I've dated him."
    TN = wt(5, "never") - 0.1; TD = wt(5, "dated") - 0.1
    ph(c, SAND, 3 + t, d, 1.12, 1.18, (0.5, 0.5), (0.5, 0.45), vign=0.45, dim=0.7)
    track(c, t + 5, 700, 1400, 1300, 300, 9, 0.01)
    chat(c, t, [("hey :)", 0.0, True), ("you up?", 0.3, True), ("hello??", TN, True), ("Seen 313,000,000 years ago", TN + 0.45, False)])
    if t > TD: stamp(c, "GHOSTED", W / 2 + 10, 1140, t - TD, col=PINK, size=110, ang=-0.06)
    series_bug(c); src(c, "Chat = a joke · drawing on sandstone: Norm_Bosworth / Pixabay")


def s6(c, t, d):   # M "Then the weird bit. Between two layers, over a billion years of rock... just missing."
    TB = wt(6, "between") - 0.1; TO = wt(6, "over") - 0.1; TJ = wt(6, "just") - 0.1
    ph(c, STRATA, t, d, 1.15, 1.3, (0.45, 0.62), (0.5, 0.7), vign=0.4, dim=0.7)
    odo(c, 508_000_000, 1, depth="THE GREAT UNCONFORMITY")
    pin = 0.62 if t < TB else lerp(0.62, 0.7, ease((t - TB) / 0.6))
    column(c, t + 0.2, W / 2, 900, 820, 640, pin=pin, gap=(t - TO) / 0.8 if t > TO else 0)
    if t > TJ + 0.3: stamp(c, "JUST MISSING", W / 2, 1140, t - TJ - 0.3, col=REDF, size=84, ang=-0.05)
    series_bug(c); src(c, "NSF: over 1 billion years of rock missing · AZGS ~1.2 bn · NPS ages, simplified")


def flag(c, x, y, s, t):
    if t <= 0: return
    k = back(min(1, t / 0.25)); c.save(); c.translate(x, y); c.scale(s * k, s * k)
    c.set_source_rgb(*INK); c.rectangle(-4, -90, 8, 120); c.fill()
    w = 6 * math.sin(t * 9)
    c.set_source_rgb(*REDF); c.move_to(4, -90); c.curve_to(30, -100 + w, 50, -70 - w, 80, -80 + w); c.line_to(80, -30 + w); c.curve_to(50, -20 - w, 30, -50 + w, 4, -40); c.close_path(); c.fill()
    c.restore()


def s7(c, t, d):   # F "A billion-year gap he won't talk about? Massive red flag."
    TG = wt(7, "gap") - 0.1; TW = wt(7, "won't") - 0.1; TM = wt(7, "massive") - 0.1; TR = wt(7, "red") - 0.05
    ph(c, STRATA, 3 + t, d, 1.3, 1.35, (0.5, 0.7), (0.5, 0.72), vign=0.45, dim=0.6)
    if card(c, W / 2 - 10, 790, 840, 720, t + 0.12, ang=0.012, col=CREAM):
        c.set_source_rgb(*CLAY); rrect(c, -420, -360, 840, 110, 34); c.fill(); c.rectangle(-420, -300, 840, 50); c.fill()
        text(c, "HIS TIMELINE", 0, -288, 50, col=WHITE)
        for j, (yr, s_) in enumerate((("508 MILLION", "beach phase (Tapeats)"), ("?", ""), ("1,840 MILLION", "basement era"))):
            yy = -150 + j * 190
            if j == 1:
                q = ease((t - TG) / 0.3) if t > TG else 0
                c.set_source_rgba(*INK, 0.15 + 0.85 * q); rrect(c, -360, yy - 60, 720, 120, 20); c.fill()
                if q > 0.3: text(c, "1 BILLION+ YEARS", 0, yy - 6, 46, col=WHITE, alpha=q); text(c, "we don't talk about it", 0, yy + 40, 32, col=CREAM, alpha=q)
            else:
                text(c, yr, -360, yy - 6, 50, col=RUST, align="left"); text(c, s_, -360, yy + 40, 32, col=GREY, align="left")
        c.restore()
    for k_, (x, y) in enumerate(((905, 700), (905, 1075), (960, 885), (150, 520))):
        flag(c, x, y, 1.1, t - TM - 0.12 * k_)
    if t > TR: stamp(c, "RED FLAG", W / 2, 1140, t - TR, col=REDF, size=110, ang=-0.05)
    series_bug(c); src(c, "Timeline = a joke · real gap: NSF / AZGS · Photo: sarangib / Pixabay")


def s8(c, t, d):   # M "And at the bottom, rock one point eight billion years old."
    TB = wt(8, "bottom") - 0.1; TR = wt(8, "rock") - 0.1; TBI = wt(8, "billion") - 0.1
    ph(c, RIVER, t, d, 1.0, 1.14, (0.55, 0.65), (0.6, 0.72), vign=0.3)
    odo(c, roll(508_000_000, 1_840_000_000, (t - TR) / (TBI - TR + 0.3)) if t > TR else 508_000_000, 1, depth="THE BOTTOM")
    if t > TB: pill(c, "THE BOTTOM: COLORADO RIVER", W / 2, 640, 54, t - TB, bgc=INK, fg=WHITE)
    if t > TBI + 0.2: stamp(c, "1.8 BILLION YEARS", W / 2, 1140, t - TBI - 0.2, col=RUST, size=90, ang=-0.04)
    series_bug(c); src(c, "NPS: oldest dated rock ~1,840 million yrs · Photo: 6248913 / Pixabay")


def switchbacks(c, t, k_up, x0=W / 2, y0=900):
    """drawn cross-section of a canyon wall with a zig-zag trail and the traveller climbing out"""
    if not card(c, x0, y0, 860, 720, t, col=hexc("2A1D17"), r=30): return
    g = cairo.LinearGradient(0, -340, 0, 340); g.add_color_stop_rgb(0, *LIME); g.add_color_stop_rgb(0.4, *RUST); g.add_color_stop_rgb(0.75, *hexc("8C6A4A")); g.add_color_stop_rgb(1, *SCHIST)
    c.set_source(g); c.move_to(-430, -260); c.line_to(-60, -260); c.line_to(-10, 300); c.line_to(-430, 300); c.close_path(); c.fill()
    c.move_to(430, -260); c.line_to(120, -260); c.line_to(40, 300); c.line_to(430, 300); c.close_path(); c.fill()
    c.set_source_rgb(*SKY); rrect(c, -420, 290, 840, 40, 12); c.fill()
    pts = [(-40, 290)]
    for j in range(8): pts.append((-80 - (j % 2) * 260, 290 - (j + 1) * 66))
    c.set_source_rgba(1, 1, 1, 0.85); c.set_line_width(7); c.set_dash([14, 10]); c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    c.stroke(); c.set_dash([])
    seg = k_up * (len(pts) - 1); i = min(len(pts) - 2, int(seg)); f = seg - i
    px, py = lerp(pts[i][0], pts[i + 1][0], f), lerp(pts[i][1], pts[i + 1][1], f)
    flat.person(c, px, py, 0.6, body=PINK, t=t, walk=1.0, hat="cap")
    if k_up > 0.1:
        for s in range(3):
            a = (t * 2 + s * 0.33) % 1; c.set_source_rgba(*SKY, 1 - a); c.arc(px + 22, py - 100 + 40 * a, 6, 0, 2 * math.pi); c.fill()
    text(c, "THE WAY OUT", 220, -300, 40, col=CREAM); text(c, "1 MILE UP", 250, -60, 52, col=SUN)
    c.restore()


def s9(c, t, d):   # F "Going down was easy. Getting back out? Every situationship I've ever had."
    TE = wt(9, "easy") - 0.1; TG = wt(9, "getting") - 0.1; TS = wt(9, "situationship") - 0.1
    ph(c, RIVER, 3 + t, d, 1.14, 1.2, (0.6, 0.72), (0.6, 0.65), vign=0.45, dim=0.65)
    if t < TG:
        odo(c, 1_840_000_000, 1, sub="DOWN: EASY", depth="GRAVITY DID IT")
        if t > TE: stamp(c, "EASY", W / 2, 900, t - TE, col=SAGE, size=170, ang=-0.05)
    else:
        k = ease((t - TG) / (d - TG + 0.5)) * 0.6
        odo(c, int(5280 * (1 - k)), 1, sub="FEET TO GO", depth="UP: NOT EASY")
        switchbacks(c, t - TG + 0.1, k)
        if t > TS: stamp(c, "SITUATIONSHIP", W / 2, 1140, t - TS, col=PINK, size=96, ang=-0.05)
    series_bug(c); src(c, "Trail = drawing · Photo: 6248913 / Pixabay")


def follow_card(c, y, t, sub):
    if card(c, W / 2, y, 940, 250, t, col=INK):
        c.set_source_rgb(*SUN); rrect(c, -470, 105, 940, 20, 10); c.fill()
        text(c, "FOLLOW HOW ON EARTH", 0, -20, 66, col=WHITE); text(c, sub, 0, 64, min(42, 42 * 880 / text_w(c, sub, 42)), col=SUN); c.restore()


def s10(c, t, d):   # M "How on Earth? Follow How On Earth for more. Next: the man who burned a wonder... to get famous."
    TF = wt(10, "follow") - 0.12; TN = wt(10, "next") - 0.12; TB = wt(10, "burned") - 0.12; TG = wt(10, "famous") - 0.3
    if t < TN:
        clip(c, AER1, t)
        if t < TF:
            for s_, yy, key, col in (("HOW", 560, "how", WHITE), ("ON", 720, "on", WHITE), ("EARTH?", 910, "earth", SUN)):
                if t > wt(10, key) - 0.06: text(c, s_, W / 2, yy, 170 if s_ != "ON" else 130, col=col, stroke=24)
        else: follow_card(c, 760, t - TF, "A NEW WONDER EVERY DAY")
        src(c, "Video: BilalAhmedQureshi / Pixabay"); series_bug(c)
    else:
        tt = t - TN; ph(c, ART, tt, d - TN, 1.0, 1.1, (0.5, 0.45), (0.5, 0.4), vign=0.2)
        ribbon(c, "NEXT", W / 2, 430, 66, tt, bg=SUN, fg=INK)
        if t > TB: pill(c, "HE BURNED A WONDER...", W / 2, 560, 60, t - TB, bgc=INK, fg=WHITE)
        if t > TG: stamp(c, "TO GET FAMOUS", W / 2 - 10, 1150, t - TG, col=RUST, size=100, ang=-0.04)
        src(c, "Photo: LoggaWiggler / Pixabay · Ephesus, Turkey")


def s_end(c, t, d):   # same framing as frame 0 -> loops
    clip(c, AER0, 0); title(c, 2)
    follow_card(c, 1120, t + 0.1, "NEXT: THE MAN WHO BURNED A WONDER TO GET FAMOUS"); series_bug(c)
    src(c, "Video: BilalAhmedQureshi / Pixabay")


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s_end]
SD = 0.4
BANDS = [LIME, RUST, hexc("B3482F"), hexc("8C6A4A"), CLAY, SCHIST]


def strata_wipe(c, t):
    """look v34 transition: rock bands slide across the cut from alternating sides, then slide on out"""
    q = t / SD; n = len(BANDS); bh = H / n
    for j, col in enumerate(BANDS):
        dirn = 1 if j % 2 else -1; k = q * 2 - j * 0.06
        x = dirn * W * (1 - ease(k)) if k < 1 else -dirn * W * ease(k - 1)
        if abs(x) >= W: continue
        c.set_source_rgb(*col); c.rectangle(x, j * bh, W, bh + 1); c.fill()
        c.set_source_rgba(0, 0, 0, 0.18)
        for s in range(6): c.rectangle(x, j * bh + s * bh / 6 + 8, W, 3); c.fill()


def frame(c, gt, surf):
    i = max((j for j in range(len(STARTS)) if STARTS[j] <= gt + 1e-9), key=lambda j: STARTS[j]); t = gt - STARTS[i]; d = DURS[i]
    c.set_source_rgb(*INK); c.paint(); SCENES[i](c, t, d)
    if i > 0 and t < SD and i not in (3, 5, 7): strata_wipe(c, t)
    badge(c, gt)
    if i < NL:
        lt = t - (PRE if i == 0 else 0)
        if lt >= 0:
            spk = meta[i]["speaker"]
            if FIRST.get(spk) == i: flat.name_tag(c, spk, lt + 0.2)
            captions(c, meta[i]["cap"], meta[i]["dur"], lt, speaker=spk, words=meta[i].get("words"))


def events():
    s = STARTS; p = PRE; ev = [("whoosh", s[k] + 0.05) for k in (1, 2, 4, 6, 8, 9, 10, 11)]
    ev += [("pop", p + wt(0, "mile")), ("tick", p + wt(0, "travel"))] + [("tick", p + wt(0, "travel") + 0.15 * j) for j in range(1, 8)] + [("boom", p + wt(0, "billion"))]
    ev += [("pop", s[1] + 0.1), ("pop", s[1] + wt(1, "every")), ("pop", s[1] + wt(1, "every") + .35), ("pop", s[1] + wt(1, "every") + .7), ("scratch", s[1] + wt(1, "says"))]
    ev += [("tick", s[2] + wt(2, "top") + 0.12 * j) for j in range(5)] + [("thunk", s[2] + wt(2, "older"))]
    ev += [("thunk", s[3] + wt(3, "zero")), ("pop", s[3] + wt(3, "photos")), ("trombone", s[3] + wt(3, "way"))]
    ev += [("steps", s[4] + wt(4, "someone's")), ("tick", s[4] + wt(4, "three")), ("boom", s[4] + wt(4, "three") + .6), ("pop", s[4] + wt(4, "right"))]
    ev += [("pop", s[5] + .05), ("pop", s[5] + .35), ("pop", s[5] + wt(5, "never")), ("ding", s[5] + wt(5, "never") + .45), ("thunk", s[5] + wt(5, "dated"))]
    ev += [("crack", s[6] + wt(6, "over")), ("quake", s[6] + wt(6, "over") + .2), ("boom", s[6] + wt(6, "just") + .3)]
    ev += [("pop", s[7] + .1), ("thunk", s[7] + wt(7, "gap")), ("pop", s[7] + wt(7, "massive")), ("pop", s[7] + wt(7, "massive") + .24), ("buzz", s[7] + wt(7, "red"))]
    ev += [("splash", s[8] + wt(8, "bottom"))] + [("tick", s[8] + wt(8, "rock") + 0.15 * j) for j in range(6)] + [("boom", s[8] + wt(8, "billion") + .2)]
    ev += [("ding", s[9] + wt(9, "easy")), ("steps", s[9] + wt(9, "getting")), ("scratch", s[9] + wt(9, "situationship"))]
    ev += [("pop", s[10] + wt(10, "follow") - .1), ("whoosh", s[10] + wt(10, "next") - .1), ("thunk", s[10] + wt(10, "famous") - .3), ("outro", s[11] + .15)]
    return ev


if __name__ == "__main__":
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    if sys.argv[1] == "stills":
        for x in sys.argv[3:]: frame(c, float(x), surf); surf.write_to_png(f"{sys.argv[2]}_{x}.png")
    elif sys.argv[1] == "beats":
        for i in range(NL): print(i, round(STARTS[i], 2), round(DURS[i], 2), meta[i]["cap"])
        print("TOTAL", round(TOTAL, 2))
    else:
        json.dump({"total": TOTAL, "events": sorted([e for e in events() if 0 <= e[1] < TOTAL], key=lambda e: e[1]), "voice_offset": PRE,
                   "music_style": "default", "music_fade": 2.4, "hf_shelf": [5000, -3.0]}, open("events.json", "w"))
        a, b = (int(v) for v in sys.argv[2:4]) if len(sys.argv) > 3 else (0, int(math.ceil(TOTAL * FPS)))
        out = sys.argv[4] if len(sys.argv) > 4 else "video.mp4"
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for f in range(a, b): frame(c, f / FPS, surf); p.stdin.write(surf.get_data())
        p.stdin.close(); p.wait(); print("frames", a, b, "total", TOTAL)

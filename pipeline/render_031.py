"""Video 031 — WHAT IF #3: what if you took Antarctica's ice off? (teased in 030). Posts Sun 20 Dec 2026 10:00 Sydney.
One cut (~46 s; WHAT IF may run 30-110 s). Narrator ALICE (British, eleven_v4) + LIAM (American, reactions).
RELATABLE angle (Bidhan 2026-12-17): the winter date where the coat comes off and it's a different person -> the ice is
Antarctica's 2 km coat -> "tall, mysterious, has depth" -> "Okay. Put the coat back on." Opening: RELATABLE (030 was fact-first).
Facts: script_031.json note (UTAS 2025, UC Irvine 2019, Bedmap3 2025).
NEW LOOK v28 "coat off": icemap.py = NASA Blue Marble (EPSG:3031) peeled off a REAL Bedmap3 bed map (measured rock under the
ice), with a bright lifting edge; an x-ray circle that sees through the ice; real Pixabay footage between.
NEW transition: FROST (a sheet of ice crystals sweeps down the frame on every cut).
usage (work dir with meta.json, media/, ../map/ice_layers.npz):  python render_031.py stills <prefix> t1 t2 ... | beats | full [a b out]"""
import cairo, json, math, os, sys, glob, subprocess
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine
from engine import *
from photo import Photo, to_ctx, blur, haze
from photo import finish as _finish
from clips import extract, Clip
from icemap import IceMap, ll2xy
import flat

Image.MAX_IMAGE_PIXELS = None
INK = hexc("0B1A2B"); ICE = hexc("DFF3FF"); GLAC = hexc("5FD3F3"); CORAL = hexc("FF5A4D"); PINK = hexc("FF6FA8")
SUN = hexc("FFC94A"); PURP = hexc("6A3D9A"); MINT = hexc("3DDC97"); GREY = hexc("7B8794"); SEA = hexc("1470B8")
engine.CAP_ACCENT = GLAC


def finish(a, t, **kw): return _finish(haze(a, t), t, **kw)


meta = json.load(open("meta.json")); NL = len(meta); assert NL == 9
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
    raise KeyError(f"wt: word '{key}' not in line {i}")


def M(p): return [f for f in sorted(glob.glob(f"media/*{p}*")) if os.path.isfile(f) and os.path.getsize(f) > 100][0]


EXPANSE = Photo(M("7788590"), maxz=1.25)     # Peter_McNally: the ice sheet to the horizon
BERG = Photo(M("8016562"), maxz=1.25)        # AlKalenski: iceberg + Antarctic mountains
PEAKS = Photo(M("482689"), maxz=1.25)        # girlart39: Antarctic peaks
BEACH = Photo(M("1975405"), maxz=1.25)       # 12019: Fort Lauderdale beach from above (people tiny, no faces)
HG = Photo(M("hg"), maxz=1.1)                # 19th-c. print 'Hanging Gardens of Babylon' (PD, Commons)
DATE = Clip(extract(M("video_188778"), 1.0, 6, "clip_date", crop=(1300, 0, 1215, 2160)))      # NickyPe: couple in winter coats, back view
ALPS = Clip(extract(M("video_22512"), 2.0, 6, "clip_alps", crop=(880, 0, 810, 1440)))         # luc_toutsimplement: French Alps
FLOE = Clip(extract(M("video_147533"), 3.0, 6, "clip_floe", crop=(660, 0, 608, 1080)))        # Makri27: Antarctic sea ice from a drone
MAP = IceMap("../map"); pill, stamp = flat.pill, flat.stamp

flat.use_speaker_colours(engine, {"M": ("ALICE", "narrator", GLAC), "F": ("LIAM", "has been on dates", PINK)})
FIRST = {}
for _o, m in enumerate(meta): FIRST.setdefault(m["speaker"], _o)

GX, GY = (v / 1000 for v in ll2xy(-80.5, 76.0))          # Gamburtsev Mountains (km, EPSG:3031)
DX, DY = 2506.5, -420.5                                  # Denman trough: deepest bed in Bedmap3 near 66.75 S 99.5 E (km)
V_ALL = (900, 150, 4700); V_GAMB = (GX, GY, 1500); V_DEN = (DX, DY, 760)


def lerpv(a, b, k): q = ease(min(1, max(0, k))); return tuple(lerp(x, y, q) for x, y in zip(a, b))


def imap(c, t, view, peel=0.0, vign=0.2): to_ctx(c, _finish(MAP.frame(view, peel, t), t, vign=vign))


def ph(c, photo, t, d, z0=1.0, z1=1.12, f0=(0.5, 0.5), f1=(0.5, 0.5), vign=0.25):
    k = min(1, max(0, t) / max(d, 0.1)); to_ctx(c, finish(photo.kb(k, z0, z1, f0, f1), t, vign=vign))


def clip(c, cl, t, vign=0.15): to_ctx(c, finish(cl.at(t).astype(np.float32), t, vign=vign))


def series_bug(c, x=56, y=284):
    c.save(); c.translate(x, y); c.set_source_rgba(*INK, 0.9); rrect(c, 0, 0, 300, 60, 30); c.fill()
    c.set_source_rgb(*GLAC); rrect(c, 6, 6, 180, 48, 24); c.fill()
    text(c, "WHAT IF", 96, 41, 34, col=INK); text(c, "#3", 240, 42, 34, col=WHITE); c.restore()


def title(c, t):
    ribbon(c, "WHAT IF YOU TOOK", W / 2, 420, 74, t, bg=INK, fg=WHITE)
    ribbon(c, "ANTARCTICA'S ICE OFF?", W / 2, 545, 92, t, bg=GLAC, fg=INK)


def card(c, x, y, w, h, t, ang=0.0, col=WHITE, r=34):
    if t <= 0: return False
    k = back(min(1, t / 0.3)); c.save(); c.translate(x, y); c.rotate(ang); c.scale(k, k)
    c.set_source_rgba(0, 0, 0, 0.35); rrect(c, -w / 2 + 10, -h / 2 + 14, w, h, r); c.fill()
    c.set_source_rgb(*col); rrect(c, -w / 2, -h / 2, w, h, r); c.fill(); return True


def ring(c, x, y, r, t, col=GLAC, lab=None, ly=None, size=46):
    if t <= 0: return
    k = eout(min(1, t / 0.35)); c.set_line_width(10)
    for cc, ww in ((INK, 18), (col, 9)):
        c.set_source_rgb(*cc); c.set_line_width(ww); c.arc(x, y, r * (1.4 - 0.4 * k), -math.pi / 2, -math.pi / 2 + 2 * math.pi * k); c.stroke()
    if lab: pill(c, lab, x, ly if ly is not None else y - r - 60, size, t - 0.15, bgc=INK, fg=col)


def hud(c, lab, val, t, sub=None, col=GLAC):
    if not card(c, W / 2 - 20, 452, 860, 176, t, col=INK): return
    text(c, lab, -395, -34, 34, col=WHITE, align="left"); text(c, val, -395, 56, min(92, 92 * 520 / text_w(c, val, 92)), col=col, align="left")
    if sub: text(c, sub, 395, 56, 34, col=WHITE, align="right")
    c.restore()


def xray(c, t, view, cx, cy, r):
    """look v28: a circle that sees THROUGH the ice (radar view) — rock inside, ice outside"""
    a = MAP.frame(view, 0.0, t); b = MAP.frame(view, 1.0, t)
    yy, xx = np.mgrid[0:H, 0:W]; m = np.clip((r - np.hypot(xx - cx, yy - cy)) / 6, 0, 1)[..., None]
    to_ctx(c, _finish(a * (1 - m) + b * m, t, vign=0.2))
    for cc, ww in ((INK, 20), (GLAC, 10)): c.set_source_rgb(*cc); c.set_line_width(ww); c.arc(cx, cy, r, 0, 2 * math.pi); c.stroke()
    for j in range(3):      # radar ping
        q = (t * 0.8 + j / 3) % 1; c.set_source_rgba(*GLAC, 0.6 * (1 - q)); c.set_line_width(5); c.arc(cx, cy, r + 30 + 160 * q, 0, 2 * math.pi); c.stroke()


def src(c, s): source_tag(c, s, 1, y=1268, size=20)


MAPSRC = "Map: Bedmap3 (BAS/SCAR, 2025) + NASA Blue Marble · no meltwater drawn"


# ---------------- scenes ----------------
def s0(c, t, d):   # F "You know that winter date where the coat comes off... and it's a totally different person?"
    TW = PRE + wt(0, "winter") - 0.1; TC = PRE + wt(0, "coat") - 0.1; TT = PRE + wt(0, "totally") - 0.1
    if t < TW:      # frame 1 = the payoff: the coat half off a real map of Antarctica
        imap(c, t, (900, 150, 4700 - 300 * t), 0.55 + 0.05 * t, vign=0.15); title(c, 1 + t)
        src(c, MAPSRC)
    else:
        tt = t - TW; clip(c, DATE, tt)
        pill(c, "WINTER DATE", W / 2, 440, 66, tt, bgc=INK, fg=WHITE)
        if t > TC: stamp(c, "THE COAT COMES OFF...", W / 2, 600, t - TC, col=PINK, size=76, ang=-0.04)
        if t > TT: stamp(c, "NEW PERSON?!", W / 2 + 20, 1120, t - TT, col=GLAC, fg=INK, size=110, ang=0.05)
        src(c, "Video: NickyPe / Pixabay")
    series_bug(c)


def s1(c, t, d):   # M "Antarctica's the same. Take the ice off... and there's a mountain range under there the size of the Alps."
    TI = wt(1, "ice") - 0.2; TM = wt(1, "mountain") - 0.25; TA = wt(1, "alps") - 0.35
    if t < TM:
        p = ease((t - TI) / 0.9) if t > TI else 0
        imap(c, t, lerpv((900, 150, 5000), (900, 150, 4500), t / TM), p)
        if t < TI: pill(c, "ANTARCTICA", W / 2, 440, 72, t, bgc=INK, fg=WHITE)
        else: stamp(c, "ICE: OFF", W / 2, 440, t - TI, col=GLAC, fg=INK, size=100, ang=-0.05)
    else:
        k = (t - TM) / 1.1; v = lerpv((900, 150, 4500), V_GAMB, k); imap(c, t, v, 1.0)
        x, y = MAP.xy(GX * 1000, GY * 1000)
        ring(c, x, y, 230, t - TM - 0.6, col=SUN, lab="GAMBURTSEV MOUNTAINS", ly=y - 300)
        if t > TA:      # the real Alps, side by side
            if card(c, W / 2, 1010, 560, 400, t - TA, ang=0.03):
                c.save(); rrect(c, -270, -190, 540, 380, 24); c.clip(); a = ALPS.at(t - TA); s_ = to_surface(np.asarray(Image.fromarray(a.astype(np.uint8)).resize((540, 960)), np.float32)[290:670] / 255)
                c.set_source_surface(s_, -270, -190); c.paint(); c.restore()
                pill(c, "THE ALPS: SAME SCALE", 0, 150, 40, 1, bgc=INK, fg=SUN); c.restore()
    series_bug(c); src(c, MAPSRC + (" · Alps video: luc_toutsimplement" if t > TA else ""))


def s2(c, t, d):   # M "That coat is nearly two kilometres thick. Nobody has ever actually seen those mountains."
    TN = wt(2, "nobody") - 0.25; TK = wt(2, "two") - 0.1; TS = wt(2, "seen") - 0.1
    if t < TN:
        ph(c, EXPANSE, t, TN, 1.0, 1.15, (0.5, 0.55), (0.5, 0.6))
        k = eout((t - TK) / 0.9) if t > TK else 0
        hud(c, "THE COAT", f"≈ {1.95 * k:.1f} KM", t + 0.1, sub="AVERAGE THICKNESS")
        # thickness bar: 2 km of ice vs a person
        c.set_source_rgba(*INK, 0.8); rrect(c, 830, 640, 140, 560, 24); c.fill()
        c.set_source_rgb(*ICE); c.rectangle(850, 1180 - 520 * k, 100, 520 * k); c.fill()
        text(c, "ICE", 900, 1170 - 520 * k - 14, 34, col=GLAC) if k > 0.2 else None
        src(c, "Bedmap3 (BAS, 2025): average 1,948 m · Photo: Peter_McNally / Pixabay")
    else:
        tt = t - TN; v = (GX, GY, 1700 - 120 * tt); x, y = MAP.xy(GX * 1000, GY * 1000)
        xray(c, t, v, W / 2, 820, 300 + 20 * min(1, tt))
        if t > TS: stamp(c, "NEVER SEEN. ONLY RADAR.", W / 2, 1220, t - TS, col=INK, fg=ICE, size=66, ang=-0.03)
        pill(c, "FOUND BY SOUND WAVES, 1958", W / 2, 420, 44, tt, bgc=INK, fg=SUN)
        src(c, "Univ. of Tasmania, 2025 · " + MAPSRC)
    series_bug(c)


def s3(c, t, d):   # F "[sarcastic] Two kilometres. So... dressed for my office air-con."
    TD = wt(3, "dressed") - 0.15; TO = wt(3, "office") - 0.1
    ph(c, BERG, t, d, 1.0, 1.1, (0.4, 0.5), (0.45, 0.5))
    if card(c, W / 2 - 10, 800, 760, 640, t + 0.05, ang=-0.015):
        c.set_source_rgb(*SEA); rrect(c, -380, -320, 760, 110, 34); c.fill(); c.rectangle(-380, -260, 760, 50); c.fill()
        text(c, "OFFICE THERMOSTAT", 0, -248, 48, col=WHITE)
        k = eout(min(1, t / 1.2)); text(c, f"{int(round(lerp(24, 16, k)))}°C", 0, -40, 190, col=SEA)
        c.set_source_rgb(*hexc("D5DCE3")); c.rectangle(-330, 40, 660, 4); c.fill()
        if t > TD: text(c, "today's outfit:", 0, 130, 44, col=GREY); text(c, "1.9 KM OF ICE", 0, 220, 78, col=INK)
        c.restore()
    if t > TO: stamp(c, "DRESSED FOR IT", W / 2 + 20, 1210, t - TO, col=PINK, size=84, ang=-0.05)
    series_bug(c); src(c, "Photo: AlKalenski / Pixabay · thermostat = a joke")


def s4(c, t, d):   # M "[dramatic] Next door: a canyon three and a half kilometres below sea level. The deepest on land."
    TC = wt(4, "canyon") - 0.2; TT = wt(4, "three") - 0.1; TD = wt(4, "deepest") - 0.15
    v = lerpv(V_GAMB, V_DEN, t / (TC + 0.6)); imap(c, t, v, 1.0); x, y = MAP.xy(DX * 1000, DY * 1000)
    if t > TC:
        ring(c, x, y, 120, t - TC, col=CORAL, lab="DENMAN GLACIER", ly=y + 200)
        k = eout((t - TT) / 1.3) if t > TT else 0
        hud(c, "BELOW SEA LEVEL", f"{int(3500 * k):,} M", t - TC + 0.2, sub="UNDER THE ICE", col=CORAL)
    else: pill(c, "NEXT DOOR...", W / 2, 440, 66, t, bgc=INK, fg=WHITE)
    if t > TD: stamp(c, "DEEPEST CANYON ON LAND", W / 2, 1210, t - TD, col=CORAL, size=72, ang=-0.04)
    series_bug(c); src(c, "UC Irvine (Morlighem, 2019) · " + MAPSRC)


def s5(c, t, d):   # F "[excited] Tall, mysterious... AND has depth? I'd swipe right."
    TM = wt(5, "mysterious") - 0.1; TD = wt(5, "depth") - 0.15; TS = wt(5, "swipe") - 0.1
    clip(c, FLOE, t)
    sx = 0 if t < TS else 700 * ease((t - TS - 0.1) / 0.45); ang = 0.0 if t < TS else 0.25 * ease((t - TS - 0.1) / 0.45)
    if card(c, W / 2 - 10 + sx, 800, 760, 860, t + 0.1, ang=-0.012 + ang):
        c.save(); rrect(c, -380, -430, 760, 520, 34); c.clip(); s_ = _prof(); c.set_source_surface(s_, -380, -430); c.paint(); c.restore()
        text(c, "ANTARCTICA, 14M KM²", -350, 50, 50, col=WHITE, align="left", stroke=12)
        for j, (s_, st, col) in enumerate((("TALL", 0.05, GLAC), ("MYSTERIOUS", TM, PURP), ("HAS DEPTH", TD, CORAL))):
            if t < st: continue
            k = back(min(1, (t - st) / 0.22)); w = text_w(c, s_, 40) + 50
            c.save(); c.translate([-250, 60, -110][j] + (0 if j < 2 else 0), 180 + (j // 2) * 100); c.scale(k, k)
            c.set_source_rgb(*col); rrect(c, -w / 2, -36, w, 72, 36); c.fill(); text(c, s_, 0, 14, 40, col=WHITE); c.restore()
        text(c, "3.5 km deep. Up to 4.7 km of ice on top.", 0, 395, 38, col=GREY)
        if t > TS: text(c, "LIKE", -230, -300, 110, col=MINT, stroke=14)
        c.restore()
    if t > TS + 0.4: stamp(c, "IT'S A MATCH", W / 2 - 40, 1200, t - TS - 0.4, col=PINK, size=88, ang=-0.06)
    series_bug(c); src(c, "Video: Makri27 · Photo: girlart39 / Pixabay · profile = a joke")


_PR = []
def _prof():
    if not _PR:
        im = PEAKS.im; w, h = im.size; cw = min(w, h * 760 / 520); box = (w / 2 - cw / 2, 0, w / 2 + cw / 2, cw * 520 / 760)
        _PR.append(to_surface(np.asarray(im.resize((760, 520), Image.LANCZOS, box=box), np.float32) / 255))
    return _PR[0]


def s6(c, t, d):   # M "But take that coat off for real... and the seas rise about fifty-eight metres."
    TO = wt(6, "off") - 0.25; TS = wt(6, "seas") - 0.2; TF = wt(6, "fifty-eight") - 0.15
    if t < TS:
        p = ease((t - TO) / 0.8) if t > TO else 0
        imap(c, t, (900, 150, 5000), p)
        pill(c, "IF IT ALL MELTED...", W / 2, 440, 66, t - 0.2, bgc=INK, fg=WHITE)
        src(c, MAPSRC)
    else:
        tt = t - TS; ph(c, BEACH, tt, d - TS, 1.0, 1.08, (0.5, 0.45), (0.5, 0.4))
        k = eout((t - TF + 0.4) / 1.3) if t > TF - 0.4 else 0.08 * min(1, tt / 0.4)
        y0 = lerp(1500, 640, k)        # water creeping up the beach (drawn)
        g = cairo.LinearGradient(0, y0, 0, H); g.add_color_stop_rgba(0, *hexc("30C6C8"), 0.85); g.add_color_stop_rgba(1, *hexc("0F5E9C"), 0.92)
        c.move_to(0, H); [c.line_to(x, y0 + 14 * math.sin(x / 70 + t * 6)) for x in range(0, W + 21, 20)]; c.line_to(W, H); c.close_path(); c.set_source(g); c.fill()
        for j in range(14):      # ripples + sun glints so the water is never a flat band (edge-band check)
            yy = y0 + 60 + j * (H - y0) / 14 + 10 * math.sin(t * 2 + j); c.set_source_rgba(1, 1, 1, 0.22 + 0.1 * (j % 3)); c.set_line_width(4 + j % 3 * 2)
            c.move_to(0, yy); [c.line_to(x, yy + 9 * math.sin(x / (40 + 7 * j) + t * (3 + j % 4) + j)) for x in range(0, W + 21, 20)]; c.stroke()
        c.set_source_rgba(1, 1, 1, .85); c.set_line_width(12); c.move_to(0, y0); [c.line_to(x, y0 + 14 * math.sin(x / 70 + t * 6)) for x in range(0, W + 21, 20)]; c.stroke()
        hud(c, "SEA LEVEL", f"+{int(58 * k)} M", tt + 0.1, sub="IF ALL OF IT MELTED", col=SUN)
        src(c, "Bedmap3 (BAS, 2025): 58 m · Photo: 12019 / Pixabay · water drawn")
    series_bug(c)


def s7(c, t, d):   # F "[deadpan] Okay. Put the coat back on."
    TP = wt(7, "put") - 0.15
    p = 1.0 - (ease((t - TP) / 0.8) if t > TP else 0)
    imap(c, t, (900, 150, 4700), p, vign=0.15)
    if t > TP + 0.5: stamp(c, "COAT: BACK ON", W / 2, 820, t - TP - 0.5, col=GLAC, fg=INK, size=110, ang=-0.05)
    series_bug(c); src(c, MAPSRC)


def follow_card(c, y, t, sub):
    if card(c, W / 2, y, 920, 250, t, col=INK):
        c.set_source_rgb(*GLAC); rrect(c, -460, 105, 920, 20, 10); c.fill()
        text(c, "FOLLOW HOW ON EARTH", 0, -20, 66, col=WHITE); text(c, sub, 0, 64, 40, col=GLAC); c.restore()


def s8(c, t, d):   # M "[deadpan] How on Earth? [beat] Follow How On Earth for more. Next: the world wonder... that might be in the wrong city."
    TF = wt(8, "follow") - 0.12; TN = wt(8, "next") - 0.12; TW = wt(8, "wrong") - 0.15
    if t < TF:
        imap(c, t, (900, 150, 4300 - 200 * t), 0.5, vign=0.15)
        for s_, yy, key, col in (("HOW", 560, "how", WHITE), ("ON", 720, "on", WHITE), ("EARTH?", 910, "earth", GLAC)):
            if t > wt(8, key) - 0.06: text(c, s_, W / 2, yy, 170 if s_ != "ON" else 130, col=col, stroke=24)
        src(c, MAPSRC)
    elif t < TN:
        imap(c, t, (900, 150, 4100), 0.5, vign=0.15); follow_card(c, 760, t - TF, "A NEW WONDER EVERY DAY"); src(c, MAPSRC)
    else:
        tt = t - TN; ph(c, HG, tt, d - TN, 1.0, 1.08, (0.45, 0.5), (0.5, 0.45))
        ribbon(c, "ANCIENT 7 WONDERS 3/7", W / 2, 430, 66, tt, bg=SUN, fg=INK)
        pill(c, "THE WORLD WONDER...", W / 2, 560, 68, tt - 0.6, bgc=INK, fg=WHITE)
        if t > TW: stamp(c, "IN THE WRONG CITY?", W / 2 - 10, 1150, t - TW, col=CORAL, size=84, ang=-0.04)
        src(c, "Print: 'Hanging Gardens of Babylon', 19th century (public domain)")
    if t < TN: series_bug(c)


def s_end(c, t, d):   # same framing as frame 0 -> loops
    imap(c, t, (900, 150, 4700), 0.55, vign=0.15); title(c, 2)
    follow_card(c, 1120, t + 0.1, "NEXT: THE WONDER IN THE WRONG CITY?"); series_bug(c); src(c, MAPSRC)


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s_end]
SD = 0.34


def frost(c, t):
    """look v28 transition: a sheet of ice crystals sweeps down across the cut"""
    q = t / SD; y = lerp(-500, H + 300, ease(q)); h = 520 * math.sin(math.pi * min(1, q)) + 60
    g = cairo.LinearGradient(0, y - h, 0, y); g.add_color_stop_rgba(0, 0.88, 0.96, 1, 0); g.add_color_stop_rgba(0.6, 0.9, 0.97, 1, 0.85); g.add_color_stop_rgba(1, 1, 1, 1, 0.97)
    c.save(); c.move_to(0, y - h)
    for x in range(0, W + 41, 40): c.line_to(x, y + 30 * math.sin(x * 0.7 + 3) + 22 * ((x // 40) % 2))
    c.line_to(W, y - h); c.close_path(); c.set_source(g); c.fill()
    rs = np.random.default_rng(int(t * 30) % 5)
    for _ in range(26):           # crystal sparkles on the edge
        x = rs.uniform(0, W); yy = y + rs.uniform(-120, 20); s = rs.uniform(8, 22)
        c.set_source_rgba(1, 1, 1, 0.9); c.set_line_width(3)
        for a in range(3): c.move_to(x - s * math.cos(a * 1.047), yy - s * math.sin(a * 1.047)); c.line_to(x + s * math.cos(a * 1.047), yy + s * math.sin(a * 1.047))
        c.stroke()
    c.restore()


def frame(c, gt, surf):
    i = max((j for j in range(len(STARTS)) if STARTS[j] <= gt + 1e-9), key=lambda j: STARTS[j]); t = gt - STARTS[i]; d = DURS[i]
    c.set_source_rgb(*INK); c.paint(); SCENES[i](c, t, d)
    if i > 0 and t < SD: frost(c, t)
    badge(c, gt)
    if i < NL:
        lt = t - (PRE if i == 0 else 0)
        if lt >= 0:
            spk = meta[i]["speaker"]
            if FIRST.get(spk) == i: flat.name_tag(c, spk, lt + 0.2)
            captions(c, meta[i]["cap"], meta[i]["dur"], lt, speaker=spk, words=meta[i].get("words"))


def events():
    s = STARTS; p = PRE; ev = [("swipe", s[k]) for k in range(1, 10)]
    ev += [("whoosh", p + wt(0, "winter") - .12), ("pop", p + wt(0, "coat")), ("ding", p + wt(0, "totally"))]
    ev += [("crack", s[1] + wt(1, "ice") - .2), ("whoosh", s[1] + wt(1, "ice")), ("boom", s[1] + wt(1, "mountain") + .3), ("pop", s[1] + wt(1, "alps") - .3)]
    ev += [("tick", s[2] + wt(2, "two") + .15 * j) for j in range(6)] + [("thunk", s[2] + wt(2, "thick")), ("bubble", s[2] + wt(2, "nobody") - .2), ("thunk", s[2] + wt(2, "seen"))]
    ev += [("tick", s[3] + .1 + .2 * j) for j in range(6)] + [("pop", s[3] + wt(3, "dressed")), ("ding", s[3] + wt(3, "office"))]
    ev += [("whoosh", s[4] + .1), ("boom", s[4] + wt(4, "canyon"))] + [("tick", s[4] + wt(4, "three") + .14 * j) for j in range(9)] + [("thunk", s[4] + wt(4, "deepest"))]
    ev += [("pop", s[5] + .05), ("pop", s[5] + wt(5, "mysterious")), ("pop", s[5] + wt(5, "depth")), ("whoosh", s[5] + wt(5, "swipe")), ("match", s[5] + wt(5, "swipe") + .45)]
    ev += [("whoosh", s[6] + wt(6, "off") - .2), ("splash", s[6] + wt(6, "seas")), ("thunk", s[6] + wt(6, "fifty-eight") + .3)]   # 2026-12-18: no crack/roar here (>4 kHz share)
    ev += [("whoosh", s[7] + wt(7, "put")), ("thunk", s[7] + wt(7, "put") + .55)]
    ev += [("boom", s[8] + wt(8, "earth")), ("pop", s[8] + wt(8, "follow") - .1), ("whoosh", s[8] + wt(8, "next") - .1), ("thunk", s[8] + wt(8, "wrong") - .1), ("outro", s[9] + .15)]
    return ev


if __name__ == "__main__":
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    if sys.argv[1] == "stills":
        for x in sys.argv[3:]: frame(c, float(x), surf); surf.write_to_png(f"{sys.argv[2]}_{x}.png")
    elif sys.argv[1] == "beats":
        for i in range(NL): print(i, round(STARTS[i], 2), round(DURS[i], 2), meta[i]["cap"])
        print("TOTAL", round(TOTAL, 2))
    else:
        json.dump({"total": TOTAL, "events": sorted([e for e in events() if 0 <= e[1] < TOTAL], key=lambda e: e[1]), "voice_offset": PRE, "music_style": "default", "music_fade": 2.4}, open("events.json", "w"))
        a, b = (int(v) for v in sys.argv[2:4]) if len(sys.argv) > 3 else (0, int(math.ceil(TOTAL * FPS)))
        out = sys.argv[4] if len(sys.argv) > 4 else "video.mp4"
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for f in range(a, b): frame(c, f / FPS, surf); p.stdin.write(surf.get_data())
        p.stdin.close(); p.wait(); print("frames", a, b, "total", TOTAL)

"""Video 035 — WHAT IF #5: what if you switched off Niagara Falls? (teased in 034). Posts Thu 24 Dec 2026 10:00 Sydney.
One cut (WHAT IF series may run 30-110 s). Narrator BILL (American, eleven_v4) + JESSICA (American, reactions).
RELATABLE running gag: IT support — "have you tried turning it off and on again?" (line 1) -> the helpdesk ticket is
closed at the end: "off and on again, left the mess, every IT guy ever" (line 8).
Facts: see script_035.json note (niagarafallsusa.com, History.com, USACE Buffalo District / DVIDS).
NEW LOOK v32 "switched off": a giant wall switch (ON/OFF, drawn) flips the real Niagara footage off -> the REAL 1969
photos (USACE Buffalo District / DVIDS, public domain) shown as glossy proof prints over a blurred copy, an IT HELPDESK
ticket that opens and closes (callback), a stories-viewer card ("seen by 100,000"), counters for tons and visitors,
a 5-month calendar, drawn rock bolts on the real cliff. NEW transition: TV OFF (the frame collapses to a glowing line
and springs back, like an old TV switching off). NEW sfx (audio2 synth): click, powerdown, powerup.
No faces: colour-coded captions + name tags. No brand logos (the Pixabay makeup photo was dropped: it showed logos).
usage (work dir with meta.json, media/):  python render_035.py stills <prefix> t1 t2 ... | beats | full [a b out]"""
import cairo, json, math, os, sys, glob, subprocess
import numpy as np
from PIL import Image, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine
from engine import *
from photo import Photo, to_ctx, blur, haze
from photo import finish as _finish
from clips import extract, Clip
import flat

INK = hexc("0B1A2E"); SUN = hexc("FFC94A"); TEAL = hexc("2FD3C4"); RED = hexc("FF4D4D"); PINK = hexc("FF6FA8")
GREEN = hexc("3DDC84"); BLUE = hexc("3B82F6"); GREY = hexc("7B8794"); SNOW = hexc("F4F7FB"); ROCK = hexc("C98A4B")
engine.CAP_ACCENT = SUN


def finish(a, t, **kw): return _finish(haze(a, t), t, **kw)


meta = json.load(open("meta.json")); NL = len(meta); assert NL == 10
PRE, END = 0.2, 2.6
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


def M(p): return [f for f in sorted(glob.glob(f"media/*{p}*")) if os.path.isfile(f) and os.path.getsize(f) > 1000][0]


DRY_FRONT = M("dry5475549")     # 1969, the dry American Falls from below (W. Stratton, NFSPC / USACE via DVIDS, PD)
DRY_AIR = M("dry5475546")       # 1969, aerial: the dry riverbed + the city
DRY_SIDE = M("dry5475540")      # 1969, the viewing area beside the dry falls
AMF = Photo(M("p205384"), maxz=1.25)       # American Falls flowing (70154 / Pixabay)
AMF2 = Photo(M("p4991538"), maxz=1.25)     # American Falls front (DEZALB / Pixabay)
COINS = Photo(M("p2941901"), maxz=1.25)    # coins under water (freestocks-photos / Pixabay)
TRUCK = Photo(M("p4646927"), maxz=1.25)    # tipper truck + rock (MarvellousPhotos / Pixabay)
QAIT = Photo(M("pqaitbay"), maxz=1.2)      # Qaitbay citadel, Alexandria (islam102 / Pixabay)
DRONE = Clip(extract(M("v28669"), 0.5, 7.4, "clip_drone", crop=(1312, 0, 1215, 2160)))    # NorthBoundDrones / Pixabay
EDGE = Clip(extract(M("v114885"), 1.0, 9.0, "clip_edge", crop=(1100, 0, 1215, 2160)))     # Sarowar2222 / Pixabay
pill, stamp = flat.pill, flat.stamp

flat.use_speaker_colours(engine, {"M": ("BILL", "switched it off", SUN), "F": ("JESS", "works in IT (sadly)", PINK)})
FIRST = {}
for _o, m in enumerate(meta): FIRST.setdefault(m["speaker"], _o)

_BG, _PR = {}, {}


def bg_of(path, k):
    """full-frame blurred, darkened copy of a 1969 photo (so the print sits on its own colours, never a flat band)"""
    if path not in _BG:
        _BG[path] = Photo(path, maxz=1.3)
    a = _BG[path].kb(k, 1.15, 1.25)
    return blur(a.astype(np.uint8), 26, 0.62)


def print_surf(path, w):
    key = (path, w)
    if key not in _PR:
        im = Image.open(path).convert("RGB"); h = int(w * im.height / im.width)
        _PR[key] = (to_surface(np.asarray(im.resize((w, h), Image.LANCZOS), np.float32) / 255), h)
    return _PR[key]


def proof(c, path, t, d, x=W / 2, y=800, w=980, z0=1.0, z1=1.12, fx=0.5, fy=0.5, ang=-0.02, label=None):
    """a glossy 1969 print (white border, shadow) that slowly pushes in; the photo itself is never stretched"""
    s, h = print_surf(path, int(w * 1.25)); k = ease(min(1, max(0, t) / max(d, 0.1))); z = lerp(z0, z1, k)
    pop = back(min(1, max(0, t) / 0.3)) if t < 0.3 else 1.0
    ph = int(w * 0.92 * 0.69)
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(pop, pop)
    c.set_source_rgba(0, 0, 0, 0.4); rrect(c, -w / 2 + 14, -ph / 2 - 26 + 18, w, ph + 52 + (60 if label else 0), 10); c.fill()
    c.set_source_rgb(*SNOW); rrect(c, -w / 2, -ph / 2 - 26, w, ph + 52 + (60 if label else 0), 10); c.fill()
    iw = w - 40; c.save(); c.rectangle(-iw / 2, -ph / 2, iw, ph); c.clip()
    sw = w * 1.25; sc = max(iw / sw, ph / h) * z
    tx = min(-iw / 2, max(iw / 2 - sw * sc, -sw * sc * fx)); ty = min(-ph / 2, max(ph / 2 - h * sc, -h * sc * fy))
    c.translate(tx, ty); c.scale(sc, sc); c.set_source_surface(s, 0, 0); c.paint(); c.restore()
    if label: text(c, label, 0, ph / 2 + 52, 40, col=INK)
    c.restore()


def ph(c, photo, t, d, z0=1.0, z1=1.12, f0=(0.5, 0.5), f1=(0.5, 0.5), vign=0.25):
    k = min(1, max(0, t) / max(d, 0.1)); to_ctx(c, finish(photo.kb(k, z0, z1, f0, f1), t, vign=vign))


def clip(c, cl, t, vign=0.2, grey=0.0, dim=1.0):
    a = cl.at(t).astype(np.float32)
    if grey > 0: l = a.mean(2, keepdims=True); a = a * (1 - grey) + l * grey
    to_ctx(c, finish(a * dim, t, vign=vign))


def series_bug(c, x=56, y=284):
    c.save(); c.translate(x, y); c.set_source_rgba(*INK, 0.9); rrect(c, 0, 0, 300, 60, 30); c.fill()
    c.set_source_rgb(*SUN); rrect(c, 6, 6, 180, 48, 24); c.fill()
    text(c, "WHAT IF", 96, 41, 34, col=INK); text(c, "#5", 240, 42, 34, col=WHITE); c.restore()


def card(c, x, y, w, h, t, ang=0.0, col=WHITE, r=34):
    if t <= 0: return False
    k = back(min(1, t / 0.3)); c.save(); c.translate(x, y); c.rotate(ang); c.scale(k, k)
    c.set_source_rgba(0, 0, 0, 0.35); rrect(c, -w / 2 + 10, -h / 2 + 14, w, h, r); c.fill()
    c.set_source_rgb(*col); rrect(c, -w / 2, -h / 2, w, h, r); c.fill(); return True


def switch(c, x, y, s, on_k):
    """a big drawn wall switch; on_k 1 = ON (green, lever up), 0 = OFF (red, lever down)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgba(0, 0, 0, 0.35); rrect(c, -110 + 10, -170 + 14, 220, 340, 34); c.fill()
    g = cairo.LinearGradient(0, -170, 0, 170); g.add_color_stop_rgb(0, *hexc("F7F9FC")); g.add_color_stop_rgb(1, *hexc("C9D2DD"))
    c.set_source(g); rrect(c, -110, -170, 220, 340, 34); c.fill()
    for sx in (-1, 1): c.set_source_rgb(*hexc("9AA6B4")); c.arc(0, sx * 140, 9, 0, 2 * math.pi); c.fill()
    c.set_source_rgb(*hexc("2A3442")); rrect(c, -58, -100, 116, 200, 22); c.fill()
    col = lerpc(RED, GREEN, on_k); yy = lerp(32, -32, ease(on_k))
    c.set_source_rgb(*col); rrect(c, -50, yy - 60, 100, 120, 20); c.fill()
    c.set_source_rgba(1, 1, 1, 0.35); rrect(c, -42, yy - 52, 84, 36, 14); c.fill()
    text(c, "ON" if on_k > 0.5 else "OFF", 0, yy + 14, 38, col=WHITE)
    c.restore()


def counter(c, val, lab, t, y=452, col=SUN, sub=None):
    if not card(c, W / 2 - 20, y, 860, 170 if not sub else 200, t, col=INK): return
    text(c, lab, -395, -30, 34, col=WHITE, align="left")
    text(c, val, -395, 58, min(92, 92 * 760 / max(1, text_w(c, val, 92))), col=col, align="left")
    if sub: text(c, sub, 395, -30, 30, col=GREY, align="right")
    c.restore()


def src(c, s): source_tag(c, s, 1, y=1268, size=20)


def title(c, t):
    ribbon(c, "WHAT IF YOU SWITCHED", W / 2, 420, 78, t, bg=INK, fg=WHITE)
    ribbon(c, "OFF NIAGARA FALLS?", W / 2, 548, 98, t, bg=SUN, fg=INK)


def ticket(c, t, rows, status, scol, y=760, head="IT HELPDESK"):
    if not card(c, W / 2 - 20, y, 860, 700, t + 0.1, ang=-0.012): return
    c.set_source_rgb(*BLUE); rrect(c, -430, -350, 860, 110, 34); c.fill(); c.rectangle(-430, -290, 860, 50); c.fill()
    text(c, head, -390, -278, 48, col=WHITE, align="left"); text(c, "#1969", 390, -278, 44, col=SUN, align="right")
    yy = -170
    for s_, st, col in rows:
        if t < st: continue
        a = ease((t - st) / 0.2); text(c, s_, -390, yy, 44, col=col, align="left", alpha=a); yy += 86
    if status:
        s_, st = status
        if t > st:
            k = back(min(1, (t - st) / 0.25)); c.save(); c.translate(0, 250); c.scale(k, k)
            w = text_w(c, s_, 54) + 80; c.set_source_rgb(*scol); rrect(c, -w / 2, -48, w, 96, 48); c.fill()
            text(c, s_, 0, 20, 54, col=WHITE); c.restore()
    c.restore()


# ---------------- scenes ----------------
def s0(c, t, d):   # M "What if you switched off Niagara Falls? [beat] America actually did. In 1969."
    TO = PRE + wt(0, "off") + 0.05; TA = PRE + wt(0, "america") - 0.25; TD = PRE + wt(0, "did") - 0.05; TY = PRE + wt(0, "1969") - 0.1
    if t < TA:
        off = min(1, max(0, t - TO) / 0.25)
        clip(c, DRONE, t if t < TO else TO + (t - TO) * 0.2, grey=0.85 * off, dim=1 - 0.35 * off)
        title(c, 1 + t)
        switch(c, W / 2 + 300, 960, 1.05, 1 - ease(off))
        if t > TO + 0.1: stamp(c, "OFF", W / 2 - 220, 960, t - TO - 0.1, col=RED, size=120, ang=-0.08)
        src(c, "Video: NorthBoundDrones / Pixabay")
    else:
        tt = t - TA; to_ctx(c, finish(bg_of(DRY_FRONT, tt / (d - TA)), t, vign=0.2))
        proof(c, DRY_FRONT, tt, d - TA, y=780, z0=1.0, z1=1.1, label="AMERICAN FALLS, 1969")
        if t > TD: stamp(c, "THEY ACTUALLY DID", W / 2, 470, t - TD, col=RED, size=78, ang=-0.04)
        if t > TY: pill(c, "JUNE 1969 · US ARMY CORPS OF ENGINEERS", W / 2, 1180, 40, t - TY, bgc=INK, fg=SUN)
        src(c, "Photo 1969: W. Stratton, NFSPC · via USACE Buffalo District / DVIDS (public domain)")
    series_bug(c)


def s1(c, t, d):   # F "Did they try turning it off and on again?"
    TT = wt(1, "turning") - 0.1; TA = wt(1, "again") - 0.1
    to_ctx(c, finish(bg_of(DRY_FRONT, 1), t, vign=0.25))
    ticket(c, t, [("Issue: Niagara Falls", 0.0, INK), ("not running", 0.15, INK), ("Tried: turning it off", TT, RED), ("...and on again?", TA, RED)],
           None, None)
    series_bug(c); src(c, "Ticket = a joke")


def cofferdam(c, k, t):
    """drawn over the real 1969 aerial: the rock dam across the river channel (simplified, labelled)"""
    pts = [(330, 790), (500, 745), (680, 715), (860, 700)]
    n = max(2, int(len(pts) * 30 * ease(k)))
    c.save(); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for wdt, col, a in ((44, (0, 0, 0), 0.35), (30, ROCK, 1.0), (10, hexc("F3D2A2"), 0.9)):
        c.set_source_rgba(*col, a); c.set_line_width(wdt)
        for j in range(n):
            q = j / (len(pts) * 30); seg = min(len(pts) - 2, int(q * (len(pts) - 1))); u = q * (len(pts) - 1) - seg
            x = lerp(pts[seg][0], pts[seg + 1][0], u); y = lerp(pts[seg][1], pts[seg + 1][1], u)
            c.move_to(x, y) if j == 0 else c.line_to(x, y)
        c.stroke()
    c.restore()


def s2(c, t, d):   # M "Twenty-eight thousand tons of rock across the river... and the American Falls just stopped."
    TR = wt(2, "rock") - 0.1; TAC = wt(2, "across") - 0.15; TS = wt(2, "stopped") - 0.1
    if t < TAC:
        ph(c, TRUCK, t, TAC, 1.0, 1.15, (0.5, 0.55), (0.48, 0.6))
        n = int(28000 * ease(t / max(0.3, TR + 0.4)))
        counter(c, f"{n:,} TONS", "ROCK DUMPED IN THE RIVER", t + 0.1, sub="1,000+ TRUCKLOADS")
        src(c, "niagarafallsusa.com / History.com · Photo: MarvellousPhotos / Pixabay")
    else:
        tt = t - TAC; to_ctx(c, finish(bg_of(DRY_AIR, tt / (d - TAC)), t, vign=0.2))
        proof(c, DRY_AIR, tt, d - TAC, y=800, z0=1.0, z1=1.08, ang=0.015)
        cofferdam(c, tt / 0.8, t)
        if tt > 0.5: pill(c, "COFFERDAM · 600 FT", 600, 640, 44, tt - 0.5, bgc=ROCK, fg=INK)
        if t > TS: stamp(c, "JUST... STOPPED", W / 2, 1090, t - TS, col=RED, size=84, ang=-0.04)
        pill(c, "(HORSESHOE FALLS, CANADA, KEPT FLOWING)", W / 2, 1185, 34, tt, bgc=INK, fg=WHITE)
        src(c, "Photo 1969: W. Stratton, NFSPC · USACE / DVIDS (PD) · dam line drawn, simplified")
    series_bug(c)


def mirror(c, k, t):
    """a drawn compact mirror opening over the bare cliff"""
    c.save(); c.translate(W / 2, 800); c.scale(back(min(1, k)), back(min(1, k)))
    c.set_source_rgba(0, 0, 0, 0.35); c.arc(12, 16, 430, 0, 2 * math.pi); c.fill()
    g = cairo.LinearGradient(-430, -430, 430, 430); g.add_color_stop_rgb(0, *hexc("FFB3CF")); g.add_color_stop_rgb(1, *hexc("D9487E"))
    c.set_source(g); c.arc(0, 0, 430, 0, 2 * math.pi); c.fill()
    c.save(); c.arc(0, 0, 385, 0, 2 * math.pi); c.clip()
    s, h = print_surf(DRY_FRONT, 1250); sc = 1100 / 1250 * (1.35 + 0.05 * t)
    c.translate(-1250 * sc * 0.62, -h * sc * 0.55); c.scale(sc, sc); c.set_source_surface(s, 0, 0); c.paint(); c.restore()
    c.set_source_rgba(1, 1, 1, 0.22); c.move_to(-300, -150); c.line_to(-150, -300); c.line_to(-90, -250); c.line_to(-250, -90); c.close_path(); c.fill()
    c.restore()


def s3(c, t, d):   # F "Niagara Falls... without its makeup?"
    TW = wt(3, "without") - 0.12; TM = wt(3, "makeup") - 0.1
    to_ctx(c, finish(bg_of(DRY_FRONT, 0.5), t, vign=0.25))
    mirror(c, t / 0.3, t)
    if t > TW: pill(c, "NO FILTER. NO WATER.", W / 2, 330 + 120, 56, t - TW, bgc=INK, fg=WHITE)
    if t > TM: stamp(c, "BARE-FACED", W / 2, 1180, t - TM, col=PINK, size=100, ang=-0.05)
    series_bug(c); src(c, "Photo 1969: W. Stratton, NFSPC · USACE / DVIDS (PD)")


def s4(c, t, d):   # M "A hundred thousand people came in the first week. To stare at a dry cliff."
    TW = wt(4, "week") - 0.1; TS = wt(4, "stare") - 0.1; TD = wt(4, "dry") - 0.1
    to_ctx(c, finish(bg_of(DRY_SIDE, t / d), t, vign=0.2))
    proof(c, DRY_SIDE, t, d, y=830, z0=1.0, z1=1.12, ang=-0.015)
    n = int(100000 * ease(t / max(0.4, TW)))
    counter(c, f"{n:,}", "VISITORS", t + 0.1, sub="IN THE FIRST WEEK")
    if t > TD: stamp(c, "TO STARE AT A DRY CLIFF", W / 2, 1170, t - TD, col=TEAL, fg=INK, size=62, ang=-0.04)
    series_bug(c); src(c, "niagarafallsusa.com / History.com · Photo 1969: W. Stratton, NFSPC · USACE / DVIDS (PD)")


def eye(c, x, y, s, col):
    c.save(); c.translate(x, y); c.scale(s, s); c.set_source_rgb(*col); c.set_line_width(6)
    c.move_to(-30, 0); c.curve_to(-12, -22, 12, -22, 30, 0); c.curve_to(12, 22, -12, 22, -30, 0); c.stroke()
    c.arc(0, 0, 9, 0, 2 * math.pi); c.fill(); c.restore()


def s5(c, t, d):   # F "Like my ex. Watches every story, never says hi."
    TE = wt(5, "ex") - 0.1; TW = wt(5, "watches") - 0.12; TN = wt(5, "never") - 0.1
    to_ctx(c, finish(bg_of(DRY_SIDE, 1), t, vign=0.3))
    if card(c, W / 2 - 20, 760, 820, 760, t + 0.12, ang=0.012):
        c.set_source_rgb(*PINK); rrect(c, -410, -380, 820, 110, 34); c.fill(); c.rectangle(-410, -320, 820, 50); c.fill()
        eye(c, -330, -322, 1.0, WHITE); text(c, "SEEN BY 100,000", 30, -308, 52, col=WHITE)
        rows = (("niagara_fan_69", 0.1), ("dad_with_camera", 0.3), ("my ex", TE), ("my ex (again)", TW), ("my ex (2 a.m.)", TW + 0.45))
        for j, (n_, st) in enumerate(rows):
            if t < st: continue
            yy = -200 + j * 112; a = ease((t - st) / 0.2); hot = n_.startswith("my ex")
            c.set_source_rgba(*(PINK if hot else hexc("E6E9EE")), a); c.arc(-330, yy, 38, 0, 2 * math.pi); c.fill()
            text(c, n_, -270, yy + 16, 46, col=PINK if hot else INK, align="left", alpha=a)
            eye(c, 320, yy, 0.8, PINK if hot else GREY)
        c.restore()
    if t > TN: stamp(c, "NEVER SAYS HI", W / 2 + 10, 1200, t - TN, col=PINK, size=92, ang=-0.05)
    series_bug(c); src(c, "Viewer list = a joke")


def s6(c, t, d):   # M "On the riverbed: coins. Decades of wishes. And a rock pile so big, it might be holding the cliff up."
    TC = wt(6, "coins") - 0.1; TD = wt(6, "decades") - 0.1; TA = wt(6, "and") - 0.2; TH = wt(6, "holding") - 0.1
    if t < TA:
        ph(c, COINS, t, TA, 1.0, 1.2, (0.5, 0.5), (0.45, 0.45), vign=0.3)
        if t > TC: stamp(c, "COINS!", W / 2, 520, t - TC, col=SUN, fg=INK, size=130, ang=-0.06)
        if t > TD: pill(c, "DECADES OF WISHES", W / 2, 1170, 60, t - TD, bgc=INK, fg=SUN)
        src(c, "niagarafallsusa.com · Photo (not Niagara): freestocks-photos / Pixabay")
    else:
        tt = t - TA; to_ctx(c, finish(bg_of(DRY_FRONT, 0.2), t, vign=0.2))
        proof(c, DRY_FRONT, tt, d - TA, y=780, z0=1.0, z1=1.06, ang=-0.01)
        k = ease(tt / 0.5)
        c.save(); c.set_source_rgba(*SUN, 0.9 * k); c.set_line_width(8); c.set_dash([18, 12])
        c.move_to(130, 880); c.curve_to(300, 800, 700, 800, 950, 860); c.stroke(); c.restore()
        if tt > 0.3: pill(c, "THE ROCK PILE: UP TO 10 STOREYS", W / 2, 1000, 44, tt - 0.3, bgc=ROCK, fg=INK)
        if t > TH:
            stamp(c, "HOLDING THE CLIFF UP?", W / 2, 1150, t - TH, col=RED, size=70, ang=-0.04)
        src(c, "History.com (1975 IJC report) · Photo 1969: W. Stratton, NFSPC · USACE / DVIDS (PD)")
    series_bug(c)


def calendar(c, t, k):
    if not card(c, W / 2 - 20, 470, 860, 190, t, col=INK): return
    ms = ("JUN", "JUL", "AUG", "SEP", "OCT", "NOV")
    for j, mth in enumerate(ms):
        x = -350 + j * 140; on = k * 6 > j
        c.set_source_rgb(*(SUN if on else hexc("2A3A52"))); rrect(c, x - 58, -60, 116, 120, 18); c.fill()
        text(c, mth, x, 14, 40, col=INK if on else GREY)
    text(c, "1969", 0, -72, 30, col=WHITE); c.restore()


def bolt(c, x, y, k):
    if k <= 0: return
    q = back(min(1, k)); c.save(); c.translate(x, y); c.scale(q, q)
    c.set_source_rgb(*hexc("D7DEE6")); c.arc(0, 0, 22, 0, 2 * math.pi); c.fill()
    c.set_source_rgb(*hexc("5B6575")); c.set_line_width(6); c.move_to(-11, 0); c.line_to(11, 0); c.stroke(); c.restore()


def s7(c, t, d):   # M "So after five months, they bolted the loose rock, left the pile... and switched it back on."
    TB = wt(7, "bolted") - 0.1; TL = wt(7, "left") - 0.1; TS = wt(7, "switched") - 0.1; TO = wt(7, "on") - 0.05
    if t < TS + 0.35:
        to_ctx(c, finish(bg_of(DRY_FRONT, 0.6), t, vign=0.2))
        proof(c, DRY_FRONT, t, d, y=840, z0=1.06, z1=1.12, ang=0.01)
        calendar(c, t + 0.1, ease(t / 0.9))
        for j, (x, y) in enumerate(((260, 690), (420, 650), (600, 640), (760, 660), (880, 700))):
            bolt(c, x, y, (t - TB - 0.12 * j) / 0.2)
        if t > TB: pill(c, "BOLTED", W / 2, 640 - 30, 50, t - TB, bgc=BLUE, fg=WHITE)
        if t > TL: pill(c, "PILE: LEFT WHERE IT WAS", W / 2, 1180, 48, t - TL, bgc=ROCK, fg=INK)
        if t > TS - 0.3: switch(c, W / 2, 1000, 0.8, ease((t - TS) / 0.25))
        src(c, "History.com / niagarafallsusa.com · Photo 1969: W. Stratton, NFSPC · USACE / DVIDS (PD)")
    else:
        tt = t - TS - 0.35; ph(c, AMF, tt, d - TS, 1.0, 1.12, (0.4, 0.5), (0.45, 0.48))
        stamp(c, "BACK ON · 25 NOV 1969", W / 2, 500, tt, col=GREEN, fg=INK, size=72, ang=-0.04)
        src(c, "USACE Buffalo District · Photo: 70154 / Pixabay")
    series_bug(c)


def s8(c, t, d):   # F "Off and on again. Left the mess. Every IT guy ever."
    TL = wt(8, "left") - 0.1; TE = wt(8, "every") - 0.1
    ph(c, AMF2, t, d, 1.0, 1.1, (0.5, 0.5), (0.55, 0.5), vign=0.35)
    ticket(c, t, [("Issue: Niagara Falls", 0.0, INK), ("Fix: off and on again", 0.15, GREEN), ("Mess: left it", TL, RED), ("Customer: fine?", TL + 0.5, GREY)],
           ("TICKET CLOSED", TE), GREEN)
    if t > TE + 0.45: stamp(c, "EVERY IT GUY EVER", W / 2, 1180, t - TE - 0.45, col=BLUE, size=82, ang=-0.05)
    series_bug(c); src(c, "Ticket = a joke · Photo: DEZALB / Pixabay")


def follow_card(c, y, t, sub):
    if card(c, W / 2, y, 940, 250, t, col=INK):
        c.set_source_rgb(*SUN); rrect(c, -470, 105, 940, 20, 10); c.fill()
        text(c, "FOLLOW HOW ON EARTH", 0, -20, 66, col=WHITE); text(c, sub, 0, 64, min(42, 42 * 880 / text_w(c, sub, 42)), col=SUN); c.restore()


def s9(c, t, d):   # M "How on Earth? Follow How On Earth for more. Next: the ancient wonder that ended up... under a castle."
    TF = wt(9, "follow") - 0.12; TN = wt(9, "next") - 0.12; TA = wt(9, "ancient") - 0.12; TU = wt(9, "under") - 0.12
    if t < TN:
        clip(c, EDGE, t)
        if t < TF:
            for s_, yy, key, col in (("HOW", 560, "how", WHITE), ("ON", 720, "on", WHITE), ("EARTH?", 910, "earth", SUN)):
                if t > wt(9, key) - 0.06: text(c, s_, W / 2, yy, 170 if s_ != "ON" else 130, col=col, stroke=24)
        else: follow_card(c, 760, t - TF, "A NEW WONDER EVERY DAY")
        src(c, "Video: Sarowar2222 / Pixabay"); series_bug(c)
    else:
        tt = t - TN; ph(c, QAIT, tt, d - TN, 1.0, 1.1, (0.5, 0.55), (0.5, 0.6), vign=0.15)
        ribbon(c, "NEXT", W / 2, 430, 66, tt, bg=SUN, fg=INK)
        if t > TA: pill(c, "AN ANCIENT WONDER...", W / 2, 560, 60, t - TA, bgc=INK, fg=WHITE)
        if t > TU: stamp(c, "UNDER A CASTLE", W / 2 - 10, 1150, t - TU, col=RED, size=100, ang=-0.04)
        src(c, "Photo: islam102 / Pixabay · Alexandria, Egypt")


def s_end(c, t, d):   # same framing as frame 0 -> loops
    clip(c, DRONE, 0.0); title(c, 2); switch(c, W / 2 + 300, 960, 1.05, 1.0)
    follow_card(c, 1170, t + 0.1, "NEXT: THE ANCIENT WONDER UNDER A CASTLE"); series_bug(c)
    src(c, "Video: NorthBoundDrones / Pixabay")


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s_end]
SD = 0.36


def tv_off(c, surf, t):
    """look v32 transition: the incoming frame collapses to a glowing horizontal line (old TV switched off) and springs
    back open. Never black: the squeezed frame sits on a deep-teal glow with scanlines."""
    q = t / SD; open_ = abs(1 - 2 * min(1, q))          # 1 -> 0 -> 1
    sy = max(0.012, open_ ** 1.6)
    if sy > 0.97: return
    surf.flush(); img = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); ic = cairo.Context(img); ic.set_source_surface(surf, 0, 0); ic.paint()
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *hexc("0E3B4A")); g.add_color_stop_rgb(0.5, *hexc("1B6F7A")); g.add_color_stop_rgb(1, *hexc("0E3B4A"))
    c.set_source(g); c.paint()
    for yy in range(0, H, 8): c.set_source_rgba(1, 1, 1, 0.05); c.rectangle(0, yy, W, 2); c.fill()
    c.save(); c.translate(W / 2, H / 2); c.scale(1 + 0.15 * (1 - sy), sy); c.translate(-W / 2, -H / 2)
    c.set_source_surface(img, 0, 0); c.paint_with_alpha(0.95); c.restore()
    gl = cairo.LinearGradient(0, H / 2 - 60, 0, H / 2 + 60)
    for o, a in ((0, 0), (0.5, 0.85 * (1 - sy)), (1, 0)): gl.add_color_stop_rgba(o, 0.85, 1, 1, a)
    c.set_source(gl); c.rectangle(0, H / 2 - 60, W, 120); c.fill()


def frame(c, gt, surf):
    i = max((j for j in range(len(STARTS)) if STARTS[j] <= gt + 1e-9), key=lambda j: STARTS[j]); t = gt - STARTS[i]; d = DURS[i]
    c.set_source_rgb(*INK); c.paint(); SCENES[i](c, t, d)
    if i > 0 and t < SD and i in (1, 3, 5, 8, 10): tv_off(c, surf, t)
    elif i > 0 and t < 0.22: wipe(c, t, col=SUN)
    badge(c, gt)
    if i < NL:
        lt = t - (PRE if i == 0 else 0)
        if lt >= 0:
            spk = meta[i]["speaker"]
            if FIRST.get(spk) == i: flat.name_tag(c, spk, lt + 0.2)
            captions(c, meta[i]["cap"], meta[i]["dur"], lt, speaker=spk, words=meta[i].get("words"))


def events():
    s = STARTS; p = PRE; ev = [("whoosh", s[k] + 0.05) for k in (2, 4, 6, 7, 9)] + [("powerdown", s[k]) for k in (1, 3, 5, 8, 10)]
    ev += [("roar", 0.0), ("click", p + wt(0, "off") + .05), ("powerdown", p + wt(0, "off") + .1), ("boom", p + wt(0, "did")), ("pop", p + wt(0, "1969"))]
    ev += [("pop", s[1] + .1), ("pop", s[1] + .25), ("pop", s[1] + wt(1, "turning")), ("ding", s[1] + wt(1, "again"))]
    ev += [("tick", s[2] + .15 * j) for j in range(10)] + [("thunk", s[2] + wt(2, "rock")), ("crack", s[2] + wt(2, "across")), ("boom", s[2] + wt(2, "stopped"))]
    ev += [("pop", s[3] + .1), ("pop", s[3] + wt(3, "without")), ("scratch", s[3] + wt(3, "makeup"))]
    ev += [("tick", s[4] + .2 * j) for j in range(8)] + [("ding", s[4] + wt(4, "week")), ("thunk", s[4] + wt(4, "dry"))]
    ev += [("pop", s[5] + .1 + .2 * j) for j in range(2)] + [("pop", s[5] + wt(5, "ex")), ("pop", s[5] + wt(5, "watches")), ("pop", s[5] + wt(5, "watches") + .45), ("trombone", s[5] + wt(5, "never"))]
    ev += [("kaching", s[6] + wt(6, "coins")), ("pop", s[6] + wt(6, "decades")), ("thunk", s[6] + wt(6, "pile")), ("clank", s[6] + wt(6, "holding"))]
    ev += [("tick", s[7] + .15 * j) for j in range(6)] + [("clank", s[7] + wt(7, "bolted") + .12 * j) for j in range(3)]
    ev += [("thunk", s[7] + wt(7, "left")), ("click", s[7] + wt(7, "switched") - .05), ("powerup", s[7] + wt(7, "on") - .1), ("roar", s[7] + wt(7, "on"))]
    ev += [("pop", s[8] + .1), ("pop", s[8] + .25), ("pop", s[8] + wt(8, "left")), ("ding", s[8] + wt(8, "every")), ("thunk", s[8] + wt(8, "every") + .45)]
    ev += [("pop", s[9] + wt(9, "follow") - .1), ("whoosh", s[9] + wt(9, "next") - .1), ("thunk", s[9] + wt(9, "under") - .1), ("outro", s[10] + .15)]
    return ev


if __name__ == "__main__":
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    if sys.argv[1] == "stills":
        for x in sys.argv[3:]: frame(c, float(x), surf); surf.write_to_png(f"{sys.argv[2]}_{x}.png")
    elif sys.argv[1] == "beats":
        for i in range(NL): print(i, round(STARTS[i], 2), round(DURS[i], 2), meta[i]["cap"])
        print("TOTAL", round(TOTAL, 2))
    else:
        json.dump({"total": TOTAL, "events": sorted([e for e in events() if 0 <= e[1] < TOTAL], key=lambda e: e[1]), "voice_offset": PRE, "music_style": "americana", "music_fade": 2.4}, open("events.json", "w"))
        a, b = (int(v) for v in sys.argv[2:4]) if len(sys.argv) > 3 else (0, int(math.ceil(TOTAL * FPS)))
        out = sys.argv[4] if len(sys.argv) > 4 else "video.mp4"
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for f in range(a, b): frame(c, f / FPS, surf); p.stdin.write(surf.get_data())
        p.stdin.close(); p.wait(); print("frames", a, b, "total", TOTAL)

"""Video 034 — Christmas Island's red crabs, "the island that built a bridge... for crabs" (teased in 033).
Posts Wed 23 Dec 2026 10:00 Sydney. One cut (~44 s). Narrator JESS (Australian woman, shared, eleven_v4) + LIAM
(American, reactions). Normal video (033 was a what-if). CHRISTMAS SPECIAL bug.
RELATABLE running gag: everyone leaving the office at once on Christmas Eve -> the group chat that actually organised
something -> a leaf blower for my freeway on Christmas Eve (on-screen callback) -> "I can't get a girl to cross the road for me".
Facts: script_034.json note (AP 2025 / Christmas Island National Park; DCCEEW minister; CI Tourism Association 2015).
NEW LOOK v31 "crab crossing": hi-vis road-sign palette (crab red, sign yellow, asphalt), real Commons photos (Chris Bray,
Ian Usher, David Stanley's real ROAD CLOSURES sign, NASA astronaut photo of the island), a drawn road-sign HUD
("CRAB CROSSING" diamond), a scoreboard, chat bubbles, a drawn 5 m crab bridge over a real island road photo.
NEW transition: CRAB SCUTTLE (a line of drawn red crabs scuttles sideways across the cut, claws up).
usage (work dir with meta.json, media/):  python render_034.py stills <prefix> t1 t2 ... | beats | full [a b out]"""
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
INK = hexc("15171C"); ASPH = hexc("2E3138"); CRAB = hexc("E8392B"); SIGN = hexc("FFD23F"); LEAF = hexc("3DBE6E")
SEA = hexc("2BA8E0"); CREAM = hexc("FFF4DC"); GREY = hexc("8A929C"); PINK = hexc("FF7AB6")
engine.CAP_ACCENT = SIGN


def finish(a, t, **kw): return _finish(haze(a, t), t, **kw)


meta = json.load(open("meta.json")); NL = len(meta); assert NL == 8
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


BRAY = Photo(M("chris_bray"), maxz=1.2)                  # ChrisBrayPhotography CC BY-SA 4.0: red crabs on a road (portrait)
USHER = Photo(M("annual_migration"), maxz=1.25)          # Ian Usher CC BY-SA 3.0 (cropped): crabs on a forest track
SIGNP = Photo(M("25172962299"), maxz=1.3)                # David Stanley CC BY 2.0: RED CRAB MIGRATION ROAD CLOSURES sign
SPACE = Photo(M("STS007"), maxz=1.3)                     # NASA STS-7 astronaut photo of Christmas Island (PD)
FOREST = Photo(M("5775114458"), maxz=1.25)               # DIAC images CC BY 2.0: forest road on Christmas Island
COAST = M("24935368013")                                 # David Stanley CC BY 2.0: east coast of Christmas Island
NIAG = Photo(M("2771202"), maxz=1.2)                     # 6493990 / Pixabay: Niagara Falls
TRAFFIC = Clip(extract(M("video_215305"), 2.0, 6, "clip_traffic", crop=(656, 0, 608, 1080)))   # JamesBarley1985: Brisbane traffic, aerial
BLOWER = Clip(extract(M("video_137132"), 4.0, 6, "clip_blower", crop=(1300, 0, 1215, 2160)))   # Trek_Jason: leaf blower
pill, stamp = flat.pill, flat.stamp

flat.use_speaker_colours(engine, {"F": ("JESS", "lives near crabs", SIGN), "M": ("LIAM", "stuck in traffic", PINK)})
FIRST = {}
for _o, m in enumerate(meta): FIRST.setdefault(m["speaker"], _o)


def ph(c, photo, t, d, z0=1.0, z1=1.12, f0=(0.5, 0.5), f1=(0.5, 0.5), vign=0.25, lift=1.0, **kw):
    k = min(1, max(0, t) / max(d, 0.1)); a = photo.kb(k, z0, z1, f0, f1)
    if lift != 1.0: a = np.clip(a * lift, 0, 255)
    to_ctx(c, finish(a, t, vign=vign, **kw))


def clip(c, cl, t, vign=0.15, lift=1.0, add=0.0):
    a = cl.at(t).astype(np.float32) * lift + add; to_ctx(c, finish(np.clip(a, 0, 255), t, vign=vign))


_BG = {}
def blurbg(c, path, t, dim=0.85):
    if path not in _BG: _BG[path] = Photo(path, maxz=1.3)
    a = _BG[path].kb(min(1, t / 6), 1.0, 1.1); to_ctx(c, finish(blur(a.astype(np.uint8), 18, dim).astype(np.float32), t, vign=0.2))


def series_bug(c, x=56, y=284):
    c.save(); c.translate(x, y); c.set_source_rgba(*INK, 0.9); rrect(c, 0, 0, 430, 60, 30); c.fill()
    c.set_source_rgb(*CRAB); rrect(c, 6, 6, 418, 48, 24); c.fill()
    text(c, "CHRISTMAS SPECIAL", 215, 41, 32, col=WHITE); c.restore()


def crab(c, x, y, s, t, col=CRAB, claws=0.0):
    """our own drawn crab silhouette (round shell, 8 legs, two claws), legs ticking as it scuttles"""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgb(*col); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for side in (-1, 1):
        for j in range(4):
            ph_ = math.sin(t * 22 + j * 1.7 + side) * 0.25
            a0 = side * (0.35 + j * 0.28) + ph_ * side
            x1, y1 = side * 40, 10 + j * 6; x2, y2 = x1 + side * 34 * math.cos(a0 * 0.6), y1 + 34 + 6 * j
            c.move_to(side * 18, 6 + j * 5); c.line_to(x1, y1); c.line_to(x2, y2); c.stroke()
        up = claws * 0.9 + 0.15 * math.sin(t * 9 + side)
        cx, cy = side * 44, -22 - 26 * up
        c.move_to(side * 22, -10); c.line_to(cx, cy); c.stroke()
        c.save(); c.translate(cx, cy); c.rotate(side * (0.5 - up)); c.scale(1, 0.8); c.arc(0, -12, 17, 0, 2 * math.pi); c.fill(); c.restore()
    c.scale(1, 0.72); c.arc(0, 0, 40, 0, 2 * math.pi); c.fill()
    c.set_source_rgb(*WHITE)
    for side in (-1, 1): c.arc(side * 14, -40, 8, 0, 2 * math.pi); c.fill()
    c.set_source_rgb(*INK)
    for side in (-1, 1): c.arc(side * 14, -40, 4, 0, 2 * math.pi); c.fill()
    c.restore()


def card(c, x, y, w, h, t, ang=0.0, col=WHITE, r=34):
    if t <= 0: return False
    k = back(min(1, t / 0.3)); c.save(); c.translate(x, y); c.rotate(ang); c.scale(k, k)
    c.set_source_rgba(0, 0, 0, 0.35); rrect(c, -w / 2 + 10, -h / 2 + 14, w, h, r); c.fill()
    c.set_source_rgb(*col); rrect(c, -w / 2, -h / 2, w, h, r); c.fill(); return True


def bubble(c, s, x, y, t, right=False, col=WHITE, fg=INK, size=46, maxw=760, who=None):
    """chat bubble that pops in (own design, no app branding)"""
    if t <= 0: return
    k = back(min(1, t / 0.25)); size = min(size, size * (maxw - 70) / max(1, text_w(c, s, size))); w = min(maxw, text_w(c, s, size) + 70)
    h = size * 1.9; c.save(); c.translate(x, y); c.scale(k, k)
    c.set_source_rgba(0, 0, 0, 0.3); rrect(c, -w / 2 + 6, -h / 2 + 8, w, h, h / 2.2); c.fill()
    c.set_source_rgb(*col); rrect(c, -w / 2, -h / 2, w, h, h / 2.2); c.fill()
    tx = w / 2 - 30 if right else -w / 2 + 30
    c.move_to(tx, h / 2 - 10); c.line_to(tx + (24 if right else -24), h / 2 + 22); c.line_to(tx + (-30 if right else 30), h / 2 - 4); c.close_path(); c.fill()
    text(c, s, 0, size * 0.36, size, col=fg)
    if who: text(c, who, -w / 2 + 30, -h / 2 - 12, 28, col=WHITE, align="left", stroke=6)
    c.restore()


def diamond(c, x, y, s, t, lab="CRAB CROSSING"):
    """a yellow warning-sign diamond with a crab on it (our own sign design)"""
    if t <= 0: return
    k = back(min(1, t / 0.3)); c.save(); c.translate(x, y); c.scale(k * s, k * s); c.rotate(math.pi / 4 + 0.04 * math.sin(t * 3))
    c.set_source_rgba(0, 0, 0, 0.35); rrect(c, -118, -110, 236, 236, 22); c.fill()
    c.set_source_rgb(*INK); rrect(c, -120, -120, 240, 240, 24); c.fill()
    c.set_source_rgb(*SIGN); rrect(c, -108, -108, 216, 216, 18); c.fill(); c.restore()
    crab(c, x, y + 8 * s, 0.95 * s * k, t, col=INK, claws=0.5)
    if lab: pill(c, lab, x, y + 230 * s, 40, t - 0.15, bgc=INK, fg=SIGN)


def src(c, s): source_tag(c, s, 1, y=1268, size=20)


def counter(c, x, y, t, n, label, col=SIGN, size=104):
    k = eout(min(1, max(0, t) / 1.0)); v = int(n * k)
    if card(c, x, y, 880, 200, t, col=INK):
        text(c, f"{v:,}", 0, 22, size, col=col); text(c, label, 0, 78, 34, col=WHITE); c.restore()


# ---------------- scenes ----------------
def title(c, t):
    ribbon(c, "THIS ISLAND CLOSES", W / 2, 440, 80, t, bg=INK, fg=WHITE)
    ribbon(c, "ITS ROADS FOR CRABS", W / 2, 565, 84, t, bg=CRAB, fg=WHITE)


def s0(c, t, d):   # F "[dramatic] Every year, this island closes its roads... for a hundred million crabs heading to the sea."
    TC = PRE + wt(0, "closes") - 0.1; TF = PRE + wt(0, "for") - 0.1; TH = PRE + wt(0, "hundred") - 0.1; TS = PRE + wt(0, "sea") - 0.15
    if t < TF:      # frame 1 = the payoff: crabs on a road + the claim; the crabs scuttle in at once
        ph(c, BRAY, t, TF + 1, 1.18, 1.06, (0.5, 0.62), (0.5, 0.6), vign=0.2); title(c, 1 + t)
        if t > TC: stamp(c, "ROAD CLOSED", W / 2, 1150, t - TC, col=SIGN, fg=INK, size=86, ang=0.04)
        for j in range(5): crab(c, -120 + ((t * 420 + j * 260) % 1400), 1225 - 30 * (j % 2), 0.75, t)
        src(c, "Photo: Chris Bray, CC BY-SA 4.0 (Wikimedia Commons)")
    elif t < TH:     # the REAL road-closure sign on the island
        tt = t - TF; ph(c, SIGNP, tt, 2.5, 1.35, 1.5, (0.22, 0.52), (0.2, 0.42), vign=0.2)
        stamp(c, "REAL SIGN", W / 2 + 190, 1150, tt - 0.1, col=CRAB, size=80, ang=-0.06)
        src(c, "Photo: David Stanley, CC BY 2.0 (Wikimedia Commons)")
    else:
        tt = t - TH; ph(c, USHER, tt, d - TH + 1, 1.25, 1.12, (0.35, 0.5), (0.5, 0.55), vign=0.2)
        counter(c, W / 2, 560, tt, 100_000_000, "RED CRABS, EVERY YEAR")
        if t > TS:
            pill(c, "FOREST  ->  THE SEA", W / 2, 1150, 60, t - TS, bgc=SEA, fg=WHITE)
        src(c, "Photo: Ian Usher, CC BY-SA 3.0 (Wikimedia Commons) · up to 100 million: Christmas Island National Park / AP")
    series_bug(c)


def s1(c, t, d):   # M "[sarcastic] Oh, so it's everyone leaving the office on Christmas Eve."
    TE = wt(1, "everyone") - 0.1; TC = wt(1, "christmas") - 0.1
    clip(c, TRAFFIC, t, lift=1.35, add=18)
    bubble(c, "boss: you can head off early :)", W / 2 - 60, 520, t - 0.05, col=WHITE)
    if t > TE: bubble(c, "EVERYONE, AT 3:01 PM:", W / 2 + 60, 700, t - TE, right=True, col=PINK, fg=WHITE)
    if t > TC: stamp(c, "DEC 24 ENERGY", W / 2, 1110, t - TC, col=SIGN, fg=INK, size=92, ang=-0.05)
    series_bug(c); src(c, "Video: JamesBarley1985 / Pixabay (Brisbane) · chat = a joke")


def s2(c, t, d):   # F "About twelve hundred people live here. The crabs win, eighty thousand to one... and they all wear red."
    TL = wt(2, "live") - 0.2; TW = wt(2, "win") - 0.2; TE = wt(2, "eighty") - 0.1; TR = wt(2, "red") - 0.15
    if t < TW:
        ph(c, SPACE, t, TW + 1, 1.0, 1.35, (0.5, 0.5), (0.55, 0.5), vign=0.2)
        pill(c, "CHRISTMAS ISLAND, INDIAN OCEAN", W / 2, 420, 46, t - 0.05, bgc=INK, fg=SEA)
        if t > TL: counter(c, W / 2, 1100, t - TL, 1200, "PEOPLE LIVE HERE", col=WHITE, size=110)
        src(c, "Photo: NASA, STS-7 astronauts (public domain)")
    elif t < TR:
        tt = t - TW; blurbg(c, COAST, tt, dim=0.8)
        if card(c, W / 2, 780, 900, 560, tt, col=INK, ang=-0.01):
            text(c, "SCOREBOARD", 0, -200, 44, col=GREY)
            c.set_source_rgb(*ASPH); rrect(c, -420, -150, 400, 330, 24); c.fill(); rrect(c, 20, -150, 400, 330, 24); c.fill()
            text(c, "PEOPLE", -220, -90, 44, col=WHITE); text(c, "CRABS", 220, -90, 44, col=CRAB)
            text(c, "1", -220, 90, 150, col=WHITE)
            k = eout(min(1, max(0, t - TE) / 0.9)); text(c, f"{int(80000 * k):,}" if t > TE else "?", 220, 80, 104, col=SIGN)
            c.restore()
        if t > TE + 0.6: stamp(c, "CRABS WIN", W / 2, 1150, t - TE - 0.6, col=CRAB, size=96, ang=0.05)
        src(c, "1,200 people, up to 100 million crabs (AP / Christmas Island National Park) · photo: David Stanley, CC BY 2.0")
    else:
        tt = t - TR; ph(c, BRAY, tt, 2, 1.55, 1.62, (0.4, 0.78), (0.4, 0.78), vign=0.25)
        stamp(c, "DRESS CODE: RED", W / 2, 520, tt, col=CRAB, size=92, ang=-0.04)
        src(c, "Photo: Chris Bray, CC BY-SA 4.0")
    series_bug(c)


def s3(c, t, d):   # M "[laughs] Matching outfits. A group chat that actually organised something."
    TG = wt(3, "group") - 0.1; TA = wt(3, "actually") - 0.1; TS = wt(3, "something") - 0.1
    ph(c, USHER, t, d, 1.05, 1.15, (0.5, 0.5), (0.55, 0.45), vign=0.2)
    c.save(); c.set_source_rgba(*INK, 0.35); c.paint(); c.restore()
    pill(c, "THE CRAB GROUP CHAT (100,000,000)", W / 2, 400, 40, t - 0.05, bgc=CRAB, fg=WHITE)
    bubble(c, "dress code: RED", W / 2 - 120, 560, t - 0.1, col=WHITE, who="mum crab")
    if t > TG: bubble(c, "leaving for the sea NOW", W / 2 + 80, 740, t - TG, right=True, col=SIGN, who="crab #4,812,331")
    if t > TA: bubble(c, "omw", W / 2 - 220, 920, t - TA, col=WHITE, who="99,999,998 others")
    if t > TS: stamp(c, "IT ACTUALLY HAPPENED", W / 2, 1140, t - TS, col=LEAF, fg=INK, size=80, ang=-0.05)
    series_bug(c); src(c, "Photo: Ian Usher, CC BY-SA 3.0 (Wikimedia Commons) · chat = a joke")


def fence(c, y, k, t):
    """drawn temporary crab fence along the road edge"""
    c.set_source_rgba(*SIGN, 0.9); c.set_line_width(10)
    x1 = lerp(-20, W + 20, k); c.move_to(-20, y); c.line_to(x1, y); c.stroke()
    for x in range(0, int(x1), 90):
        c.set_source_rgb(*INK); c.rectangle(x, y - 40, 10, 80); c.fill()
    c.set_source_rgba(1, 1, 1, 0.55); c.rectangle(-20, y - 34, x1 + 20, 28); c.fill()


def s4(c, t, d):   # F "Rangers fence off the roads and build dozens of crab tunnels. The tiny ones? Locals clear them... with leaf blowers."
    TF = wt(4, "fence") - 0.15; TT = wt(4, "tunnels") - 0.3; TY = wt(4, "tiny") - 0.1; TB = wt(4, "leaf") - 0.12
    if t < TY:
        ph(c, FOREST, t, TY + 1, 1.12, 1.02, (0.74, 0.55), (0.72, 0.55), vign=0.15, lift=1.25)
        if t > TF: fence(c, 1230, eout((t - TF) / 0.8), t)
        if t > TT:      # a tunnel mouth under the road with crabs going in
            k = back(min(1, (t - TT) / 0.3)); c.save(); c.translate(W / 2, 1060); c.scale(k, k)
            c.set_source_rgb(*hexc("9AA3AD")); c.arc(0, 0, 150, math.pi, 2 * math.pi); c.close_path(); c.fill()
            c.set_source_rgb(*INK); c.arc(0, 0, 112, math.pi, 2 * math.pi); c.close_path(); c.fill(); c.restore()
            for j in range(4): crab(c, W / 2 - 330 + ((t - TT) * 260 + j * 95) % 330, 1040, 0.42, t)
            pill(c, "DOZENS OF CRAB TUNNELS", W / 2, 840, 56, t - TT, bgc=SIGN, fg=INK)
        diamond(c, W / 2, 560, 0.85, t - 0.1, lab=None)
        src(c, "Photo: DIAC images, CC BY 2.0 · fences + tunnels: Parks Australia / DCCEEW · tunnel drawn")
    elif t < TB:
        tt = t - TY; ph(c, USHER, tt, 2, 1.6, 1.75, (0.15, 0.75), (0.15, 0.75), vign=0.25)
        pill(c, "BABY CRABS: ~5 MM", W / 2, 520, 60, tt, bgc=INK, fg=SIGN)
        src(c, "Photo: Ian Usher, CC BY-SA 3.0 (adult crabs) · baby size: Parks Australia")
    else:
        tt = t - TB; clip(c, BLOWER, tt + 1.0, lift=1.1)
        stamp(c, "LEAF BLOWERS. REALLY.", W / 2, 520, tt, col=SIGN, fg=INK, size=84, ang=-0.04)
        if tt > 0.7:
            if card(c, W / 2, 1100, 820, 170, tt - 0.7, col=WHITE, ang=0.03):
                text(c, "ALSO NEEDED:", 0, -22, 36, col=GREY); text(c, "MY FREEWAY, DEC 24", 0, 42, 56, col=CRAB); c.restore()
        src(c, "Video: Trek_Jason / Pixabay · \"we use leaf blowers\": Christmas Island National Park (AP, 2025)")
    series_bug(c)


def bridge(c, t, k, y0=1250):
    """a drawn crab bridge arching over a real road (the real one: ~5 m, over the island's busiest road, 2015)"""
    L, R = 110, W - 110; top = y0 - 330
    c.set_line_width(26); c.set_source_rgb(*hexc("5B6470"))
    for x in (L + 40, R - 40): c.move_to(x, y0 + 40); c.line_to(x, top + 70); c.stroke()      # legs
    c.save(); c.rectangle(0, 0, W * k, H); c.clip()
    c.set_source_rgb(*hexc("7D8794")); c.set_line_width(46)
    c.move_to(L - 40, y0 + 40); c.curve_to(L + 80, top, R - 80, top, R + 40, y0 + 40); c.stroke()
    c.set_source_rgb(*hexc("4A7A3A")); c.set_line_width(16)                                    # mesh deck
    c.move_to(L - 40, y0 + 18); c.curve_to(L + 80, top - 22, R - 80, top - 22, R + 40, y0 + 18); c.stroke()
    c.restore()
    for j in range(7):     # crabs walking over the top
        q = ((t * 0.18 + j / 7) % 1) * min(1, k * 1.2)
        x = lerp(L - 40, R + 40, q); yy = (1 - q) ** 3 * (y0 + 18) + 3 * (1 - q) ** 2 * q * (top - 22) + 3 * (1 - q) * q * q * (top - 22) + q ** 3 * (y0 + 18)
        crab(c, x, yy - 26, 0.36, t + j)
    # 5 m measuring line
    c.set_source_rgb(*SIGN); c.set_line_width(6); c.move_to(R + 60 - 140, y0 + 40); c.line_to(R + 60 - 140, top + 20); c.stroke()


def s5(c, t, d):   # F "And over the busiest road... they built a bridge. Five metres tall. Just for crabs."
    TBR = wt(5, "bridge") - 0.25; TF = wt(5, "five") - 0.1; TJ = wt(5, "just") - 0.1
    ph(c, FOREST, t, d, 1.0, 1.08, (0.72, 0.55), (0.72, 0.57), vign=0.15, lift=1.25)
    pill(c, "THE ISLAND'S BUSIEST ROAD", W / 2, 420, 52, t - 0.05, bgc=INK, fg=WHITE)
    if t > TBR: bridge(c, t, eout((t - TBR) / 0.8))
    if t > TF: stamp(c, "5 METRES TALL", W / 2 - 40, 560, t - TF, col=SIGN, fg=INK, size=88, ang=-0.04)
    if t > TJ: stamp(c, "JUST FOR CRABS", W / 2 + 20, 1210, t - TJ, col=CRAB, size=90, ang=0.05)
    series_bug(c); src(c, "Bridge drawn from descriptions (5 m, 2015: CI Tourism Assoc. / Parks) · road photo: DIAC images, CC BY 2.0")


def s6(c, t, d):   # M "[deadpan] A bridge. For crabs. I can't get a girl to cross the road for me."
    TC = wt(6, "can't") - 0.1; TR = wt(6, "road") - 0.1
    ph(c, FOREST, t + 4, d + 5, 1.08, 1.1, (0.72, 0.57), (0.72, 0.58), vign=0.2, lift=1.1)
    bridge(c, t + 6, 1.0)
    c.save(); c.set_source_rgba(*INK, 0.35 * min(1, t / 0.3)); c.paint(); c.restore()
    if card(c, W / 2, 640, 860, 300, t - 0.05, col=WHITE, ang=-0.02):
        text(c, "BRIDGES BUILT FOR...", 0, -80, 40, col=GREY)
        text(c, "CRABS:", -380, 10, 54, col=INK, align="left"); text(c, "1", 330, 12, 64, col=LEAF)
        text(c, "ME:", -380, 96, 54, col=INK, align="left"); text(c, "0" if t > TC else "", 330, 98, 64, col=CRAB)
        c.restore()
    if t > TC: bubble(c, "\"ugh, it's across the road\"", W / 2 + 40, 960, t - TC, right=True, col=PINK, fg=WHITE, who="my date")
    if t > TR: stamp(c, "LEFT ON READ", W / 2, 1180, t - TR, col=CRAB, size=96, ang=-0.05)
    series_bug(c); src(c, "Bridge drawn · chat = a joke")


def follow_card(c, y, t, sub):
    if card(c, W / 2, y, 920, 250, t, col=INK):
        c.set_source_rgb(*CRAB); rrect(c, -460, 105, 920, 20, 10); c.fill()
        text(c, "FOLLOW HOW ON EARTH", 0, -20, 66, col=WHITE); text(c, sub, 0, 64, 40, col=SIGN); c.restore()


def s7(c, t, d):   # F "[deadpan] How on Earth? [beat] Follow How On Earth for more. Next: what if you switched off Niagara Falls?"
    TF = wt(7, "follow") - 0.12; TN = wt(7, "next") - 0.12; TS = wt(7, "switched") - 0.15; TNI = wt(7, "niagara") - 0.15
    if t < TF:
        ph(c, BRAY, t, d, 1.05, 1.12, (0.5, 0.6), (0.5, 0.56), vign=0.2)
        for s_, yy, key, col in (("HOW", 560, "how", WHITE), ("ON", 720, "on", WHITE), ("EARTH?", 910, "earth", SIGN)):
            if t > wt(7, key) - 0.06: text(c, s_, W / 2, yy, 170 if s_ != "ON" else 130, col=col, stroke=24)
        src(c, "Photo: Chris Bray, CC BY-SA 4.0")
    elif t < TN:
        ph(c, BRAY, t, d, 1.12, 1.15, (0.5, 0.56), (0.5, 0.55), vign=0.2); follow_card(c, 760, t - TF, "A NEW WONDER EVERY DAY")
        src(c, "Photo: Chris Bray, CC BY-SA 4.0")
    else:
        tt = t - TN; ph(c, NIAG, tt, 3, 1.3, 1.45, (0.5, 0.5), (0.45, 0.5), vign=0.2)
        ribbon(c, "WHAT IF #5", W / 2, 430, 66, tt, bg=SEA, fg=WHITE)
        if t > TS:      # a big drawn OFF switch
            k = back(min(1, (t - TS) / 0.3)); c.save(); c.translate(W / 2, 800); c.scale(k, k)
            c.set_source_rgb(*INK); rrect(c, -110, -170, 220, 340, 40); c.fill(); c.set_source_rgb(*WHITE); rrect(c, -80, -140, 160, 280, 30); c.fill()
            flip = min(1, max(0, (t - TS - 0.25) / 0.15)); c.set_source_rgb(*(CRAB if flip > 0.5 else LEAF)); rrect(c, -60, lerp(-120, 0, flip), 120, 120, 24); c.fill()
            text(c, "OFF" if flip > 0.5 else "ON", 0, 230, 60, col=WHITE, stroke=10); c.restore()
        if t > TNI: stamp(c, "SWITCH OFF NIAGARA FALLS?", W / 2 - 10, 1140, t - TNI, col=CRAB, size=70, ang=-0.04)
        src(c, "Photo: 6493990 / Pixabay")
    if t < TN: series_bug(c)


def s_end(c, t, d):   # same framing as frame 0 -> loops
    ph(c, BRAY, 0, 1, 1.18, 1.18, (0.5, 0.62), (0.5, 0.62), vign=0.2); title(c, 2)
    follow_card(c, 1120, t + 0.1, "NEXT: SWITCH OFF NIAGARA FALLS?"); series_bug(c)
    src(c, "Photo: Chris Bray, CC BY-SA 4.0")


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s_end]
SD = 0.36


def scuttle(c, t):
    """look v31 transition: a line of drawn red crabs scuttles sideways across the cut, claws up"""
    q = t / SD
    for row in range(3):
        y = 500 + row * 420; dirn = 1 if row % 2 == 0 else -1
        for j in range(6):
            x = (-300 + (q * 1.0) * (W + 900) - j * 170) if dirn > 0 else (W + 300 - q * (W + 900) + j * 170)
            crab(c, x, y + 40 * math.sin(j + row), 1.25, t * 3 + j, claws=1.0)


def frame(c, gt, surf):
    i = max((j for j in range(len(STARTS)) if STARTS[j] <= gt + 1e-9), key=lambda j: STARTS[j]); t = gt - STARTS[i]; d = DURS[i]
    c.set_source_rgb(*INK); c.paint(); SCENES[i](c, t, d)
    if i > 0 and t < SD: scuttle(c, t)
    badge(c, gt)
    if i < NL:
        lt = t - (PRE if i == 0 else 0)
        if lt >= 0:
            spk = meta[i]["speaker"]
            if FIRST.get(spk) == i: flat.name_tag(c, spk, lt + 0.2)
            captions(c, meta[i]["cap"], meta[i]["dur"], lt, speaker=spk, words=meta[i].get("words"))


def events():
    s = STARTS; p = PRE; ev = [("swipe", s[k]) for k in range(1, 9)]
    ev += [("thunk", p + wt(0, "closes")), ("ding", p + wt(0, "for")), ("whoosh", p + wt(0, "hundred") - .15)] + [("tick", p + wt(0, "hundred") + .1 * j) for j in range(8)] + [("splash", p + wt(0, "sea"))]
    ev += [("pop", s[1] + .05), ("pop", s[1] + wt(1, "everyone")), ("thunk", s[1] + wt(1, "christmas"))]
    ev += [("tick", s[2] + wt(2, "live") + .1 * j) for j in range(6)] + [("whoosh", s[2] + wt(2, "win") - .2), ("ding", s[2] + wt(2, "eighty") + .8), ("scratch", s[2] + wt(2, "red"))]
    ev += [("pop", s[3] + .1), ("pop", s[3] + wt(3, "group")), ("pop", s[3] + wt(3, "actually")), ("match", s[3] + wt(3, "something"))]
    ev += [("clank", s[4] + wt(4, "fence")), ("thunk", s[4] + wt(4, "tunnels")), ("whoosh", s[4] + wt(4, "tiny") - .1), ("buzz", s[4] + wt(4, "leaf")), ("pop", s[4] + wt(4, "leaf") + .7)]
    ev += [("clank", s[5] + wt(5, "bridge")), ("ding", s[5] + wt(5, "five")), ("thunk", s[5] + wt(5, "just"))]
    ev += [("pop", s[6] + .05), ("pop", s[6] + wt(6, "can't")), ("trombone", s[6] + wt(6, "road") + .1)]
    ev += [("thunk", s[7] + wt(7, "earth") + .35), ("pop", s[7] + wt(7, "follow") - .1), ("whoosh", s[7] + wt(7, "next") - .1), ("tink", s[7] + wt(7, "switched") + .25), ("outro", s[8] + .15)]
    return ev


if __name__ == "__main__":
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    if sys.argv[1] == "stills":
        for x in sys.argv[3:]: frame(c, float(x), surf); surf.write_to_png(f"{sys.argv[2]}_{x}.png")
    elif sys.argv[1] == "beats":
        for i in range(NL): print(i, round(STARTS[i], 2), round(DURS[i], 2), meta[i]["cap"])
        print("TOTAL", round(TOTAL, 2))
    else:
        json.dump({"total": TOTAL, "events": sorted([e for e in events() if 0 <= e[1] < TOTAL], key=lambda e: e[1]), "voice_offset": PRE, "music_style": "festive", "music_fade": 2.4, "speaker_db": {}}, open("events.json", "w"))
        a, b = (int(v) for v in sys.argv[2:4]) if len(sys.argv) > 3 else (0, int(math.ceil(TOTAL * FPS)))
        out = sys.argv[4] if len(sys.argv) > 4 else "video.mp4"
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for f in range(a, b): frame(c, f / FPS, surf); p.stdin.write(surf.get_data())
        p.stdin.close(); p.wait(); print("frames", a, b, "total", TOTAL)

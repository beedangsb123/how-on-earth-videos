"""Video 046 — "America made this sea by accident" (Salton Sea), teased in 045. Two voices: ERIC (American) + JESSICA (American).
RUNNING GAG = the "temporary fix" at home: set up at line 2-3, last laugh at line 13.
NEW in 046: (1) terrain: the desert basin with today's lake painted out, then flooded to the level of February 1907 (terrain3d, cam.py keeps the same
camera maths in Python, so lines and labels can be pinned to real places: project()); (2) river(): glowing water that runs along a real lon/lat route on that 3-D land;
(3) old book photos cleaned of their print screen and of the text shining through (old.py), camera move only, nothing in them moves.
usage (work dir: l*.wav, meta.json, img/, t3d/A.mp4 B.mp4 C.mp4, d_*.mp4):  python render_046.py pad | mix | beats | stills <prefix> t... | full a b out"""
import cairo, json, math, os, subprocess, sys
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *
import cine as K

PRE, END = 0.06, 1.8
GAPS = [0.1, 0.1, 0.05, 0.12, 0.08, 0.15, 0.15, 0.12, 0.12, 0.3, 0.1, 0.12, 0.1, 0.55, 0.0]
if sys.argv[1] == "pad": K.pad_lines(GAPS, PRE); sys.exit()
meta = json.load(open("meta.json")); ST = [PRE]
for m in meta: ST.append(ST[-1] + m["dur"])
TOTAL = ST[-1] + END
GOLD = hexc("FFC94A"); PINK = (1.0, 0.72, 0.82); BLUE = (0.35, 0.80, 1.0)


def at(i, key, nth=0):
    k = [w for w in meta[i]["words"] if w[0].lower().strip('.,!?"').startswith(key)]; return ST[i] + k[nth][1]


T_Q = ST[1] - 0.08; T_DITCH = ST[2] - 0.05; T_CLOG = at(2, "in") - 0.12; T_CUT = at(2, "so") - 0.15; T_OH = ST[3] - 0.08; T_FLOOD = ST[4] - 0.05; T_STEEP = at(4, "and") - 0.15
T_FALL = ST[6] - 0.05; T_CHAN = at(6, "into") - 0.1; T_TWO = at(6, "for") - 0.1; T_TOWN = ST[7] - 0.05; T_TRY = ST[8] - 0.05; T_GATE = at(8, "fix") + 0.12; T_GUY = ST[9] - 0.1
T_TR = ST[10] - 0.1; T_ROCK = at(10, "three") + 0.3; T_ROAR = at(10, "dumped") - 0.1; T_STOP = at(10, "in", 1) - 0.1; T_GONE = ST[11] - 0.05; T_NOPE = ST[12] - 0.05; T_TEMP = ST[13] - 0.05
T_FOL = ST[14] - 0.12; T_NEXT = at(14, "next") - 0.1
if sys.argv[1] == "mix":
    K.mix(TOTAL, PRE,
          beds=[["sea", 0, T_Q + .2, .26, 2200], ["wind", 0, T_Q, .12, 1200], ["sea", T_Q, T_DITCH + .2, .22, 1800], ["gurgle", T_DITCH, T_CLOG + .2, .26, 3000], ["wind", T_CLOG, T_CUT + .2, .12, 1000], ["gurgle", T_CUT + .4, T_OH, .20, 2500],
                ["roar", T_FLOOD - .1, T_STEEP + .3, .34, 2200], ["gurgle", T_STEEP, T_FALL, .22, 2500], ["roar", at(5, "took"), T_TWO + .3, .36, 2400], ["sea", T_TWO, T_TOWN + .2, .24, 2000], ["bubble", T_TOWN, T_TRY + .1, .14, 2000],
                ["wind", T_TRY, T_GATE, .05, 900], ["roar", T_GATE + 1.1, T_GUY + .1, .20, 1200], ["wind", T_GUY, T_TR, .12, 900], ["roar", T_TR, T_ROCK, .20, 700], ["soilfall", T_ROCK, T_ROAR + .2, .30, 3000], ["roar", T_ROAR, T_STOP + .15, .38, 2400],
                ["wind", T_STOP, T_GONE + .2, .12, 900], ["sea", T_GONE, T_TEMP + .2, .20, 1700], ["wind", T_TEMP - .2, T_FOL + .2, .18, 1200], ["sea", T_FOL, T_NEXT, .18, 1800], ["wind", T_NEXT, TOTAL, .12, 1500]],
          hits=[["boom", .05, .42, .8], ["splash", .25, .30, .8], ["pop", ST[1] + .03, .12, 1.0], ["brush", T_DITCH + .05, .25, 1.0], ["thunk", at(2, "clogged") + .1, .32, .8], ["whoosh", T_CUT, .24, .9], ["chisel", at(2, "cut"), .22, 1.0], ["brush", at(2, "quick"), .25, .9], ["thunk", at(2, "fix") + .1, .16, 1.3],
                ["tick", T_OH + .35, .12, .7], ["bubble", T_OH + .9, .12, 1.3], ["boom", T_FLOOD, .45, .8], ["whoosh", T_STEEP, .22, .9], ["whoosh", ST[5] + .2, .32, .8], ["splash", ST[5] + .75, .34, .8], ["boom", T_FALL, .40, .8], ["thunk", T_CHAN, .2, .6], ["whoosh", T_TWO, .22, .8],
                ["pop", ST[7] + .05, .12, .9], ["thunk", T_TRY + .05, .12, 1.0], ["crack", at(8, "gate") + .25, .42, .8], ["crack", at(8, "mostly") - .05, .30, .6], ["splash", at(8, "floated"), .34, .8], ["ding", T_GUY + .1, .06, .8],
                ["clank", T_TR + .1, .30, .8], ["whoosh", T_TR, .25, .7], ["clank", T_ROCK, .25, 1.1], ["thunk", at(10, "rock") - .1, .35, .7], ["soilfall", at(10, "rock"), .35, 1.0], ["boom", T_ROAR, .36, .9], ["thunk", at(10, "stopped"), .42, .6],
                ["pop", ST[11] + .05, .10, .9], ["ding", at(12, "still"), .09, .9], ["whoosh", T_NEXT, .22, .8], ["boom", T_NEXT + .1, .38, .9]],
          drone=[[0, [43, 50, 55, 58], 1.5], [T_DITCH, [45, 52, 57, 60], 1.0], [T_FLOOD, [40, 47, 52, 55], 1.4], [T_TWO, [43, 50, 55, 59], 1.4], [T_TRY, [45, 52, 57, 60], 1.0], [T_TR, [41, 48, 53, 57], 1.5], [T_STOP, [43, 50, 55], 1.0], [T_NOPE, [45, 52, 57, 61], 1.1], [T_NEXT, [43, 50, 55, 59], 1.3]])
    sys.exit()


def E(t, a, b): return ease(min(1, max(0, (t - a) / (b - a))))
def X(t, a, d): return min(1, max(0, (t - a) / d))


sys.path.insert(0, os.path.abspath("t3d")); import cam
A, B, C = (K.clip(f"t3d/{n}.mp4", fps=30) for n in "ABC"); D = {n: K.clip(f"d_{n}.mp4", fps=30) for n in ("shore", "still", "palm", "posts", "arch")}
V = {n: K.clip(f"img/c_{n}.mp4", fps=30) for n in ("ditch", "tap", "flood", "train")}
OLD = {n: cv2.imread(f"img/{n}.png")[:, :, ::-1].astype(np.float32) for n in ("gate01", "fail46", "rails34", "roar33", "fall32", "town28", "matt30", "chan13", "sea02", "dam50")}


def old(n, z, cx, cy):
    """window on a 1200x2100 archive picture: z = zoom (1 = 1080 px of it), cx, cy = centre 0..1. Camera only."""
    a = OLD[n]; h, w = a.shape[:2]; k = z; x = min(max(cx * w, W / 2 / k), w - W / 2 / k); y = min(max(cy * h, H / 2 / k), h - H / 2 / k)
    return cv2.warpAffine(a, np.float32([[k, 0, W / 2 - x * k], [0, k, H / 2 - y * k]]), (W, H), flags=cv2.INTER_LINEAR)


def aged(a): m = a.mean(2, keepdims=True); return np.clip((a * .25 + m * .75) * np.float32([1.05, .97, .87]), 0, 255)      # the modern train sits between 1906 photos


_rn = np.random.default_rng(11); _RP = []
for _sx, _sy in ((7, 1.3), (11, 1.7)): _n = cv2.GaussianBlur(_rn.normal(0, 1, (H, W)).astype(np.float32), (0, 0), sigmaX=_sx, sigmaY=_sy); _RP.append(_n / _n.std())


def water(a, t):
    """ripples, glints and a paler shallow rim on the flat 3-D water (only blue pixels below the mountains)"""
    m = np.clip((a[..., 2] - a[..., 0] - 34) / 26, 0, 1) * np.clip((K._yy - 690) / 30, 0, 1); m = cv2.morphologyEx(cv2.GaussianBlur(m, (0, 0), 1.2), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)); q = cv2.resize(m, (270, 480), interpolation=cv2.INTER_AREA)
    rim = np.exp(-cv2.resize(cv2.distanceTransform((q > .5).astype(np.uint8), cv2.DIST_L2, 5), (W, H)) / 7); per = np.clip((K._yy - 600) / 900, .12, 1.4)
    i, j = int(t * 46) % H, int(t * 31) % W; n1 = np.roll(_RP[0], (i // 3, j), (0, 1)); n2 = np.roll(_RP[1], (-i // 4, -j), (0, 1)); gl = np.clip(np.clip(n1, 0, 9) * np.clip(n2, 0, 9) - 1.3, 0, 2.2); far = np.clip(1.25 - (K._yy - 720) / 900, .25, 1)
    o = a * (1 + .055 * n1 + .045 * n2)[..., None] + (rim * 62)[..., None] * np.float32([.45, .95, .95]) + (gl * far * 52)[..., None] * np.float32([.9, 1, 1])
    return a + (o - a) * m[..., None]


def vivid(a, s=1.15, g=.92): m = a.mean(2, keepdims=True); return np.clip(255 * (np.clip(m + (a - m) * s, 0, 255) / 255) ** g, 0, 255)


# ---------- real routes on the 3-D land (simplified) ----------
BREAK = (-114.755, 32.665)
UP = [(-114.47, 32.95), (-114.50, 32.84), (-114.60, 32.74), (-114.70, 32.73), (-114.725, 32.70), BREAK]
SOUTH = [BREAK, (-114.81, 32.52), (-114.90, 32.33), (-115.02, 32.13), (-114.98, 31.95), (-114.84, 31.80), (-114.76, 31.62)]
WEST = [BREAK, (-114.90, 32.635), (-115.08, 32.60), (-115.28, 32.60), (-115.45, 32.66), (-115.53, 32.78), (-115.62, 32.95), (-115.68, 33.08), (-115.74, 33.17)]


def smooth(P, n=90):
    P = np.array(P); q = []
    for i in range(len(P) - 1):
        a, b, c, d = P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, len(P) - 1)]
        for u in np.linspace(0, 1, n // (len(P) - 1), endpoint=False): q.append(.5 * ((2 * b) + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3))
    return q + [P[-1]]


UP, SOUTH, WEST = smooth(UP), smooth(SOUTH), smooth(WEST)


def river(c, u, pts, t, k=1.0, w=13, col=BLUE, a=1.0, speed=1.0):
    """k = how much of the route the water has reached; light dashes run downstream"""
    S = [cam.project("B", u, *p, h=5) for p in pts]; n = max(2, int(len(S) * k)); S = S[:n]; c.set_line_cap(1); c.set_line_join(1)
    def path():
        c.move_to(*S[0]); [c.line_to(*q) for q in S[1:]]
    for ww, cc, aa in ((w + 9, (.02, .10, .18), .55), (w, tuple(.55 * v for v in col), 1), (w * .62, col, 1)): path(); c.set_source_rgba(*cc, aa * a); c.set_line_width(ww); c.stroke()
    path(); c.set_dash([16, 34], -t * 150 * speed); c.set_source_rgba(1, 1, 1, .85 * a); c.set_line_width(w * .30); c.stroke(); c.set_dash([])
    return S[-1]


def ub(t):   # which moment of render B is on screen: two visits to the same map
    if t < T_OH + .3: return .03 + .41 * X(t, T_CUT, T_OH - T_CUT)
    return .485 + .055 * X(t, T_STEEP, ST[5] + .3 - T_STEEP) + .46 * X(t, ST[5] + .62, T_FALL - ST[5] - .62) ** .55


def mapshot(t):
    a = B.at(ub(t) * 8.75); hz = np.clip(1.25 - K._yy / 330, 0, 1)[..., None]; return a * (1 - hz) + np.float32([150, 182, 214]) * hz      # haze hides the far edge of the model


def shot(t):
    if t < T_Q: return water(vivid(A.at(.1 + 3.0 * (t / T_Q) ** .9), 1.2, .88), t)
    if t < T_DITCH: return K.zoomed(D["shore"].at(t - T_Q), 1.28, (.7, .82))
    if t < T_CLOG: return vivid(V["ditch"].at(t - T_DITCH), 1.15, .72)
    if t < T_CUT: e = (t - T_CLOG) / (T_CUT - T_CLOG); return old("gate01", .94 + .10 * e, .52, .44 - .02 * e)
    if t < T_OH: return mapshot(t)
    if t < T_FLOOD: return V["tap"].at(t - T_OH)
    if t < T_STEEP: return vivid(V["flood"].at(t - T_FLOOD), 1.1, .95)
    if t < T_FALL: return mapshot(t)
    if t < T_CHAN: e = (t - T_FALL) / (T_CHAN - T_FALL); return old("fall32", .94 + .07 * e, .5, .48)
    if t < T_TWO: e = (t - T_CHAN) / (T_TWO - T_CHAN); return old("chan13", 1.10 - .12 * e, .55 - .03 * e, .44)
    if t < T_TOWN: return water(vivid(C.at(.05 + 3.4 * X(t, T_TWO, T_TOWN - T_TWO)), 1.2, .9), t)
    if t < T_TRY: e = (t - T_TOWN) / (T_TRY - T_TOWN); return old("town28", 1.0 + .07 * e, .45 + .05 * e, .46)
    if t < T_GATE: e = (t - T_TRY) / (T_GATE - T_TRY); return old("matt30", .95 + .07 * e, .48, .5)
    if t < T_GUY: e = E(t, T_GATE, T_GUY); return old("fail46", 1.35 - .41 * e, .80 - .37 * e, .52 - .03 * e)          # starts on the broken beams, pulls back: the man was there all along
    if t < T_TR: e = E(t, T_GUY, T_GUY + .9); f = (t - T_GUY) * .02; return old("fail46", .94 + .92 * e + f, .43 - .28 * e, .49 - .125 * e)
    if t < T_ROCK: return aged(V["train"].at(t - T_TR))
    if t < T_ROAR: e = (t - T_ROCK) / (T_ROAR - T_ROCK); return old("rails34", 1.16 - .18 * e, .47 + .05 * e, .52 - .05 * e)
    if t < T_STOP: e = (t - T_ROAR) / (T_STOP - T_ROAR); return old("roar33", .95 + .10 * e, .5, .46 + .03 * e)
    if t < T_GONE: e = (t - T_STOP) / (T_GONE - T_STOP); return old("dam50", 1.10 - .12 * e, .5, .47)
    if t < T_NOPE: e = (t - T_GONE) / (T_NOPE - T_GONE); return old("sea02", 1.0 + .07 * e, .5, .47)
    if t < T_TEMP: return D["still"].at(t - T_NOPE)
    if t < T_FOL: return D["palm"].at(t - T_TEMP)
    if t < T_NEXT: return D["posts"].at(t - T_FOL)
    return K.zoomed(D["arch"].at(t - T_NEXT), 1 + .045 * (t - T_NEXT), (.45, .2))


CUTS = [T_Q, T_DITCH, T_CLOG, T_CUT, T_OH, T_STEEP, T_CHAN, T_TWO, T_TOWN, T_TRY, T_TR, T_STOP, T_GONE, T_TEMP, T_FOL, T_NEXT]


def picture(t):
    a = shot(t)
    for q in CUTS:
        if q <= t < q + .13: a = shot(q - .001) * (1 - X(t, q, .13)) + a * X(t, q, .13)
    return a


def plate(c, s, x, y, size, col, a=1.0, align="center"): text(c, s, x, y, size, col=col, stroke=size * .15, alpha=a, align=align)


def graphics(c, t):
    u = ub(t)
    if T_CUT + .12 <= t < T_OH:
        river(c, u, UP, t, 1, 13); river(c, u, SOUTH, t, 1, 12)
        k = E(t, at(2, "cut"), at(2, "from") + .1); x, y = cam.project("B", u, *BREAK, h=5)
        plate(c, "COLORADO RIVER", x + 30, y - 92, 40, (1, 1, 1), X(t, T_CUT + .15, .2), "left"); gx, gy = cam.project("B", u, -114.76, 31.62, h=5); plate(c, "to the ocean", gx - 30, gy + 6, 34, (1, 1, 1), X(t, T_CUT + .3, .2), "right")
        if k > 0: river(c, u, WEST, t, max(.03, k), 6, col=(1.0, .80, .35), speed=.6)
        nx, ny = W - 120, 300; q = X(t, T_CUT + .2, .2); c.set_source_rgba(1, 1, 1, q); c.move_to(nx, ny + 66); c.line_to(nx - 20, ny + 22); c.line_to(nx + 20, ny + 22); c.close_path(); c.fill(); plate(c, "N", nx, ny + 4, 36, (1, 1, 1), q)
        dx, dy = cam.project("B", u, -115.62, 32.95, h=5); plate(c, "DRY DESERT", dx - 46, dy - 6, 40, (1, 1, 1), X(t, T_CUT + .5, .2), "right"); plate(c, "far below sea level", dx - 46, dy + 36, 30, (1, 1, 1), X(t, T_CUT + .5, .2), "right")
        if t > at(2, "quick"): a = X(t, at(2, "quick"), .15); ring_marker(c, x, y, t, col=(1, .8, .35)); plate(c, "THE QUICK NEW DITCH", x - 60, y + 150, 40, GOLD, a, "left")
    if T_STEEP + .12 <= t < T_FALL:
        go = E(t, ST[5] + .02, ST[5] + .78); river(c, u, UP, t, 1, 13 + 4 * go, speed=1 + go); river(c, u, SOUTH, t, 1, 12 * (1 - .75 * go), a=1 - .55 * go); river(c, u, WEST, t, 1, 6, col=(1.0, .80, .35), a=1 - .5 * go, speed=.6)
        if go > 0: river(c, u, WEST, t, max(.03, go), 19, speed=2)
        gx, gy = cam.project("B", u, -114.84, 31.80, h=5); sx, sy = cam.project("B", u, -115.62, 32.95, h=5); a1 = X(t, T_STEEP + .15, .2); a2 = X(t, at(4, "four") - .1, .2)
        plate(c, "OLD WAY: DROPS 100 FT", gx - 40, gy + 30, 40, (1, 1, 1), a1, "right"); plate(c, "NEW WAY: DROPS", sx - 40, sy - 30, 40, GOLD, a2, "right"); plate(c, "ALMOST 400 FT", sx - 40, sy + 28, 54, GOLD, a2, "right"); plate(c, "= 4x STEEPER", sx - 40, sy + 82, 44, (1, 1, 1), a2, "right")
    if T_TWO + .1 < t < T_TOWN:
        q = X(t, T_TWO + .1, 1.55); m = int(round(2 + 23 * q)); plate(c, f"{['JAN','FEB','MAR','APR','MAY','JUN','JUL','AUG','SEP','OCT','NOV','DEC'][m % 12]} {1905 + m // 12}", 70, 392, 84, GOLD, 1, "left")
    if T_Q + .12 < t < T_DITCH: q = X(t, T_Q + .12, .2); plate(c, "THE SALTON SEA", W / 2, 500, 88, GOLD, q); plate(c, "CALIFORNIA", W / 2, 572, 46, (1, 1, 1), q)
    if T_NOPE + .6 < t < T_TEMP: q = X(t, T_NOPE + .6, .2); plate(c, "35 MILES LONG", W / 2, 520, 78, GOLD, q); plate(c, "farm runoff keeps it topped up", W / 2, 586, 42, (1, 1, 1), q)
    if T_TR + .05 < t < T_ROCK: q = X(t, T_TR + .05, .12); plate(c, "PLUGGED IN NOVEMBER.", 70, 374, 54, (1, 1, 1), q, "left"); plate(c, "BROKE OUT AGAIN IN DECEMBER.", 70, 440, 54, GOLD, q, "left")
    if T_STOP > t >= T_ROCK: n = int(3000 * E(t, T_ROCK - .2, at(10, "rock") + .15)); plate(c, f"{n:,} CARS OF ROCK", 70, 375, 62, GOLD, 1, "left")
    if T_STOP <= t < T_GONE: d = 1 + int(14 * E(t, T_STOP, at(10, "days") + .1)); plate(c, f"DAY {d}", 70, 392, 84, GOLD, 1, "left"); plate(c, "FEBRUARY 1907", 70, 446, 42, (1, 1, 1), 1, "left")


TAGS = [(0, "real land (Sentinel-2 by EOX), height x6 · Feb 1907 water level · our 3D"), (T_Q, "the Salton Sea, California · Carol M. Highsmith / Library of Congress"), (T_DITCH, "a ditch today · Espace-Aventures / Pixabay"), (T_CLOG, "the real canal's first gate, 1901 · H. T. Cory, 1915"),
        (T_CUT, "map: Sentinel-2 by EOX · height x14 · routes simplified"), (T_OH, "mariya_m / Pixabay"), (T_FLOOD, "a river flood today, not 1905 · Engin_Akyurt / Pixabay"), (T_STEEP, "map: Sentinel-2 by EOX · height x14 · routes simplified"),
        (T_FALL, "the real thing: the runaway river, June 1906 · H. T. Cory"), (T_CHAN, "the channel it cut · G. Kennan, 1917"), (T_TWO, "real land (Sentinel-2 by EOX), height x6 · our 3D"), (T_TOWN, "Calexico and Mexicali, June 1906 · H. T. Cory"),
        (T_TRY, "weaving a brush mat for the dam, 1906 · H. T. Cory"), (T_GATE, "the gate, October 11, 1906 · C. W. Peterson"), (T_TR, "a steam train today · zaryabkhanmiczon / Pixabay"), (T_ROCK, "the rock dam, November 1906 · H. T. Cory"), (T_ROAR, "the river going over the rocks, 1906 · H. T. Cory"),
        (T_STOP, "the finished dam · G. Kennan, 1917"), (T_GONE, "the new sea, August 1906 · G. Kennan, 1917"), (T_NOPE, "the Salton Sea · Carol M. Highsmith / Library of Congress"), (T_TEMP, "Salton Sea shore · Carol M. Highsmith / Library of Congress"), (T_FOL, "Salton Sea · Carol M. Highsmith / Library of Congress"), (T_NEXT, "Gateway Arch, St. Louis · Erdenebayar / Pixabay")]


def frame(c, t, surf):
    a = K.grade(K.edge_texture(picture(t), t), t, grain=4.0); surf.flush(); b = np.ndarray((H, W, 4), np.uint8, surf.get_data())
    sh = (np.clip((K._yy - 1380) / 190, 0, 1) * np.clip((1860 - K._yy) / 240, 0, 1) * .15 + np.clip((300 - K._yy) / 200, 0, 1) * .10)[..., None]; a = a * (1 - sh)      # captions and tags stay readable on bright sand
    b[:, :, :3] = a[:, :, ::-1].astype(np.uint8); surf.mark_dirty()
    graphics(c, t)
    c.save(); c.translate(212, 215); c.scale(0.68, 0.68); c.translate(-W / 2, -225); badge(c, t); c.restore()
    if t < T_DITCH - .05:      # the hook: readable on frame 1
        q = 1 - X(t, T_Q - .05, .15); p = 1 + .05 * math.exp(-t * 6)
        if q > 0: text(c, "THIS SEA WAS", W / 2, 405, 92 * p, col=(1, 1, 1), stroke=14, alpha=q); text(c, "AN ACCIDENT", W / 2, 515, 112 * p, col=GOLD, stroke=15, alpha=q)
    tag = [s for q, s in TAGS if q <= t + 1e-6][-1]; text(c, tag, 70, 292, 28, col=(1, 1, 1), stroke=6, alpha=.95, align="left")
    if t > T_NEXT + .15:
        q = X(t, T_NEXT + .15, .35); text(c, "NEXT: THEY HAD TO HOSE IT DOWN", W / 2, 1405 if t < ST[-1] else 1625, 50, col=GOLD, stroke=8, alpha=q)
    if t > ST[-1] - .05: text(c, "FOLLOW HOW ON EARTH", W / 2, 1540, 70, col=(1, 1, 1), stroke=10, alpha=X(t, ST[-1] - .05, .4)); return
    i = max((j for j in range(len(meta)) if ST[j] <= t + 1e-6), default=None)
    if i is not None: K.words(c, meta[i]["words"], t - ST[i], y=1575, size=68, col=(1, 1, 1) if meta[i]["speaker"] == "M" else PINK)


if __name__ == "__main__":
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    if sys.argv[1] == "beats":
        for i, m in enumerate(meta): print(i, round(ST[i], 2), m["cap"])
        print("TOTAL", round(TOTAL, 2), {k: round(v, 2) for k, v in globals().items() if k.startswith("T_")})
    elif sys.argv[1] == "stills":
        for x in sys.argv[3:]: frame(c, float(x), surf); surf.write_to_png(f"{sys.argv[2]}_{float(x):05.2f}.png")
    else:
        a, b, out = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for f in range(a, b): frame(c, f / 30, surf); p.stdin.write(surf.get_data())
        p.stdin.close(); p.wait(); print("frames", a, b)

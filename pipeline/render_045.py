"""Video 045 — SOLO "YOU ARE THE RIVER": the day Chicago turned its river around (2 Jan 1900), teased in 044. One voice: BILL (American).
NEW in 045: (1) mapfly.py = the satellite picture as ground, the river as a band of light with chevrons that flow to the lake, then away from it;
(2) LIVE PHOTOS: live() makes the water and steam of a glass negative move (masked two-phase warp, the rest of the photo stays still), rise() lets a dynamite cloud of 1896
grow; (3) blender_cutaway_045.py = a museum-model slice: lake, city, canal floor falling away (Blender, tagged "3D illustration"); (4) real photos of the work, and of the
water being let in on 2 January 1900 (Library of Congress / Internet Archive, public domain).
usage (work dir: l*.wav, meta.json, img/, cand/, geo/, bl/): python render_045.py pad | mix | beats | stills <prefix> t... | full a b out"""
import cairo, json, math, os, subprocess, sys
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.getcwd())
from engine import *
import cine as K, mapfly as M
HERE045 = os.path.dirname(os.path.abspath(__file__))
PRE, END = 0.06, 2.3
GAPS = [0.05, 0.1, 0.05, 0.2, 0.1, 0.1, 0.1, 0.1, 0.15, 0.6, 0.15, 0.1, 0.0, 0.35, 0.35, 0.0]
if sys.argv[1] == "pad": K.pad_lines(GAPS, PRE); sys.exit()
meta = json.load(open("meta.json")); ST = [PRE]
for m in meta: ST.append(ST[-1] + m["dur"])
TOTAL = ST[-1] + END; GOLD = hexc("FFC94A"); BLUE = hexc("7FD6FF")


def at(i, key, nth=0, d=-.1):
    k = [w for w in meta[i]["words"] if w[0].lower().strip('.,!?"').startswith(key)]; return ST[i] + k[nth][1] + d


T_REV = at(0, "run"); T_MAP = ST[1] - .1; T_CITY = ST[2] - .08; T_DRAIN = at(2, "every"); T_WC = at(2, "every", 1); T_CARRY = ST[3] - .08; T_GLASS = at(3, "the", 1); T_SUN = ST[4] - .1
T_SHOV = ST[5] - .08; T_28 = at(5, "twenty"); T_BLAST = at(5, "half", 0, -.06); T_CUT = ST[6] - .1; T_JAN = ST[7] - .08; T_STL = ST[8] - .1; T_LAW = at(8, "st", 1); T_STOP = ST[9] - .12; T_TURN = at(9, "you", 1, -.04)
T_BLUE = ST[10] - .1; T_PROB = at(10, "and"); T_DOC = ST[11] - .1; T_NOW = ST[12] - .1; T_STORM = at(12, "but"); T_GATE = at(12, "they"); T_HOME = ST[13] - .1; T_HOE = ST[14] - .3; T_FOL = ST[15] - .12; T_NEXT = at(15, "next", 0, -.15)
STOPPED = at(9, "stop", 0, .25)
if sys.argv[1] == "mix":
    K.mix(TOTAL, PRE,
          beds=[["sea", 0, T_MAP + .2, .20, 2200], ["gurgle", .5, T_MAP + .3, .22, 2800], ["sea", T_MAP, T_CITY + .2, .20, 1800], ["sea", T_CITY, T_DRAIN + .1, .16, 1500], ["gurgle", T_DRAIN, T_CARRY + .2, .34, 3500],
                ["gurgle", T_CARRY, T_GLASS + .1, .20, 1200], ["gurgle", T_GLASS, T_GLASS + 2.0, .22, 4000], ["wind", T_SUN, T_SHOV + .2, .16, 900], ["wind", T_SHOV, T_CUT + .2, .12, 900], ["roar", T_CUT + .3, T_JAN + .1, .17, 1100],
                ["wind", T_JAN, T_STL + .2, .20, 1200], ["gurgle", at(7, "they"), T_STL + .2, .26, 2500], ["wind", T_STL, T_LAW, .10, 800], ["sea", T_STOP, STOPPED + .15, .22, 1800], ["roar", T_TURN, T_BLUE + .5, .50, 3200],
                ["sea", T_BLUE, T_DOC + .2, .22, 2200], ["roar", T_BLUE, T_PROB + .2, .12, 900], ["sea", T_NOW, T_STORM + .2, .20, 2000], ["wind", T_STORM, T_HOME + .3, .28, 1800], ["roar", T_GATE, T_HOME + .4, .22, 1500],
                ["sea", T_HOME, T_NEXT + .2, .24, 1500], ["wind", T_NEXT, TOTAL, .14, 1000]],
          hits=[["boom", 0.02, .28, 1.0], ["scratch", .42, .24, 1.2], ["whoosh", .5, .32, .7], ["whoosh", T_REV + .15, .22, .8], ["whoosh", T_MAP, .20, .9], ["clank", T_CITY + .3, .10, .8], ["splash", T_DRAIN, .18, 1.3], ["unplug", T_WC + .05, .30, 1.0], ["whoosh", T_CARRY, .16, .8],
                ["thunk", T_GLASS + .05, .16, 1.2], ["clank", T_SHOV + .1, .22, .7], ["thunk", T_SHOV + .45, .25, .8], ["tick", T_28 + .1, .12, 1], ["tick", T_28 + .45, .12, 1], ["tick", T_28 + .8, .12, 1], ["whoosh", T_28, .18, .9],
                ["blast", at(5, "solid", 0, -.25), .55, .9], ["boom", at(5, "solid", 0, -.25), .55, .7], ["soilfall", at(5, "rock"), .30, 1.0], ["whoosh", T_CUT, .16, .8], ["thunk", T_JAN + .05, .22, .7], ["splash", at(7, "let"), .30, .8],
                ["whoosh", T_STL, .18, .9], ["pop", at(8, "lives"), .14, 1.0], ["ding", T_LAW + .05, .07, .7], ["boom", STOPPED, .30, .6], ["boom", T_TURN, .62, .65], ["splash", T_TURN + .02, .50, .7], ["whoosh", T_TURN - .25, .32, .9],
                ["whoosh", T_PROB, .20, .9], ["pop", at(10, "problem"), .16, .9], ["thunk", T_DOC + .1, .34, .8], ["tick", at(11, "fifteen"), .12, .9], ["thunder", T_STORM + .25, .42, 1.0], ["clank", T_GATE + .1, .26, .6], ["boom", T_GATE + .1, .30, .7],
                ["ding", ST[14] + .05, .06, .7], ["whoosh", T_NEXT, .22, .8], ["boom", T_NEXT + .1, .34, .9]],
          drone=[[0, [45, 52, 57, 60], 1.3], [T_CITY, [43, 50, 55, 58], 1.2], [T_GLASS, [41, 48, 53, 56], 1.1], [T_SHOV, [45, 52, 57, 60], 1.35], [T_CUT, [48, 55, 60, 64], 1.25], [T_JAN, [41, 48, 53, 57], 1.3], [T_STOP, [38, 45], .5], [T_TURN, [45, 52, 57, 61, 64], 1.8],
                 [T_DOC, [43, 50, 55, 58], 1.0], [T_NOW, [41, 48, 53, 56], 1.2], [T_HOME, [45, 52, 57, 61, 64], 1.5], [T_HOE, [45, 52, 57], .9], [T_NEXT, [43, 50, 55, 59], 1.3]])
    sys.exit()


def E(t, a, b): return ease(min(1, max(0, (t - a) / (b - a))))
def X(t, a, d): return min(1, max(0, (t - a) / d))


# ---------- live photos ----------
class Photo:
    """a still seen through a moving window; flows = [(polygon in image px, (vx, vy) px/s, feather, period s)] move, everything else stands still"""
    def __init__(self, path, flows=()):
        self.a = cv2.imread(path)[:, :, ::-1].astype(np.float32); h, w = self.a.shape[:2]; self.h, self.w = h, w; self.f = []
        for poly, v, fe, T in flows:
            m = np.zeros((h // 2, w // 2), np.float32); cv2.fillPoly(m, [np.int32(np.array(poly) / 2)], 1.0, cv2.LINE_AA); self.f.append((cv2.GaussianBlur(m, (0, 0), fe / 2), v, T))

    def win(self, cx, cy, hh):
        """centre and height of the window, in image px"""
        k = hh / H; cx = min(max(cx, W * k / 2), self.w - W * k / 2); cy = min(max(cy, hh / 2), self.h - hh / 2); return (cx + (K._xx - W / 2) * k).astype(np.float32), (cy + (K._yy - H / 2) * k).astype(np.float32)

    def at(self, xy, t, go=1.0, warp=None):
        x, y = xy
        sk = None
        if warp: x, y, sk = warp(x, y)
        s = lambda dx, dy: cv2.remap(self.a, (x - dx).astype(np.float32), (y - dy).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        if sk is not None: return s(0, 0) * (1 - sk[..., None]) + SKYP * sk[..., None]
        if not self.f or go is None: return s(0, 0)
        d = [np.zeros((H, W), np.float32) for _ in range(4)]; wt = None
        T = self.f[0][2]; p = (t / T) % 1; q = (p + .5) % 1; w = 1 - abs(2 * p - 1)
        for m, v, _ in self.f:
            mm = cv2.remap(m, (x / 2).astype(np.float32), (y / 2).astype(np.float32), cv2.INTER_LINEAR)
            vx, vy = v(x, y) if callable(v) else v
            d[0] += mm * vx * T * (p - .5); d[1] += mm * vy * T * (p - .5); d[2] += mm * vx * T * (q - .5); d[3] += mm * vy * T * (q - .5)
        return s(d[0] * go, d[1] * go) * w + s(d[2] * go, d[3] * go) * (1 - w)


P = {
    "tug": Photo("img/tug.jpg", [([(0, 1420), (900, 1400), (2100, 1390), (2800, 1400), (3250, 1640), (3250, 2100), (0, 2100)], (-70, 6), 30, 2.2), ([(1230, 1240), (1330, 1240), (1700, 980), (1640, 700), (1380, 800)], (60, -150), 60, 2.2)]),
    "sunday": Photo("img/sunday.jpg", [([(0, 1450), (2806, 1540), (2806, 2230), (2000, 2040), (560, 1690), (0, 1570)], (60, 0), 24, 2.6)]),
    "conv": Photo("img/conv.jpg"),
    "blast": Photo("img/blast.jpg"),
    "jan2": Photo("img/jan2.jpg", [([(560, 1720), (1030, 1700), (1180, 1640), (1900, 1740), (2703, 1800), (2703, 2100), (470, 2100)], (150, 14), 26, 1.5)]),
    "bascule": Photo("img/bascule.jpg", [([(360, 1450), (2100, 1400), (2650, 1560), (3270, 1830), (3270, 2340), (0, 2340), (0, 1750), (460, 1620)], (26, 92), 30, 2.0)]),
    "dam": Photo("img/dam.jpg", [([(0, 1040), (1040, 1080), (1290, 1180), (1420, 1560), (1380, 2400), (0, 2400)], lambda x, y: (150 + .12 * x, 420), 22, .9), ([(1390, 1400), (1980, 1560), (1860, 2400), (1380, 2400)], (60, 560), 24, .9), ([(2000, 1600), (3134, 1640), (3134, 2400), (1880, 2400)], (-130, 330), 26, .9)]),
}


def rise(g):
    """the cloud of 1896 grows: everything above the ground line inside the blast columns is squeezed down by g, sky fills in"""
    base, top, x0, x1 = 2010, 420, 960, 3080
    def f(x, y):
        h = base - y; Ht = base - top; lim = base; src = np.where(h < g * Ht, h / g, Ht + (h - g * Ht) * (lim - Ht) / max(1, lim - g * Ht)); m = np.clip((x - x0 + 90) / 260, 0, 1) * np.clip((x1 + 120 - x) / 260, 0, 1) * (h > 0); m = m * m * (3 - 2 * m); return x, y + (h - src) * m, np.clip((h - g * Ht) / 90 + .5, 0, 1) * m
    return f


_s = P["blast"].a[430:930, 200:980]; _s = cv2.resize(cv2.GaussianBlur(_s, (0, 0), 40), (W, H)); SKYP = np.clip(_s + cv2.GaussianBlur(np.random.default_rng(2).normal(0, 1, (H, W)).astype(np.float32), (0, 0), 1.6)[..., None] * 22 + 26 * (K._HZ[:H, :W, None] - .5), 0, 255)


# ---------- clips, maps, model ----------
def cut(name, src, ss, d, vf):
    o = f"img/{name}.mp4"
    if not os.path.exists(o): subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-i", src, "-t", str(d), "-vf", vf, "-an", "-c:v", "libx264", "-crf", "14", "-r", "30", o])
    return K.clip(o, fps=30)


FULL = lambda cx: f"scale=-2:1920:flags=lanczos,crop=1080:1920:(iw-1080)*{cx}:0"
BOAT = cut("boat", "cand/river_boat.mp4", 9, 20, "scale=1080:1920:flags=lanczos"); DR = cut("drain", "cand/drain.mp4", 8, 3, FULL(.28)); WC = cut("wc", "cand/flush.mp4", 14.5, 4, FULL(.5)); GL = cut("glass", "cand/glass.mp4", 5.2, 4, FULL(.33))
AER = cut("aer", "cand/river_aerial.mp4", 2, 6, FULL(.56)); BOLT = cut("bolt", "cand/bolt.mp4", .6, 4, FULL(.66)); DUSK = cut("dusk", "cand/dusk.mp4", 3, 12, FULL(.60)); SHORE = cut("shore", "cand/shore.mp4", .5, 8, FULL(.62))


def liv(p, s=1.25, g=.78): a = cv2.imread(p)[:, :, ::-1].astype(np.float32); m = a.mean(2, keepdims=True); return np.clip(255 * (np.clip(m + (a - m) * s, 0, 255) / 255) ** g * 1.05, 0, 255)


from paths_045 import MAIN, ALL
ROUTE = json.load(open(os.path.join(HERE045, "route_045.json"))); G = M.Ground(liv("geo/chi14b.jpg"), -87.80, 41.795, -87.44, 41.985); B = M.Ground(liv("geo/chi13.jpg"), -88.16, 41.53, -87.50, 42.0, far=75, pad=(40, 60, 50)); Q = M.Ground(liv("geo/mid8.jpg"), -104, 28.5, -82, 44.0, far=2200, pad=(40, 60, 50))
MUD, CLEAN, BRIGHT = (122, 104, 48), (62, 160, 150), (60, 190, 255); LAB = []


def lab(G_, c, lon, lat, s, size=40, col=(1, 1, 1), pin=False, al=1.0):
    p = G_.pt(c, lon, lat)
    if p: LAB.append((p[0], p[1], s, size, col, pin, al))


def gcam(u): return G.cam(-87.672 + .016 * u, 41.865 + .006 * u, 2.75 - .75 * u, 62 + 8 * u, 35 - 1.5 * u)


def to_lake(t):
    u = (t - T_MAP) / (T_CITY - T_MAP); c = gcam(.35 * u); a = G.view(c); lab(G, c, -87.555, 41.890, "LAKE MICHIGAN", 46); lab(G, c, -87.650, 41.8905, "YOU", 46, BLUE)
    return G.flow(a, c, MAIN, t, -1, col=CLEAN, width=.15, fade=.14, speed=1.5)


def carry(t):
    u = (t - T_CARRY) / (T_GLASS - T_CARRY); c = gcam(.4 + .35 * u); a = G.view(c); r = 260 * (.15 + .85 * E(t, T_CARRY, T_GLASS + .2)); p = G.pt(c, MAIN[0][0] + .004, MAIN[0][1])      # the plume in the lake
    n = (K._HZ[:H, :W] - .5) * 1.3; d = np.hypot((K._xx - p[0]) / 1.5, (K._yy - p[1]) / .42) / r + n; m = np.clip(1.15 - d, 0, 1)[..., None] * .85; a = a * (1 - m) + np.float32([112, 92, 44]) * m
    lab(G, c, -87.555, 41.890, "LAKE MICHIGAN", 46); return G.flow(a, c, MAIN, t, -1, col=MUD, width=.15, fade=.10, speed=1.8)


def miles(t):
    u = (t - T_28) / (T_BLAST - T_28); c = B.cam(-87.50 - .03 * u, 41.945 - .02 * u, 13.5 - 1.2 * u, 231, 38); a = B.view(c); k = .24; lab(B, c, -87.47, 41.875, "LAKE MICHIGAN", 40)
    a = B.flow(a, c, ALL, t, -1, col=MUD, width=.42, upto=k, arrows=False, fade=.05); return B.flow(a, c, ALL, t, 1, col=(255, 196, 60), width=.42, since=k, upto=k + (1 - k) * E(t, T_28 + .1, T_BLAST - .2), arrows=False)


def far(t, lit, t0, t1):
    u = (t - t0) / (t1 - t0); c = Q.cam(-86.25 - .25 * u, 43.40 - .20 * u, 585 - 25 * u, 218, 56); a = Q.view(c)
    a = Q.flow(a, c, ROUTE, t, 1, col=(235, 235, 220), width=5.0, arrows=False, glow=.5)
    if lit: a = Q.flow(a, c, ROUTE, t, 1, col=BRIGHT, width=13, upto=max(.02, E(t, t0, t0 + (t1 - t0) * .62)), speed=130, gap=52)
    lab(Q, c, -87.64, 41.88, "CHICAGO", 44, (1, 1, 1), True); q = 1 if lit else X(t, at(8, "lives"), .2); lab(Q, c, -90.20, 38.62, "ST. LOUIS", 54, GOLD, True, q); return a


def from_lake(t):
    u = (t - T_BLUE) / (T_PROB - T_BLUE); c = gcam(.75 + .3 * u); a = G.view(c); lab(G, c, -87.555, 41.890, "LAKE MICHIGAN", 46); return G.flow(a, c, MAIN, t, 1, col=BRIGHT, width=.15, fade=.14, speed=2.3)


def gates(t):      # night, rain, and the chevrons swing back to the lake
    u = (t - T_GATE) / (T_HOME - T_GATE); c = gcam(.35 + .5 * u); a = G.view(c) * np.float32([.30, .36, .50]); tf = at(12, "gates", 0, -.05)
    a = G.flow(a, c, MAIN, t, 1 if t < tf else -1, col=(40, 120, 190) if t < tf else (90, 205, 255), width=.15, fade=.14, speed=.5 if t < tf else 3.2, glow=1 + 1.5 * (t > tf)); lab(G, c, -87.555, 41.890, "LAKE MICHIGAN", 46); return rain(a, t)


_r = np.random.default_rng(5).random((420, 4))


def rain(a, t, k=1.0):
    m = np.zeros((H // 2, W // 2), np.float32)
    for x, y, s, b in _r: L = 26 + 50 * s; yy = ((y + t * (1.9 + 1.5 * s)) % 1.15) * H / 2; xx = (x * 1.2 - .1) * W / 2 - yy * .10; cv2.line(m, (int(xx * 4), int(yy * 4)), (int((xx - L * .10) * 4), int((yy + L) * 4)), .12 + .30 * b * s, 1, cv2.LINE_AA, 2)
    return a + cv2.resize(cv2.GaussianBlur(m, (0, 0), .6), (W, H))[..., None] * 210 * k


_bl = {}


NM = 114      # frames bl/m_0000.. : Blender rendered every second frame, ffmpeg minterpolate made the ones between


def model(t):
    x = min(NM, max(0, (t - T_CUT) / (T_JAN - T_CUT) * NM)); i = int(x); u = x - i
    for k in [k for k in _bl if k < i]: del _bl[k]
    for j in (i, min(NM, i + 1)):
        if j not in _bl:
            a = cv2.resize(cv2.imread(f"bl/m_{j:04d}.png"), (W, H), interpolation=cv2.INTER_LANCZOS4)[:, :, ::-1].astype(np.float32); _bl[j] = np.clip(a + .7 * (a - cv2.GaussianBlur(a, (0, 0), 2.2)), 0, 255)
    a = _bl[i] * (1 - u) + _bl[min(NM, i + 1)] * u; g = a.mean(2, keepdims=True); a = 255 * (np.clip(g + (a - g) * 1.2, 0, 255) / 255) ** 1.22
    return a * np.clip(1.14 - .5 * np.clip((K._yy - 1150) / 770, 0, 1), 0, 1.06)[..., None]


DOC = cv2.imread("mo/a4.jpg")[:, :, ::-1].astype(np.float32); D_STL, D_SAL = (K.clip(f"img/d_{n}.mp4", fps=30) for n in ("stl", "salton"))


def doc(t):
    s = t - T_DOC; z = .80 + .035 * s; dr = math.exp(-s * 9) * .35; k = z * (1 + dr); M_ = cv2.getRotationMatrix2D((664, 560), 2.2 - .5 * s, k); M_[:, 2] += (W / 2 - 664, 905 - 560)
    bg = np.float32([44, 34, 27]) * (.8 + .5 * (K._HZ[:H, :W] - .3))[..., None] + 12 * np.sin(K._yy / 9 + 3 * K._HZ[:H, W:2 * W])[..., None]
    a = cv2.warpAffine(DOC, M_, (W, H), flags=cv2.INTER_CUBIC); m = cv2.warpAffine(np.ones(DOC.shape[:2], np.float32), M_, (W, H)); sh = cv2.GaussianBlur(np.roll(m, (26, 18), (0, 1)), (0, 0), 24)[..., None]
    a = np.clip(a * 1.06 - 12, 0, 255); return bg * (1 - .6 * sh) * (1 - m[..., None]) + a * m[..., None]


def nosign(a):
    """no names or logos: the lettering on one tower is smoothed into its own wall"""
    y0, y1, x0, x1 = 912, 946, 616, 720; p = a[y0:y1, x0:x1]; u = np.linspace(0, 1, x1 - x0)[None, :, None]; f = p[:, :6].mean(1, keepdims=True) * (1 - u) + p[:, -6:].mean(1, keepdims=True) * u
    m = np.zeros((y1 - y0, x1 - x0), np.float32); m[5:-5, 8:-8] = 1; m = cv2.GaussianBlur(m, (0, 0), 2)[..., None]; a = a.copy(); a[y0:y1, x0:x1] = p * (1 - m) + f * m; return a




def boat(t):
    """half a second forward, then the whole river runs in reverse, faster and faster: the payoff is on screen in the first second"""
    f0, hit = 14.0, .5
    if t < hit: return K.zoomed(nosign(BOAT.at(f0 + 3.0 * t)), 1.0, (.3, .75))
    s = t - hit; return K.zoomed(nosign(BOAT.at(max(0, f0 + 3.0 * hit - 3.2 * s - .55 * s * s))), 1 + .012 * s, (.3, .75))


def shot(t):
    p = P
    if t < T_MAP: return boat(t)
    if t < T_CITY: return to_lake(t)
    if t < T_DRAIN: s = t - T_CITY; return p["tug"].at(p["tug"].win(1330 - 30 * s, 1260, 1680 - 70 * s), t)
    if t < T_WC: return K.zoomed(DR.at(.4 + t - T_DRAIN), 1.05 + .05 * (t - T_DRAIN), (.45, .55))
    if t < T_CARRY: return K.zoomed(WC.at(.2 + 1.3 * (t - T_WC)), 1.02 + .04 * (t - T_WC))
    if t < T_GLASS: return carry(t)
    if t < T_SUN: return K.zoomed(GL.at(.9 + .8 * (t - T_GLASS)), 1.02 + .03 * (t - T_GLASS), (.5, .45))
    if t < T_SHOV: s = t - T_SUN; return p["sunday"].at(p["sunday"].win(1560 + 70 * s, 1330, 2100 - 90 * s), t)
    if t < T_28: s = t - T_SHOV; return p["conv"].at(p["conv"].win(2010 + 90 * s, 1060, 1960 - 130 * s), t)
    if t < T_BLAST: return miles(t)
    if t < T_CUT:
        b = at(5, "solid", 0, -.22); s = max(0, t - b); g = .16 + .9 * (1 - math.exp(-s * 3.4)) + .05 * s; q = 30 * math.exp(-s * 3) if t >= b else 0; x = p["blast"].win(2060 + q * math.sin(t * 71), 1120 + q * math.cos(t * 57), 1950 - 60 * (t - T_BLAST)); return p["blast"].at(x, t, None, rise(g))
    if t < T_JAN: return model(t)
    if t < T_STL: s = t - T_JAN; e = E(t, T_JAN + .9, T_STL); return p["jan2"].at(p["jan2"].win(1420 - 70 * e, 1060 + 300 * e, 2090 - 760 * e), t)
    if t < T_LAW: return far(t, False, T_STL, T_LAW)
    if t < T_STOP: return D_STL.at(t - T_LAW)
    if t < T_TURN:      # the water slows, and stands still
        v = T_STOP; fz = STOPPED + .5; tt = t if t < v else v + (1 - (1 - min(1, (t - v) / (fz - v))) ** 2) * (fz - v) * .5; s = t - T_STOP; return p["bascule"].at(p["bascule"].win(1640, 1240, 2150 - 110 * s), tt)
    if t < T_BLUE: s = t - T_TURN; q = 16 * math.exp(-s * 4); return p["dam"].at(p["dam"].win(1310 + 50 * s + q * math.sin(t * 67), 1360 + q * math.cos(t * 51), 1980 - 150 * s), t)
    if t < T_PROB: return from_lake(t)
    if t < T_DOC: return far(t, True, T_PROB, T_DOC)
    if t < T_NOW: return doc(t)
    if t < T_STORM: return K.zoomed(AER.at(5.5 - 1.6 * (t - T_NOW)), 1.02 + .03 * (t - T_NOW))
    if t < T_GATE: return rain(BOLT.at(.75 + .8 * (t - T_STORM)) * np.float32([.62, .70, .84]), t, .8)
    if t < T_HOME: return gates(t)
    if t < T_HOE: return DUSK.at(t - T_HOME) * 1.12
    if t < T_NEXT: return SHORE.at(.9 * (t - T_HOE))
    return D_SAL.at(t - T_NEXT) * .96


SOFT = [T_MAP, T_CITY, T_CARRY, T_SUN, T_CUT, T_JAN, T_STL, T_BLUE, T_PROB, T_NOW, T_HOME, T_HOE, T_NEXT]      # short dissolves; the others are hard cuts


def picture(t):
    LAB.clear(); a = shot(t)
    for c in SOFT:
        if c <= t < c + .16: k = list(LAB); b = shot(c - .001); LAB[:] = k; a = b * (1 - X(t, c, .16)) + a * X(t, c, .16)
    return a


def counter(t):
    if T_28 <= t < T_BLAST: return f"{int(28 * E(t, T_28 + .1, T_BLAST - .2))} MILES"
    if T_BLAST <= t < T_CUT: return "28 MILES"
    if T_JAN <= t < T_STL: return "JAN 2, 1900"
    if T_DOC <= t < T_NOW: return "JAN 17, 1900"
    if T_NOW <= t < T_STORM: return "TODAY"


def tag(t):
    for a, s in ((T_NEXT, "Salton Sea, California · 12019 / Pixabay"), (T_HOE, "Lake Michigan, Chicago · attilaolah / Pixabay"), (T_HOME, "Chicago · captainmk / Pixabay"), (T_GATE, "satellite: Sentinel-2 by EOX, CC BY 4.0 · flow drawn by us"), (T_STORM, "a storm, not Chicago · AlexPhoto83 / Pixabay"),
                 (T_NOW, "Chicago River · Genusphotog / Pixabay, played in reverse"), (T_DOC, "a real page from the case, 1904 · public domain"), (T_BLUE, "satellite: Sentinel-2 by EOX, CC BY 4.0 · flow drawn by us"), (T_TURN, "dam on the canal, Joliet · Library of Congress · water moved by us"), (T_STOP, "Chicago River, c. 1900 · Library of Congress · water moved by us"),
                 (T_LAW, "Old Courthouse, St. Louis · 12019 / Pixabay"), (T_STL, "satellite: Sentinel-2 by EOX, CC BY 4.0"), (T_JAN, "the real photo: water let in, Jan 2, 1900 · Library of Congress"), (T_CUT, "3D illustration · slope hugely exaggerated"), (T_BLAST, "1,800 lb of dynamite, 1896 · public domain · cloud moved by us"),
                 (T_28, "satellite: Sentinel-2 by EOX, CC BY 4.0"), (T_SHOV, "a 640-foot conveyor, 1890s · Library of Congress"), (T_SUN, "Chicago River, c. 1900 · Library of Congress · water moved by us"), (T_GLASS, "Martin_Grabo / Pixabay"), (T_CARRY, "satellite: Sentinel-2 by EOX, CC BY 4.0 · flow drawn by us"), (T_WC, "KlausHausmann / Pixabay"), (T_DRAIN, "Life-Of-Vids / Pixabay"),
                 (T_CITY, "Chicago River, c. 1900 · Library of Congress · water moved by us"), (T_MAP, "satellite: Sentinel-2 by EOX, CC BY 4.0 · flow drawn by us"), (0, "Chicago River · Pro_Asset / Pixabay")):
        if t >= a: return s


def frame(c, t, surf):
    a = picture(t); labs = list(LAB); bw = T_CITY <= t < T_DRAIN or T_SUN <= t < T_28 or T_BLAST <= t < T_CUT or T_JAN <= t < T_STL or T_STOP <= t < T_BLUE
    a = K.grade(K.edge_texture(a, t), t, grain=7.0 if bw else 4.5, vign=.34 if bw else .24); surf.flush(); b = np.ndarray((H, W, 4), np.uint8, surf.get_data()); b[:, :, :3] = a[:, :, ::-1].astype(np.uint8); surf.mark_dirty()
    for x, y, s, sz, col, pin, al in labs:
        if al <= 0 or not -200 < x < W + 200: continue
        if pin: c.set_source_rgba(0, 0, 0, .6 * al); c.arc(x, y, 17, 0, 7); c.fill(); c.set_source_rgba(*col, al); c.arc(x, y, 12, 0, 7); c.fill()
        half = text_w(c, s, sz) / 2 + 30; text(c, s, min(max(x, half), W - half), y - (34 if pin else 0), sz, col=col, stroke=7, alpha=al)
    c.save(); c.translate(212, 215); c.scale(0.68, 0.68); c.translate(-W / 2, -225); badge(c, t); c.restore()
    if t < T_MAP:
        q = 1 - X(t, T_MAP - .15, .15); p = 1 + .05 * math.exp(-t * 6); text(c, "THIS RIVER", W / 2, 445, 104 * p, col=(1, 1, 1), stroke=14, alpha=q); text(c, "RUNS BACKWARDS", W / 2, 550, 94 * p, col=GOLD, stroke=14, alpha=q)
    cn = counter(t)
    if cn: text(c, cn, 70, 345, 58, col=GOLD, stroke=8, align="left")
    if T_CUT + .2 < t < T_JAN:
        q = X(t, T_CUT + .2, .25) * (1 - X(t, T_JAN - .12, .12)); text(c, "LAKE", 40, 1010, 44, col=(1, 1, 1), stroke=7, align="left", alpha=q); q2 = q * X(t, at(6, "two"), .25); text(c, "ABOUT 2 INCHES DOWN", 560, 1210, 52, col=GOLD, stroke=8, alpha=q2); text(c, "for every mile", 560, 1262, 38, col=(1, 1, 1), stroke=6, alpha=q2)
    text(c, tag(t), 70, 400 if cn else 300, 25, col=(1, 1, 1), stroke=5, alpha=.95, align="left") if t >= T_MAP else text(c, tag(t), W / 2, 625, 25, col=(1, 1, 1), stroke=4, alpha=0.8)
    if t > T_NEXT + .15: text(c, "NEXT: AMERICA'S ACCIDENTAL SEA", W / 2, 1405 if t < ST[-1] else 1625, 48, col=GOLD, stroke=7, alpha=min(1, (t - T_NEXT - .15) / .35))
    if t > ST[-1] - .05: text(c, "FOLLOW HOW ON EARTH", W / 2, 1540, 70, col=(1, 1, 1), stroke=9, alpha=min(1, (t - ST[-1] + .05) / .4)); return
    i = max((j for j in range(len(meta)) if ST[j] <= t + 1e-6), default=None)
    if i is not None:
        ws = []
        for w in meta[i]["words"]:      # "St." is not the end of a sentence
            if ws and ws[-1][0] == "St.": ws[-1] = ["St. " + w[0], ws[-1][1], w[2]]
            else: ws.append(list(w))
        K.words(c, ws, t - ST[i], y=1560, size=70, n=8 if i in (0, 6) else 6)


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

"""Video 045 v2 (2027-01-01, Bidhan live: make it photorealistic; same voice, 0 new credits) — SOLO "YOU ARE THE RIVER": the day Chicago turned its river around (2 Jan 1900), teased in 044. One voice: BILL (American).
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
GAPS = [0.05, 0.1, 0.05, 0.2, 0.1, 0.1, 0.1, 0.1, 0.15, 0.6, 0.15, 0.1, 0.0, 1.0, 0.0]
if sys.argv[1] == "pad": K.pad_lines(GAPS, PRE); sys.exit()
meta = json.load(open("meta.json")); ST = [PRE]
for m in meta: ST.append(ST[-1] + m["dur"])
TOTAL = ST[-1] + END; GOLD = hexc("FFC94A"); BLUE = hexc("7FD6FF")


def at(i, key, nth=0, d=-.1):
    k = [w for w in meta[i]["words"] if w[0].lower().strip('.,!?"').startswith(key)]; return ST[i] + k[nth][1] + d


T_REV = at(0, "wants", 0, .12); T_BOAT = 1.30; T_MAP = ST[1] - .1; T_CITY = ST[2] - .08; T_DRAIN = at(2, "every"); T_WC = at(2, "every", 1); T_CARRY = ST[3] - .08; T_GLASS = at(3, "the", 1); T_SUN = ST[4] - .1
T_SHOV = ST[5] - .08; T_28 = at(5, "twenty"); T_BLAST = at(5, "half", 0, -.06); T_CUT = ST[6] - .1; T_JAN = ST[7] - .08; T_STL = ST[8] - .1; T_LAW = at(8, "st", 1); T_STOP = ST[9] - .12; T_TURN = at(9, "you", 1, -.04)
T_BLUE = ST[10] - .1; T_PROB = at(10, "and"); T_DOC = ST[11] - .1; T_NOW = ST[12] - .1; T_STORM = at(12, "but"); T_GATE = at(12, "they"); T_HOME = ST[13] - .1; T_HOE = T_FOL = ST[14] - .12; T_NEXT = at(14, "next", 0, -.15)
STOPPED = at(9, "stop", 0, .25)
if sys.argv[1] == "mix":
    K.mix(TOTAL, PRE,
          beds=[["wind", 0, T_BOAT + .1, .24, 1300], ["roar", 0, T_BOAT + .1, .15, 900], ["sea", 0, T_MAP + .2, .22, 2400], ["gurgle", T_BOAT, T_MAP + .3, .24, 2800], ["sea", T_MAP, T_CITY + .2, .20, 1800], ["sea", T_CITY, T_DRAIN + .1, .16, 1500], ["gurgle", T_DRAIN, T_CARRY + .2, .34, 3500],
                ["roar", T_CARRY, T_GLASS + .1, .26, 1500], ["gurgle", T_GLASS, T_GLASS + 2.0, .22, 4000], ["wind", T_SUN, T_SHOV + .2, .16, 900], ["wind", T_SHOV, T_CUT + .2, .12, 900], ["roar", T_CUT, T_JAN + .1, .26, 1700], ["gurgle", T_CUT, T_JAN + .1, .16, 2600],
                ["wind", T_JAN, T_STL + .2, .20, 1200], ["gurgle", at(7, "they"), T_STL + .2, .26, 2500], ["wind", T_STL, T_LAW, .10, 800], ["sea", T_STOP, STOPPED + .15, .22, 1800], ["roar", T_TURN, T_BLUE + .5, .50, 3200],
                ["sea", T_BLUE, T_DOC + .2, .22, 2200], ["roar", T_BLUE, T_PROB + .2, .12, 900], ["sea", T_NOW, T_STORM + .2, .20, 2000], ["wind", T_STORM, T_HOME + .3, .28, 1800], ["roar", T_GATE, T_HOME + .3, .40, 2600],
                ["sea", T_HOME, T_NEXT + .2, .30, 2400], ["wind", T_NEXT, TOTAL, .14, 1000]],
          hits=[["boom", 0.02, .28, 1.0], ["icecreak", .9, .22, 1.0], ["scratch", T_BOAT, .26, 1.2], ["whoosh", T_BOAT + .05, .34, .7], ["whoosh", T_MAP, .20, .9], ["clank", T_CITY + .3, .10, .8], ["splash", T_DRAIN, .18, 1.3], ["unplug", T_WC + .05, .30, 1.0], ["splash", T_CARRY, .22, .7],
                ["thunk", T_GLASS + .05, .16, 1.2], ["clank", T_SHOV + .1, .22, .7], ["thunk", T_SHOV + .45, .25, .8], ["tick", T_28 + .1, .12, 1], ["tick", T_28 + .45, .12, 1], ["tick", T_28 + .8, .12, 1], ["whoosh", T_28, .18, .9],
                ["blast", T_BLAST, .40, 1.1], ["boom", T_BLAST, .40, .8], ["blast", at(5, "solid", 0, -.25), .55, .9], ["boom", at(5, "solid", 0, -.25), .55, .7], ["soilfall", at(5, "rock"), .30, 1.0], ["whoosh", T_CUT, .16, .8], ["thunk", T_JAN + .05, .22, .7], ["splash", at(7, "let"), .30, .8],
                ["whoosh", T_STL, .18, .9], ["pop", at(8, "lives"), .14, 1.0], ["ding", T_LAW + .05, .07, .7], ["boom", STOPPED, .30, .6], ["boom", T_TURN, .62, .65], ["crack", T_TURN - .06, .45, .7], ["splash", T_TURN + .02, .50, .7], ["whoosh", T_TURN - .25, .32, .9],
                ["whoosh", T_PROB, .20, .9], ["pop", at(10, "problem"), .16, .9], ["thunk", T_DOC + .1, .34, .8], ["tick", at(11, "fifteen"), .12, .9], ["thunder", T_STORM + .25, .42, 1.0], ["clank", T_GATE + .1, .26, .6], ["boom", T_GATE + .1, .30, .7],
                ["whoosh", T_NEXT, .22, .8], ["boom", T_NEXT + .1, .34, .9]],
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


P = {k: Photo(f"img/{k}.jpg") for k in ("tug", "sunday", "conv", "blast", "blast2", "jan2", "bascule")}


def fitw(p, x0, x1, y0, hh, z=1.0):
    """a band of the photo across the full width: 1080 x hh, zoom z about its centre"""
    k = (x1 - x0) / W; M_ = np.float32([[k / z, 0, x0 + (x1 - x0) / 2 * (1 - 1 / z)], [0, k / z, y0 + k * hh / 2 * (1 - 1 / z)]]); return cv2.warpAffine(p.a, M_, (W, hh), flags=cv2.INTER_AREA | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REFLECT)


def blasts(t):
    """two real dynamite photos, cropped only (v4: the mirrored reflection is gone); the camera shakes, the photos don't"""
    b = at(5, "solid", 0, -.22); u = t - (T_BLAST if t < b else b); q = (20 if t < b else 30) * math.exp(-u * 5)
    return P["blast"].at(P["blast"].win(2060 + q * math.sin(t * 73), 1090 + q * math.cos(t * 61), 2000 - 110 * u), 0) if t < b else P["blast2"].at(P["blast2"].win(2010 + q * math.sin(t * 73), 1060 + q * math.cos(t * 61), 2040 - 120 * u), 0)


# ---------- clips, maps, model ----------
def cut(name, src, ss, d, vf):
    o = f"img/{name}.mp4"
    if not os.path.exists(o): subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-i", src, "-t", str(d), "-vf", vf, "-an", "-c:v", "libx264", "-crf", "14", "-r", "30", o])
    return K.clip(o, fps=30)


FULL = lambda cx: f"scale=-2:1920:flags=lanczos,crop=1080:1920:(iw-1080)*{cx}:0"
BOAT = cut("boat", "cand/river_boat.mp4", 9, 20, "scale=1080:1920:flags=lanczos"); DR = cut("drain", "cand/drain.mp4", 8, 3, FULL(.28)); WC = cut("wc", "cand/flush.mp4", 14.5, 4, FULL(.5)); GL = cut("glass", "cand/glass.mp4", 5.2, 4, FULL(.33))
MUDC = cut("mud", "c2/mud.mp4", 4, 3, FULL(.62)); CHAN = cut("chan", "c2/chan.mp4", 3, 3, FULL(.45)); RUSH = cut("rush", "c2/rush.mp4", 2, 3, FULL(.5)); GATE = cut("gate", "c2/gate.mp4", 4, 4, FULL(.60)); ICE = cut("lmice", "c2/lmice.mp4", 3, 9, FULL(.49)); SUN = cut("lmsun", "c2/lmsun.mp4", 1, 8, FULL(.46))
AER = cut("aer", "cand/river_aerial.mp4", 2, 6, FULL(.56)); BOLT = cut("bolt", "cand/bolt.mp4", .6, 4, FULL(.66)); DUSK = cut("dusk", "cand/dusk.mp4", 3, 12, FULL(.60)); SHORE = cut("shore", "cand/shore.mp4", .5, 8, FULL(.62))


def liv(p, s=1.25, g=.78): a = cv2.imread(p)[:, :, ::-1].astype(np.float32); m = a.mean(2, keepdims=True); return np.clip(255 * (np.clip(m + (a - m) * s, 0, 255) / 255) ** g * 1.05, 0, 255)


from paths_045 import MAIN, ALL
ROUTE = json.load(open(os.path.join(HERE045, "route_045.json"))); G = M.Ground(liv("geo/chi14b.jpg"), -87.80, 41.795, -87.44, 41.985); B = M.Ground(liv("geo/chi13.jpg"), -88.16, 41.53, -87.50, 42.0, far=75, pad=(40, 60, 50)); Q = M.Ground(liv("geo/mid8.jpg"), -104, 28.5, -82, 44.0, far=2200, pad=(40, 60, 50))
MUD, CLEAN, BRIGHT = (122, 104, 48), (62, 160, 150), (60, 190, 255); LAB = []; NOR = []


def north(G_, c, lon, lat):
    a, b = G_.pt(c, lon, lat), G_.pt(c, lon, lat + .012 * (1 if G_ is not Q else 30)); NOR.append(math.atan2(b[1] - a[1], b[0] - a[0])) if a and b else None


def lab(G_, c, lon, lat, s, size=40, col=(1, 1, 1), pin=False, al=1.0):
    p = G_.pt(c, lon, lat)
    if p: LAB.append((p[0], p[1], s, size, col, pin, al))


def gcam(u): return G.cam(-87.700 + .012 * u, 41.852 + .005 * u, 5.0 - .7 * u, 60 + 5 * u, 39 - 1.0 * u)


def to_lake(t):
    u = (t - T_MAP) / (T_CITY - T_MAP); c = gcam(.35 * u); a = G.view(c); north(G, c, -87.64, 41.885); lab(G, c, -87.555, 41.890, "LAKE MICHIGAN", 46); lab(G, c, -87.646, 41.8955, "YOU", 52, BLUE)
    return G.flow(a, c, MAIN, t, -1, col=CLEAN, width=.22, fade=.14, speed=1.5)


def carry(t):
    u = (t - T_CARRY) / (T_GLASS - T_CARRY); c = gcam(.4 + .35 * u); a = G.view(c); r = 260 * (.15 + .85 * E(t, T_CARRY, T_GLASS + .2)); p = G.pt(c, MAIN[0][0] + .004, MAIN[0][1])      # the plume in the lake
    n = (K._HZ[:H, :W] - .5) * 1.3; d = np.hypot((K._xx - p[0]) / 1.5, (K._yy - p[1]) / .42) / r + n; m = np.clip(1.15 - d, 0, 1)[..., None] * .85; a = a * (1 - m) + np.float32([112, 92, 44]) * m
    lab(G, c, -87.555, 41.890, "LAKE MICHIGAN", 46); return G.flow(a, c, MAIN, t, -1, col=MUD, width=.22, fade=.10, speed=1.8)


def miles(t):
    u = (t - T_28) / (T_BLAST - T_28); c = B.cam(-87.50 - .03 * u, 41.945 - .02 * u, 13.5 - 1.2 * u, 231, 38); a = B.view(c); north(B, c, -87.75, 41.80); k = .24; lab(B, c, -87.47, 41.875, "LAKE MICHIGAN", 40)
    a = B.flow(a, c, ALL, t, -1, col=MUD, width=.42, upto=k, arrows=False, fade=.05); return B.flow(a, c, ALL, t, 1, col=(255, 196, 60), width=.42, since=k, upto=k + (1 - k) * E(t, T_28 + .1, T_BLAST - .2), arrows=False)


def far(t, lit, t0, t1):
    u = (t - t0) / (t1 - t0); c = Q.cam(-86.25 - .25 * u, 43.40 - .20 * u, 585 - 25 * u, 218, 56); a = Q.view(c); north(Q, c, -89.2, 40.4)
    a = Q.flow(a, c, ROUTE, t, 1, col=(235, 235, 220), width=5.0, arrows=False, glow=.5)
    if lit: a = Q.flow(a, c, ROUTE, t, 1, col=BRIGHT, width=13, upto=max(.02, E(t, t0, t0 + (t1 - t0) * .62)), speed=130, gap=52)
    lab(Q, c, -87.64, 41.88, "CHICAGO", 44, (1, 1, 1), True); q = 1 if lit else X(t, at(8, "lives"), .2); lab(Q, c, -90.20, 38.62, "ST. LOUIS", 54, GOLD, True, q); return a


def from_lake(t):
    u = (t - T_BLUE) / (T_PROB - T_BLUE); c = gcam(.75 + .3 * u); a = G.view(c); north(G, c, -87.64, 41.885); lab(G, c, -87.555, 41.890, "LAKE MICHIGAN", 46); return G.flow(a, c, MAIN, t, 1, col=BRIGHT, width=.22, fade=.14, speed=2.3)


def gates(t):      # night, rain, and the chevrons swing back to the lake
    u = (t - T_GATE) / (T_HOME - T_GATE); c = gcam(.35 + .5 * u); a = G.view(c) * np.float32([.30, .36, .50]); tf = at(12, "gates", 0, -.05)
    a = G.flow(a, c, MAIN, t, 1 if t < tf else -1, col=(40, 120, 190) if t < tf else (90, 205, 255), width=.22, fade=.14, speed=.5 if t < tf else 3.2, glow=1 + 1.5 * (t > tf)); lab(G, c, -87.555, 41.890, "LAKE MICHIGAN", 46); return rain(a, t)


_r = np.random.default_rng(5).random((420, 4))


def rain(a, t, k=1.0):
    m = np.zeros((H // 2, W // 2), np.float32)
    for x, y, s, b in _r: L = 26 + 50 * s; yy = ((y + t * (1.9 + 1.5 * s)) % 1.15) * H / 2; xx = (x * 1.2 - .1) * W / 2 - yy * .10; cv2.line(m, (int(xx * 4), int(yy * 4)), (int((xx - L * .10) * 4), int((yy + L) * 4)), .12 + .30 * b * s, 1, cv2.LINE_AA, 2)
    return a + cv2.resize(cv2.GaussianBlur(m, (0, 0), .6), (W, H))[..., None] * 210 * k


_bl = {}


def seq(d, x, n):
    """Blender frames d/m_0000.. (30 fps, every frame rendered), fractional position x, held for the last call's neighbours"""
    x = min(n, max(0, x)); i = int(x); u = x - i
    for k in [k for k in _bl if k[0] == d and k[1] < i or k[0] != d]: del _bl[k]
    for j in (i, min(n, i + 1)):
        if (d, j) not in _bl:
            a = cv2.resize(cv2.imread(f"{d}/m_{j:04d}.png"), (W, H), interpolation=cv2.INTER_LANCZOS4)[:, :, ::-1].astype(np.float32); a = a + .9 * (a - cv2.GaussianBlur(a, (0, 0), 2.4)); g = a.mean(2, keepdims=True); _bl[(d, j)] = np.clip(255 * (np.clip(g + (a - g) * 1.18, 0, 255) / 255) ** 1.08, 0, 255)
    a = _bl[(d, i)]; return a * (1 - u) + _bl[(d, min(n, i + 1))] * u if u > .02 else a


NA, NB = len(os.listdir("pov/fA")) - 1, len(os.listdir("pov/fB")) - 1


DOC = cv2.imread("mo/a4.jpg")[:, :, ::-1].astype(np.float32); D_STL = K.clip("img/d_stl.mp4", fps=30); SISS = cv2.GaussianBlur(cv2.imread("img/saltiss.jpg")[:, :, ::-1].astype(np.float32), (0, 0), .9); SISS = np.clip((SISS - 18) * 1.10, 0, 255)


def doc(t):
    s = t - T_DOC; z = .80 + .035 * s; dr = math.exp(-s * 9) * .35; k = z * (1 + dr); M_ = cv2.getRotationMatrix2D((664, 560), 2.2 - .5 * s, k); M_[:, 2] += (W / 2 - 664, 905 - 560)
    bg = np.float32([44, 34, 27]) * (.8 + .5 * (K._HZ[:H, :W] - .3))[..., None] + 12 * np.sin(K._yy / 9 + 3 * K._HZ[:H, W:2 * W])[..., None]
    a = cv2.warpAffine(DOC, M_, (W, H), flags=cv2.INTER_CUBIC); m = cv2.warpAffine(np.ones(DOC.shape[:2], np.float32), M_, (W, H)); sh = cv2.GaussianBlur(np.roll(m, (26, 18), (0, 1)), (0, 0), 24)[..., None]
    a = np.clip(a * 1.06 - 12, 0, 255); return bg * (1 - .6 * sh) * (1 - m[..., None]) + a * m[..., None]


def nosign(a):
    """no names or logos: the lettering on one tower is smoothed into its own wall"""
    y0, y1, x0, x1 = 912, 946, 616, 720; p = a[y0:y1, x0:x1]; u = np.linspace(0, 1, x1 - x0)[None, :, None]; f = p[:, :6].mean(1, keepdims=True) * (1 - u) + p[:, -6:].mean(1, keepdims=True) * u
    m = np.zeros((y1 - y0, x1 - x0), np.float32); m[5:-5, 8:-8] = 1; m = cv2.GaussianBlur(m, (0, 0), 2)[..., None]; a = a.copy(); a[y0:y1, x0:x1] = p * (1 - m) + f * m; return a




def boat(t): s = t - T_BOAT; return K.zoomed(nosign(BOAT.at(max(0, 15.5 - 3.9 * s - .55 * s * s))), 1.02 + .02 * s, (.3, .7))


def shot(t):
    p = P
    if t < T_BOAT: return seq("pov/fA", t * 30, NA)
    if t < T_MAP: return boat(t)
    if t < T_CITY: return to_lake(t)
    if t < T_DRAIN: s = t - T_CITY; return p["tug"].at(p["tug"].win(1290 + 34 * s, 1230, 1800 - 130 * s), 0)
    if t < T_WC: return K.zoomed(DR.at(.4 + t - T_DRAIN), 1.05 + .05 * (t - T_DRAIN), (.45, .55))
    if t < T_CARRY: return K.zoomed(WC.at(.2 + 1.3 * (t - T_WC)), 1.02 + .04 * (t - T_WC))
    if t < T_GLASS: s = t - T_CARRY; return K.zoomed(MUDC.at(1.15 * s), 1.03 + .05 * s, (.5, .4)) * .95
    if t < T_SUN: return K.zoomed(GL.at(.9 + .8 * (t - T_GLASS)), 1.02 + .03 * (t - T_GLASS), (.5, .45))
    if t < T_SHOV: s = t - T_SUN; return p["sunday"].at(p["sunday"].win(1500 + 110 * s, 1330, 2130 - 110 * s), 0)
    if t < T_28: s = t - T_SHOV; return p["conv"].at(p["conv"].win(1960 + 130 * s, 1060, 2020 - 170 * s), 0)
    if t < T_BLAST: return miles(t)
    if t < T_CUT: return blasts(t)
    if t < T_JAN: a = seq("pov/fB", (t - T_CUT) / (T_JAN - T_CUT) * NB, NB); lo = np.clip((K._yy - 1350) / 570, 0, 1)[..., None]; return np.clip(a * (1 + .55 * lo), 0, 255)
    if t < T_STL: s = t - T_JAN; e = E(t, T_JAN + .2, T_STL); return p["jan2"].at(p["jan2"].win(1440 - 40 * e, 1050 + 150 * e, 2095 - 430 * e), 0)
    if t < T_LAW: return far(t, False, T_STL, T_LAW)
    if t < T_STOP: return D_STL.at(t - T_LAW)
    if t < T_TURN:      # we glide up the river... and stop dead on the word
        e = 1 - (1 - min(1, (t - T_STOP) / (STOPPED - T_STOP))) ** 2; return p["bascule"].at(p["bascule"].win(1690 - 50 * e, 1200 + 40 * e, 2330 - 420 * e), 0)
    if t < T_BLUE:
        s = t - T_TURN; h = (T_BLUE - T_TURN) * .52; q = 24 * math.exp(-s * 3.5); z = 1.07 + .05 * s; a = CHAN.at(.3 + 1.35 * s) if s < h else RUSH.at(.3 + 1.4 * (s - h)); return K.zoomed(a, z, (.5 + q * math.sin(t * 67) / W / .07, .5 + q * math.cos(t * 51) / H / .07))
    if t < T_PROB: return from_lake(t)
    if t < T_DOC: return far(t, True, T_PROB, T_DOC)
    if t < T_NOW: return doc(t)
    if t < T_STORM: return K.zoomed(AER.at(5.5 - 1.6 * (t - T_NOW)), 1.02 + .03 * (t - T_NOW))
    if t < T_GATE: return rain(BOLT.at(.75 + .8 * (t - T_STORM)) * np.float32([.62, .70, .84]), t, .8)
    if t < T_HOME: s = t - T_GATE; fl = math.exp(-((s - .35) / .05) ** 2) + .6 * math.exp(-((s - .5) / .04) ** 2); return rain(np.clip(K.zoomed(GATE.at(.4 + 1.2 * s), 1.04 + .06 * s) * np.float32([.42, .48, .55]) * (1 + 1.5 * fl), 0, 255), t)
    if t < T_HOE: s = t - T_HOME; return K.zoomed(ICE.at(1.25 * s), 1.02 + .05 * s, (.5, .45))
    if t < T_NEXT: s = t - T_HOE; return K.zoomed(DUSK.at(1.6 * s), 1.02 + .03 * s, (.4, .6)) * 1.12
    s = t - T_NEXT; th = math.radians(-5 + 1.3 * s); k = 1.0 / (1.50 - .030 * s) * SISS.shape[1] / W; c_, s_ = math.cos(th), math.sin(th); x, y = K._xx - W / 2, K._yy - H * .40
    return cv2.remap(SISS, (SISS.shape[1] * .50 + (x * c_ - y * s_) * k).astype(np.float32), (SISS.shape[0] * .485 + (x * s_ + y * c_) * k).astype(np.float32), cv2.INTER_AREA if 0 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


SOFT = [T_MAP, T_CITY, T_SUN, T_CUT, T_JAN, T_STL, T_BLUE, T_PROB, T_NOW, T_HOME, T_HOE, T_NEXT]      # short dissolves; the others are hard cuts


def picture(t):
    LAB.clear(); NOR.clear(); a = shot(t)
    for c in SOFT:
        if c <= t < c + .16: k = list(LAB); k2 = list(NOR); b = shot(c - .001); LAB[:] = k; NOR[:] = k2; a = b * (1 - X(t, c, .16)) + a * X(t, c, .16)
    return a


def counter(t):
    if T_28 <= t < T_BLAST: return f"{int(28 * E(t, T_28 + .1, T_BLAST - .2))} MILES"
    if T_BLAST <= t < T_CUT: return "28 MILES"
    if T_JAN <= t < T_STL: return "JAN 2, 1900"
    if T_DOC <= t < T_NOW: return "JAN 17, 1900"
    if T_NOW <= t < T_STORM: return "TODAY"


def tag(t):
    sat = "satellite picture of today: Sentinel-2 by EOX, CC BY 4.0"; loc = "Chicago River, c. 1900 · Library of Congress"
    for a, s in ((T_NEXT, "the real Salton Sea, from the Space Station · NASA"), (T_HOE, "Chicago · captainmk / Pixabay"), (T_HOME, "the real Lake Michigan, winter sunrise · WOKANDAPIX / Pixabay"), (T_GATE, "floodgates elsewhere, darkened · silas267 / Pixabay"), (T_STORM, "a storm, not Chicago · AlexPhoto83 / Pixabay"),
                 (T_NOW, "Chicago River · Genusphotog / Pixabay, played in reverse"), (T_DOC, "a real page from the case, 1904 · public domain"), (T_BLUE, sat), (T_TURN, "real water, not the 1900 dam · baranova_n, xat-ch / Pixabay"), (T_STOP, loc),
                 (T_LAW, "Old Courthouse, St. Louis · 12019 / Pixabay"), (T_STL, sat), (T_JAN, "the real photo: water let in, Jan 2, 1900 · Library of Congress"), (T_CUT, "3D illustration · 2 inches a mile is too small to see"), (T_BLAST, "real blasts on the canal, 1896 · public domain"),
                 (T_28, sat), (T_SHOV, "a 640-foot conveyor, 1890s · Library of Congress"), (T_SUN, loc), (T_GLASS, "Martin_Grabo / Pixabay"), (T_CARRY, "muddy floodwater · Engin_Akyurt / Pixabay"), (T_WC, "KlausHausmann / Pixabay"), (T_DRAIN, "Life-Of-Vids / Pixabay"),
                 (T_CITY, loc), (T_MAP, sat), (T_BOAT, "Chicago River today · Pro_Asset / Pixabay"), (0, "3D illustration · inside the canal cut")):
        if t >= a: return s


def frame(c, t, surf):
    a = picture(t); labs = list(LAB); bw = T_CITY <= t < T_DRAIN or T_SUN <= t < T_28 or T_BLAST <= t < T_CUT or T_JAN <= t < T_STL or T_STOP <= t < T_TURN
    a = K.grade(K.edge_texture(a, t), t, grain=7.0 if bw else 4.5, vign=.34 if bw else .24); surf.flush(); b = np.ndarray((H, W, 4), np.uint8, surf.get_data()); b[:, :, :3] = a[:, :, ::-1].astype(np.uint8); surf.mark_dirty()
    for x, y, s, sz, col, pin, al in labs:
        if al <= 0 or not -200 < x < W + 200: continue
        if pin: c.set_source_rgba(0, 0, 0, .6 * al); c.arc(x, y, 17, 0, 7); c.fill(); c.set_source_rgba(*col, al); c.arc(x, y, 12, 0, 7); c.fill()
        half = text_w(c, s, sz) / 2 + 30; y = max(y, 385) if s.startswith('LAKE') else y; text(c, s, min(max(x, half), W - half), y - (34 if pin else 0), sz, col=col, stroke=7, alpha=al)
    if NOR:
        x, y, th = W - 120, 590, NOR[0]; c.set_source_rgba(0, 0, 0, .45); c.arc(x, y, 62, 0, 7); c.fill(); c.save(); c.translate(x, y); c.rotate(th); c.set_source_rgba(1, 1, 1, .95); c.move_to(34, 0); c.line_to(-20, 17); c.line_to(-10, 0); c.line_to(-20, -17); c.close_path(); c.fill(); c.restore(); text(c, "N", x + 46 * math.cos(th), y + 46 * math.sin(th) + 9, 27, col=GOLD, stroke=4)
    c.save(); c.translate(212, 215); c.scale(0.68, 0.68); c.translate(-W / 2, -225); badge(c, t); c.restore()
    if t < T_MAP:
        q = 1 - X(t, T_MAP - .15, .15); p = 1 + .05 * math.exp(-t * 6); text(c, "THIS RIVER", W / 2, 445, 104 * p, col=(1, 1, 1), stroke=14, alpha=q); text(c, "RUNS BACKWARDS", W / 2, 550, 94 * p, col=GOLD, stroke=14, alpha=q)
    if ST[4] + .1 < t < T_28:
        q = X(t, at(4, "they", 1) + .05, .2) * (1 - X(t, T_28 - .15, .15)); text(c, "THEY DIG A CANAL", W / 2, 470, 92, col=GOLD, stroke=13, alpha=q); text(c, "deep enough to pull the river away from the lake", W / 2, 540, 37, col=(1, 1, 1), stroke=7, alpha=q)
    cn = counter(t)
    if cn: text(c, cn, 70, 345, 58, col=GOLD, stroke=8, align="left")
    if T_CUT + .2 < t < T_JAN:
        q2 = X(t, at(6, "two"), .25) * (1 - X(t, T_JAN - .12, .12)); text(c, "ABOUT 2 INCHES DOWN", W / 2, 470, 76, col=GOLD, stroke=12, alpha=q2); text(c, "for every mile", W / 2, 545, 52, col=(1, 1, 1), stroke=8, alpha=q2)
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

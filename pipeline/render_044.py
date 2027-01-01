"""Video 044 — WHAT IF #8: "Pour out this one lake" (Lake Superior), teased in 043. Two voices: CHARLIE (Australian) + LAURA (American).
RUNNING GAG = the five-foot-two friend: the lake over the lower 48 is 5 ft 2 in deep (2,900 cubic miles / 2.96M sq mi of land).
NEW in 044: (1) terrain3d hero shots: the real NOAA lake floor draining (played backwards for the refill) and the billion-year-old rift
glowing along the floor; (2) flood(): a flood front that spreads over the REAL map (NASA Blue Marble + Natural Earth land mask) from the lake
outwards; (3) gauge(): two people pictograms (6'0" / 5'2", no faces) in water drawn TO SCALE = the one graphic of the video;
(4) sink(): the photographed Empire State Building dropped to scale into 1,332 ft of water.
usage (work dir: l*.wav, meta.json, img/, map/, t3d/A.mp4 B0.mp4 B1.mp4, d_*.mp4):  python render_044.py pad | mix | beats | stills <prefix> t... | full a b out"""
import cairo, json, math, os, subprocess, sys
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *
import cine as K

PRE, END = 0.1, 3.0
GAPS = [0.15, 0.2, 0.05, 0.3, 0.0, 0.15, 0.3, 0.1, 0.25, 0.15, 0.4, 0.25, 0.45, 0.4, 0.0]
if sys.argv[1] == "pad": K.pad_lines(GAPS, PRE); sys.exit()
meta = json.load(open("meta.json")); ST = [PRE]
for m in meta: ST.append(ST[-1] + m["dur"])
TOTAL = ST[-1] + END
GOLD = hexc("FFC94A"); PINK = (1.0, 0.72, 0.82)


def at(i, key, nth=0):
    k = [w for w in meta[i]["words"] if w[0].lower().strip('.,!?"').startswith(key)]; return ST[i] + k[nth][1]


T_USA = at(0, "america") - 0.12; T_GAL = ST[2] - 0.1; T_ESB = ST[3] - 0.1; T_RIFT = ST[4] - 0.15; T_RIP = at(4, "ripping") - 0.1; T_MAP = T_RIP - 0.75; T_ICE = at(5, "glaciers") - 0.12
T_AWW = ST[6] - 0.12; T_NA = ST[7] - 0.1; T_KNEE = ST[8] - 0.05; T_SA = ST[9] - 0.1; T_POOL = ST[10] - 0.05; T_FILL = ST[11] - 0.12; T_FIVE = ST[12] - 0.1
T_HOE = ST[13] - 0.25; T_FOL = ST[14] - 0.1; T_NEXT = at(14, "next") - 0.15
if sys.argv[1] == "mix":
    K.mix(TOTAL, PRE,
          beds=[["sea", 0, T_USA + 0.2, 0.22, 2000], ["wind", 0, T_USA + 0.2, 0.10, 1200], ["sea", T_USA, T_GAL + 0.3, 0.26, 2200], ["roar", T_GAL, T_ESB + 0.2, 0.26, 1300], ["gurgle", T_GAL + 1.2, T_ESB + 0.1, 0.18, 2500],
                ["bubble", T_ESB + 0.6, T_RIFT + 0.2, 0.16, 2500], ["wind", T_RIFT, T_ICE + 0.2, 0.14, 1000], ["icecreak", T_ICE, T_AWW + 0.2, 0.22, 3000], ["sea", T_AWW, T_NA + 0.3, 0.20, 1800],
                ["roar", T_NA, T_KNEE, 0.22, 1500], ["sea", T_KNEE, T_SA + 0.2, 0.20, 2200], ["roar", T_SA, T_POOL, 0.22, 1500], ["sea", T_POOL, T_FILL + 0.3, 0.20, 2200],
                ["roar", T_FILL, T_FIVE + 0.2, 0.18, 1200], ["wind", T_FIVE, T_HOE + 0.3, 0.10, 1000], ["sea", T_HOE, T_FOL + 0.3, 0.22, 1800], ["sea", T_NEXT, TOTAL, 0.20, 2200]],
          hits=[["splash", 0.05, 0.16, 0.7], ["unplug", T_GAL + 0.1, 0.22, 1.0], ["whoosh", T_USA - 0.1, 0.30, 1.0], ["splash", T_USA + 0.35, 0.40, 1.0], ["boom", T_USA + 0.1, 0.45, 0.9], ["pop", ST[1] + 0.05, 0.18, 1.0], ["bubble", ST[1] + 0.5, 0.2, 1.0],
                ["boom", T_GAL + 0.1, 0.45, 0.8], ["whoosh", T_ESB + 0.1, 0.25, 0.8], ["splash", T_ESB + 0.62, 0.50, 0.8], ["boom", T_ESB + 1.55, 0.50, 0.7],
                ["crack", T_RIP, 0.42, 0.7], ["boom", T_RIP + 0.05, 0.5, 0.65], ["crack", at(4, "right") - 0.05, 0.35, 0.9], ["thunk", at(5, "stopped"), 0.35, 0.8], ["ding", T_AWW + 0.2, 0.09, 0.9],
                ["whoosh", T_NA, 0.28, 0.9], ["splash", T_NA + 0.3, 0.42, 0.9], ["pop", T_KNEE + 0.05, 0.18, 1.0], ["whoosh", T_SA, 0.28, 0.8], ["splash", T_SA + 0.3, 0.42, 0.8],
                ["splash", T_POOL + 0.45, 0.30, 1.3], ["splash", T_POOL + 1.15, 0.24, 1.5], ["tick", at(11, "hundred"), 0.12, 1.0], ["ding", at(11, "years"), 0.10, 0.8], ["pop", T_FIVE + 0.1, 0.12, 0.8],
                ["ding", ST[13] + 0.05, 0.07, 0.7], ["boom", T_NEXT + 0.1, 0.4, 0.9]],
          drone=[[0, [45, 52, 57, 60, 64], 1.5], [T_GAL, [43, 50, 55, 59], 1.3], [T_RIFT, [38, 45, 50, 53], 1.4], [T_AWW, [45, 52, 57, 61], 1.1], [T_NA, [47, 54, 59, 62], 1.4],
                 [T_SA, [48, 55, 60, 64], 1.5], [T_FILL, [43, 50, 55, 58], 1.1], [T_HOE, [45, 52, 57], 0.9], [T_NEXT, [43, 50, 55, 59], 1.3]])
    sys.exit()


def E(t, a, b): return ease(min(1, max(0, (t - a) / (b - a))))
def X(t, a, d): return min(1, max(0, (t - a) / d))


A, B0, B1 = (K.clip(f"t3d/{n}.mp4", fps=30) for n in ("A", "B0", "B1")); D = {n: K.clip(f"d_{n}.mp4", fps=30) for n in ("splitrock", "lake", "chi1")}
ICE = K.clip("img/glacier2.mp4", fps=30, fill=True); UW = K.clip("img/glac3.mp4", fps=30, fill=True); SKY = K.still("img/storm.jpg")

# ---------- the real map and the flood ----------
Z = 5; LON0, LAT1 = -179, 82


def mpx(lon, lat): n = 256 * 2 ** Z; return (lon + 180) / 360 * n, (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n


OX, OY = mpx(LON0, LAT1); MAP = cv2.imread("map/map.jpg")[:, :, ::-1].copy(); SEA = MAP[int(mpx(0, -30)[1] - OY), int(mpx(-120, 0)[0] - OX)].tolist()
_a, _b = (int(mpx(0, v)[1] - OY) for v in (-57, -61)); _k = np.clip((np.arange(MAP.shape[0]) - _a) / (_b - _a), 0, 1)[:, None, None]; MAP[_a:] = (MAP[_a:] * (1 - _k[_a:]) + np.float64(SEA) * _k[_a:]).astype(np.uint8)
LAKE = np.subtract(mpx(-87.8, 47.7), (OX, OY))
_m = {k: cv2.imread(f"map/{k}.png", 0) for k in ("usa", "na", "sa")}; _m["all"] = np.maximum(_m["na"], _m["sa"])
MASK = {k: cv2.GaussianBlur(cv2.resize(v, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA), (0, 0), 1.0) for k, v in _m.items()}
_y, _x = np.mgrid[0:MASK["usa"].shape[0], 0:MASK["usa"].shape[1]].astype(np.float32); DIST = np.hypot(_x * 2 - LAKE[0], _y * 2 - LAKE[1])
DIST = DIST + 90 * (cv2.resize(K._HZ, (DIST.shape[1], DIST.shape[0])) - .5) * np.clip(DIST / 150, 0, 1)
RMAX = {k: float(DIST[MASK[k] > 128].max()) + 12 for k in MASK}


def flood(t, lon, lat, wide, cy, layers):
    """layers = [(mask, progress 0..1)]; wide = degrees of longitude across the frame; the camera centre sits at screen height cy"""
    px, py = np.subtract(mpx(lon, lat), (OX, OY)); k = W / (wide / 360 * 256 * 2 ** Z); ax, ay = W / 2 - px * k, cy - py * k
    a = cv2.warpAffine(MAP, np.float32([[k, 0, ax], [0, k, ay]]), (W, H), flags=cv2.INTER_CUBIC if k > 1 else cv2.INTER_AREA, borderMode=cv2.BORDER_CONSTANT, borderValue=SEA).astype(np.float32)
    a = np.clip(255 * (a / 255) ** .80 * 1.05, 0, 255); q = np.float32([[2 * k, 0, ax], [0, 2 * k, ay]])
    d = cv2.warpAffine(DIST, q, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); w = np.zeros((H, W), np.float32); fr = w.copy()
    for name, p in layers:
        m = cv2.warpAffine(MASK[name], q, (W, H), flags=cv2.INTER_LINEAR).astype(np.float32) / 255; r = p ** .85 * RMAX[name]; s = 5 / k
        w = np.maximum(w, m * np.clip((r - d) / s + .5, 0, 1)); fr = np.maximum(fr, m * np.exp(-((d - r) / (9 / k)) ** 2) * (p < .995))
    ox, oy = int((t * 60) % W), int((t * 38) % H); hz = K._HZ[oy:oy + H, ox:ox + W]; hz2 = K._HZ[H - oy:2 * H - oy, W - ox:2 * W - ox]
    glint = np.clip(1 - np.abs(hz - hz2) * 16, 0, 1) ** 2; wat = np.float32([22, 118, 205]) * (.8 + .4 * hz)[..., None] + (glint * 70)[..., None] * np.float32([.7, 1, 1])
    a = a * (1 - .80 * w[..., None]) + wat * .80 * w[..., None]
    return np.clip(a + fr[..., None] * np.float32([225, 245, 255]), 0, 255)


# ---------- the tower in the lake, to scale ----------
def _tower():
    a = cv2.imread("img/esb1.jpg")[:, :, ::-1]; s = a.shape[1] / 720; pts = np.float32([(422, 196), (424, 235), (426, 276), (432, 300), (435, 328), (447, 349), (453, 356), (460, 382), (461, 430), (464, 600), (464, 713), (379, 713), (384, 600), (386, 430), (389, 382), (394, 357), (401, 347), (411, 328), (416, 300), (420, 276), (421, 235)]) * s
    m = np.zeros(a.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32(pts * 16)], 255, cv2.LINE_AA, 4); x0, x1, y0, y1 = (int(v * s) for v in (372, 470, 194, 714)); f = 1020 / (y1 - y0)
    return cv2.resize(a[y0:y1, x0:x1], None, fx=f, fy=f, interpolation=cv2.INTER_LANCZOS4).astype(np.float32), cv2.GaussianBlur(cv2.resize(m[y0:y1, x0:x1], None, fx=f, fy=f, interpolation=cv2.INTER_LINEAR).astype(np.float32) / 255, (0, 0), 1)


TOW, TOWM = _tower(); FT = TOW.shape[0] / 1458; YB = 1440; YS = int(YB - 1332 * FT)   # px per foot, lake floor, lake surface


_l = K.still("img/lake.jpg"); _p = _l[1560:1900, -1500:-420]; PEB = np.zeros((H, W, 3), np.float32); _q = cv2.resize(_p, (W, H - 1380), interpolation=cv2.INTER_CUBIC); PEB[1380:] = np.clip(_q * np.float32([.75, .95, 1.1]) * 1.15 + 6, 0, 255) * np.linspace(1.05, .7, H - 1380)[:, None, None]


def sink(t):
    s = t - T_ESB; sky = K.zoomed(crop(SKY, .35, 0), 1.12 + .02 * s, (.5, 0)); u = UW.at(6.6 + s); g = u.mean(2, keepdims=True)
    dep = np.clip((K._yy - YS) / (YB - YS), 0, 1)[..., None]; uw = (g * .55 + 42) / 90 * (np.float32([24, 120, 160]) * (1 - dep) + np.float32([10, 42, 84]) * dep)
    rays = np.clip(np.sin(K._xx / 70 + K._yy / 330 + t * .5) * np.sin(K._xx / 118 - K._yy / 400 - t * .3), 0, 1)[..., None] * (1 - dep) ** 1.5; uw = uw + rays * np.float32([40, 70, 70])
    bed = np.clip((K._yy - (YB - 8 + 14 * np.sin(K._xx / 150) + 30 * (K._HZ[:H, :W] - .5))) / 5, 0, 1)[..., None]; uw = uw * (1 - bed) + PEB * bed
    wave = YS + 6 * np.sin(K._xx / 60 + t * 3) + 4 * np.sin(K._xx / 23 - t * 4); under = np.clip((K._yy - wave) / 3 + .5, 0, 1)[..., None]
    f = min(1, s / 1.6); drop = (1 - (1 - (1 - f) ** 2) ** 1.4) * 1250 if s < 1.6 else 0; q = 10 * math.exp(-(s - 1.6) * 5) * math.sin(s * 60) if s >= 1.6 else 0
    h, w = TOWM.shape; M = np.float32([[1, 0, W / 2 + 90 - w / 2], [0, 1, YB + 6 - h - drop + q]]); tw = cv2.warpAffine(TOW, M, (W, H)); tm = cv2.warpAffine(TOWM, M, (W, H))[..., None]
    b = uw * (1 - tm) + (tw * np.float32([.35, .75, .85]) * (1 - .45 * dep) + uw * .25) * tm; o = sky * (1 - tm) + tw * tm; o = o * (1 - under) + b * under
    o = o + np.exp(-((K._yy - wave) / 4) ** 2)[..., None] * 95
    if .55 < s < 1.7: z = (s - .55) / 1.15; o = o + (np.exp(-((K._xx - W / 2 - 90) / (90 + 260 * z)) ** 2) * np.exp(-np.clip(wave - K._yy, 0, None) / (120 * math.sin(math.pi * min(1, z * 1.1 + .1)) + 4)) * (K._yy < wave) * (K._HZ[:H, W:] > .42))[..., None] * 170 * (1 - z)
    return np.clip(o, 0, 255)


def crop(a, cx=0.5, cy=0.5): ox, oy = int((a.shape[1] - W) * cx), int((a.shape[0] - H) * cy); return a[oy:oy + H, ox:ox + W]


# ---------- shots ----------
T_A = T_ESB - T_GAL + (T_USA + .3)     # the drain runs 0..T_USA, pauses for the USA, then finishes during the "quadrillion" line


def lively(a): g = a.mean(2, keepdims=True); return np.clip(255 * (np.clip(g + (a - g) * 1.22, 0, 255) / 255) ** .84, 0, 255)


HOOK = K.clip("hook.mp4", fps=30)      # v2: blender_flood.py, a real-scale street corner in 5 ft 2 in of water


def drain(t): return np.clip(255 * (HOOK.at(t) / 255) ** .80 * 1.06, 0, 255) if t < T_USA + .25 else lively(A.at(min(5.95, 5.95 * (t - T_GAL) / (T_ESB - T_GAL))))


def usa(t): return flood(t, -96, 40, 72 - 4 * E(t, T_USA, T_GAL), 742, [("usa", E(t, T_USA - .1, T_USA + 1.25))])
def na(t): return flood(t, -96, 40 + 11 * E(t, T_NA, T_NA + 1.4), 68 + 44 * E(t, T_NA, T_NA + 1.4), 640 - 90 * E(t, T_NA, T_NA + 1.4), [("usa", 1), ("na", E(t, T_NA + .15, T_NA + 2.0))])
def both(t):
    e = E(t, T_SA, T_SA + 1.6); return flood(t, -96 + 20 * e, 51 - 39 * e, 112 + 93 * e, 550 + 10 * e, [("na", 1), ("all", max(.45, E(t, T_SA - .6, T_SA + 2.4)))])


def rift(t):
    s = 1.0 + .5 * (t - T_MAP) / (T_RIP - T_MAP) if t < T_RIP else 1.5 + 2.2 * (t - T_RIP) / (T_ICE + .2 - T_RIP); a = B0.at(s)
    if t > T_RIP:      # the crack races from the far end towards us on "ripping"
        cut = H * .28 + H * .85 * min(1, (t - T_RIP) / .9) ** 1.4; m = np.clip((cut - K._yy) / 60, 0, 1)[..., None]; k = 1 - .85 * E(t, at(5, "stopped"), at(5, "stopped") + .5)
        q = 9 * math.exp(-(t - T_RIP) * 1.4); a = a + (B1.at(s) - a) * m * k * (1 + .12 * math.sin(t * 17)); a = K.zoomed(a, 1.02, (.5 + q * math.sin(t * 61) / W, .5 + q * math.cos(t * 47) / H))
    return lively(np.clip(a, 0, 255))


def refill(t): return lively(A.at(5.95 * (1 - E(t, T_FILL, T_FIVE - .15))))


def shot(t):
    if t < T_USA: return drain(t)
    if t < T_GAL: return usa(t)
    if t < T_ESB: return drain(t)
    if t < T_RIFT: return sink(t)
    if t < T_MAP: e = E(t, T_RIFT, T_MAP + .3); return flood(t, -95 + 7.3 * e, 47 + .7 * e, 104 * (30 / 104) ** e, 800, [])      # zoom over the real map into the lake
    if t < T_ICE: return rift(t)
    if t < T_AWW: return ICE.at(2 + (t - T_ICE) * 1.0)
    if t < T_NA: return D["lake"].at(t - T_AWW)
    if t < T_SA: return na(t)
    if t < T_FILL: return both(t)
    if t < T_HOE: return refill(t)
    if t < T_NEXT: return D["splitrock"].at(t - T_HOE)
    return D["chi1"].at(t - T_NEXT)


CUTS = [T_USA, T_GAL, T_ESB, T_RIFT, T_MAP, T_ICE, T_AWW, T_NA, T_FILL, T_HOE, T_NEXT]


def picture(t):
    a = shot(t)
    for c in CUTS:
        if c <= t < c + 0.2: a = shot(c - 0.001) * (1 - X(t, c, 0.2)) + a * X(t, c, 0.2)
    return a


# ---------- the ONE graphic: two people in water, to scale ----------
def person(c, x, y, ft, s, col, arms=0.0, snorkel=0.0):
    """a pictogram, no face: x = centre, y = feet, ft = height, s = px per foot"""
    h = ft * s; u = h / 8; c.save(); c.translate(x, y); c.set_line_cap(1); c.set_line_join(1)
    def body(col, g):
        c.set_source_rgba(*col); c.arc(0, -h + u * .56, u * .56 + g, 0, 7); c.fill()
        c.set_line_width(u * .62 + 2 * g); c.move_to(-u * .36, -u * 3.9); c.line_to(-u * .38, -u * .3); c.move_to(u * .36, -u * 3.9); c.line_to(u * .38, -u * .3); c.stroke()
        c.set_line_width(u * 1.0 + 2 * g); c.move_to(-u * .24, -u * 6.1); c.line_to(-u * .2, -u * 4.0); c.move_to(u * .24, -u * 6.1); c.line_to(u * .2, -u * 4.0); c.stroke()
        c.set_line_width(u * .44 + 2 * g); a = 1.25 - 2.45 * arms
        for sg in (-1, 1): c.move_to(sg * u * .72, -u * 6.2); c.line_to(sg * (u * .8 + u * 2.4 * math.cos(a) * .62), -u * 6.2 + u * 2.5 * math.sin(a)); c.stroke()
    body((0, 0, 0, .55), 5); body((*col, 1), 0)
    if snorkel > 0:
        c.set_line_width(u * .22); c.set_source_rgba(1, .45, .1, snorkel); c.move_to(u * .1, -h + u * .72); c.line_to(u * .85, -h + u * .72); c.line_to(u * .85, -h - u * .75); c.stroke()
    c.restore()


def gauge(c, t, dep_ft, a, label, sub=None, z=1.0, arms=0.0, hop=0.0, snork=0.0, solo=False, water=True):
    s, y0 = 60 * z, 1430; top = y0 - 7.0 * s
    c.push_group(); g = cairo.LinearGradient(0, top - 60, 0, y0 + 40); g.add_color_stop_rgba(0, .02, .05, .1, 0); g.add_color_stop_rgba(.25, .02, .05, .1, .62); g.add_color_stop_rgba(1, .02, .05, .1, .78)
    c.set_source(g); c.rectangle(0, top - 60, W, y0 + 40 - top + 60); c.fill(); g = cairo.LinearGradient(0, y0 + 40, 0, y0 + 180); g.add_color_stop_rgba(0, .02, .05, .1, .78); g.add_color_stop_rgba(1, .02, .05, .1, 0); c.set_source(g); c.rectangle(0, y0 + 40, W, 140); c.fill()
    xt, xs = (430, 720) if not solo else (-500, 540)
    if not solo: person(c, xt, y0, 6.0, s, (1, 1, 1))
    person(c, xs, y0 - hop, 5.167, s, PINK, arms, snork)
    if water:
        bob = lambda x: y0 - dep_ft * s + 4 * math.sin(x / 55 + t * 3.2) + 3 * math.sin(x / 21 - t * 4.1)
        c.move_to(0, y0 + 40); [c.line_to(x, bob(x)) for x in range(0, W + 1, 12)]; c.line_to(W, y0 + 40); c.close_path(); c.set_source_rgba(.08, .48, .86, .50); c.fill()
        c.move_to(0, bob(0)); [c.line_to(x, bob(x)) for x in range(0, W + 1, 12)]; c.set_source_rgba(.85, .97, 1, .95); c.set_line_width(5); c.stroke()
    c.set_source_rgba(1, 1, 1, .8); c.set_line_width(4); c.move_to(0, y0 + 3); c.line_to(W, y0 + 3); c.stroke()
    if not solo: text(c, "6'0\"", xt, y0 - 6 * s - 22, 38, col=(1, 1, 1), stroke=6)
    text(c, "5'2\"", xs + (0 if not snork else 78 + 20 * z), y0 - 5.167 * s - hop - (22 + 52 * arms if not snork else 2), 44 if solo else 38, col=PINK, stroke=6)
    if label: text(c, label, 60, max(top + 30, y0 - max(dep_ft, 1.4) * s - 40), 74, col=GOLD, stroke=9, align="left")
    if sub: text(c, sub, W - 50, y0 + 34, 24, col=(1, 1, 1), stroke=4, align="right", alpha=.85)
    c.pop_group_to_source(); c.paint_with_alpha(a)


def ftin(v): i = round(v * 12); return f"{i // 12} FT {i % 12} IN" if i >= 12 else f"{i} IN"


def graphics(c, t):
    if T_USA + .15 < t < T_GAL + .15:
        d = 5.17 * E(t, T_USA + .25, at(0, "five") + .25); s1 = ST[1]
        gauge(c, t, d, X(t, T_USA + .15, .25) * (1 - X(t, T_GAL - .05, .2)), ftin(d), "our math: 2,900 cubic miles ÷ the lower 48's land area", snork=X(t, s1 + .55, .15), hop=6 * abs(math.sin(t * 5)) * (t > s1))
    if T_NA + .5 < t < T_SA + .3:
        d = 5.17 - (5.17 - 1.61) * E(t, T_NA + .5, at(7, "still") + .1); z = 1 + .28 * E(t, T_KNEE, T_KNEE + .35)
        gauge(c, t, d, X(t, T_NA + .5, .25), ftin(d), "2,900 cubic miles ÷ North America's area", z=z, hop=0)
    if T_SA + .3 <= t < T_FILL + .15:
        d = 1.61 - (1.61 - .93) * E(t, T_SA + .8, at(9, "still") + .2); p = t - T_POOL; j = max(0, p - .25) if p > 0 else 0
        z = 1.28 - .28 * E(t, T_SA + .3, T_SA + .8) + .15 * E(t, T_POOL, T_POOL + .3)
        gauge(c, t, d, 1 - X(t, T_FILL - .05, .2), "~1 FOOT" if t > at(9, "foot") - .1 else ftin(d), "about a foot, both Americas (NPS)", z=z, arms=E(t, T_POOL + .05, T_POOL + .3), hop=46 * abs(math.sin(j * 4.5)) if j else 0)
    if T_FIVE - .05 < t < T_HOE + .15:
        gauge(c, t, 0, X(t, T_FIVE - .05, .25) * (1 - X(t, T_HOE, .15)), None, z=1.15, solo=True, water=False)


def counter(t):
    if t < T_USA: return None
    if T_GAL - .05 < t < T_ESB:
        v = 3e15 * (1 - E(t, T_GAL + .9, T_ESB + .1)); return f"{int(v):,}", GOLD, "GALLONS LEFT"
    if T_ESB <= t < T_RIFT: return "1,332 FT DEEP", GOLD, None
    if T_RIFT <= t < T_ICE: return "1.1 BILLION YEARS AGO", GOLD, None
    if T_FILL - .05 < t < T_HOE: return f"YEAR {int(2027 + 191 * E(t, T_FILL + .2, T_FIVE - .15))}", GOLD, None
    return None


def frame(c, t, surf):
    a = K.grade(K.edge_texture(picture(t), t), t); surf.flush(); b = np.ndarray((H, W, 4), np.uint8, surf.get_data()); b[:, :, :3] = a[:, :, ::-1].astype(np.uint8); surf.mark_dirty()
    graphics(c, t)
    c.save(); c.translate(212, 215); c.scale(0.68, 0.68); c.translate(-W / 2, -225); badge(c, t); c.restore()
    text(c, "WHAT IF  ·  #8", W - 70, 238, 30, col=(1, 1, 1), stroke=5, alpha=0.85, align="right")
    if t < T_GAL:      # the hook: readable on frame 1
        q = 1 - X(t, T_GAL - .15, .15); p = 1 + .05 * math.exp(-t * 6); text(c, "POUR OUT 1 LAKE,", W / 2, 405, 92 * p, col=(1, 1, 1), stroke=13, alpha=q); text(c, "FLOOD AMERICA?", W / 2, 505, 100 * p, col=GOLD, stroke=13, alpha=q)
    cn = counter(t)
    if cn:
        text(c, cn[0], 70, 330, 58, col=cn[1], stroke=8, align="left")
        if cn[2]: text(c, cn[2], 70, 378, 30, col=(1, 1, 1), stroke=5, align="left")
    if T_ESB + 1.7 < t < T_RIFT:   # two leader lines on the tower
        q = X(t, T_ESB + 1.7, .2); yr = YB + 6 - 1250 * FT
        c.set_source_rgba(1, 1, 1, q); c.set_line_width(4); c.move_to(W / 2 + 96, yr); c.line_to(W / 2 + 190, yr + 60); c.stroke(); text(c, "ROOF 1,250 FT", W / 2 + 200, yr + 74, 38, col=(1, 1, 1), stroke=6, alpha=q, align="left"); text(c, "under water", W / 2 + 200, yr + 114, 30, col=(1, 1, 1), stroke=5, alpha=q, align="left")
    lo = 380 if t < T_ESB and t > T_GAL else 330
    tag = ("3D illustration, to scale: 5 ft 2 in of water · sky: Poly Haven" if t < T_USA else "real lake floor (NOAA) · height exaggerated x48 · floor colour is ours" if T_MAP < t < T_ICE or T_FILL < t < T_HOE or T_GAL < t < T_ESB else "map of today: NASA Blue Marble" if T_RIFT <= t <= T_MAP else "map: NASA Blue Marble · flood is our simulation" if t < T_GAL or T_NA < t < T_FILL else
           "Javaistan, csbonawitz, BINGIL / Pixabay · to scale, at the deepest point" if t < T_RIFT else "a glacier today, Swiss Alps · xat-ch / Pixabay" if t < T_AWW else "Lake Superior · csbonawitz / Pixabay" if t < T_NA else
           "Split Rock, Lake Superior · chrisemerson721 / Pixabay" if t < T_NEXT else "Chicago River · Michelle-Maria / Pixabay")
    text(c, tag, 70, lo + (45 if cn else 0) if t >= T_GAL else 290, 25, col=(1, 1, 1), stroke=4, alpha=0.8, align="left")
    if T_RIP + .5 < t < at(5, "stopped"): text(c, "the rift (simplified line)", 70, 1330, 30, col=(1, 1, 1), stroke=5, align="left", alpha=X(t, T_RIP + .5, .3))
    if t > T_NEXT + .15:
        q = min(1, (t - T_NEXT - .15) / 0.35); text(c, "NEXT: THE RIVER THAT RUNS BACKWARDS", W / 2, 1405 if t < ST[-1] else 1625, 44, col=GOLD, stroke=7, alpha=q)
    if t > ST[-1] - 0.05:
        q = min(1, (t - ST[-1] + 0.05) / 0.4); text(c, "FOLLOW HOW ON EARTH", W / 2, 1540, 70, col=(1, 1, 1), stroke=9, alpha=q); return
    i = max((j for j in range(len(meta)) if ST[j] <= t + 1e-6), default=None)
    if i is not None: K.words(c, meta[i]["words"], t - ST[i], y=1575, size=66, col=(1, 1, 1) if meta[i]["speaker"] == "M" else PINK)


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

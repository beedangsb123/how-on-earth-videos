"""Video 041 — the Diomede Islands, "two islands so close you can see tomorrow". The TWO-VOICE one-minute video of the week (Bidhan
2026-12-27: same length and look as solo 040, so the test is fair): second person, narrator CHARLIE + reactor LAURA, cine.py look.
REAL imagery only (AI shots skipped: ElevenLabs balance below the 900 x days-to-reset voice reserve): Little Diomede drone photo
(Walter Holt Rose, CC BY-SA 4.0), Ansgar Walk's 2014 photos (CC BY-SA 3.0), NASA ASTER PIA10631, NASA MODIS "Ice and Clouds in the
Bering Strait", LoC 1867 "North Western America showing the territory ceded by Russia", Pixabay clips (sea ice by Makri27, fireworks, Sydney).
One small live counter = the two clocks (HERE / THERE, 21 hours apart). Speaker colour: Charlie white, Laura pink.
usage (work dir: l*.wav, meta.json, img/):  python render_041.py pad | mix | beats | stills <prefix> t... | full a b out"""
import cairo, json, math, os, subprocess, sys
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *
import cine as K

PRE, END = 0.4, 3.2
GAPS = [0.3, 0.6, 0.4, 0.3, 0.5, 0.4, 1.0, 0.8, 0.3, 0.5, 0.4, 0.6, 0.5, 0.2, 0.0]
if sys.argv[1] == "pad": K.pad_lines(GAPS, PRE); sys.exit()
meta = json.load(open("meta.json")); ST = [PRE]
for m in meta: ST.append(ST[-1] + m["dur"])
TOTAL = ST[-1] + END


def at(i, key, nth=0):
    k = [w for w in meta[i]["words"] if w[0].lower().strip('.,!?"').startswith(key)]; return ST[i] + k[nth][1]


T_SAT = ST[1] - 0.1; T_TUE = at(1, "tues"); T_LINE = ST[3] - 0.1; T_CLOUD = ST[4] - 0.2; T_MAP = ST[5] - 0.15; T_DL = ST[6] - 0.2
T_WIN = ST[7] - 0.25; T_FREEZE = at(7, "freeze"); T_ICE = ST[8] - 0.2; T_FORB = at(8, "forbid"); T_NYE = ST[10] - 0.2; T_MID = at(10, "midnight")
T_HOE = ST[12] - 0.35; T_NEXT = at(14, "next") - 0.25
if sys.argv[1] == "mix":
    K.mix(TOTAL, PRE,
          beds=[["sea", 0, T_SAT + 0.6, 0.30, 2500], ["wind", T_SAT, T_CLOUD + .4, 0.12, 900], ["sea", T_CLOUD - .2, T_MAP + .4, 0.22, 1800], ["wind", T_MAP, T_WIN + .3, 0.06, 600],
                ["wind", T_WIN, T_NYE + .3, 0.20, 1200], ["icecreak", T_FREEZE - .3, T_NYE, 0.30, 3000], ["fireworks", T_NYE - .1, T_HOE + .3, 0.34, 5000],
                ["sea", T_HOE - .2, T_NEXT + .3, 0.26, 2200], ["sea", T_NEXT, TOTAL, 0.18, 2500]],
          hits=[["tick", 0.15, 0.10, 1.0], ["tick", 1.15, 0.08, 1.0], ["boom", T_TUE - 0.05, 0.55, 0.8], ["whoosh", T_MAP - .1, 0.10, 0.8], ["tick", T_DL + 1.0, 0.10, 1.0],
                ["crack", T_FREEZE + .1, 0.30, 0.7], ["boom", T_FORB, 0.45, 0.7], ["boom", T_MID, 0.5, 0.9], ["ding", ST[12] + .05, 0.07, 0.7], ["boom", T_NEXT + .2, 0.4, 0.9]],
          drone=[[0, [45, 52, 57], 1.0], [T_TUE, [45, 52, 57, 64], 1.6], [T_LINE, [43, 50, 55, 59], 1.2], [T_MAP, [41, 48, 53, 57], 1.1], [T_DL, [45, 52, 57, 61, 64], 1.5],
                 [T_WIN, [40, 47, 52], 1.0], [T_FORB, [38, 45, 50], 1.2], [T_NYE, [45, 52, 57, 61, 64], 1.6], [T_HOE, [43, 50, 55, 59], 1.0], [T_NEXT, [45, 52, 57, 64], 1.5]])
    sys.exit()

I = {n: K.still(f"img/{n}.jpg") for n in ("drone", "village", "cloudisle", "winter", "map")}
CL = {"ice": K.clip("img/px147533.mp4", fps=30), "fw": K.clip("img/px134017.mp4", fps=60), "syd": K.clip("img/px46435.mp4", fps=30)}
D_DRONE = K.depth([(0.5, 0.86, 0.6, 0.12, 0.9)], floor=(0.6, 1.0)); D_VIL = K.depth([(0.5, 0.62, 0.55, 0.1, 0.8)], floor=(0.62, 1.0)); D_CLOUD = K.depth([(0.5, 0.58, 0.5, 0.08, 0.6)], floor=(0.64, 1.0))
# the real ASTER picture (both islands whole) on its own blurred dark sea, as in 040's last shot: the same picture links the two videos
_d = cv2.imread("img/dio_orig.jpg")[:, :, ::-1].astype(np.float32)
_s = 1.05; _d2 = cv2.resize(_d, None, fx=_s, fy=_s, interpolation=cv2.INTER_LANCZOS4); _h, _w = _d2.shape[:2]
_X0, _Y0 = (W - _w) // 2, 520       # both islands whole, inside the safe frame (040 cropped the small one at the edge)
DIO = cv2.GaussianBlur(cv2.resize(_d[:, 400:560], (W, H)), (0, 0), 30)
_m = (np.clip(np.minimum.outer(np.minimum(np.arange(_h), np.arange(_h)[::-1]), np.minimum(np.arange(_w), np.arange(_w)[::-1])) / 70, 0, 1) ** 1.5)[..., None]
DIO[_Y0:_Y0 + _h, _X0:_X0 + _w] = DIO[_Y0:_Y0 + _h, _X0:_X0 + _w] * (1 - _m) + _d2 * _m
DIO = np.clip(DIO * 1.1 + 6 + ((K._HZ[::2, ::2] - 0.35) * 125 * (1 - np.clip(1 - np.abs(K._yy - 900) / 560, 0, 1)))[..., None] * np.float32((0.75, 0.95, 1.25)), 0, 255)
P = lambda x, y: (_X0 + x * _s, _Y0 + y * _s)      # ASTER pixel -> frame px
LX = P(513, 0)[0]; BIG = P(245, 640); LIT = P(735, 570); LY0, LY1 = P(0, 20)[1], P(0, 700)[1]


def E(t, a, b): return ease(min(1, max(0, (t - a) / (b - a))))


def X(t, a, d): return min(1, max(0, (t - a) / d))


def sat(t, t0):
    z = 1.0 + 0.012 * (t - t0); return K.zoomed(DIO, z, (0.52, 0.47)), z


def picture(t):
    cold = (210, 225, 245)
    if t < T_SAT:   # you are here: Little Diomede, snow, the village at the bottom
        a = K.dolly(I["drone"], D_DRONE, z=0.04 + 0.05 * t, dy=-6 * t, c=(0.5, 0.75)); return K.dust(a, t, cold, 0.5, wind=(18, 6))
    if t < T_CLOUD:
        a, _ = sat(t, T_SAT); u = X(t, T_SAT, 0.45)
        if u < 1: a = a * u + K.dolly(I["drone"], D_DRONE, z=0.04 + 0.05 * t, dy=-6 * t, c=(0.5, 0.75)) * (1 - u)
        if t > T_CLOUD - 0.45: v = X(t, T_CLOUD - 0.45, 0.45); a = a * (1 - v) + cloud(t) * v
        return a
    if t < T_MAP:
        a = cloud(t)
        if t > T_MAP - 0.4: v = X(t, T_MAP - 0.4, 0.4); a = a * (1 - v) + mapv(t) * v
        return K.dust(a, t, cold, 0.4)
    if t < T_DL:
        a = mapv(t)
        if t > T_DL - 0.4: v = X(t, T_DL - 0.4, 0.4); a = a * (1 - v) + sat(t, T_DL - 2)[0] * v
        return a
    if t < T_WIN:
        a = sat(t, T_DL - 2)[0]
        if t > T_WIN - 0.45: v = X(t, T_WIN - 0.45, 0.45); a = a * (1 - v) + winter(t) * v
        return a
    if t < T_ICE:
        a = winter(t)
        if t > T_ICE - 0.4: v = X(t, T_ICE - 0.4, 0.4); a = a * (1 - v) + ice(t) * v
        return K.dust(a, t, (235, 240, 255), 0.8, wind=(40, 10))
    if t < T_NYE:
        a = ice(t)
        if t > T_NYE - 0.35: v = X(t, T_NYE - 0.35, 0.35); a = a * (1 - v) + fw(t) * v
        return K.dust(a, t, (240, 245, 255), 1.0, wind=(50, 14))
    if t < T_HOE:
        a = fw(t)
        if t > T_HOE - 0.5: v = X(t, T_HOE - 0.5, 0.5); a = a * (1 - v) + vil(t) * v
        return a
    if t < T_NEXT:
        a = vil(t)
        if t > T_NEXT - 0.35: v = X(t, T_NEXT - 0.35, 0.35); a = a * (1 - v) + syd(t) * v
        return K.dust(a, t, cold, 0.4)
    return syd(t)


def cloud(t): s = t - T_CLOUD; return K.dolly(I["cloudisle"], D_CLOUD, z=0.03 + 0.03 * s, dx=-5 * s, c=(0.5, 0.6)) * 0.96


def mapv(t):   # the 1867 map: drift from Alaska's pink to the strait
    s = t - T_MAP; k = E(t, T_MAP + 0.3, T_DL - 0.1); return K.zoomed(I["map"], 1.02 + 0.9 * k, (0.39, 0.44))


def winter(t): s = t - T_WIN; return K.zoomed(I["winter"], 1.05 + 0.025 * s, (0.5, 0.45))


def ice(t): s = t - T_ICE; return K.zoomed(CL["ice"].at(0.4 + s * 0.55), 1.03 + 0.01 * s, (0.5, 0.6))


def fw(t): s = t - T_NYE; return K.zoomed(CL["fw"].at(0.1 + s * 0.95), 1.02, (0.5, 0.5)) * 1.08


def vil(t): s = t - T_HOE; return K.dolly(I["village"], D_VIL, z=0.02 + 0.03 * s, dx=6 * s, c=(0.5, 0.65))


def syd(t): s = t - T_NEXT; return K.zoomed(CL["syd"].at(s * 0.8), 1.02 + 0.01 * s, (0.5, 0.5))


def hm(base_min):   # 12-hour clock text from minutes after midnight
    h, m = divmod(int(base_min) % 1440, 60); return f"{(h % 12) or 12}:{m:02d} {'AM' if h < 12 else 'PM'}"


def clocks(t):
    """the one small live counter: HERE (Little Diomede, Alaska Time) / THERE (Big Diomede, Kamchatka Time, +21 h)"""
    if T_MAP - 0.2 < t < T_DL: return [("1867", (1, 1, 1))]
    if t >= T_HOE - 0.3: return []
    if t >= T_NYE:
        return [("THERE  JAN 1  " + hm(0 + (t - T_MID) * 2 if t > T_MID else 23 * 60 + 59), hexc("FFC94A")), ("HERE  DEC 31  " + hm(3 * 60 + (t - T_MID) * 2 if t > T_MID else 2 * 60 + 59), (1, 1, 1))]
    m = 14 * 60 + 14 + t * 1.0      # Monday 2:14 pm, one clock minute per second
    out = [("HERE  MON " + hm(m), (1, 1, 1))]
    if t > T_TUE - 0.1: out.append(("THERE  TUE " + hm(m + 21 * 60 - 1440), hexc("FFC94A")))
    return out


def frame(c, t, surf):
    a = K.grade(K.edge_texture(picture(t), t), t); surf.flush(); b = np.ndarray((H, W, 4), np.uint8, surf.get_data()); b[:, :, :3] = a[:, :, ::-1].astype(np.uint8); surf.mark_dirty()
    c.save(); c.translate(212, 215); c.scale(0.68, 0.68); c.translate(-W / 2, -225); badge(c, t); c.restore()
    for k, (s, col) in enumerate(clocks(t)): text(c, s, 70, 318 + 52 * k, 40, col=col, stroke=6, align="left")
    # labels on the real satellite picture (the only graphic besides captions + badge)
    if T_SAT + 0.3 < t < T_CLOUD or T_DL < t < T_WIN:
        t0 = T_SAT if t < T_CLOUD else T_DL - 2; z = 1.0 + 0.012 * (t - t0); fx = lambda x: 0.52 * W + (x - 0.52 * W) * z; fy = lambda y: 0.47 * H + (y - 0.47 * H) * z
        q = min(1, (t - (T_SAT + 0.3)) / 0.4) if t < T_CLOUD else min(1, (t - T_DL) / 0.4)
        names = ("TOMORROW", "YESTERDAY") if t > at(3, "yester") - 0.1 else ("TUESDAY", "MONDAY")
        if t > T_TUE - 0.15 or t > T_CLOUD: text(c, names[0], fx(BIG[0]), fy(BIG[1]), 46, col=hexc("FFC94A"), stroke=6, alpha=q)
        text(c, names[1], fx(LIT[0]), fy(LIT[1]), 46, col=(1, 1, 1), stroke=6, alpha=q)
        if t > T_LINE:
            p = min(1, (t - T_LINE) / 1.0) if t < T_CLOUD else 1
            c.set_source_rgba(1, 1, 1, 0.85); c.set_line_width(4); c.set_dash([16, 14]); c.move_to(fx(LX), fy(LY0)); c.line_to(fx(LX), fy(LY0 + (LY1 - LY0) * p)); c.stroke(); c.set_dash([])
        if t > T_DL + 0.8: text(c, "21 HOURS · 3.8 KM", W / 2, fy(1420), 50, col=(1, 1, 1), stroke=7, alpha=min(1, (t - T_DL - 0.8) / 0.4))
    tag = ("Little Diomede · Walter Holt Rose / CC BY-SA 4.0" if t < T_SAT else "Real NASA satellite image · Diomede Islands" if t < T_CLOUD else
           "Bering Strait · Ansgar Walk / CC BY-SA 3.0" if t < T_MAP else "1867 map · Library of Congress" if t < T_DL else "Real NASA satellite image · Diomede Islands" if t < T_WIN else
           "NASA · Bering Strait in winter" if t < T_ICE else "Sea ice · Makri27 / Pixabay" if t < T_NYE else "Fireworks · Pixabay" if t < T_HOE else "Little Diomede · Ansgar Walk / CC BY-SA 3.0" if t < T_NEXT else "Sydney · Pixabay")
    n = len(clocks(t)); text(c, tag, 70, 330 + 52 * n, 25, col=(1, 1, 1), stroke=4, alpha=0.8, align="left")   # source tag sits under the clocks
    if t > ST[-1] - 0.05:
        q = min(1, (t - ST[-1] + 0.05) / 0.4); text(c, "FOLLOW HOW ON EARTH", W / 2, 1450, 66, col=(1, 1, 1), stroke=8, alpha=q)
        text(c, "NEXT: THE BRIDGE THAT GROWS IN THE HEAT", W / 2, 1525, 40, col=hexc("FFC94A"), stroke=6, alpha=q)
        return
    i = max((j for j in range(len(meta)) if ST[j] <= t + 1e-6), default=None)
    if i is not None: K.words(c, meta[i]["words"], t - ST[i], y=1535, col=(1, 1, 1) if meta[i]["speaker"] == "M" else (1.0, 0.72, 0.82))


if __name__ == "__main__":
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    if sys.argv[1] == "beats":
        for i, m in enumerate(meta): print(i, round(ST[i], 2), m["cap"])
        print("TOTAL", round(TOTAL, 2))
    elif sys.argv[1] == "stills":
        for x in sys.argv[3:]: frame(c, float(x), surf); surf.write_to_png(f"{sys.argv[2]}_{x}.png")
    else:
        a, b, out = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for f in range(a, b): frame(c, f / 30, surf); p.stdin.write(surf.get_data())
        p.stdin.close(); p.wait(); print("frames", a, b)

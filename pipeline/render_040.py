"""Video 040 — ANCIENT 7 #6/7, the Statue of Zeus at Olympia. FIRST SOLO "YOU ARE THE ..." film (Bidhan 2026-12-27): you are Pheidias's
cup. One narrator (CALLUM), one world, the cup in the same place while everything around it changes. AI stills/clips (label ON) made with
ElevenLabs (GPT Image 2.5 + LTX 2 Fast), saved in pipeline/ai_shots/040-*; last picture = real NASA Terra image (Diomede Islands).
usage (work dir: raw or padded l*.wav, meta.json, img/):  python render_040.py pad | mix | beats | stills <prefix> t... | full a b out"""
import cairo, json, math, os, subprocess, sys
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *
import cine as K

PRE, END = 0.4, 2.4
GAPS = [0.5, 0.5, 2.2, 0.5, 0.6, 0.7, 1.3, 1.2, 0.2, 0.3, 0.5, 0.6, 0.4, 0.0]
if sys.argv[1] == "pad": K.pad_lines(GAPS, PRE); sys.exit()
meta = json.load(open("meta.json")); ST = [PRE]
for m in meta: ST.append(ST[-1] + m["dur"])
TOTAL = ST[-1] + END


def at(i, key, nth=0):
    k = [w for w in meta[i]["words"] if w[0].lower().strip('.,!?"').startswith(key)]; return ST[i] + k[nth][1]


T_WINE = ST[2] - 0.15; T_BUILD = ST[3] - 0.2; T_APART = at(3, "take") - 0.1; T_TEMPLE = at(3, "inside") - 0.35
T_CRACK = at(4, "cracks") - 0.1; T_POOL = at(4, "so") - 0.1; T_GONE = at(5, "gone") - 0.25; T_QUAKE = ST[6] - 0.25; T_DARK = ST[7] - 0.35
T_BRUSH = ST[8] - 0.15; T_BASE = at(8, "reads") - 0.15; T_REAL = ST[10] - 0.1; T_MUS = ST[11] - 0.25; T_NEXT = at(13, "next") - 0.3
if sys.argv[1] == "mix":
    K.mix(TOTAL, PRE,
          beds=[["wind", 0, T_WINE + 0.5, 0.10, 900], ["chisel", 0.2, T_WINE + 0.3, 0.16, 3500], ["chisel", T_BUILD, T_TEMPLE, 0.22, 4000], ["wind", T_TEMPLE - .3, T_GONE, 0.07, 500],
                ["wind", T_GONE - .4, T_QUAKE + 1.2, 0.34, None], ["wind", T_DARK + 1.2, T_BRUSH + .3, 0.05, 250], ["brush", T_BRUSH + .1, T_BASE + 1.0, 0.42, 6000], ["wind", T_BASE, T_MUS + 1, 0.06, 700], ["wind", T_NEXT, TOTAL, 0.16, 900]],
          hits=[["boom", at(1, "zeus") - 0.05, 0.75, 0.8], ["gurgle", T_WINE + 0.3, 0.30, 1.0], ["gurgle", T_WINE + 2.1, 0.24, 1.12], ["thunk", T_APART + .15, 0.35, 0.6], ["crack", T_CRACK + .1, 0.38, 1.2], ["crack", T_CRACK + .45, 0.22, 1.6],
                ["thunder", T_QUAKE + .1, 0.7, 0.8], ["crack", at(6, "roof"), 0.6, 0.7], ["blast", at(6, "roof") + .2, 0.65, 0.8], ["roar", at(6, "mud") - .3, 0.55, 0.8], ["soilfall", T_DARK - 1.0, 0.8, 1.0], ["boom", T_DARK, 0.9, 0.6],
                ["boom", at(9, "phei") - .1, 0.4, 0.9], ["ding", at(11, "cup") - .05, 0.10, 0.7], ["boom", T_NEXT + .2, 0.45, 0.9]],
          drone=[[0, [38, 45, 50], 1.0], [at(1, "zeus"), [38, 45, 50, 57, 62], 1.7], [T_WINE, [36, 43, 51, 55], 1.0], [T_TEMPLE, [38, 45, 50, 57, 66], 1.6], [T_CRACK, [37, 44, 50, 56], 1.2], [T_POOL, [38, 45, 54, 57], 1.3], [T_GONE, [34, 41, 50, 53], 1.3],
                 [T_QUAKE + .2, [26, 33, 38], 2.4], [T_DARK, [26, 38], 0.9], [T_BRUSH, [38, 45, 54, 57, 62], 1.6], [at(9, "phei"), [43, 50, 55, 59, 62], 1.7], [T_REAL, [40, 47, 55, 59], 1.0], [T_MUS, [38, 45, 50, 54, 57], 1.4], [T_NEXT, [36, 43, 50, 55, 62], 1.6]])
    sys.exit()

I = {n: K.still(f"img/{n}.png") for n in ("still2", "apart", "oil", "empty", "base2", "museum")}
TALL = K.still("img/tall2.png"); SOIL = K.still("img/soil2.png")
CL = {n: K.clip(f"img/{n}.mp4") for n in ("wine", "quake", "brush")}
D_CUP = K.depth([(0.31, 0.71, 0.25, 0.12, 0.8)], floor=(0.74, 0.95)); D_OIL = K.depth([], floor=(0.55, 1.0)); D_BASE = K.depth([(0.47, 0.47, 0.42, 0.2, 1.0)], blur=60); D_MUS = K.depth([(0.24, 0.74, 0.14, 0.06, 1), (0.22, 0.92, 0.3, 0.15, 1)], blur=40)
_d = cv2.imread("img/dio_orig.jpg")[:, :, ::-1].astype(np.float32)
_s = 1.21; _d2 = cv2.resize(_d, None, fx=_s, fy=_s, interpolation=cv2.INTER_LANCZOS4)      # both islands whole, on their own real dark sea
DIO = cv2.GaussianBlur(cv2.resize(_d[:, 400:560], (W, H)), (0, 0), 30); _h, _w = _d2.shape[:2]; _x0 = (_w - W) // 2; _y = 470
_m = (np.clip(np.minimum(np.arange(_h), np.arange(_h)[::-1]) / 90, 0, 1) ** 1.5)[:, None, None]
DIO[_y:_y + _h] = DIO[_y:_y + _h] * (1 - _m) + _d2[:, _x0:_x0 + W] * _m; DIO = np.clip(DIO * 1.1 + 6 + ((K._HZ[::2, ::2] - 0.35) * 125 * (1 - np.clip(1 - np.abs(K._yy - 910) / 640, 0, 1)) ** 1.0)[..., None] * np.float32((0.75, 0.95, 1.25)), 0, 255)   # drifting sea haze: no flat band at the edges
_r = np.random.default_rng(12); CR = []
for sx, sy, ang, n in ((0.462, 0.128, 1.35, 15), (0.482, 0.160, 0.5, 8), (0.535, 0.140, 1.75, 13), (0.522, 0.172, 2.5, 7), (0.445, 0.175, 1.6, 9)):   # hairlines in the ivory chest
    p = [(sx * W, sy * H)]
    for k in range(n): a2 = ang + (0.55 if k % 2 else -0.55) * (0.5 + _r.random()); q = 5 + 5 * _r.random(); p.append((p[-1][0] + q * math.cos(a2), p[-1][1] + q * math.sin(a2)))
    CR.append(p)


def E(t, a, b): return ease(min(1, max(0, (t - a) / (b - a))))


def X(t, a, d): return min(1, max(0, (t - a) / d))


def oil(t):
    k = E(t, T_TEMPLE, T_CRACK + 0.3) - E(t, T_POOL, T_POOL + 2.6)            # push to the ivory chest, then fall back and down to the pool
    a = I["oil"]
    if t > T_CRACK:
        a = a.copy(); q = X(t, T_CRACK, 0.8); al = 1 - X(t, T_POOL + 1.2, 1.0); lay = a.copy()
        for p in CR: cv2.polylines(lay, [np.int32(np.array(p[:max(2, int(q * len(p)))]) * 16)], False, (70, 46, 28), 1, cv2.LINE_AA, 4)
        a = a * (1 - 0.8 * al) + lay * 0.8 * al
    b = K.zoomed(a, 1 + 1.35 * k, (0.49, 0.175)); y0 = (0.565 * H - 0.175 * H) * (1 + 1.35 * k) + 0.175 * H
    if y0 < H:                                                                  # the oil surface breathes
        w = np.clip((K._yy - y0) / 200, 0, 1); amp = 5 + 9 * w
        b = cv2.remap(b.astype(np.float32), (K._xx + w * amp * np.sin(K._yy / 17 + t * 2.4) * 0.8).astype(np.float32), np.clip(K._yy + w * amp * 0.6 * np.sin(K._yy / 23 + K._xx / 160 - t * 2.0), 0, H - 1).astype(np.float32), cv2.INTER_LINEAR)
    z = X(t, T_POOL, 7.0) * 0.10
    return K.zoomed(b, 1.02 + z, (0.5, 0.75))


def picture(t):
    warm = (255, 215, 150); cold = (190, 205, 225)
    if t < T_WINE + 0.35:
        a = K.tilt(TALL, 1 - E(t, 1.05, 4.6)); a = K.zoomed(a, 1.0 + 0.10 * X(t, 4.4, T_WINE - 4.4), (0.5, 0.0) if t > 2.5 else (0.5, 0.8)); a = K.dust(a, t, warm)
        if t > T_WINE: u = X(t, T_WINE, 0.35); a = a * (1 - u) + K.zoomed(CL["wine"].at(0.05), 1.5 - 0.1 * u, (0.3, 0.72)) * u
        return a
    if t < T_BUILD + 0.5:
        s = t - T_WINE; a = K.zoomed(CL["wine"].at(0.05 + max(0, s - 0.35) * 1.15), 1.4 - 0.36 * E(s, 0.8, 4.4), (0.3, 0.72))
        if t > T_BUILD: u = X(t, T_BUILD, 0.5); a = a * (1 - u) + cup(t) * u
        return K.dust(a, t, (255, 180, 100), 0.7)
    if t < T_TEMPLE + 0.5:
        a = cup(t)
        if t > T_TEMPLE: u = X(t, T_TEMPLE, 0.5); a = a * (1 - u) + oil(t) * u
        return K.dust(a, t, warm)
    if t < T_GONE + 1.1:
        a = oil(t)
        if t > T_GONE: u = ease(X(t, T_GONE, 1.1)); g = a.mean(2, keepdims=True); a = (a * (1 - u) + g * 0.5 * u) * (1 - u) + empty(t) * u
        return K.dust(a, t, warm if t < T_GONE else cold)
    if t < T_QUAKE + 0.3:
        a = empty(t)
        if t > T_QUAKE: u = X(t, T_QUAKE, 0.3); a = a * (1 - u) + CL["quake"].at(0) * u
        return K.dust(a, t, cold, 1.0, wind=(26, 8))
    if t < T_DARK:
        s = t - T_QUAKE - 0.3; L = T_DARK - T_QUAKE - 0.3; a = CL["quake"].at(5.25 * s / L); j = 7 * math.exp(-0.25 * s)
        return cv2.warpAffine(a, np.float32([[1.03, 0, -16 + j * math.sin(t * 47)], [0, 1.03, -28 + j * math.sin(t * 61 + 1)]]), (W, H))
    if t < T_BRUSH:
        s = t - T_DARK; L = T_BRUSH - T_DARK; a = K.tilt(SOIL, 1 - E(s, 1.0, L - 0.1)); g = 0.42 + 0.58 * E(s, 1.2, L)
        r = np.exp(-(((K._xx / W - 0.45) / 0.45) ** 2 + ((K._yy / H - (0.62 if s < 1 else 0.55)) / 0.3) ** 2))[..., None]
        return K.dust(a * (g * 0.75 + 0.55 * r * g + 0.1), t, cold, 0.35)
    if t < T_BASE:
        s = t - T_BRUSH; a = K.zoomed(CL["brush"].at(s * 3.6 / (T_BASE - T_BRUSH)), 1.03 + 0.03 * s, (0.3, 0.75)); f = max(0, 1 - s / 0.6)
        return K.dust(a, t, warm) * (1 - f) + 250 * f
    if t < T_MUS + 0.6:
        s = t - T_BASE; k = E(t, T_BASE + 0.2, at(9, "phei") + 0.8); q = X(t, T_REAL, T_MUS - T_REAL)
        a = K.dolly(I["base2"], D_BASE, z=0.42 * k - 0.16 * ease(q), c=(0.44, 0.475), rot=0.035 * math.sin(s * 0.55)); u = (s * 0.28) % 1.6 - 0.3     # a glint travels across the scratched letters
        a = a * (1 + 0.32 * np.exp(-(((K._xx + 0.5 * K._yy) / W - 0.6 - u) / 0.12) ** 2)[..., None]); a = K.dust(a, t, warm)
        if t > T_MUS: v = ease(X(t, T_MUS, 0.6)); a = a * (1 - v) + museum(t) * v
        return a
    if t < T_NEXT + 0.35:
        a = museum(t)
        if t > T_NEXT: u = X(t, T_NEXT, 0.35); a = a * (1 - u) + dio(t) * u
        return a
    return dio(t)


def cup(t):
    s = t - T_BUILD; u = ease(X(t, T_APART, 0.7)); f = lambda n: K.dolly(I[n], D_CUP, z=0.05 + 0.035 * s, dx=-10 + 5 * s, c=(0.45, 0.6))
    return f("still2") if u <= 0 else f("apart") if u >= 1 else f("still2") * (1 - u) + f("apart") * u


def empty(t): s = t - T_GONE; return K.dolly(I["empty"], D_CUP, z=0.20 - 0.028 * s, dx=6 - 4 * s, c=(0.45, 0.6)) * 1.12


def museum(t):
    s = t - T_MUS; a = K.dolly(I["museum"], D_MUS, z=0.02 + 0.03 * s, dx=-8 + 3 * s, c=(0.3, 0.72), base=1.04) * (1.18 + 0.05 * math.sin(t * 1.3)); return K.dust(a, t, (255, 205, 140), 1.1)


def dio(t): s = t - T_NEXT; return K.zoomed(DIO, 1.0 + 0.018 * s, (0.52, 0.42))


def year(t):
    if t < T_TEMPLE: return "435 BC"
    if t < T_GONE: return "430 BC"
    if t < T_QUAKE: v = lerp(-430, 500, E(t, T_GONE, T_GONE + 1.5)); return f"{int(-v)} BC" if v < 0 else f"AD {int(v)}"
    if t < T_DARK + 0.7: return "AD 551"
    if t < T_BRUSH: return f"AD {int(lerp(551, 1958, E(t, T_DARK + 0.7, T_BRUSH - 0.15)))}"
    if t < T_MUS: return "1958"
    return "TODAY" if t < T_NEXT else None


def frame(c, t, surf):
    a = K.grade(picture(t), t); surf.flush(); b = np.ndarray((H, W, 4), np.uint8, surf.get_data()); b[:, :, :3] = a[:, :, ::-1].astype(np.uint8); surf.mark_dirty()
    c.save(); c.translate(212, 215); c.scale(0.68, 0.68); c.translate(-W / 2, -225); badge(c, t); c.restore()
    y = year(t)
    if y: text(c, y, 212, 318, 52, col=(1, 1, 1), stroke=6)
    if t > T_NEXT + 0.6 and t < ST[-1] + 0.1:
        q = min(1, (t - T_NEXT - 0.6) / 0.5); k = 1.0 + 0.018 * (t - T_NEXT); fx = lambda x: 0.52 * W + (x - 0.52 * W) * k
        c.set_source_rgba(1, 1, 1, 0.85 * q); c.set_line_width(4); c.set_dash([16, 14]); lx = fx(((508 * _s) - _x0)); c.move_to(lx, 470); c.line_to(lx, 470 + 870 * q); c.stroke(); c.set_dash([])
        text(c, "TOMORROW", fx(245 * _s - _x0), 490, 46, col=(1, 1, 1), stroke=6, alpha=q); text(c, "TODAY", fx(735 * _s - _x0), 690, 46, col=(1, 1, 1), stroke=6, alpha=q)
    tag = "Real NASA satellite image · Diomede Islands" if t > T_NEXT + 0.2 else "AI reconstruction"
    text(c, tag, 70, 366 if t < T_NEXT + 0.2 else 300, 25, col=(1, 1, 1), stroke=4, alpha=0.85, align="left")
    if t > ST[-1] - 0.05:
        q = min(1, (t - ST[-1] + 0.05) / 0.4); text(c, "FOLLOW HOW ON EARTH", W / 2, 1450, 66, col=(1, 1, 1), stroke=8, alpha=q); text(c, "NEXT: THE ISLAND WHERE IT'S TOMORROW", W / 2, 1525, 40, col=hexc("FFC94A"), stroke=6, alpha=q)
        return
    i = max((j for j in range(len(meta)) if ST[j] <= t + 1e-6), default=None)
    if i is not None: K.words(c, meta[i]["words"], t - ST[i], y=1535)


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

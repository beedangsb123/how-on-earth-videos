"""Video 042 — the Sydney Harbour Bridge, "the bridge that grows when it's hot" (teased in 041; New Year's Eve). Normal two-voice
video (45-60 s): narrator GEORGE (British) + reactor JESSICA (American), cine.py look (like 040/041), REAL imagery only:
Pixabay clips (artemistudio 46435 sunset, sangphotography 214087 night), Pixabay photos (dwickerham 5916865 arch, olkbp 791110
table, stux 1161035 denim, GoodGuyPaul 1676597 steel, Simon 3605033, pattyjansen 586225/586224 NYE fireworks, Alpcem 4675259 Bodrum),
1930 construction photos (Royal Australian Historical Society / Flickr Commons; Ted Hood, State Library of NSW; E. F. N. Cash,
Samuel Marsden Archives; all public domain / no known restrictions).
One small live counter (ARCH +0 -> +18 CM, then the year 1930, then DEC 31) + ONE drawn graphic (the rising top chord and the
hinge-pin marker on the real arch photo). Speaker colour: George white, Jessica pink.
NEW in 042: K.fit() = a landscape photo shown WHOLE on its own blurred, darkened copy (the arch keeps both ends in a 9:16 frame),
K.desat() = a colour -> grey ramp for a joke beat ("Fifty Shades of Grey").
usage (work dir: l*.wav, meta.json, img/):  python render_042.py pad | mix | beats | stills <prefix> t... | full a b out"""
import cairo, json, math, os, subprocess, sys
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *
import cine as K

PRE, END = 0.3, 3.0
GAPS = [0.05, 0.1, 0.05, 0.1, 0.0, 0.05, 0.15, 0.0, 0.1, 0.0, 0.15, 0.05, 0.0, 0.0]
if sys.argv[1] == "pad": K.pad_lines(GAPS, PRE); sys.exit()
meta = json.load(open("meta.json")); ST = [PRE]
for m in meta: ST.append(ST[-1] + m["dur"])
TOTAL = ST[-1] + END


def at(i, key, nth=0):
    k = [w for w in meta[i]["words"] if w[0].lower().strip('.,!?"').startswith(key)]; return ST[i] + k[nth][1]


T_EIGHT = at(0, "eight"); T_XMAS = ST[1] - 0.15; T_ARCH = ST[2] - 0.15; T_LIFT = at(2, "lift"); T_HINGE = at(2, "hinge"); T_JEANS = ST[3] - 0.1
T_HALVES = ST[4] - 0.15; T_CABLE = at(4, "cable"); T_TOUCH = ST[5] - 0.1; T_TOUCHED = at(5, "touched"); T_NORTH = ST[6] - 0.1; T_PAINT = ST[7] - 0.1
T_GREY = ST[8] - 0.1; T_NYE = ST[9] - 0.1; T_FW = at(9, "firework"); T_PARTY = ST[10] - 0.1; T_HOE = ST[11] - 0.2; T_NEXT = ST[13] - 0.2
if sys.argv[1] == "mix":
    K.mix(TOTAL, PRE,
          beds=[["sea", 0, T_XMAS + 0.4, 0.30, 2500], ["wind", T_ARCH, T_JEANS + .3, 0.12, 1200], ["sea", T_HALVES - .2, T_GREY + .4, 0.20, 1800],
                ["wind", T_NORTH, T_PAINT + .4, 0.10, 900], ["fireworks", T_NYE + 0.6, T_HOE + 0.6, 0.30, 5000], ["sea", T_HOE - .2, TOTAL, 0.22, 2200]],
          hits=[["tick", 0.12, 0.08, 1.0], ["boom", T_EIGHT + 0.1, 0.45, 0.8], ["pop", T_JEANS + 0.05, 0.20, 1.0], ["whoosh", T_HALVES - .1, 0.10, 0.8],
                ["clank", T_HALVES + 0.6, 0.18, 1.0], ["clank", T_CABLE, 0.16, 0.9], ["boom", T_TOUCHED, 0.55, 0.8], ["thunk", T_HINGE + 0.05, 0.25, 0.9],
                ["trombone", ST[9] - 0.55, 0.10, 1.0], ["boom", T_FW, 0.45, 0.9], ["ding", ST[11] + .05, 0.07, 0.7], ["boom", T_NEXT + .2, 0.4, 0.9]],
          drone=[[0, [43, 50, 55, 59], 1.0], [T_EIGHT, [43, 50, 55, 59, 62], 1.5], [T_ARCH, [41, 48, 53, 57], 1.1], [T_HALVES, [45, 52, 57, 61], 1.2],
                 [T_TOUCHED, [45, 52, 57, 61, 64], 1.6], [T_PAINT, [43, 50, 55], 1.0], [T_NYE, [45, 52, 57, 61, 64], 1.6], [T_HOE, [43, 50, 55, 59], 1.0], [T_NEXT, [41, 48, 53, 57], 1.3]])
    sys.exit()


def fit(path, y0=None, x0=0, w=W, blur=34, dark=0.62):
    """2026-12-29 (042): a landscape photo shown WHOLE (w px wide at x0) on its own blurred, darkened copy -> (frame, scale, x0, y0)"""
    a = cv2.imread(path)[:, :, ::-1].astype(np.float32); s = w / a.shape[1]; b = cv2.resize(a, (w, round(a.shape[0] * s)), interpolation=cv2.INTER_LANCZOS4)
    h = b.shape[0]; y0 = (H - h) // 2 - 60 if y0 is None else y0
    bg = cv2.GaussianBlur(crop(K.still(path, 0.0)), (0, 0), blur) * dark
    ey = np.minimum(np.arange(h), np.arange(h)[::-1]); ex = np.minimum(np.arange(w), np.arange(w)[::-1]) + (9999 if w == W else 0)
    m = (np.clip(np.minimum.outer(ey, ex) / 60, 0, 1) ** 1.4)[..., None]
    bg[y0:y0 + h, x0:x0 + w] = bg[y0:y0 + h, x0:x0 + w] * (1 - m) + b * m
    return np.clip(bg, 0, 255), s, x0, y0


def crop(a, cx=0.5, cy=0.5):
    """centre (or cx/cy) window of a cover-sized still, so K.zoomed() sees a frame-sized picture"""
    ox, oy = int((a.shape[1] - W) * cx), int((a.shape[0] - H) * cy); return a[oy:oy + H, ox:ox + W]


def desat(a, k):
    g = a.mean(2, keepdims=True) * np.float32((1.0, 1.0, 1.03)); return a * (1 - k) + g * k


I = {n: K.still(f"img/{n}.jpg") for n in ("px791110", "px1161035", "halves", "joined", "northarch", "px1676597", "px3605033", "px586225", "px586224", "px4675259")}
CL = {"sun": K.clip("img/px46435.mp4", fps=30, fill=True), "night": K.clip("img/px214087.mp4", fps=30, fill=True)}
ARCH, AS, AX, AY = fit("img/px5916865.jpg", y0=600, x0=90, w=990)
D_TAB = K.depth([(0.5, 0.75, 0.6, 0.2, 0.9)], floor=(0.6, 1.0)); D_GEN = K.depth([(0.5, 0.6, 0.5, 0.15, 0.6)], floor=(0.65, 1.0))
CHORD = [(40, 415), (150, 350), (300, 282), (450, 236), (600, 216), (700, 212), (800, 219), (900, 232), (1000, 250)]   # top chord, px on the 1000-wide grid
FOOT = (58, 538)


def E(t, a, b): return ease(min(1, max(0, (t - a) / (b - a))))


def X(t, a, d): return min(1, max(0, (t - a) / d))


def AP(x, y): return AX + x * 1.28 * AS, AY + y * 1.28 * AS


def xf(a, b, t, t0, d=0.4):
    if t < t0: return a
    v = X(t, t0, d); return a * (1 - v) + b * v


def shot(t):
    """the picture at time t (before transitions)"""
    if t < T_XMAS: return K.dust(K.zoomed(CL["sun"].at(2 + t * 0.9), 1.06 + 0.012 * t, (0.5, 0.55)), t, (255, 200, 150), 0.5)
    if t < T_ARCH: s = t - T_XMAS; return K.dust(K.dolly(I["px791110"], D_TAB, z=0.03 + 0.04 * s, dx=-5 * s, c=(0.5, 0.7)), t, (255, 210, 160), 0.6)
    if t < T_JEANS: s = t - T_ARCH; return K.zoomed(ARCH, 1.0 + 0.008 * s, (0.45, 0.45))
    if t < T_HALVES: s = t - T_JEANS; return K.zoomed(crop(I["px1161035"]), 1.05 + 0.03 * s + 0.01 * math.sin(s * 5), (0.5, 0.5))
    if t < T_TOUCH: s = t - T_HALVES; return desat(K.dolly(I["halves"], D_GEN, z=0.02 + 0.035 * s, dx=-4 * s, c=(0.42, 0.5)), 0.3)
    if t < T_NORTH: s = t - T_TOUCH; return desat(K.zoomed(crop(I["joined"]), 1.04 + 0.03 * s, (0.5, 0.42)), 0.3)
    if t < T_PAINT: s = t - T_NORTH; return desat(K.dolly(I["northarch"], D_GEN, z=0.03 + 0.05 * s, dy=-8 * s, c=(0.55, 0.45)), 0.3)
    if t < T_GREY: s = t - T_PAINT; return K.dolly(I["px1676597"], D_GEN, z=0.03 + 0.05 * s, dx=6 * s, c=(0.55, 0.45))
    if t < T_NYE: s = t - T_GREY; return desat(K.zoomed(crop(I["px3605033"], 0.45), 1.05 + 0.02 * s, (0.5, 0.5)), min(1, s / 1.2))
    if t < T_PARTY: s = t - T_NYE; return K.dust(K.dolly(I["px586225"], D_GEN, z=0.03 + 0.05 * s, c=(0.5, 0.45)), t, (255, 220, 150), 1.0, wind=(6, 22))
    if t < T_HOE: s = t - T_PARTY; return K.dust(K.dolly(I["px586224"], D_GEN, z=0.03 + 0.04 * s, dx=-6 * s, c=(0.45, 0.45)), t, (255, 200, 140), 1.3, wind=(4, 26))
    if t < T_NEXT: s = t - T_HOE; return K.zoomed(CL["night"].at(1 + s * 0.8), 1.04 + 0.01 * s, (0.5, 0.5))
    s = t - T_NEXT; return K.dolly(I["px4675259"], D_GEN, z=0.02 + 0.03 * s, dx=-4 * s, c=(0.42, 0.55))


CUTS = [T_XMAS, T_ARCH, T_JEANS, T_HALVES, T_TOUCH, T_NORTH, T_PAINT, T_GREY, T_NYE, T_PARTY, T_HOE, T_NEXT]


def picture(t):
    a = shot(t)
    for c in CUTS:          # 0.35 s cross-dissolve INTO each new shot (never a black frame)
        if c <= t < c + 0.35: a = shot(c - 0.001) * (1 - X(t, c, 0.35)) + a * X(t, c, 0.35)
    return a


def counter(t):
    if t < T_HALVES - 0.1:
        v = 18 * E(t, T_EIGHT - 0.1, T_EIGHT + 0.9) if t < T_ARCH else 18 * E(t, T_LIFT - 0.2, T_LIFT + 0.8)
        return f"ARCH  +{v:.0f} CM", (1, 1, 1) if v < 17.5 else hexc("FFC94A")
    if t < T_PAINT: return "1930", (1, 1, 1)
    if T_NYE - 0.1 < t < T_HOE - 0.3: return "DEC 31", hexc("FFC94A")
    return None


def frame(c, t, surf):
    a = K.grade(K.edge_texture(picture(t), t), t); surf.flush(); b = np.ndarray((H, W, 4), np.uint8, surf.get_data()); b[:, :, :3] = a[:, :, ::-1].astype(np.uint8); surf.mark_dirty()
    c.save(); c.translate(212, 215); c.scale(0.68, 0.68); c.translate(-W / 2, -225); badge(c, t); c.restore()
    cn = counter(t)
    if cn: text(c, cn[0], 70, 318, 40, col=cn[1], stroke=6, align="left")
    # the ONE drawn graphic: the real top chord lifting (exaggerated on screen) + the hinge pin at the arch's foot
    if T_ARCH + 0.3 < t < T_JEANS + 0.1:
        z = 1.0 + 0.008 * (t - T_ARCH); fx = lambda x: 0.45 * W + (x - 0.45 * W) * z; fy = lambda y: 0.45 * H + (y - 0.45 * H) * z
        q = min(1, (t - T_ARCH - 0.3) / 0.4) * min(1, (T_JEANS + 0.1 - t) / 0.25); up = 34 * E(t, T_LIFT - 0.2, T_LIFT + 0.8)
        pts = [AP(x, y) for x, y in CHORD]; n = len(pts)
        for k, (px, py) in enumerate(pts):
            w = math.sin(math.pi * min(1, k / (n - 1) * 1.15))     # the crown rises most, the foot (hinge) stays put
            pts[k] = (fx(px), fy(py - up * w))
        for lw, al in ((16, 0.18), (6, 0.95)):
            c.set_source_rgba(1, 0.79, 0.29, al * q); c.set_line_width(lw); c.move_to(*pts[0])
            for p in pts[1:]: c.line_to(*p)
            c.stroke()
        if t > T_LIFT: text(c, "+18 CM", fx(AP(690, 212)[0]), fy(AP(690, 212)[1]) - up - 50, 50, col=hexc("FFC94A"), stroke=7, alpha=q * min(1, (t - T_LIFT) / 0.3))
        if t > T_HINGE - 0.1:
            r = min(1, (t - T_HINGE + 0.1) / 0.35); hx, hy = fx(AP(*FOOT)[0]), fy(AP(*FOOT)[1])
            c.set_source_rgba(1, 1, 1, 0.95 * q); c.set_line_width(5); c.arc(hx + 6, hy, 34 * r + 6 * math.sin(t * 6) * r, 0, 2 * math.pi); c.stroke()
            text(c, "HINGE PIN", hx + 70, hy + 92, 44, col=(1, 1, 1), stroke=6, alpha=q * r, align="left")
            text(c, "(one at each corner)", hx + 72, hy + 140, 30, col=(1, 1, 1), stroke=5, alpha=q * r * 0.9, align="left")
    tag = ("Sydney Harbour Bridge · artemistudio / Pixabay" if t < T_XMAS else "olkbp / Pixabay" if t < T_ARCH else "dwickerham / Pixabay · lift exaggerated" if t < T_JEANS else
           "stux / Pixabay" if t < T_HALVES else "1930 · Royal Australian Historical Society" if t < T_TOUCH else "1930 · Ted Hood / State Library of NSW" if t < T_NORTH else
           "July 1930 · E. F. N. Cash / Samuel Marsden Archives" if t < T_PAINT else "GoodGuyPaul / Pixabay" if t < T_GREY else "Simon / Pixabay" if t < T_NYE else
           "New Year's Eve · pattyjansen / Pixabay" if t < T_HOE else "sangphotography / Pixabay" if t < T_NEXT else "Bodrum, Türkiye · Alpcem / Pixabay")
    text(c, tag, 70, 330 + (52 if cn else 0), 25, col=(1, 1, 1), stroke=4, alpha=0.8, align="left")
    if t > ST[-1] - 0.05:
        q = min(1, (t - ST[-1] + 0.05) / 0.4); text(c, "FOLLOW HOW ON EARTH", W / 2, 1450, 66, col=(1, 1, 1), stroke=8, alpha=q)
        text(c, "NEXT: THE TOMB EVERY TOMB IS NAMED AFTER", W / 2, 1525, 40, col=hexc("FFC94A"), stroke=6, alpha=q)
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

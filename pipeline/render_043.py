"""Video 043 — ANCIENT 7 #7/7 (series finale): the Mausoleum at Halicarnassus, "the tomb so extra, every tomb is named after it"
(teased in 042). Normal two-voice video (45-60 s): narrator BRIAN (American) + reactor SARAH (American), cine.py look like 040-042,
REAL imagery only: Antonio Tempesta's 1608 "Seven Wonders" plate 5 (The Met, public domain, two impressions), Simon Vouet "Artemisia
Building the Mausolaeum" (Nationalmuseum, public domain), the chariot horse and a lion in the British Museum (Andres Rueda CC BY 2.0;
Ethan Doyle White CC BY-SA 4.0), the ruins in Bodrum (Carole Raddato CC BY-SA 2.0), Bodrum Castle (Ad Meskens CC BY-SA 3.0),
Pixabay (jwvein bbq, boutiquegirlish21 rack, johannesbayer0 desk, congerdesign closet, Alexas_Fotos clock, csbonawitz Lake Superior).
One small live counter (350 BC -> 45 M -> AD 1494 -> LONDON) + ONE drawn graphic: the name turning into the word
(MAUSOLUS -> MAUSOLEUM, letter by letter) over the real ruins. Speaker colour: Brian white, Sarah pink.
NEW in 043: K.engrave() = an old print gets a warm paper tone + a slow light sweep so a black-and-white engraving reads as a
lit object, not a scan; word_morph() = one word rewriting itself into another (the hook's payoff as the one graphic).
usage (work dir: l*.wav, meta.json, img/):  python render_043.py pad | mix | beats | stills <prefix> t... | full a b out"""
import cairo, json, math, os, subprocess, sys
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *
import cine as K

PRE, END = 0.3, 3.2
GAPS = [0.05, 0.12, 0.0, 0.08, 0.0, 0.1, 0.05, 0.12, 0.05, 0.15, 0.0, 0.25, 0.45, 0.0, 0.0]
if sys.argv[1] == "pad": K.pad_lines(GAPS, PRE); sys.exit()
meta = json.load(open("meta.json")); ST = [PRE]
for m in meta: ST.append(ST[-1] + m["dur"])
TOTAL = ST[-1] + END


def at(i, key, nth=0):
    k = [w for w in meta[i]["words"] if w[0].lower().strip('.,!?"').startswith(key)]; return ST[i] + k[nth][1]


T_BBQ = ST[1] - 0.1; T_TALL = ST[2] - 0.1; T_CHAR = at(2, "chariot") - 0.15; T_NAME = ST[3] - 0.1; T_SCUL = ST[4] - 0.1; T_STY = ST[5] - 0.1
T_QUEEN = ST[6] - 0.1; T_DESK = ST[7] - 0.1; T_QUAKE = ST[8] - 0.1; T_KNIGHT = at(8, "knight") - 0.1; T_TOP = ST[9] - 0.1; T_WALLS = ST[10] - 0.1
T_LONDON = at(10, "statue") - 0.1; T_LATE = ST[11] - 0.1; T_HOE = ST[12] - 0.2; T_FOL = ST[13] - 0.1; T_NEXT = ST[14] - 0.2
if sys.argv[1] == "mix":
    K.mix(TOTAL, PRE,
          beds=[["wind", 0, T_BBQ + 0.3, 0.16, 1400], ["wind", T_TALL, T_STY + 0.3, 0.12, 1200], ["chisel", T_SCUL + 0.2, T_STY + 0.2, 0.10, 3000],
                ["wind", T_QUEEN, T_DESK + 0.3, 0.10, 1000], ["sea", T_KNIGHT - 0.3, T_TOP + 0.3, 0.20, 1800], ["sea", T_WALLS, T_LONDON + 0.4, 0.16, 1600],
                ["wind", T_HOE - 0.2, T_NEXT + 0.2, 0.12, 1100], ["sea", T_NEXT, TOTAL, 0.24, 2200]],
          hits=[["tick", 0.12, 0.08, 1.0], ["boom", at(0, "named") + 0.05, 0.45, 0.85], ["pop", T_BBQ + 0.05, 0.16, 1.0], ["thunk", T_CHAR + 0.15, 0.30, 0.9],
                ["ding", T_NAME + 1.1, 0.10, 0.9], ["chisel", T_SCUL + 0.3, 0.14, 1.0], ["pop", T_STY + 0.05, 0.16, 1.1], ["thunk", at(6, "kept"), 0.22, 0.9],
                ["boom", at(8, "earthquake") + 0.1, 0.5, 0.75], ["clank", T_KNIGHT + 0.4, 0.16, 1.0], ["scratch", T_TOP + 0.05, 0.10, 1.0],
                ["boom", T_LONDON + 0.1, 0.35, 0.9], ["tick", T_LATE + 1.6, 0.10, 1.0], ["ding", ST[12] + .05, 0.07, 0.7], ["boom", T_NEXT + .2, 0.4, 0.9]],
          drone=[[0, [45, 52, 57, 60], 1.2], [T_TALL, [45, 52, 57, 60, 64], 1.4], [T_NAME, [41, 48, 53, 57], 1.2], [T_SCUL, [43, 50, 55, 59], 1.1],
                 [T_QUEEN, [40, 47, 52, 55], 1.0], [T_QUAKE, [38, 45, 50, 53], 1.4], [T_WALLS, [45, 52, 57, 60], 1.2], [T_HOE, [45, 52, 57], 1.0], [T_NEXT, [43, 50, 55, 59], 1.3]])
    sys.exit()


def crop(a, cx=0.5, cy=0.5):
    """centre (or cx/cy) window of a cover-sized still, so K.zoomed() sees a frame-sized picture (042)"""
    ox, oy = int((a.shape[1] - W) * cx), int((a.shape[0] - H) * cy); return a[oy:oy + H, ox:ox + W]


def engrave(a, t, tone=(1.0, 0.9, 0.74), sweep=0.22):
    """2026-12-30 (043): a black-and-white print as a lit object: paper-warm tone, deeper ink, and a soft light band sweeping across"""
    g = a.mean(2, keepdims=True); g = np.clip((g - 30) * 1.18, 0, 255)
    x = (K._xx / W + K._yy / H * 0.4 - (t * 0.12) % 1.8 + 0.4)[..., None]
    return g * np.float32(tone) * (1 + sweep * np.exp(-(x * 3.2) ** 2))


I = {n: K.still(f"img/{n}.jpg") for n in ("tomb", "tomb2", "tempesta2", "vouet", "horse", "lion", "ruins", "castle5", "castle6", "bbq", "rack", "desk", "closet", "clock", "lake")}
D_GEN = K.depth([(0.5, 0.6, 0.5, 0.15, 0.6)], floor=(0.65, 1.0)); D_OBJ = K.depth([(0.5, 0.5, 0.42, 0.3, 0.9)], floor=(0.75, 1.0))


def E(t, a, b): return ease(min(1, max(0, (t - a) / (b - a))))


def X(t, a, d): return min(1, max(0, (t - a) / d))


def shot(t):
    """the picture at time t (before transitions)"""
    if t < T_BBQ:   # hook: the tomb on Tempesta's plate, camera pushing in, dust in the light
        s = t; return K.dust(engrave(K.zoomed(crop(I["tomb"], 0.5, 0.25), 1.02 + 0.025 * s, (0.5, 0.35)), t), t, (255, 225, 170), 0.6)
    if t < T_TALL: s = t - T_BBQ; return K.dust(K.dolly(I["bbq"], D_OBJ, z=0.03 + 0.05 * s, dx=-4 * s, c=(0.5, 0.55)), t, (255, 190, 120), 0.8, wind=(4, -26))
    if t < T_CHAR:  # tilt up the tomb to its roof
        s = t - T_TALL; y = 1.0 - 0.9 * E(t, T_TALL, T_CHAR); return engrave(K.zoomed(crop(I["tomb2"], 0.45, y), 1.04, (0.5, 0.5)), t)
    if t < T_NAME: s = t - T_CHAR; return K.dolly(I["horse"], D_OBJ, z=0.03 + 0.05 * s, dy=-6 * s, c=(0.5, 0.35))
    if t < T_SCUL: s = t - T_NAME; return K.dust(K.dolly(I["ruins"], D_GEN, z=0.02 + 0.035 * s, dx=-5 * s, c=(0.5, 0.55)), t, (255, 235, 190), 0.5)
    if t < T_STY: s = t - T_SCUL; return engrave(K.zoomed(crop(I["tempesta2"], 0.95, 0.6), 1.12 + 0.03 * s, (0.6, 0.6)), t)
    if t < T_QUEEN: s = t - T_STY; return K.zoomed(crop(I["rack"], 0.6), 1.05 + 0.025 * s, (0.5, 0.5))
    if t < T_DESK: s = t - T_QUEEN; return K.dust(K.dolly(I["vouet"], D_GEN, z=0.03 + 0.04 * s, dx=4 * s, c=(0.55, 0.4)), t, (255, 220, 170), 0.5)
    if t < T_QUAKE: s = t - T_DESK; return K.zoomed(crop(I["desk"], 0.4), 1.05 + 0.03 * s + 0.008 * math.sin(s * 6), (0.5, 0.5))
    if t < T_KNIGHT:   # the ruins shake on "earthquakes"
        s = t - T_QUAKE; q = 7 * math.exp(-max(0, t - at(8, "earthquake")) * 2.5) * (t > at(8, "earthquake"))
        return K.zoomed(crop(I["ruins"], 0.75, 0.6), 1.15 + 0.02 * s, (0.5 + q * math.sin(t * 60) / W, 0.6 + q * math.cos(t * 47) / H))
    if t < T_TOP: s = t - T_KNIGHT; return K.dolly(I["castle5"], D_GEN, z=0.03 + 0.05 * s, dx=-6 * s, c=(0.5, 0.45))
    if t < T_WALLS: s = t - T_TOP; return K.zoomed(crop(I["closet"], 0.55), 1.05 + 0.03 * s, (0.5, 0.45))
    if t < T_LONDON: s = t - T_WALLS; return K.zoomed(crop(I["castle6"], 0.48, 0.5), 1.35 + 0.05 * s, (0.5, 0.48))
    if t < T_LATE: s = t - T_LONDON; return K.zoomed(crop(I["lion"], 0.97, 0.5), 1.02 + 0.03 * s, (0.7, 0.5))
    if t < T_HOE: s = t - T_LATE; return K.zoomed(crop(I["clock"], 0.5), 1.05 + 0.02 * s, (0.5, 0.45))
    if t < T_NEXT: s = t - T_HOE; return K.dust(K.dolly(I["ruins"], D_GEN, z=0.06 + 0.03 * s, dx=4 * s, c=(0.45, 0.5)), t, (255, 235, 190), 0.6)
    s = t - T_NEXT; return K.dolly(I["lake"], D_GEN, z=0.02 + 0.03 * s, dx=-4 * s, c=(0.5, 0.5))


CUTS = [T_BBQ, T_TALL, T_CHAR, T_NAME, T_SCUL, T_STY, T_QUEEN, T_DESK, T_QUAKE, T_KNIGHT, T_TOP, T_WALLS, T_LONDON, T_LATE, T_HOE, T_NEXT]


def picture(t):
    a = shot(t)
    for c in CUTS:          # 0.3 s cross-dissolve INTO each new shot (never a black frame)
        if c <= t < c + 0.3: a = shot(c - 0.001) * (1 - X(t, c, 0.3)) + a * X(t, c, 0.3)
    return a


def counter(t):
    if t < T_TALL - 0.1: return "350 BC", (1, 1, 1)
    if t < T_NAME: v = 45 * E(t, T_TALL, T_TALL + 1.0); return f"{v:.0f} M TALL", (1, 1, 1) if v < 44.5 else hexc("FFC94A")
    if T_KNIGHT - 0.1 < t < T_TOP: return "AD 1494", hexc("FFC94A")
    if T_LONDON - 0.1 < t < T_LATE: return "LONDON", hexc("FFC94A")
    return None


def word_morph(c, t, t0, a="MAUSOLUS", b="MAUSOLEUM", y=820, size=118):
    """the ONE graphic: the man's name rewrites itself, letter by letter, into the word"""
    q = min(1, (t - t0) / 0.35) * min(1, max(0, (T_SCUL + 0.1 - t) / 0.3))
    if q <= 0: return
    k = E(t, t0 + 0.9, t0 + 1.7); n = len(b); shown = ""
    for i in range(n):
        if k * n > i + 0.5: shown += b[i]
        elif i < len(a): shown += a[i]
    shown = shown if k > 0 else a
    col = (1, 1, 1) if k < 0.99 else hexc("FFC94A")
    text(c, shown, W / 2, y, size, col=col, stroke=10, alpha=q)
    if k >= 0.99: text(c, "= every grand tomb since", W / 2, y + 85, 44, col=(1, 1, 1), stroke=6, alpha=q * E(t, t0 + 1.7, t0 + 2.0))


def frame(c, t, surf):
    a = K.grade(K.edge_texture(picture(t), t), t); surf.flush(); b = np.ndarray((H, W, 4), np.uint8, surf.get_data()); b[:, :, :3] = a[:, :, ::-1].astype(np.uint8); surf.mark_dirty()
    c.save(); c.translate(212, 215); c.scale(0.68, 0.68); c.translate(-W / 2, -225); badge(c, t); c.restore()
    text(c, "ANCIENT 7  ·  #7/7", W - 70, 238, 30, col=(1, 1, 1), stroke=5, alpha=0.85, align="right")
    cn = counter(t)
    if cn: text(c, cn[0], 70, 318, 40, col=cn[1], stroke=6, align="left")
    if T_NAME - 0.05 < t < T_SCUL + 0.15: word_morph(c, t, T_NAME)
    tag = ("1608 engraving · Antonio Tempesta / The Met" if t < T_BBQ else "jwvein / Pixabay" if t < T_TALL else "Tempesta / The Met" if t < T_CHAR else
           "chariot horse from the roof · British Museum · Andres Rueda, CC BY 2.0" if t < T_NAME else "the site today, Bodrum, Türkiye · Carole Raddato, CC BY-SA 2.0" if t < T_SCUL else
           "Tempesta / The Met" if t < T_STY else "boutiquegirlish21 / Pixabay" if t < T_QUEEN else "Simon Vouet, Artemisia Building the Mausolaeum · Nationalmuseum" if t < T_DESK else
           "johannesbayer0 / Pixabay" if t < T_QUAKE else "Carole Raddato, CC BY-SA 2.0" if t < T_KNIGHT else "Bodrum Castle · Ad Meskens, CC BY-SA 3.0" if t < T_TOP else
           "congerdesign / Pixabay" if t < T_WALLS else "Bodrum Castle · Ad Meskens, CC BY-SA 3.0" if t < T_LONDON else "lion from the Mausoleum · British Museum · Ethan Doyle White, CC BY-SA 4.0" if t < T_LATE else
           "Alexas_Fotos / Pixabay" if t < T_HOE else "Carole Raddato, CC BY-SA 2.0" if t < T_NEXT else "Lake Superior · csbonawitz / Pixabay")
    text(c, tag, 70, 330 + (52 if cn else 0), 25, col=(1, 1, 1), stroke=4, alpha=0.8, align="left")
    if t > ST[-1] - 0.05:
        q = min(1, (t - ST[-1] + 0.05) / 0.4); text(c, "FOLLOW HOW ON EARTH", W / 2, 1450, 66, col=(1, 1, 1), stroke=8, alpha=q)
        text(c, "NEXT: THE LAKE THAT COULD FLOOD TWO CONTINENTS", W / 2, 1525, 38, col=hexc("FFC94A"), stroke=6, alpha=q)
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

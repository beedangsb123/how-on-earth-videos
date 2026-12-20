"""sample_trend_draft.py (2026-12-20, Bidhan live: "send me a draft of how it will look with the trendy Chinese groovy music
— Chinese cities in drone view, show the development; no voice needed").
A MUSIC-LED edit: no voices, real drone footage (Pixabay, D-GM etc.), on-screen text cut on the beat, original groovy
placeholder beat (112 bpm, pentatonic hook, riser + drop on the reveal). The REAL trending song can't be put in the file
(copyrighted): on a real post it is attached inside the app (Instagram audio via Metricool audioConfiguration, or in the
TikTok app), and the placeholder here only shows the timing/feel. Facts: Wikipedia "Pudong" (before 1990 "mainly farmland",
opening announced 18 Apr 1990); Shanghai Tower 632 m.
usage: cd <work dir with media/> && python sample_trend_draft.py out.mp4"""
import os, sys, math, subprocess, glob, json
import numpy as np, soundfile as sf, cairo
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *
from clips import extract, Clip
from photo import to_ctx, finish as _finish, haze
import flat

BPM = 112; B = 60 / BPM; SR = 44100
INK = hexc("101320"); RED = hexc("FF3B4E"); GOLDY = hexc("FFD23F"); CYAN = hexc("3FE0FF"); PINKN = hexc("FF5FD2")


def M(p): return [f for f in sorted(glob.glob(f"media/*{p}*")) if os.path.getsize(f) > 100][0]
def cl(id_, start, name, w4k=True):
    crop = (1312, 0, 1215, 2160) if w4k else (660, 0, 608, 1080)
    return Clip(extract(M(id_), start, 4.5, name, crop=crop, grade="eq=contrast=1.12:saturation=1.35:gamma=0.95"))


SHOTS = [  # (start beat, clip, label)
    (0, cl("315063", 2, "c_farm"), "farm"),
    (8, cl("198980", 6, "c_pud"), "pudong"),
    (12, cl("200193", 10, "c_night"), "night"),
    (16, cl("390431", 2, "c_tower"), "tower"),
    (20, cl("173201", 8, "c_cq"), "chongqing"),
    (24, cl("174305", 12, "c_neon"), "neon"),
    (28, cl("174319", 10, "c_loop"), "loop"),
    (32, cl("172350", 20, "c_new"), "end"),
]
TOTAL = 38 * B   # ~20.4 s


def shot_at(gt):
    k = max(i for i, s in enumerate(SHOTS) if s[0] * B <= gt); return k, gt - SHOTS[k][0] * B


def frame(c, gt):
    k, t = shot_at(gt); _, clip, lab = SHOTS[k]
    a = clip.at(t).astype(np.float32)
    if lab == "farm" and gt < 8 * B:        # slow push-in + warm "old" grade before the drop
        z = 1 + 0.03 * gt; h, w = a.shape[:2]; ch, cw = int(h / z), int(w / z)
        from PIL import Image
        a = np.asarray(Image.fromarray(a.astype(np.uint8)[(h - ch) // 2:(h + ch) // 2, (w - cw) // 2:(w + cw) // 2]).resize((W, H)), np.float32)
        l = a.mean(2, keepdims=True); a = 0.5 * a + 0.5 * (l * np.array([1.1, 0.98, 0.8]))
    to_ctx(c, _finish(haze(a, gt), gt, vign=0.25))
    beat = gt / B; ph = beat % 1; pulse = math.exp(-ph * 6)
    if gt >= 8 * B and k < 7:   # beat flash on every downbeat after the drop
        c.set_source_rgba(1, 1, 1, 0.10 * pulse); c.paint()
    if lab == "farm":
        if gt > 0.0: flat.stamp(c, "SHANGHAI, 1990", W / 2, 520, gt + 0.2, col=INK, fg=GOLDY, size=88, ang=-0.03)
        if gt > 2 * B: flat.stamp(c, "MOSTLY FARMLAND", W / 2, 700, gt - 2 * B, col=GOLDY, fg=INK, size=96, ang=0.03)
        if gt > 5 * B:
            n = int(min(35, (gt - 5 * B) / (2.8 * B) * 35))
            text(c, f"+{n} YEARS", W / 2, 1100, 150, col=WHITE, stroke=22)
        source_tag(c, "Farmland: stock footage, not Pudong · aerofotografialincoln / Pixabay", 1, y=1268, size=20)
    elif lab == "pudong":
        flat.stamp(c, "PUDONG, TODAY", W / 2, 520, t, col=RED, size=104, ang=-0.04); source_tag(c, "Video: D-GM / Pixabay", 1, y=1268, size=20)
    elif lab == "night":
        text(c, "SAME PLACE.", W / 2, 600, 120, col=WHITE, stroke=22)
        if t > 2 * B: text(c, "35 YEARS.", W / 2, 760, 140, col=CYAN, stroke=22)
        source_tag(c, "Video: D-GM / Pixabay", 1, y=1268, size=20)
    elif lab == "tower":
        k2 = eout(min(1, t / (2.5 * B))); text(c, f"{int(632 * k2)} M", W / 2, 640, 200, col=GOLDY, stroke=26)
        flat.pill(c, "SHANGHAI TOWER", W / 2, 760, 56, t - B, bgc=INK, fg=WHITE); source_tag(c, "Video: acresoffilm / Pixabay", 1, y=1268, size=20)
    elif lab == "chongqing":
        flat.stamp(c, "CHONGQING", W / 2, 520, t, col=PINKN, size=110, ang=0.04); source_tag(c, "Video: D-GM / Pixabay", 1, y=1268, size=20)
    elif lab == "neon":
        text(c, "BUILT", W / 2, 600, 150, col=WHITE, stroke=22)
        if t > B: text(c, "UPWARDS", W / 2, 770, 150, col=PINKN, stroke=22)
        source_tag(c, "Video: D-GM / Pixabay", 1, y=1268, size=20)
    elif lab == "loop":
        for s_, yy, b0, col in (("HOW", 560, 0, WHITE), ("ON", 720, 1, WHITE), ("EARTH?", 910, 2, GOLDY)):
            if t > b0 * B: text(c, s_, W / 2, yy, 170 if s_ != "ON" else 130, col=col, stroke=24)
        source_tag(c, "Video: D-GM / Pixabay", 1, y=1268, size=20)
    else:
        if flat_card(c, t): pass
        source_tag(c, "Video: D-GM / Pixabay (Xiong'an)", 1, y=1268, size=20)
    # draft watermark + mock "sound" sticker (shows where the trending track would be attached in-app)
    c.save(); c.set_source_rgba(*INK, 0.75); rrect(c, 60, 1560, 620, 70, 35); c.fill()
    text(c, "TRENDING SOUND ADDED IN-APP", 370, 1607, 30, col=WHITE); c.restore()
    text(c, "DRAFT", W - 120, 300, 40, col=RED, stroke=8)
    badge(c, gt)


def flat_card(c, t):
    k = back(min(1, t / 0.3)); c.save(); c.translate(W / 2, 800); c.scale(k, k)
    c.set_source_rgba(*INK, 0.92); rrect(c, -460, -125, 920, 250, 34); c.fill(); c.set_source_rgb(*GOLDY); rrect(c, -460, 105, 920, 20, 10); c.fill()
    text(c, "FOLLOW HOW ON EARTH", 0, -20, 66, col=WHITE); text(c, "HOW CHINA BUILT IT — NEXT", 0, 64, 40, col=GOLDY); c.restore(); return True


def music():
    """original groove (not a copy of any song): four-on-the-floor kick, claps on 2+4, off-beat hats, funky octave bass,
    pentatonic pluck hook (D minor pentatonic), white-noise riser into the drop at beat 8."""
    n = int(TOTAL * SR) + SR; t = np.arange(n) / SR; out = np.zeros(n); rng = np.random.default_rng(1)
    def env(s, d, a=0.004, r=8.0):
        i0 = int(s * SR); i1 = min(n, i0 + int(d * SR)); tt = t[i0:i1] - s
        return i0, i1, tt, np.minimum(1, tt / a) * np.exp(-tt * r)
    def hz(m): return 440 * 2 ** ((m - 69) / 12)
    PENT = [62, 65, 67, 69, 72, 74, 77, 79]
    hook = [0, 2, 3, 4, 3, 2, 5, 4, 0, 2, 3, 1, 2, 0, -1, -1]   # 16th-step pattern per 2 bars (indices into PENT, -1 rest)
    for b in range(int(TOTAL / B) + 1):
        s = b * B; drop = b >= 8
        if drop or b >= 4:   # kick
            i0, i1, tt, e = env(s, 0.35, r=9); f = 50 + 90 * np.exp(-tt * 30); out[i0:i1] += 0.9 * e * np.sin(2 * np.pi * np.cumsum(f) / SR)
        if drop and b % 2 == 1:   # clap
            i0, i1, tt, e = env(s, 0.2, r=22); out[i0:i1] += 0.35 * e * rng.standard_normal(i1 - i0)
        if drop:   # off-beat hat
            i0, i1, tt, e = env(s + B / 2, 0.06, r=60); hp = rng.standard_normal(i1 - i0); hp = hp - np.convolve(hp, np.ones(6) / 6, "same")
            out[i0:i1] += 0.25 * e * hp
            for q in (0, 0.75):   # bass: root + octave pop
                root = [38, 38, 41, 36][(b // 4) % 4] + (12 if q else 0)
                i0, i1, tt, e = env(s + q * B, 0.22, r=10); out[i0:i1] += 0.45 * e * np.tanh(2.5 * np.sin(2 * np.pi * hz(root) * tt))
        for st in range(4):   # pluck hook, 16th notes (quiet before the drop)
            idx = hook[(b * 4 + st) % 16]
            if idx < 0 or (not drop and st % 2): continue
            i0, i1, tt, e = env(s + st * B / 4, 0.3, r=14); f = hz(PENT[idx] + (12 if drop and b % 8 >= 4 else 0))
            out[i0:i1] += (0.32 if drop else 0.2) * e * (np.sin(2 * np.pi * f * tt) + 0.4 * np.sin(4 * np.pi * f * tt) * np.exp(-tt * 20))
    i0, i1 = int(5 * B * SR), int(8 * B * SR)   # riser
    rr = np.linspace(0, 1, i1 - i0); noise = rng.standard_normal(i1 - i0); out[i0:i1] += 0.3 * rr ** 2 * (noise - np.convolve(noise, np.ones(4) / 4, "same"))
    i0 = int(8 * B * SR); _, i1, tt, e = env(8 * B, 1.2, r=3); out[i0:i1] += 0.8 * e * np.sin(2 * np.pi * 45 * tt)   # drop boom
    out = out[:int(TOTAL * SR)]; fade = np.clip((TOTAL - t[:len(out)]) / 1.2, 0, 1); out *= fade
    out = np.tanh(1.3 * out / (np.abs(out).max() + 1e-9)) * 0.9
    sf.write("music.wav", np.stack([out, out], 1), SR)


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "draft.mp4"
    music()
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    if len(sys.argv) > 2 and sys.argv[2] == "stills":
        for x in sys.argv[3:]: frame(c, float(x)); surf.write_to_png(f"st_{x}.png")
        sys.exit()
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-i", "music.wav", "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                          "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for f in range(int(TOTAL * FPS)): frame(c, f / FPS); p.stdin.write(surf.get_data())
    p.stdin.close(); p.wait(); print("done", out, round(TOTAL, 2))

"""trend_china.py (2026-12-20, FINAL of sample_trend_draft.py; old photos instead of stock farmland, no music: Bidhan adds the
trending sound in-app himself). Based on sample_trend_draft.py, Bidhan live: "send me a draft of how it will look with the trendy Chinese groovy music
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


from photo import Photo
OLD87 = Photo("old/o1.jpg", maxz=1.25)   # Till Niermann, CC BY-SA 3.0: the Bund from the north, 23 Apr 1987 (Pudong = far/left bank)
OLD88 = Photo("old/o5.jpg", maxz=1.25)   # Jan Kranendonk, CC0: the Huangpu river, 1988 (Pudong bank across the river)
SHOTS = [  # (start beat, clip, label)
    (0, None, "farm"),
    (8, cl("198980", 6, "c_pud"), "pudong"),
    (12, cl("200193", 10, "c_night"), "night"),
    (16, cl("390431", 2, "c_tower"), "tower"),
    (20, cl("173201", 8, "c_cq"), "chongqing"),
    (24, cl("174305", 12, "c_neon"), "neon"),
    (28, cl("174319", 10, "c_loop"), "loop"),
    (32, cl("172350", 20, "c_new"), "end"),
]
_yy = np.arange(H)[:, None]; _xx = np.arange(W)[None, :]
EDGE = np.clip(1 - np.minimum(np.minimum(_yy, H - 1 - _yy), np.minimum(_xx, W - 1 - _xx)) / 220.0, 0, 1)[..., None] ** 1.5
TOTAL = 38 * B   # ~20.4 s


def shot_at(gt):
    k = max(i for i, s in enumerate(SHOTS) if s[0] * B <= gt); return k, gt - SHOTS[k][0] * B


def frame(c, gt):
    k, t = shot_at(gt); _, clip, lab = SHOTS[k]
    if lab == "farm":     # the real old photos, slow push-in (no fake footage)
        if gt < 4 * B: a = OLD87.kb(gt / (4 * B), 1.0, 1.05, (0.2, 0.3), (0.18, 0.28))
        else: a = OLD88.kb((gt - 4 * B) / (4 * B), 1.15, 1.22, (0.55, 0.66), (0.6, 0.66))
    else: a = clip.at(t).astype(np.float32)
    if lab == "pudong":   # flat white sky at the top -> frame lower (towers + trees fill the edges)
        from PIL import Image
        a = np.asarray(Image.fromarray(a.astype(np.uint8)[260:, 60:W - 60]).resize((W, H), Image.BICUBIC), np.float32)
    if lab != "farm":   # night drone shots: lift the dark outer edges (Facebook "border" flag / edge-band check)
        a = a * (1 + 0.6 * EDGE) + 26 * EDGE
    to_ctx(c, _finish(haze(a, gt), gt, vign=0.25 if lab == "farm" else 0.05))
    beat = gt / B; ph = beat % 1; pulse = math.exp(-ph * 6)
    if gt >= 8 * B and k < 7:   # beat flash on every downbeat after the drop
        c.set_source_rgba(1, 1, 1, 0.10 * pulse); c.paint()
    if lab == "farm":
        if gt < 4 * B:
            flat.stamp(c, "SHANGHAI, 1987", W / 2, 1080, gt + 0.2, col=INK, fg=GOLDY, size=88, ang=-0.03)
            if gt > 1.5 * B:   # point at the Pudong bank (left/far side of the river in this photo)
                flat.pill(c, "PUDONG: DOCKS + FIELDS", W / 2 + 40, 700, 54, gt - 1.5 * B, bgc=GOLDY, fg=INK)
                c.set_source_rgb(*GOLDY); c.set_line_width(10); c.move_to(W / 2 - 120, 640); c.line_to(260, 440); c.stroke()
                c.move_to(260, 440); c.line_to(268, 505); c.move_to(260, 440); c.line_to(322, 465); c.stroke()
            source_tag(c, "Photo: Till Niermann, 1987 (CC BY-SA 3.0, Wikimedia Commons)", 1, y=1268, size=20)
        else:
            flat.stamp(c, "1988: NO SKYLINE", W / 2, 520, gt - 4 * B, col=INK, fg=GOLDY, size=92, ang=0.03)
            if gt > 5.5 * B: text(c, "JUST WAIT...", W / 2, 1100, 120, col=WHITE, stroke=22)
            source_tag(c, "Photo: Jan Kranendonk, 1988 (CC0, Wikimedia Commons)", 1, y=1268, size=20)
    elif lab == "pudong":
        flat.stamp(c, "PUDONG, TODAY", W / 2, 520, t, col=RED, size=104, ang=-0.04); source_tag(c, "Video: D-GM / Pixabay", 1, y=1268, size=20)
    elif lab == "night":
        text(c, "SAME RIVER.", W / 2, 600, 120, col=WHITE, stroke=22)
        if t > 2 * B: text(c, "ONE LIFETIME.", W / 2, 760, 120, col=CYAN, stroke=22)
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
    badge(c, gt)


def flat_card(c, t):
    k = back(min(1, t / 0.3)); c.save(); c.translate(W / 2, 800); c.scale(k, k)
    c.set_source_rgba(*INK, 0.92); rrect(c, -460, -125, 920, 250, 34); c.fill(); c.set_source_rgb(*GOLDY); rrect(c, -460, 105, 920, 20, 10); c.fill()
    text(c, "FOLLOW HOW ON EARTH", 0, -20, 66, col=WHITE); text(c, "A NEW WONDER EVERY DAY", 0, 64, 40, col=GOLDY); c.restore(); return True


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
    # no music: the trending sound is added in the app; a silent track keeps every platform happy
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    if len(sys.argv) > 2 and sys.argv[2] == "stills":
        for x in sys.argv[3:]: frame(c, float(x)); surf.write_to_png(f"st_{x}.png")
        sys.exit()
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                          "-t", f"{TOTAL:.2f}", "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for f in range(int(TOTAL * FPS)): frame(c, f / FPS); p.stdin.write(surf.get_data())
    p.stdin.close(); p.wait(); print("done", out, round(TOTAL, 2))

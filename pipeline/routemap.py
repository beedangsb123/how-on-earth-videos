"""routemap.py (2027-01-02, for 047) - a real road draws itself across satellite land while the camera follows; mile counter, place pins, border line, stamps.
Road: OSRM / OpenStreetMap (credit "Route: (c) OpenStreetMap contributors"). Picture: Sentinel-2 cloudless 2016 by EOX (CC BY 4.0, credit line in terrain3d.py). Borders: Natural Earth (public domain).
python routemap.py still 0.5,4,8 | python routemap.py go out.mp4"""
import json, math, os, subprocess, sys, urllib.request
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
import terrain3d as T, mapfly as M
B = (-96.0, 48.5, -94.6, 49.75); D = 'angle'; W, H = 1080, 1920
FT = '/usr/share/fonts/truetype/google-fonts/Poppins-%s.ttf'; font = lambda s, w='Bold': ImageFont.truetype(FT % w, s)


def data():
    p = f'{D}/sat.png'
    if not os.path.exists(p):
        a = T.mosaic(T.SAT, *B, 12).astype(np.float32) / 255; a = a ** .6 * np.array([.92, 1.0, 1.05], np.float32); l = a.mean(2, keepdims=True); a = l + (a - l) * 1.18; cv2.imwrite(p, np.clip(a * 255, 0, 255))
    r = f'{D}/route.json'
    if not os.path.exists(r):
        u = 'https://routing.openstreetmap.de/routed-car/route/v1/driving/-95.3145,48.9053;-95.0703,49.3450?overview=full&geometries=geojson'
        open(r, 'wb').write(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'HowOnEarth/1.0'}), timeout=40).read())
    j = json.load(open(r))['routes'][0]; return cv2.imread(p)[:, :, ::-1], j['geometry']['coordinates'], j['distance'] / 1609.344


img, R, miles = data(); G = M.Ground(img, *B, far=2500.0); R = np.array(R)
km = np.hypot(np.diff(R[:, 0]) * 111.32 * np.cos(np.radians(R[:-1, 1])), np.diff(R[:, 1]) * 111.13); S = np.r_[0, np.cumsum(km)] / km.sum()
at = lambda s: (np.interp(s, S, R[:, 0]), np.interp(s, S, R[:, 1]))
LON = -95.1532; TOP = 49.3844
us = (R[:, 1] < 49.0) | ((R[:, 0] > LON) & (R[:, 1] < TOP)); k = np.where(np.diff(us.astype(int)) != 0)[0]; CROSS = [float(S[i]) for i in k]
ease = lambda u: (lambda v: v * v * v * (v * (v * 6 - 15) + 10))(min(1, max(0, u)))
# draw progress s(t): overview tease, then the drive, then pull back
DUR = 15.0
def prog(t): return ease((t - 2.2) / 9.0)
smR = np.stack([np.convolve(np.pad(np.interp(np.linspace(0, 1, 600), S, R[:, i]), 60, 'edge'), np.hanning(121) / np.hanning(121).sum(), 'valid') for i in (0, 1)], 1)
def cam(t):
    s = prog(t); i = min(599, s * 599); q = smR[int(i)]; a = ease((t - 1.3) / 1.9) * (1 - ease((t - 11.0) / 1.9))
    f = np.array([q[0], q[1] - .085]); o = np.array([-95.33, 49.035]); c = o * (1 - a) + f * a; return G.cam(c[0], c[1], math.exp(math.log(114) * (1 - a) + math.log(25) * a), 0, 82 * (1 - a) + 58 * a)


def line(fr, c, P, col, w, dash=None):
    q = [G.pt(c, *p) for p in P]; 
    for i in range(len(q) - 1):
        if q[i] and q[i + 1] and (dash is None or (i // dash) % 2 == 0): 
            if max(abs(v) for v in (*q[i][:2], *q[i + 1][:2])) < 9000: cv2.line(fr, tuple(int(v * 8) for v in q[i][:2]), tuple(int(v * 8) for v in q[i + 1][:2]), col, w, cv2.LINE_AA, 3)


BORDER = [(x, 49.0) for x in np.linspace(-96.0, LON, 160)] + [(LON, y) for y in np.linspace(49.0, TOP, 90)]
ANGLE = [(LON, 49.0), (LON, TOP), (-95.06, 49.358), (-94.98, 49.37), (-94.94, 49.32), (-94.82, 49.30), (-94.69, 48.84), (-94.6, 48.74), (-94.6, 48.5), (-96, 48.5), (-96, 49.0)]


def text(d, x, y, s, f, fill, st=8, anchor='mm', a=255): d.text((x, y), s, font=f, fill=(*fill, a), stroke_width=st, stroke_fill=(8, 14, 24, a), anchor=anchor)


def frame(t):
    c = cam(t); fr = np.ascontiguousarray(G.view(c)); g = np.clip(fr, 0, 255).astype(np.uint8); s = prog(t)
    line(g, c, BORDER, (10, 16, 26), 11, 2); line(g, c, BORDER, (255, 255, 255), 6, 2)
    n = int(np.searchsorted(S, s)); P = [tuple(p) for p in R[:n]] + [at(s)]
    if s > 0: line(g, c, P, (12, 16, 24), 19); line(g, c, P, (255, 92, 40), 12)
    elif t > .15:  # the whole trip flashes once so the strange detour is readable at a glance
        m = int(len(R) * ease((t - .1) / 1.1)) + 2; line(g, c, [tuple(p) for p in R[:m]], (12, 16, 24), 15); line(g, c, [tuple(p) for p in R[:m]], (255, 92, 40), 9)
    im = Image.fromarray(g).convert('RGBA'); sh = Image.new('L', (1, H)); sh.putdata([int(max(0, 150 * (1 - y / 620))) for y in range(H)]); im.paste(Image.new('RGBA', (W, H), (6, 10, 20, 255)), (0, 0), sh.resize((W, H)))
    L = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(L)
    for nm, sub, lo, la, dy in (('WARROAD', 'Minnesota', *R[0], 1), ('ANGLE INLET', 'also Minnesota', *R[-1], -1)):
        q = G.pt(c, lo, la)
        if q and -50 < q[1] < H + 50:
            x, y = q[:2]; d.ellipse((x - 15, y - 15, x + 15, y + 15), fill=(255, 255, 255, 255), outline=(8, 14, 24, 255), width=6); tx = min(max(x, 220), W - 250); yy = y + dy * 74 if dy > 0 else y - 106; text(d, tx, yy, nm, font(46), (255, 255, 255)); text(d, tx, yy + 46, sub, font(32), (255, 211, 78), 6)
    q = G.pt(c, -95.52, 49.20)
    if c['h'] * G.kmpx > 70 and q: text(d, q[0], q[1], 'CANADA', font(64), (255, 255, 255), 9)
    if 0 < s < 1 or t > 11:
        x, y = G.pt(c, *at(s))[:2]; d.ellipse((x - 21, y - 21, x + 21, y + 21), fill=(255, 92, 40, 255), outline=(255, 255, 255, 255), width=7)
    if t < 2.5 or t > 11.9:
        a = int(255 * min(1, max(0, (2.5 - t) / .3) if t < 3 else (t - 11.9) / .35))
        A, Bt = (('SAME STATE.', 'BRING A PASSPORT.') if t < 3 else ('BLAME A BAD MAP', 'FROM 1783'))
        text(d, W / 2, 300, A, font(96), (255, 255, 255), 13, a=a); text(d, W / 2, 408, Bt, font(84), (255, 211, 78), 12, a=a)
    if 2.6 < t < 11.9:
        a = int(255 * min(1, (t - 2.6) / .3, (11.9 - t) / .3)); text(d, W / 2, 290, f'{miles * s:.0f} miles', font(92), (255, 255, 255), 12, a=a)
        inside = CROSS[0] < s < CROSS[-1]; lab, col = (('IN CANADA', (255, 96, 84)) if inside else ('IN MINNESOTA', (255, 211, 78)))
        last = 0 if s < CROSS[0] else CROSS[0] if inside else CROSS[-1]; tc = next(u for u in np.arange(2.2, 12, .02) if prog(u) >= last); z = 1 + .35 * max(0, 1 - (t - tc) / .28) if last else 1
        text(d, W / 2, 400, lab + (' AGAIN' if not inside and last else ''), font(int(62 * z)), col, 10, a=a)
    im.alpha_composite(L); return np.asarray(im.convert('RGB'))


if __name__ == '__main__':
    print('miles', round(miles, 1), 'crossings', CROSS)
    if sys.argv[1] == 'still':
        ts = [float(x) for x in sys.argv[2].split(',')]; cv2.imwrite(f'{D}/s.jpg', cv2.resize(np.hstack([frame(t) for t in ts])[:, :, ::-1], None, fx=.36, fy=.36, interpolation=cv2.INTER_AREA))
    else:
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', '30', '-i', '-', '-c:v', 'libx264', '-crf', '19', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', sys.argv[2]], stdin=subprocess.PIPE)
        for i in range(int(DUR * 30)): p.stdin.write(frame(i / 30).tobytes())
        p.stdin.close(); p.wait()

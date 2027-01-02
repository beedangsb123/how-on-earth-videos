"""example_route3d_047.py (2027-01-02, for 047) - REAL 3-D land with a real road drawing itself. First: python terrain3d.py (setup). Then, from a work folder: still 0.3,3 | go out.mp4 [part nparts] (render 2 parts at once).
Another place: change B, A0, A1, MI, the texts and the three cameras in cam(). Look at stills of every camera move first.
Height AWS Terrain Tiles; picture Sentinel-2 cloudless 2016 by EOX (CC BY 4.0); road (c) OpenStreetMap contributors. Distance shown = 212 miles, National Park Service."""
import json, math, os, sys, subprocess, threading, functools, http.server, urllib.request, io
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import terrain3d as T
D = 'gc'; B = (-112.50, 35.72, -111.28, 36.98); W, H, FOV, DUR = 1080, 1920, 46, 15.0; MI = 212
A0, A1 = (-112.1383, 36.0570), (-112.0526, 36.1990)
FT = '/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'; font = lambda s: ImageFont.truetype(FT, int(s))
if not os.path.exists(f'{D}/info.json'):
    i = T.build(D, *B, 12, 11, exag=2.3, size=2.0, grid=1500, bright=1.5, smooth=.7, sky='#cfe0ee', skyTop='#3f78b8', fog=[2.2, 6.0], ambient=1.5, sun=2.6, sunDir=[-1, .62, .25], fov=FOV)
    u = f'https://routing.openstreetmap.de/routed-car/route/v1/driving/{A0[0]},{A0[1]};{A1[0]},{A1[1]}?overview=full&geometries=geojson'; j = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'HowOnEarth/1.0'}), timeout=60))['routes'][0]
    i['route'] = j['geometry']['coordinates']; i['mi'] = j['distance'] / 1609.344; json.dump(i, open(f'{D}/info.json', 'w'))
I = json.load(open(f'{D}/info.json')); q = json.load(open(f'{D}/scene.json')); hg = np.fromfile(f'{D}/height.f32', np.float32).reshape(q['ny'], q['nx'])
x0, y0 = T._px(B[0], B[3], 0); x1, y1 = T._px(B[2], B[1], 0)
BASE = float(np.percentile(hg, 50))
def P(lon, lat, up=.0):
    x, y = T._px(lon, lat, 0); u, v = (x - x0) / (x1 - x0), (y - y0) / (y1 - y0); gx, gy = u * (q['nx'] - 1), v * (q['ny'] - 1); h = cv2.remap(hg, np.float32([[gx]]), np.float32([[gy]]), cv2.INTER_LINEAR)[0, 0]; return np.array([(u - .5) * q['sx'], h + up, (v - .5) * q['sy']])
R = np.array(I['route']); k = np.hypot(np.diff(R[:, 0]) * .807, np.diff(R[:, 1])); S = np.r_[0, np.cumsum(k)] / k.sum(); ss = np.linspace(0, 1, 2400); RR = np.stack([np.interp(ss, S, R[:, i]) for i in (0, 1)], 1)
RP = np.array([P(a, b, .0022) for a, b in RR]); a, b = P(*A0), P(*A1); u = np.linspace(0, 1, 160)[:, None]; ARC = a * (1 - u) + b * u + np.array([0, .085, 0]) * (4 * u * (1 - u))
json.dump(dict(q, w=W, h=H, route=RP.ravel().tolist(), arc=ARC.ravel().tolist(), lw=13), open(f'{D}/scene.json', 'w'))
ease = lambda v: (lambda v: v * v * v * (v * (v * 6 - 15) + 10))(min(1, max(0, v))); lerp = lambda a, b, t: np.asarray(a, float) * (1 - t) + np.asarray(b, float) * t
T0, T1 = 2.9, 11.6
prog = lambda t: (lambda v: v if v < 0 else v)(min(1, max(0, (t - T0) / (T1 - T0)))) ** 1.0
pr = lambda t: (lambda v: v * v * (3 - 2 * v))(prog(t))
SM = np.stack([np.convolve(np.pad(RP[:, i], 300, 'edge'), np.hanning(601) / np.hanning(601).sum(), 'valid') for i in range(3)], 1)
MID = (a + b) / 2
def cam(t):
    o = -.10 * t; p0 = MID + np.array([-.20 - .02 * t, .25 + .012 * t, .46 - .02 * t]); l0 = MID + np.array([.0, -.02, -.03])                      # opening: both rims, low, slow push
    f = SM[int(pr(t) * 2399)]; p1 = f + np.array([-.16, .46, .50]); l1 = f + np.array([.03, -.04, -.05])                                      # follow the road
    e = np.array([(RP[:, 0].min() + RP[:, 0].max()) / 2, BASE, (RP[:, 2].min() + RP[:, 2].max()) / 2 - .17]); p2 = e + np.array([-.05 + .02 * (t - 12), 3.02 - .03 * (t - 12), 1.5]); l2 = e                        # whole detour
    w1, w2 = ease((t - 2.5) / 2.0), ease((t - 10.4) / 2.2); return lerp(lerp(p0, p1, w1), p2, w2), lerp(lerp(l0, l1, w1), l2, w2)
def proj(c, v):
    p, l = c; f = (l - p) / np.linalg.norm(l - p); r = np.cross(f, [0, 1, 0]); r /= np.linalg.norm(r); up = np.cross(r, f); d = v - p; z = d @ f; k = H / 2 / math.tan(math.radians(FOV / 2)); return (W / 2 + k * (d @ r) / z, H / 2 - k * (d @ up) / z) if z > .01 else None
def text(d, x, y, s, f, fill, st=10, a=255): d.text((x, y), s, font=f, fill=(*fill, int(a)), stroke_width=st, stroke_fill=(20, 12, 8, int(a)), anchor='mm')
WH, YE, OR = (255, 255, 255), (255, 211, 78), (255, 92, 40)
def pop(t, t0): v = (t - t0) / .22; return 0 if v <= 0 else 1 + .3 * max(0, 1 - v)
def over(im, t):
    c = cam(t); s = pr(t); im = im.convert('RGBA'); sh = Image.new('L', (1, H)); sh.putdata([int(max(0, 120 * (1 - y / 640))) for y in range(H)]); im.paste(Image.new('RGBA', (W, H), (14, 16, 26, 255)), (0, 0), sh.resize((W, H))); L = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(L)
    near = t < 3.6 or t > 11.2
    for nm, v, t_on in (('SOUTH RIM', a, 0), ('NORTH RIM', b, 0)):
        z = proj(c, v)
        if z and -80 < z[0] < W + 80 and (430 if t < 3 else 600) < z[1] < 1750:
            x, y = z; yy = y + 74 if nm[0] == 'S' else y - 74; d.ellipse((x - 17, y - 17, x + 17, y + 17), fill=(*WH, 255), outline=(20, 12, 8, 255), width=7); text(d, min(max(x, 190), W - 190), yy, nm, font(50), WH)
    if 0 < s < 1:
        z = proj(c, RP[int(s * 2399)])
        if z: x, y = z; d.ellipse((x - 23, y - 23, x + 23, y + 23), fill=(*OR, 255), outline=(*WH, 255), width=8)
    if t < 3.0:
        al = 255 * min(1, (3.0 - t) / .25); text(d, W / 2, 290, '10 MILES ACROSS.', font(104), WH, 14, al); z = pop(t, 1.15)
        if z: text(d, W / 2, 412, '212 MILES TO DRIVE.', font(88 * z), YE, 13, al)
    elif t < 11.9:
        al = 255 * min(1, (t - 3.0) / .25, (11.9 - t) / .25); text(d, W / 2, 300, f'{MI * s:.0f} miles', font(112), WH, 14, al); text(d, W / 2, 408, 'and still not across', font(54), YE, 9, al) if s < .97 else text(d, W / 2, 408, 'made it', font(54), YE, 9, al)
    else:
        al = 255 * min(1, (t - 11.9) / .25); text(d, W / 2, 290, '4½ HOURS', font(118), WH, 14, al); z = pop(t, 12.7)
        if z: text(d, W / 2, 412, 'to get 10 miles away', font(70 * z), YE, 11, al)
    im.alpha_composite(L); return np.asarray(im.convert('RGB'))
def frames(ts):
    for f in ('route3d.html', 'node_modules'):
        if not os.path.exists(f'{D}/{f}'): os.symlink(os.path.join(HERE, f), f'{D}/{f}')
    class Q(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Q, directory=os.path.abspath(D))); threading.Thread(target=srv.serve_forever, daemon=True).start()
    st = []
    for t in ts: p, l = cam(t); st.append(dict(pos=p.tolist(), look=l.tolist(), s=pr(t), arc=ease((t + .05) / .9), arcA=max(0., min(1., (3.6 - t) / .5)) if t < 11 else min(1., max(0., (t - 12.5) / .4))))
    js = """const {chromium}=require('playwright-core');(async()=>{const b=await chromium.launch({executablePath:process.env.CHROME||'/usr/bin/google-chrome',args:['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage({viewport:{width:%d,height:%d}});p.on('pageerror',e=>console.error(e.message));p.on('console',m=>{if(m.type()=='error')console.error(m.text())});await p.goto('http://127.0.0.1:%d/route3d.html');await p.waitForFunction('window.ready',null,{timeout:180000});
for(const f of %s){const u=Buffer.from((await p.evaluate(f=>window.draw(f),f)).slice(23),'base64');const h=Buffer.alloc(4);h.writeUInt32LE(u.length);process.stdout.write(h);if(!process.stdout.write(u))await new Promise(r=>process.stdout.once('drain',r));}await b.close();})().catch(e=>{console.error(e);process.exit(1)});""" % (W, H, srv.server_address[1], json.dumps(st))
    open(f'{D}/_{os.getpid()}.js', 'w').write(js); n = subprocess.Popen(['node', f'{D}/_{os.getpid()}.js'], stdout=subprocess.PIPE)
    for t in ts:
        h = n.stdout.read(4); assert len(h) == 4, 'browser stopped'; yield over(Image.open(io.BytesIO(n.stdout.read(int.from_bytes(h, 'little')))), t)
    n.wait(); srv.shutdown()
if __name__ == '__main__':
    print('road', I['mi'], 'metres', I['min_m'], I['max_m'])
    if sys.argv[1] == 'still': cv2.imwrite(f'{D}/s.jpg', cv2.resize(np.hstack(list(frames([float(x) for x in sys.argv[2].split(',')])))[:, :, ::-1], None, fx=.36, fy=.36, interpolation=cv2.INTER_AREA))
    else:
        k, n = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (0, 1); F = int(DUR * 30); ts = [i / 30 for i in range(F * k // n, F * (k + 1) // n)]
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p', sys.argv[2]], stdin=subprocess.PIPE)
        for f in frames(ts): p.stdin.write(f.tobytes())
        p.stdin.close(); p.wait()

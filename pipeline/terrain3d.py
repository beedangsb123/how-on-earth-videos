"""terrain3d.py - fly a camera over any REAL place on Earth in 3-D, and raise or drain its water. Free, no credits, no Google Earth.
Height: AWS Terrain Tiles (SRTM / ETOPO1 / NOAA and others, incl. sea and lake floors). Picture: Sentinel-2 cloudless 2016 by EOX (CC BY 4.0).
  ONLY the 2016 and 2017 layers are CC BY; 2018 and later are non-commercial, never use them. Google Earth Studio is not licensed for commercial use: do not use it.
CREDIT (caption + on-screen tag): "Sentinel-2 cloudless by EOX (Contains modified Copernicus Sentinel data 2016), CC BY 4.0" and "Terrain: AWS Terrain Tiles".
  sat="blue" uses NASA Blue Marble instead (public domain, no cloud stripes): best for areas wider than ~150 km (zsat max 8). sat="eox" for smaller places. Credit NASA Earth Observatory.
WARNING: AWS terrain has NO real floor for many lakes (Superior is a flat plate at 179 m). Check min_m that build() prints against the known depth; use dem_file=great_lake(...) or say the floor is not shown. Never invent one.
Height is exaggerated (exag): put a small "height x48" style tag on screen, and say the drained-floor colour is ours. First: python terrain3d.py (= setup). Speed: about 0.65 frames/s, so 7 s of video = 5-6 min; test with frames=[...] stills first.
Example: example_terrain_044.py (Lake Superior draining).
  build(dir, lon0, lat0, lon1, lat1, exag=…, water=…) then render(dir, out.mp4, keys, secs). World units: the box is `size` wide, centred on 0,0; x east, z south, y up."""
import io, json, math, os, subprocess, sys, threading, http.server, functools, base64, concurrent.futures as cf, urllib.request, time
import cv2, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
BLUE = "https://gibs.earthdata.nasa.gov/wmts/epsg3857/best/BlueMarble_NextGeneration/default/2004-07-01/GoogleMapsCompatible_Level8/{z}/{y}/{x}.jpeg"
SAT = "https://tiles.maps.eox.at/wmts/1.0.0/s2cloudless_3857/default/g/{z}/{y}/{x}.jpg"; DEM = "https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png"


def setup():
    """First use in a fresh workspace: gets three.js + playwright-core (npm, free) and rasterio next to this file. Not committed."""
    if not os.path.isdir(f"{HERE}/node_modules/three"): subprocess.run(["npm", "i", "--silent", "--no-save", "--prefix", HERE, "three@0.180", "playwright-core"], check=True)
    try: import rasterio  # noqa
    except ImportError: subprocess.run([sys.executable, "-m", "pip", "install", "-q", "--break-system-packages", "rasterio"], check=True)


def great_lake(name, d):
    """NOAA measured lake floor (public domain in the US). name = superior|michigan|huron|erie|ontario -> geotiff path. Heights are relative to the lake's own low water."""
    os.makedirs(d, exist_ok=True); tif = f"{d}/{name}_lld/{name}_lld.tif"
    if not os.path.exists(tif):
        subprocess.run(["curl", "-sfL", "-o", f"{d}/{name}.tgz", f"https://www.ngdc.noaa.gov/mgg/greatlakes/{name}/data/geotiff/{name}_lld.geotiff.tar.gz"], check=True); subprocess.run(["tar", "xzf", f"{d}/{name}.tgz", "-C", d, "--no-same-owner"], check=True)
    return tif


def _get(url):
    for k in range(5):
        try: return cv2.imdecode(np.frombuffer(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "HowOnEarth/1.0"}), timeout=40).read(), np.uint8), cv2.IMREAD_COLOR)
        except Exception as e: err = e; time.sleep(1.5 * (k + 1))
    raise RuntimeError(f"{url}: {err}")


def _px(lon, lat, z): n = 256 * 2 ** z; return (lon + 180) / 360 * n, (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n


def mosaic(tpl, lon0, lat0, lon1, lat1, z):
    x0, y0 = _px(lon0, lat1, z); x1, y1 = _px(lon1, lat0, z); X, Y = range(int(x0 // 256), int(x1 // 256) + 1), range(int(y0 // 256), int(y1 // 256) + 1)
    if len(X) * len(Y) > 400: raise ValueError(f"{len(X) * len(Y)} tiles: lower the zoom")
    im = np.zeros((len(Y) * 256, len(X) * 256, 3), np.uint8)
    with cf.ThreadPoolExecutor(8) as ex:
        for (i, j), t in zip([(i, j) for j in range(len(Y)) for i in range(len(X))], ex.map(lambda q: _get(tpl.format(z=z, x=q[0], y=q[1])), [(x, y) for y in Y for x in X])): im[j * 256:j * 256 + 256, i * 256:i * 256 + 256] = t
    ox, oy = X[0] * 256, Y[0] * 256; return im[int(y0 - oy):int(y1 - oy), int(x0 - ox):int(x1 - ox)]


def build(d, lon0, lat0, lon1, lat1, zsat, zdem, exag=1.0, size=2.0, lake=None, bed=None, grid=720, sat="eox", dem_file=None, bright=1.0, smooth=1.0, **scene):
    """lake=(surface_m, seed_lon, seed_lat): makes a water sheet for that lake only. bed=(shallow BGR, deep BGR): colours the drained floor (satellites can't see it)."""
    os.makedirs(d, exist_ok=True); sat = mosaic(BLUE if sat == "blue" else SAT, lon0, lat0, lon1, lat1, zsat); r = mosaic(DEM, lon0, lat0, lon1, lat1, zdem).astype(np.float32)
    h = r[..., 2] * 256 + r[..., 1] + r[..., 0] / 256 - 32768
    if dem_file:  # (geotiff in degrees, metres to add): a better measured grid, e.g. NOAA Great Lakes bathymetry
        import rasterio
        with rasterio.open(dem_file[0]) as R: G = R.read(1).astype(np.float32); T = R.transform
        H_, W_ = h.shape; X0, Y0 = _px(lon0, lat1, zdem); N = 256 * 2 ** zdem
        lon = (X0 + np.arange(W_) + .5) / N * 360 - 180; lat = np.degrees(np.arctan(np.sinh(math.pi * (1 - 2 * (Y0 + np.arange(H_) + .5) / N))))
        mx, my = np.meshgrid(((lon - T.c) / T.a - .5).astype(np.float32), ((lat - T.f) / T.e - .5).astype(np.float32)); bad = (G < -9000).astype(np.float32); G[G < -9000] = 0
        G = cv2.GaussianBlur(G, (0, 0), 1.2); g = cv2.remap(G, mx, my, cv2.INTER_LINEAR); b = cv2.remap(bad, mx, my, cv2.INTER_LINEAR, borderValue=1)
        h = np.where(b > .001, h, g + dem_file[1]).astype(np.float32)
    asp = h.shape[0] / h.shape[1]; km = 111.32 * math.cos(math.radians((lat0 + lat1) / 2)) * (lon1 - lon0); u = size / km / 1000 * exag  # metres -> world units
    nx = grid; ny = int(grid * asp); sat = cv2.resize(sat, (4096, int(4096 * asp)), interpolation=cv2.INTER_CUBIC); sat = np.clip(255 * (sat / 255.) ** (1 / bright), 0, 255).astype(np.uint8); base = 0
    if lake:
        lvl, slon, slat = lake; base = lvl; m = (h < lvl - .5).astype(np.uint8); n, lab = cv2.connectedComponents(m)
        sx, sy = _px(slon, slat, zdem); x0, y0 = _px(lon0, lat1, zdem); w = (lab == lab[int(sy - y0), int(sx - x0)]).astype(np.uint8) * 255
        cv2.imwrite(f"{d}/mask.png", cv2.resize(cv2.dilate(w, np.ones((3, 3), np.uint8)), (2048, int(2048 * asp)), interpolation=cv2.INTER_LINEAR))
        if bed:
            H = cv2.resize(h, (sat.shape[1], sat.shape[0]), interpolation=cv2.INTER_CUBIC); W_ = cv2.GaussianBlur(cv2.resize(w, (sat.shape[1], sat.shape[0])), (0, 0), 3)[..., None] / 255.
            k = np.clip((lvl - H) / max(1, np.percentile(lvl - h[w > 0], 98)), 0, 1)[..., None] ** .8; rng = np.random.default_rng(3); tex = sum(cv2.resize(rng.normal(0, 1, (sat.shape[0] // s, sat.shape[1] // s)).astype(np.float32), (sat.shape[1], sat.shape[0]), interpolation=cv2.INTER_CUBIC) * a for s, a in ((3, 5), (12, 5), (60, 6)))[..., None]
            sat = np.clip(sat * (1 - W_) + (np.array(bed[0]) * (1 - k) + np.array(bed[1]) * k + tex) * W_, 0, 255).astype(np.uint8)
    cv2.imwrite(f"{d}/color.jpg", sat, [1, 93]); hh = cv2.resize(cv2.GaussianBlur(h, (0, 0), smooth), (nx, ny), interpolation=cv2.INTER_AREA); ((hh - base) * u).astype(np.float32).tofile(f"{d}/height.f32")
    json.dump(dict(w=1080, h=1920, nx=nx, ny=ny, sx=size, sy=size * asp, water=bool(lake), **scene), open(f"{d}/scene.json", "w")); return dict(unit_per_m=u, km=km, min_m=float(h.min()), max_m=float(h.max()), aspect=asp)


def render(d, out, keys, secs, fps=30, frames=None, w=1080, h=1920):
    """keys = [{t:0..1, pos:[x,y,z], look:[x,y,z], water:y}]. frames=[t,...] writes stills instead (use this first)."""
    q = json.load(open(f"{d}/scene.json")); q.update(keys=keys, w=w, h=h); json.dump(q, open(f"{d}/scene.json", "w"))
    for f in ("terrain3d.html", "node_modules"):
        if not os.path.exists(f"{d}/{f}"): os.symlink(os.path.join(HERE, f), f"{d}/{f}")
    class Q(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Q, directory=os.path.abspath(d))); threading.Thread(target=srv.serve_forever, daemon=True).start()
    n = int(secs * fps); ts = frames or [i / (n - 1) for i in range(n)]
    js = """const {chromium}=require('playwright-core');(async()=>{const b=await chromium.launch({executablePath:process.env.CHROME||'/usr/bin/google-chrome',args:['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage({viewport:{width:%d,height:%d}});p.on('pageerror',e=>console.error(e.message));p.on('console',m=>{if(m.type()=='error')console.error(m.text())});await p.goto('http://127.0.0.1:%d/terrain3d.html');await p.waitForFunction('window.ready',null,{timeout:120000});
for(const t of %s){const u=await p.evaluate(([t,s])=>window.draw(t,s),[t,t*%f]);const ok=process.stdout.write(Buffer.from(u.slice(23),'base64'));if(!ok)await new Promise(r=>process.stdout.once('drain',r));}
await b.close();})().catch(e=>{console.error(e);process.exit(1)});""" % (w, h, srv.server_address[1], json.dumps(ts), secs)
    node = subprocess.Popen(["node", "-e", js], stdout=subprocess.PIPE, cwd=HERE)
    tail = [out] if frames else ["-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "17", "-preset", "fast", out]
    ff = subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-c:v", "mjpeg", "-r", str(fps), "-i", "-"] + tail, stdin=node.stdout); srv.shutdown()
    if node.wait() or ff.returncode: raise RuntimeError("render failed")


if __name__ == "__main__": setup()

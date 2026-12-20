"""pacmap.py (added 2026-12-20, video 033 WHAT IF #4 "pull the plug on the Pacific") — seamap.py generalised:
any zoom level, any box (also ACROSS the date line: give lon0 < lon1 in 0..360, e.g. 100 -> 295 for the whole Pacific),
and ONE drainable basin chosen by a lon/lat polygon (everything else stays Blue-Marble sea). Real data only:
NASA GIBS Blue Marble land colour + AWS/Tilezen "terrarium" sea-floor heights (ETOPO1 / GMRT / SRTM), shaded.
  python pacmap.py tiles <wd> Z lon0 lon1 latTop latBottom      (downloads + stitches dem.npy and bm.png)
  python pacmap.py build <wd> [poly.json]                        (layers.npz; poly = [[lon,lat],...] basin outline, lon 0..360)
  m = PacMap(wd); a = m.frame((lon, lat, h_px), level_m, t); m.xy(lon, lat) -> screen
Credit line: "Map: NASA Blue Marble + NOAA ETOPO1 sea floor (Tilezen)"."""
import math, os, sys, json, subprocess, io, concurrent.futures as cf
import numpy as np
from PIL import Image
W, H = 1080, 1920


def _my(lat, N): return (1 - math.log(math.tan(math.radians(lat)) + 1 / math.cos(math.radians(lat))) / math.pi) / 2 * N


class Grid:
    def __init__(self, Z, lon0, lon1, top, bot):
        self.Z, self.N, self.lon0, self.lon1 = Z, 2 ** Z, lon0, lon1
        self.X0 = int((lon0 + 180) / 360 * self.N); self.X1 = int((lon1 + 180) / 360 * self.N)      # unwrapped tile columns
        self.Y0, self.Y1 = int(_my(top, self.N)), int(_my(bot, self.N))

    def px(self, lon, lat):
        lon = lon % 360
        if lon < self.lon0 - 1e-9: lon += 360
        return ((lon + 180) / 360 * self.N - self.X0) * 256, (_my(lat, self.N) - self.Y0) * 256


def tiles(wd, Z, lon0, lon1, top, bot):
    os.makedirs(wd, exist_ok=True); g = Grid(int(Z), float(lon0), float(lon1), float(top), float(bot)); json.dump([int(Z), float(lon0), float(lon1), float(top), float(bot)], open(f"{wd}/grid.json", "w"))
    def get(k, xu, y):
        x = xu % g.N
        u = (f"https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{g.Z}/{x}/{y}.png" if k == "dem" else
             f"https://gibs.earthdata.nasa.gov/wmts/epsg3857/best/BlueMarble_NextGeneration/default/2004-08/GoogleMapsCompatible_Level8/{g.Z}/{y}/{x}.jpeg")
        for _ in range(5):
            d = subprocess.run(["curl", "-sf", "-m", "40", u], capture_output=True).stdout
            if d: return k, xu, y, d
        raise RuntimeError("tile failed " + u)
    out = {k: Image.new("RGB", ((g.X1 - g.X0 + 1) * 256, (g.Y1 - g.Y0 + 1) * 256)) for k in ("dem", "bm")}
    jobs = [(k, x, y) for k in out for x in range(g.X0, g.X1 + 1) for y in range(g.Y0, g.Y1 + 1)]
    print("tiles", len(jobs))
    with cf.ThreadPoolExecutor(16) as ex:
        for k, x, y, d in ex.map(lambda j: get(*j), jobs):
            out[k].paste(Image.open(io.BytesIO(d)).convert("RGB"), ((x - g.X0) * 256, (y - g.Y0) * 256))
    a = np.asarray(out["dem"], np.float32); np.save(f"{wd}/dem.npy", (a[..., 0] * 256 + a[..., 1] + a[..., 2] / 256 - 32768).astype(np.float32))
    out["bm"].save(f"{wd}/bm.png"); print("size", out["bm"].size)


def _ramp(v, stops):
    xs = [s[0] for s in stops]; return np.stack([np.interp(v, xs, [s[1][j] for s in stops]) for j in range(3)], -1).astype(np.float32)


def build(wd, poly=None):
    from scipy import ndimage as nd
    from PIL import ImageDraw
    g = Grid(*json.load(open(f"{wd}/grid.json")))
    z = np.load(f"{wd}/dem.npy"); bm = np.asarray(Image.open(f"{wd}/bm.png").convert("RGB"), np.float32)
    if poly:
        P = json.load(open(poly)); im = Image.new("L", (z.shape[1], z.shape[0]), 0)
        ImageDraw.Draw(im).polygon([g.px(lo, la) for lo, la in P], fill=255); basin = (np.asarray(im) > 0) & (z < 0)
    else: basin = z < 0
    gy, gx = np.gradient(nd.gaussian_filter(z, 1.0)); sh = np.clip((gx * 0.6 + gy * 0.8) / 130, -1, 1)
    land = np.clip((bm * 1.25 + 12) * (1 + 0.45 * sh)[..., None], 0, 255)
    rng = np.random.default_rng(2); gr = nd.gaussian_filter(rng.standard_normal(z.shape), 1.2); gr /= gr.std()
    floor = _ramp(z, [(-11000, (92, 50, 44)), (-7000, (140, 84, 62)), (-5500, (214, 196, 168)), (-4200, (240, 232, 214)), (-2600, (236, 222, 192)),
                      (-1500, (210, 172, 118)), (-200, (186, 140, 88)), (0, (170, 124, 78))])
    floor = np.clip(floor * (1 + 0.85 * sh)[..., None] + (gr * 5)[..., None], 0, 255)
    dry = np.where(basin[..., None], floor, land)
    np.savez(f"{wd}/layers.npz", dry=dry.astype(np.uint8), z=np.clip(z, -11500, 6000).astype(np.float32), b=(basin * 255).astype(np.uint8))
    print("basin px", int(basin.sum()), "deepest", float(z[basin].min()) if basin.any() else 0)


class PacMap:
    def __init__(self, wd):
        self.g = Grid(*json.load(open(f"{wd}/grid.json"))); d = np.load(f"{wd}/layers.npz")
        self.dry = Image.fromarray(d["dry"]); self.z = Image.fromarray(d["z"]); self.b = Image.fromarray(d["b"]); self.v = (0, 0, 1); self.size = self.dry.size

    def xy(self, lon, lat):
        x, y = self.g.px(lon, lat); cx, cy, s = self.v; return W / 2 + (x - cx) * s, H / 2 + (y - cy) * s

    def frame(self, view, level=0.0, t=0.0, foam=True):
        lon, lat, h = view; x, y = self.g.px(lon, lat); h = min(h, self.size[1] - 2); w = h * W / H
        x = min(max(x, w / 2), self.size[0] - w / 2); y = min(max(y, h / 2), self.size[1] - h / 2); self.v = (x, y, H / h)
        b = (x - w / 2, y - h / 2, x + w / 2, y + h / 2)
        a = np.asarray(self.dry.resize((W, H), Image.BICUBIC, box=b), np.float32); z = np.asarray(self.z.resize((W, H), Image.BICUBIC, box=b))
        k = np.asarray(self.b.resize((W, H), Image.BILINEAR, box=b), np.float32) / 255
        yy, xx = np.mgrid[0:H, 0:W]; rip = 3.5 * np.sin(xx / 23 + t * 1.7 + np.sin(yy / 41)) * np.sin(yy / 17 - t * 1.3)
        dep = level - z; al = k * np.clip(dep / 40 + 0.5, 0, 1)
        col = _ramp(dep, [(0, (120, 222, 214)), (150, (52, 176, 196)), (1200, (20, 112, 168)), (3500, (12, 66, 130)), (8000, (8, 36, 88))]) + rip[..., None]
        a = a * (1 - al[..., None]) + col * al[..., None]
        if foam and level < -5:
            fm = k * np.exp(-(dep / 30) ** 2) * 0.6; a = a * (1 - fm[..., None]) + 250 * fm[..., None]
        return a


if __name__ == "__main__":
    if sys.argv[1] == "tiles": tiles(sys.argv[2], *sys.argv[3:8])
    else: build(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)

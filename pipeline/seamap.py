"""seamap.py (added 2026-12-16, video 029) — a REAL map whose sea level can be moved: NASA Blue Marble land colours + the
real sea floor (AWS/Tilezen "terrarium" elevation tiles: ETOPO1 / GMRT / EU-DEM), shaded, with the water drawn on top at any level.
Not CGI scenery: every pixel is measured height + satellite colour. Reuse for "what if" videos (drain the Pacific, ice ages...).
build(workdir): needs dem.npy (metres) + bm.png from tiles(); makes layers.npz (dry floor, land, masks) once.
SeaMap.frame(view, west, east): view = (lon, lat, height_in_map_px); west/east = level in metres (0 = today). xy(lon, lat) -> screen.
usage: python seamap.py tiles|build <workdir>     Credit line: "Map: NASA Blue Marble + NOAA ETOPO1 via Tilezen"."""
import math, os, sys, subprocess, io, concurrent.futures as cf
import numpy as np
from PIL import Image
Z = 7; N = 2 ** Z; BOX = (-11, 38.5, 48.5, 27)      # lon0, lon1, lat top, lat bottom (Mediterranean)
W, H = 1080, 1920


def mx(lon): return (lon + 180) / 360 * N
def my(lat): return (1 - math.log(math.tan(math.radians(lat)) + 1 / math.cos(math.radians(lat))) / math.pi) / 2 * N


X0, X1, Y0, Y1 = int(mx(BOX[0])), int(mx(BOX[1])), int(my(BOX[2])), int(my(BOX[3]))
def px(lon, lat): return (mx(lon) - X0) * 256, (my(lat) - Y0) * 256


def tiles(wd):
    def get(k, x, y):
        u = (f"https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{Z}/{x}/{y}.png" if k == "dem" else
             f"https://gibs.earthdata.nasa.gov/wmts/epsg3857/best/BlueMarble_NextGeneration/default/2004-08/GoogleMapsCompatible_Level8/{Z}/{y}/{x}.jpeg")
        for _ in range(4):
            d = subprocess.run(["curl", "-sf", "-m", "40", u], capture_output=True).stdout
            if d: return k, x, y, d
        raise RuntimeError("tile failed " + u)
    out = {k: Image.new("RGB", ((X1 - X0 + 1) * 256, (Y1 - Y0 + 1) * 256)) for k in ("dem", "bm")}
    with cf.ThreadPoolExecutor(16) as ex:
        for k, x, y, d in ex.map(lambda j: get(*j), [(k, x, y) for k in out for x in range(X0, X1 + 1) for y in range(Y0, Y1 + 1)]):
            out[k].paste(Image.open(io.BytesIO(d)).convert("RGB"), ((x - X0) * 256, (y - Y0) * 256))
    a = np.asarray(out["dem"], np.float32); np.save(f"{wd}/dem.npy", a[..., 0] * 256 + a[..., 1] + a[..., 2] / 256 - 32768)
    out["bm"].save(f"{wd}/bm.png")


def _ramp(v, stops):
    xs = [s[0] for s in stops]; return np.stack([np.interp(v, xs, [s[1][j] for s in stops]) for j in range(3)], -1).astype(np.float32)


def build(wd):
    from scipy import ndimage as nd
    z = np.load(f"{wd}/dem.npy"); bm = np.asarray(Image.open(f"{wd}/bm.png").convert("RGB"), np.float32)
    sea = z < 0; bar = np.zeros_like(z, np.uint8)
    def cut(a, b, g, w=5):          # barrier line (lon, lat) -> (lon, lat)
        (xa, ya), (xb, yb) = px(*a), px(*b); n = int(max(abs(xa - xb), abs(ya - yb))) * 2 + 2
        for k in range(n): x = int(xa + (xb - xa) * k / n); y = int(ya + (yb - ya) * k / n); sea[y - w // 2:y + w // 2 + 1, x - w // 2:x + w // 2 + 1] = False; bar[y - w // 2:y + w // 2 + 1, x - w // 2:x + w // 2 + 1] = g   # g: basin that gets the barrier pixels back
    cut((-5.6, 36.35), (-5.6, 35.6), 1); cut((26.15, 39.9), (26.15, 40.2), 2); cut((26.7, 40.7), (26.7, 40.2), 2)      # Gibraltar, Dardanelles
    cut((10.9, 36.95), (12.55, 37.95), 2); cut((15.45, 38.3), (15.8, 38.2), 2)                                  # Sicily sill, Messina
    lab, _ = nd.label(sea)
    at = lambda lon, lat: lab[int(px(lon, lat)[1]), int(px(lon, lat)[0])]
    west = np.isin(lab, [at(5, 39), at(12, 40)]); east = np.isin(lab, [at(18, 35), at(16, 42), at(25, 38), at(30, 33.5)])
    ocean = np.isin(lab, [at(-9.8, 37), at(34, 43), at(28, 40.8), at(-5, 45), at(35, 27.8)])
    close = lambda m: nd.binary_closing(m, iterations=5) & (z < 0)      # swallow the barrier pixels again
    west = close(west) | ((bar == 1) & (z < 0)); east = (close(east) | ((bar == 2) & (z < 0))) & ~west; ocean = close(ocean) & ~west & ~east
    print("west", west.sum(), "east", east.sum(), "ocean", ocean.sum())
    gy, gx = np.gradient(nd.gaussian_filter(z, 1.0)); sh = np.clip((gx * 0.6 + gy * 0.8) / 130, -1, 1)
    land = np.clip((bm * 1.28 + 14) * (1 + 0.45 * sh)[..., None], 0, 255)
    rng = np.random.default_rng(2); gr = nd.gaussian_filter(rng.standard_normal(z.shape), 1.2); gr /= gr.std()
    floor = _ramp(z, [(-4200, (250, 246, 236)), (-2600, (247, 241, 226)), (-2200, (232, 214, 178)), (-1200, (196, 152, 98)), (-200, (182, 132, 82)), (0, (170, 124, 78))])
    floor = np.clip(floor * (1 + 0.75 * sh)[..., None] + (gr * 5)[..., None], 0, 255)
    med = west | east
    dry = np.where(med[..., None], floor, land)
    np.savez(f"{wd}/layers.npz", dry=dry.astype(np.uint8), z=np.clip(z, -5200, 4000).astype(np.float32),
             w=(west * 255).astype(np.uint8), e=(east * 255).astype(np.uint8), o=(ocean * 255).astype(np.uint8))


class SeaMap:
    def __init__(self, wd):
        d = np.load(f"{wd}/layers.npz"); self.dry = Image.fromarray(d["dry"]); self.z = Image.fromarray(d["z"])
        self.m = [Image.fromarray(d[k]) for k in "weo"]; self.v = (0, 0, 1); self.size = self.dry.size

    def xy(self, lon, lat):
        x, y = px(lon, lat); cx, cy, s = self.v; return W / 2 + (x - cx) * s, H / 2 + (y - cy) * s

    def frame(self, view, west=0.0, east=0.0, t=0.0):
        lon, lat, h = view; x, y = px(lon, lat); h = min(h, self.size[1] - 2); w = h * W / H
        x = min(max(x, w / 2), self.size[0] - w / 2); y = min(max(y, h / 2), self.size[1] - h / 2); self.v = (x, y, H / h)
        b = (x - w / 2, y - h / 2, x + w / 2, y + h / 2)
        a = np.asarray(self.dry.resize((W, H), Image.BICUBIC, box=b), np.float32); z = np.asarray(self.z.resize((W, H), Image.BICUBIC, box=b))
        yy, xx = np.mgrid[0:H, 0:W]; rip = 3.5 * np.sin(xx / 23 + t * 1.7 + np.sin(yy / 41)) * np.sin(yy / 17 - t * 1.3)
        for m, lv in zip(self.m, (west, east, 0.0)):
            k = np.asarray(m.resize((W, H), Image.BILINEAR, box=b), np.float32) / 255
            dep = lv - z; al = k * np.clip(dep / 25 + 0.5, 0, 1)
            col = _ramp(dep, [(0, (120, 222, 214)), (120, (52, 176, 196)), (900, (20, 112, 168)), (2600, (12, 66, 130)), (4500, (9, 44, 100))]) + rip[..., None]
            a = a * (1 - al[..., None]) + col * al[..., None]
            foam = k * np.exp(-(dep / 22) ** 2) * (0.0 if lv == 0 else 0.6); a = a * (1 - foam[..., None]) + 250 * foam[..., None]
        return a


if __name__ == "__main__": {"tiles": tiles, "build": build}[sys.argv[1]](sys.argv[2])

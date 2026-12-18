"""icemap.py (added 2026-12-18, video 031 WHAT IF #3) — a REAL map of Antarctica with its ice "coat" that can come off.
Top layer: NASA Blue Marble (GIBS, EPSG:3031 polar stereographic) = what the ice looks like from space.
Under it: Bedmap3 (British Antarctic Survey / SCAR, 2025, 500 m grid) = the measured rock under the ice, shaded + coloured by
height. Same projection (EPSG:3031) for both, so a wipe from one to the other is honest: every pixel is satellite colour or a
measured height. Not CGI scenery. Credit line: "Map: Bedmap3 (BAS/SCAR) + NASA Blue Marble · no meltwater drawn".
Data: bm3_bed.tif + bm3_surface.tif from ramadda.data.bas.ac.uk (Bedmap3 gridding products, ~360 MB each; not in the repo).
usage: python icemap.py tiles <wd>   (GIBS level-3 tiles -> bm.png, 1 km/px)
       python icemap.py build <wd>   (needs <wd>/bm3/bm3_bed.tif + bm3_surface.tif -> ice_layers.npz)
In a render: M = IceMap(wd); a = M.frame((x_km, y_km, height_km), peel=0..1, t=...); M.xy_ll(lat, lon) -> screen px.
Reuse: any "what's under the ice" topic (Greenland needs EPSG:3413 GIBS + BedMachine Greenland)."""
import math, os, sys, subprocess, io, concurrent.futures as cf
import numpy as np
from PIL import Image

W, H = 1080, 1920
RES = 1000.0                  # metres per map pixel
HALF = 3333500.0              # map covers -HALF..HALF (EPSG:3031 metres) = the Bedmap3 grid edges
NPX = int(round(2 * HALF / RES))     # 6667
_TR = None


def ll2xy(lat, lon):
    """lat/lon -> EPSG:3031 metres (pyproj)"""
    global _TR
    if _TR is None:
        from pyproj import Transformer
        _TR = Transformer.from_crs("EPSG:4326", "EPSG:3031", always_xy=True)
    return _TR.transform(lon, lat)


def m2px(x, y): return (x + HALF) / RES, (HALF - y) / RES


def tiles(wd):
    Z, TS = 3, 512                      # level 3: 1024 m/px, 512 px tiles, origin (-4194304, 4194304)
    res = 8192.0 / (2 ** Z); span = TS * res; org = 4194304.0
    i0, i1 = int((org - HALF) // span), int((org + HALF) // span)
    def get(r, cidx):
        u = f"https://gibs.earthdata.nasa.gov/wmts/epsg3031/best/BlueMarble_NextGeneration/default/2004-08/500m/{Z}/{r}/{cidx}.jpeg"
        for _ in range(4):
            d = subprocess.run(["curl", "-sf", "-m", "40", u], capture_output=True).stdout
            if d: return r, cidx, d
        raise RuntimeError("tile failed " + u)
    n = i1 - i0 + 1; mos = Image.new("RGB", (n * TS, n * TS))
    with cf.ThreadPoolExecutor(16) as ex:
        for r, cidx, d in ex.map(lambda j: get(*j), [(r, cc) for r in range(i0, i1 + 1) for cc in range(i0, i1 + 1)]):
            mos.paste(Image.open(io.BytesIO(d)).convert("RGB"), ((cidx - i0) * TS, (r - i0) * TS))
    x0 = -org + i0 * span                # metres at the mosaic's left/top edge
    box = ((-HALF - x0) / res, (-HALF - x0) / res, (HALF - x0) / res, (HALF - x0) / res)
    mos.resize((NPX, NPX), Image.LANCZOS, box=box).save(f"{wd}/bm.png")


def _ramp(v, stops):
    xs = [s[0] for s in stops]; return np.stack([np.interp(v, xs, [s[1][j] for s in stops]) for j in range(3)], -1).astype(np.float32)


BED_RAMP = [(-3600, (52, 22, 74)), (-2200, (96, 46, 120)), (-1000, (58, 104, 150)), (-300, (64, 150, 150)), (0, (150, 176, 120)),
            (500, (196, 182, 120)), (1200, (190, 140, 88)), (2000, (150, 98, 70)), (2800, (226, 212, 200)), (4200, (255, 255, 255))]


def build(wd):
    import tifffile
    from scipy import ndimage as nd
    def load(n):
        a = tifffile.imread(f"{wd}/bm3/{n}.tif").astype(np.float32); a[a < -9000] = np.nan
        k = int(RES / 500); a = a[:a.shape[0] // k * k, :a.shape[1] // k * k]
        a = np.nanmean(a.reshape(a.shape[0] // k, k, a.shape[1] // k, k), axis=(1, 3))
        return a[:NPX, :NPX]
    bed, srf = load("bm3_bed"), load("bm3_surface")
    ice = ~np.isnan(srf); bed = np.where(np.isnan(bed), -4000, bed)
    bm = np.asarray(Image.open(f"{wd}/bm.png").convert("RGB"), np.float32)
    gy, gx = np.gradient(nd.gaussian_filter(bed, 1.2)); sh = np.clip((gx * 0.7 - gy * 0.7) / 160, -1, 1)
    col = _ramp(bed, BED_RAMP); col = np.clip(col * (1 + 0.7 * sh)[..., None], 0, 255)
    sea = (~ice) & (bed < 0)                      # open ocean: real measured sea floor (Bedmap3 bathymetry), shaded blue
    ocean = _ramp(bed, [(-5200, (14, 46, 98)), (-3500, (20, 70, 132)), (-1500, (34, 104, 164)), (-400, (60, 146, 190)), (0, (96, 182, 204))])
    ocean = np.clip(ocean * (1 + 0.45 * sh)[..., None], 0, 255)
    sm = nd.gaussian_filter(sea.astype(np.float32), 1.0)[..., None]
    rock = col * (1 - sm) + ocean * sm
    icel = np.clip(bm * 1.05 + 6, 0, 255) * (1 - sm) + ocean * sm
    icem = nd.gaussian_filter(ice.astype(np.float32), 0.8)
    np.savez(f"{wd}/ice_layers.npz", ice=icel.astype(np.uint8), rock=rock.astype(np.uint8),
             m=(icem * 255).astype(np.uint8), bed=bed.astype(np.float32), srf=np.nan_to_num(srf, nan=0).astype(np.float32))
    print("built", bed.shape, "ice px", int(ice.sum()))


class IceMap:
    def __init__(self, wd):
        d = np.load(f"{wd}/ice_layers.npz")
        self.ice = Image.fromarray(d["ice"]); self.rock = Image.fromarray(d["rock"]); self.m = Image.fromarray(d["m"])
        self.bed = d["bed"]; self.srf = d["srf"]; self.v = (NPX / 2, NPX / 2, 1.0)

    def bed_at(self, x, y):
        i, j = m2px(x, y); return float(self.bed[int(j), int(i)])

    def xy(self, x, y):
        """EPSG:3031 metres -> screen px for the last frame"""
        px, py = m2px(x, y); cx, cy, s = self.v; return W / 2 + (px - cx) * s, H / 2 + (py - cy) * s

    def xy_ll(self, lat, lon): return self.xy(*ll2xy(lat, lon))

    def frame(self, view, peel=0.0, t=0.0, origin=None, ang=0.6):
        """view = (x_km, y_km, height_km). peel 0 = ice on, 1 = ice off: a sweeping 'coat' edge with a bright rim + shadow."""
        xk, yk, hk = view; cx, cy = m2px(xk * 1000, yk * 1000); h = hk * 1000 / RES; w = h * W / H
        self.v = (cx, cy, H / h); b = (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)
        ice = np.asarray(self.ice.resize((W, H), Image.BICUBIC, box=b), np.float32)
        if peel <= 0.001: return ice
        rock = np.asarray(self.rock.resize((W, H), Image.BICUBIC, box=b), np.float32)
        m = np.asarray(self.m.resize((W, H), Image.BILINEAR, box=b), np.float32) / 255
        if peel >= 0.999: return ice * (1 - m[..., None]) + rock * m[..., None]
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        ox, oy = origin or (-200, H + 200); ux, uy = math.cos(-ang), math.sin(-ang)       # sweep direction (up-right)
        s = (xx - ox) * ux + (yy - oy) * uy + 18 * np.sin(xx / 61 + t * 3) + 12 * np.sin(yy / 37)
        reach = peel * (W * abs(ux) + H * abs(uy) + 500)
        off = np.clip((reach - s) / 30, 0, 1) * m                                            # 1 = ice removed
        out = ice * (1 - off[..., None]) + rock * off[..., None]
        rim = np.exp(-((s - reach) / 26) ** 2) * m; sh = np.clip((s - reach) / 90, 0, 1) * np.exp(-np.clip(s - reach, 0, None) / 140) * m
        out = out * (1 - 0.35 * sh[..., None]) + 255 * 0.85 * rim[..., None] * (1 - 0.35 * sh[..., None])
        return np.clip(out, 0, 255)


if __name__ == "__main__": {"tiles": tiles, "build": build}[sys.argv[1]](sys.argv[2])

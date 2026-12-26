"""profile.py (added 2026-12-26, video 039 WHAT IF #7 "drop Everest in the ocean") — a REAL measured terrain/sea-floor
cross-section along any line, from the same free AWS/Tilezen "terrarium" elevation tiles pacmap.py uses (SRTM on land,
ETOPO1/GMRT under the sea). Lets a video put two real places side by side TO SCALE (Everest's real ridge line dropped into
the real Challenger Deep) instead of a hand-drawn triangle.
  python profile.py <out.json> Z lat0 lon0 lat1 lon1 [n]     -> {"d_km": [...], "h_m": [...]} sampled along the line
  from profile import load; d, h = load("everest.json")
Credit line: "Profile: AWS Terrain Tiles (SRTM / ETOPO1 / GMRT)"."""
import io, json, math, subprocess, sys
import numpy as np
from PIL import Image

_cache = {}


def tile(Z, x, y):
    k = (Z, x, y)
    if k not in _cache:
        u = f"https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{Z}/{x % (2 ** Z)}/{y}.png"
        for _ in range(5):
            d = subprocess.run(["curl", "-sf", "-m", "40", u], capture_output=True).stdout
            if d: break
        else: raise RuntimeError("tile failed " + u)
        a = np.asarray(Image.open(io.BytesIO(d)).convert("RGB")).astype(np.float64)
        _cache[k] = a[:, :, 0] * 256 + a[:, :, 1] + a[:, :, 2] / 256 - 32768
    return _cache[k]


def height(Z, lat, lon):
    N = 2 ** Z; fx = (lon + 180) / 360 * N
    fy = (1 - math.log(math.tan(math.radians(lat)) + 1 / math.cos(math.radians(lat))) / math.pi) / 2 * N
    x, y = int(fx), int(fy); px, py = min(255, int((fx - x) * 256)), min(255, int((fy - y) * 256))
    return float(tile(Z, x, y)[py, px])


def line(Z, lat0, lon0, lat1, lon1, n=400):
    lats, lons = np.linspace(lat0, lat1, n), np.linspace(lon0, lon1, n)
    h = [height(Z, a, o) for a, o in zip(lats, lons)]
    R = 6371.0; dlat = math.radians(lat1 - lat0); dlon = math.radians(lon1 - lon0) * math.cos(math.radians((lat0 + lat1) / 2))
    L = R * math.hypot(dlat, dlon)
    return list(np.linspace(0, L, n)), h


def load(p):
    j = json.load(open(p)); return np.array(j["d_km"]), np.array(j["h_m"])


if __name__ == "__main__":
    out, Z, a0, o0, a1, o1 = sys.argv[1], int(sys.argv[2]), *map(float, sys.argv[3:7])
    n = int(sys.argv[7]) if len(sys.argv) > 7 else 400
    d, h = line(Z, a0, o0, a1, o1, n)
    json.dump({"d_km": d, "h_m": h}, open(out, "w"))
    print(out, f"length {d[-1]:.1f} km  min {min(h):.0f} m  max {max(h):.0f} m")

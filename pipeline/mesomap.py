"""mesomap.py (added 2026-12-19, video 032) — a real satellite map of any region from NASA GIBS Blue Marble tiles
(EPSG:3857, Level 8, public domain), stitched once into <wd>/map.png, with a lon/lat -> pixel projection and a smooth
camera (centre lon/lat + width in km) that returns full 1080x1920 frames. Used for 032 (Babylon -> Nineveh, 440 km).
usage: m = MesoMap(wd, lon0, lat0, lon1, lat1); a = m.frame(lon, lat, km_wide, t); x, y = m.xy(lon, lat, lon_c, lat_c, km)"""
import math, os, subprocess, numpy as np
from PIL import Image
from engine import W, H

Z = 8; N = 2 ** Z
URL = "https://gibs.earthdata.nasa.gov/wmts/epsg3857/best/BlueMarble_NextGeneration/default/2004-08/GoogleMapsCompatible_Level8/{z}/{y}/{x}.jpeg"


def mx(lon): return (lon + 180) / 360 * N
def my(lat): return (1 - math.log(math.tan(math.radians(lat)) + 1 / math.cos(math.radians(lat))) / math.pi) / 2 * N


class MesoMap:
    def __init__(self, wd, lon0, lat0, lon1, lat1):
        os.makedirs(wd, exist_ok=True); p = f"{wd}/map.png"
        self.X0, self.X1 = int(mx(lon0)), int(mx(lon1)) + 1; self.Y0, self.Y1 = int(my(lat1)), int(my(lat0)) + 1
        if not os.path.exists(p):
            im = Image.new("RGB", ((self.X1 - self.X0) * 256, (self.Y1 - self.Y0) * 256))
            for x in range(self.X0, self.X1):
                for y in range(self.Y0, self.Y1):
                    f = f"{wd}/t{x}_{y}.jpg"
                    if not os.path.exists(f) or os.path.getsize(f) < 500:
                        subprocess.run(["curl", "-s", "-m", "60", "-o", f, URL.format(z=Z, x=x, y=y)])
                    im.paste(Image.open(f).convert("RGB"), ((x - self.X0) * 256, (y - self.Y0) * 256))
            im.save(p)
        self.im = Image.open(p).convert("RGB")

    def px(self, lon, lat): return (mx(lon) - self.X0) * 256, (my(lat) - self.Y0) * 256

    def ppk(self, lat):   # map pixels per km at this latitude
        return N * 256 / (40075.0 * math.cos(math.radians(lat)))

    def box(self, lon, lat, km):
        cx, cy = self.px(lon, lat); w = km * self.ppk(lat); h = w * H / W
        return cx - w / 2, cy - h / 2, w, h

    def frame(self, lon, lat, km, t=0.0, grade=True):
        x0, y0, w, h = self.box(lon, lat, km)
        a = np.asarray(self.im.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + w, y0 + h)), np.float32)
        if grade: a = np.clip((a - 128) * 1.12 + 132, 0, 255) * np.array([1.04, 1.0, 0.94])
        return a

    def xy(self, plon, plat, lon, lat, km):
        x0, y0, w, h = self.box(lon, lat, km); px, py = self.px(plon, plat)
        return (px - x0) / w * W, (py - y0) / h * H

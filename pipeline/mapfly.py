"""mapfly.py (2027-01-01, video 045) — fly a camera over ONE satellite picture as if it were the ground, and run light along a river on it, in either direction.
Why: terrain3d needs 4 min for 6 s and its scene is fixed; a flat city needs no height. This is numpy/cv2 only (~6 frames/s) and the flow is drawn per frame.
Ground(img_rgb, lon0, lat0, lon1, lat1): web-mercator picture with those corners. Camera: lon/lat on the ground below it, height km, yaw (0 = north, 90 = east), pitch down in degrees.
flow(a, cam, path, t, dirn): glowing water along path=[(lon,lat),...]; dirn +1 runs from the first point to the last, -1 the other way; upto/since = 0..1 part of the path that is lit."""
import math, numpy as np, cv2
W, H = 1080, 1920
_y, _x = np.mgrid[0:H, 0:W].astype(np.float32)


def merc(lon, lat): return (lon + 180) / 360, (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2


class Ground:
    def __init__(self, img, lon0, lat0, lon1, lat1, sky=((150, 178, 205), (70, 112, 168)), far=26.0, pad=(26, 70, 92)):
        self.b = merc(lon0, lat1), merc(lon1, lat0); self.h, self.w = img.shape[:2]; self.kmpx = 40075.017 * math.cos(math.radians((lat0 + lat1) / 2)) * (self.b[1][0] - self.b[0][0]) / self.w
        self.lv = [img.astype(np.float32)]
        for _ in range(4): self.lv.append(cv2.pyrDown(self.lv[-1]))
        self.sky, self.far, self.pad = np.float32(sky), far, pad

    def px(self, lon, lat):
        x, y = merc(lon, lat); return (x - self.b[0][0]) / (self.b[1][0] - self.b[0][0]) * self.w, (y - self.b[0][1]) / (self.b[1][1] - self.b[0][1]) * self.h

    def cam(self, lon, lat, hkm, yaw, pitch, fov=52): return dict(p=self.px(lon, lat), h=hkm / self.kmpx, yaw=math.radians(yaw), pit=math.radians(pitch), f=H / 2 / math.tan(math.radians(fov / 2)))

    def view(self, c):
        u, v = (_x - W / 2) / c["f"], (_y - H / 2) / c["f"]; cp, sp = math.cos(c["pit"]), math.sin(c["pit"])
        fwd = cp - v * sp; down = sp + v * cp; d = np.where(down > 1e-3, c["h"] / np.maximum(down, 1e-3), 1e6); F, R = fwd * d, u * d
        sy, cy = math.sin(c["yaw"]), math.cos(c["yaw"]); gx = c["p"][0] + F * sy + R * cy; gy = c["p"][1] - F * cy + R * sy
        foot = d / c["f"] / np.maximum(.25, down) ** .5; lev = np.clip(np.log2(np.maximum(foot, 1e-3)), 0, 3.99); out = np.zeros((H, W, 3), np.float32); gx, gy = gx.astype(np.float32), gy.astype(np.float32)
        for k in range(5):
            w = np.clip(1 - np.abs(lev - k), 0, 1)
            if w.max() > 0: s = 2.0 ** k; out += cv2.remap(self.lv[k], (gx + .5) / s - .5, (gy + .5) / s - .5, cv2.INTER_CUBIC if k == 0 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=self.pad) * w[..., None]
        dist = np.minimum(F * self.kmpx, 1e5); hz = np.clip(1 - np.exp(-np.maximum(dist, 0) / self.far), 0, 1)[..., None] ** 1.5; hz = np.where(down[..., None] > 1e-3, hz, 1)
        el = np.clip(-down / .55, 0, 1)[..., None]; sky = self.sky[0] * (1 - el) + self.sky[1] * el
        return np.clip(out, 0, 255) * (1 - hz) + sky * hz

    def pt(self, c, lon, lat, up=0.0):
        x, y = self.px(lon, lat); dx, dy = x - c["p"][0], y - c["p"][1]; sy, cy = math.sin(c["yaw"]), math.cos(c["yaw"]); F, R = dx * sy - dy * cy, dx * cy + dy * sy; D = c["h"] - up / self.kmpx
        cp, sp = math.cos(c["pit"]), math.sin(c["pit"]); z = F * cp + D * sp; v = -F * sp + D * cp
        return (W / 2 + c["f"] * R / z, H / 2 + c["f"] * v / z, c["f"] / z) if z > c["h"] * .05 else None

    def flow(self, a, c, path, t, dirn=1, col=(70, 200, 255), width=.16, since=0.0, upto=1.0, speed=.9, glow=1.0, gap=.9, arrows=True, fade=0.0):
        """width km; speed km/s of the white chevrons; gap km between them; fade = share of the path that melts away at its first point (the open lake)"""
        P = np.array([self.px(*p) for p in path]); P = cv2.GaussianBlur(np.stack([np.interp(np.linspace(0, 1, 1200), np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))] / np.hypot(*np.diff(P, axis=0).T).sum(), P[:, k]) for k in (0, 1)], 1).astype(np.float64), (1, 0), 3, 7, borderType=cv2.BORDER_REPLICATE) if len(path) < 200 else P
        s = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; X = lambda km: (np.interp(km / self.kmpx, s, P[:, 0]), np.interp(km / self.kmpx, s, P[:, 1])); tot = s[-1] * self.kmpx
        cp, sp, sy, cy = math.cos(c["pit"]), math.sin(c["pit"]), math.sin(c["yaw"]), math.cos(c["yaw"])
        def proj(x, y):
            dx, dy = x - c["p"][0], y - c["p"][1]; F, R = dx * sy - dy * cy, dx * cy + dy * sy; z = F * cp + c["h"] * sp; v = -F * sp + c["h"] * cp; ok = z > c["h"] * .12; z = np.maximum(z, 1e-6); return W / 2 + c["f"] * R / z, H / 2 + c["f"] * v / z, c["f"] / z / self.kmpx, ok
        km = np.linspace(since * tot, upto * tot, 900); sx, syy, sc, ok = proj(*X(km)); L = np.zeros((H // 2, W // 2), np.float32); D = L.copy()
        for i in range(1, len(km)):
            if ok[i] and ok[i - 1] and max(abs(sx[i]), abs(syy[i])) < 6000:
                q = min(1, km[i] / max(1e-6, fade * tot)) if fade else 1; cv2.line(L, (int(sx[i - 1] * 4), int(syy[i - 1] * 4)), (int(sx[i] * 4), int(syy[i] * 4)), float(q), max(1, int(round(sc[i] * width / 2))), cv2.LINE_AA, 3)
        if arrows:
            k0 = (dirn * t * speed) % gap; w = width * .36
            for k in np.arange(k0 - gap, tot + gap, gap):
                if not since * tot + .2 * gap < k < upto * tot - .2 * gap: continue
                (x, y), (x1, y1) = X(k), X(k + .02 * gap * dirn); n = math.hypot(x1 - x, y1 - y) + 1e-9; ux, uy = (x1 - x) / n / self.kmpx, (y1 - y) / n / self.kmpx
                q = np.array([(x + ux * f * w + -uy * r * w, y + uy * f * w + ux * r * w) for f, r in ((1.5, 0), (0, 1), (-.9, 1), (.6, 0), (-.9, -1), (0, -1))]); a_, b_, _, o = proj(q[:, 0], q[:, 1])
                if o.all(): cv2.fillPoly(D, [np.int32(np.stack([a_, b_], 1) * 4)], min(1., k / max(1e-6, fade * tot)) if fade else 1., cv2.LINE_AA, 3)
        up = lambda m: cv2.resize(m, (W, H), interpolation=cv2.INTER_LINEAR)[..., None]
        g, l, d = up(cv2.GaussianBlur(L, (0, 0), 9)) * glow, up(cv2.GaussianBlur(L, (0, 0), .7)), up(cv2.GaussianBlur(D, (0, 0), .5)); col = np.float32(col)
        a = a + g * col * .4; a = a * (1 - .85 * l) + col * .85 * l; return np.clip(a * (1 - .95 * d) + 250 * .95 * d, 0, 255)

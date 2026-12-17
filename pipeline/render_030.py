"""Video 030 — ANCIENT 7 WONDERS #2/7: the Colossus of Rhodes (teased in 029). Posts Sat 19 Dec 2026 10:00 Sydney.
One cut, 30-45 s. Narrator ROGER (American, eleven_v4) + JESSICA (4 short reactions). Ends on a deadpan "How on Earth?".
Facts: see script_030.json (National Geographic History, World History Encyclopedia quoting Pliny).
NEW LOOK v27 "bronze print": the stars are two REAL old prints that already tell the story — Heemskerck/Galle 1572
(statue + giant head) and Tempesta 1608 (the legs left standing, the fallen hand, the camels) — printed in teal ink with the
Colossus cut out BY HAND (polygon masks) and poured in bronze. The bronze cut-out also stands in a REAL photo of Rhodes
harbour, where the quake snaps it at the knees (upper part pivots and falls in the sea, legs stay).
The harbour-straddling pose is a Renaissance myth -> labelled on screen every time it is shown in the photo.
NEW transition: BRONZE POUR (molten metal curtain with drips). NEW sfx: "kaching", "quake".
No faces for the speakers: colour-coded captions + name tags. Music "swing".
usage (work dir with meta.json, media/):  python render_030.py stills <prefix> t1 t2 ... | beats | full [a b out]"""
import cairo, json, math, os, sys, glob, subprocess
import numpy as np
from PIL import Image, ImageFilter, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine
from engine import *
from photo import Photo, to_ctx, blur, haze
from photo import finish as _finish
from clips import extract, Clip
import flat

Image.MAX_IMAGE_PIXELS = None
INK = hexc("07201F"); BRONZE = hexc("FF9D2E"); CREAM = hexc("FFF1D2"); TEAL = hexc("0E6E6B"); RED = hexc("F0432E")
PINK = hexc("FF6FA8"); MINT = hexc("3DDC97"); GREY = hexc("6E7C7B"); SUN = hexc("FFC94A"); ICE = hexc("8FE3FF")
engine.CAP_ACCENT = BRONZE


def finish(a, t, **kw): return _finish(haze(a, t), t, **kw)


# ORDER (added 2026-12-17, Instagram Trial Reels: same video, different opening): env ORDER="2,0,1,3,..." plays the lines in
# another order from the SAME recording. The work dir keeps meta_orig.json (script order, read here) and meta.json + l*.wav
# in play order (read by audio2 and the checks). See reorder.py.
ORDER = [int(v) for v in os.environ["ORDER"].split(",")] if os.environ.get("ORDER") else None
meta = json.load(open("meta_orig.json" if ORDER else "meta.json"))
NL = len(meta); assert NL == 11
PRE, END = (0.0 if ORDER else 0.3), 2.6
_t = PRE
STARTS = [0.0] * NL; DURS = [m["dur"] for m in meta]
for _i in (ORDER or range(NL)): STARTS[_i] = _t; _t += meta[_i]["dur"]
STARTS.append(_t); DURS.append(END); TOTAL = _t + END
if not ORDER: STARTS[0] = 0.0; DURS[0] += PRE


def wt(i, key, nth=0):
    """start of a spoken word (whole-word match for short keys); raises if the word is not in the line"""
    k = 0
    for w in meta[i]["words"]:
        x = w[0].lower().strip(".,!?'\":…")
        if x == key or (len(key) > 3 and x.startswith(key)):
            if k == nth: return w[1]
            k += 1
    raise KeyError((i, key))


def Mf(prefix): return [f for f in sorted(glob.glob(f"media/*{prefix}*")) if os.path.getsize(f) > 100][0]


HARB = Photo(Mf("3759260"), maxz=1.3)    # manfredrichter: Mandraki harbour entrance with the two deer columns
FORT = Photo(Mf("7462448"), maxz=1.3)    # dimitrisvetsikas1969: harbour + fort + column
WALL = Photo(Mf("6733378"), maxz=1.3)    # manfredrichter: deer + city walls
MOLT = Photo(Mf("2109202"), maxz=1.3)    # MarPockStudios: bronze pour
MILL = Photo(Mf("7227751"), maxz=1.3)    # dimitrisvetsikas1969: windmills
ICEP = Photo(Mf("482689"), maxz=1.3)     # girlart39: Antarctica
CAMV = Clip(extract(Mf("video_112040"), 3, 6, "clip_camel", crop=(560, 0, 608, 1080)))

flat.use_speaker_colours(engine, {"M": ("ROGER", "has the receipts", SUN), "F": ("JESS", "has an ex", PINK)})
FIRST = {}
for _o in (ORDER or range(NL)): FIRST.setdefault(meta[_o]["speaker"], _o)
LEADS = ORDER[0] if ORDER else 0      # the line that opens the video
pill, stamp = flat.pill, flat.stamp

# ---------------- prints: teal ink on warm paper, bronze inside the masks ----------------
STAT = [(886,121),(921,121),(919,132),(932,142),(925,149),(920,152),(917,170),(912,182),(912,195),(920,194),(926,201),(940,212),(958,220),(963,219),(966,205),(973,193),(974,178),(976,160),(982,150),(992,144),(1003,143),(1020,140),(1030,138),(1034,128),(1030,120),(1023,113),(1020,100),(1018,87),(1016,76),(1023,68),(1032,60),(1040,50),(1055,46),(1067,41),(1082,42),(1091,47),(1098,55),(1101,65),(1108,72),(1107,81),(1101,88),(1107,97),(1107,106),(1112,103),(1121,102),(1121,112),(1126,120),(1124,138),(1117,149),(1106,153),(1115,159),(1125,168),(1132,182),(1134,205),(1137,222),(1142,238),(1150,253),(1157,268),(1158,283),(1153,303),(1144,322),(1138,340),(1131,352),(1124,362),(1130,385),(1137,405),(1141,422),(1148,440),(1162,457),(1185,477),(1200,500),(1209,525),(1212,547),(1216,570),(1226,586),(1240,600),(1252,612),(1258,630),(1240,635),(1222,626),(1207,612),(1199,600),(1198,582),(1190,567),(1175,547),(1160,530),(1150,505),(1140,490),(1122,477),(1107,460),(1097,445),(1090,427),(1080,412),(1062,397),(1055,391),(1047,396),(1040,398),(1027,392),(1020,385),(1012,390),(1000,407),(990,425),(977,442),(960,462),(942,482),(940,500),(932,522),(920,537),(903,565),(894,585),(894,600),(887,615),(867,622),(855,632),(842,628),(833,618),(836,602),(850,596),(865,590),(874,577),(876,555),(880,530),(884,505),(892,485),(914,465),(922,445),(932,427),(939,407),(944,387),(950,376),(940,374),(925,365),(912,350),(909,338),(915,332),(925,322),(940,312),(955,295),(967,281),(962,262),(950,252),(935,240),(920,222),(912,212),(900,213),(885,212),(879,200),(882,192),(890,195),(895,184),(890,178),(886,165),(884,150),(873,142),(884,134),(890,131)]
HOLE = [(1106,240),(1114,250),(1121,262),(1122,290),(1117,314),(1112,312),(1108,280)]
HEAD = [(462,780),(470,765),(490,762),(505,750),(520,730),(545,718),(560,722),(580,714),(600,720),(612,732),(625,742),(655,740),(675,755),(690,770),(720,772),(755,778),(775,766),(800,775),(815,795),(805,815),(805,850),(780,865),(760,880),(735,915),(732,930),(755,920),(790,895),(800,900),(810,930),(800,945),(845,950),(855,960),(858,1000),(870,1040),(890,1070),(896,1085),(880,1080),(850,1090),(820,1110),(780,1150),(745,1165),(735,1178),(645,1178),(620,1160),(570,1150),(540,1110),(515,1060),(495,1020),(480,970),(460,920),(450,880),(455,865),(485,850),(500,830),(520,805),(533,800),(525,795),(505,797),(490,815),(475,825),(462,820)]
ARM = [(268,985),(290,988),(312,1000),(320,1020),(318,1045),(305,1070),(300,1095),(285,1125),(255,1150),(215,1168),(160,1172),(108,1168),(100,1155),(120,1135),(165,1122),(210,1115),(235,1095),(245,1060),(242,1030),(250,1005)]
LEGS = [(700,216),(730,214),(738,224),(760,232),(766,262),(800,268),(834,272),(834,292),(824,330),(812,370),(806,404),(822,422),(826,440),(790,446),(752,440),(752,430),(772,404),(764,366),(756,348),(740,330),(728,360),(726,390),(708,424),(690,444),(650,446),(638,432),(646,410),(676,396),(684,372),(676,320),(664,276),(672,236)]
HAND = [(985,498),(1010,502),(1060,498),(1110,490),(1150,492),(1190,520),(1196,540),(1165,546),(1140,548),(1180,560),(1178,568),(1130,562),(1090,555),(1060,552),(1078,570),(1068,580),(1030,566),(1000,552),(975,530)]
HEADT = [(572,560),(590,535),(615,518),(660,514),(700,528),(712,550),(700,580),(700,608),(660,625),(620,628),(580,622),(562,600)]


def mask(size, polys, k, holes=(), feather=1.2):
    im = Image.new("L", size, 0); d = ImageDraw.Draw(im)
    for p in polys: d.polygon([(x * k, y * k) for x, y in p], fill=255)
    for p in holes: d.polygon([(x * k, y * k) for x, y in p], fill=0)
    return np.asarray(im.filter(ImageFilter.GaussianBlur(feather)), np.float32) / 255


def duo(a, lo, hi):   # a 0..1 (0 = ink) -> colour ramp
    return np.array(lo, np.float32) * (1 - a[..., None]) + np.array(hi, np.float32) * a[..., None]


def tone(path, size, p0, p1, mk):
    im = Image.open(path).convert("L").resize(size, Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 90, 2))
    a = np.clip((np.asarray(im, np.float32) - p0) / (p1 - p0), 0, 1); h, w = a.shape
    n = fbm(h, w, octaves=6, seed=12, base=4); n = (n - n.mean()) / n.std()
    paper = duo(a, (10, 62, 66), (236, 224, 190)) + (n * 7)[..., None]
    yy = np.linspace(0, 1, h, dtype=np.float32)[:, None]
    br = duo(a, (74, 26, 4), (255, 190, 66)) * (1.06 - 0.16 * yy + 0.04 * n)[..., None]
    out = paper * (1 - mk[..., None]) + br * mk[..., None]
    return np.clip(out, 0, 255).astype(np.uint8), np.clip(br, 0, 255).astype(np.uint8), np.clip(paper, 0, 255).astype(np.uint8)


HS = (3072, 2530); TS = (2880, 2228); HK = 2.0; TK = 2.0       # both prints: 2 px per polygon unit
MS = mask(HS, [STAT], HK, [HOLE]); MH = np.maximum(mask(HS, [HEAD, ARM], HK, feather=3), MS)
_pr, _br, _pp = tone(Mf("Kolos*1926"), HS, 60, 205, MH)
HEEM = Image.fromarray(_pr)
_x0, _y0, _x1, _y1 = 820 * 2, 30 * 2, 1270 * 2, 645 * 2        # statue crop (polygon units: 820..1270 x 30..645)
HEEM_PLAIN = Image.fromarray(np.clip(_pr * (1 - MS[..., None]) + (_pp * 0.72 + 50) * MS[..., None], 0, 255).astype(np.uint8))
_tr, _, _ = tone(Mf("LACMA"), TS, 45, 225, mask(TS, [LEGS, HAND, HEADT], TK, feather=2))
TEMP = Image.fromarray(_tr)


def rgba_surface(rgb, al):
    h, w = al.shape; buf = np.zeros((h, w, 4), np.uint8); al = np.clip(al, 0, 1)
    for k in range(3): buf[..., 2 - k] = (rgb[..., k] * al).astype(np.uint8)
    buf[..., 3] = (al * 255).astype(np.uint8)
    s = cairo.ImageSurface.create_for_data(bytearray(buf.tobytes()), cairo.FORMAT_ARGB32, w, h, w * 4); return s


_sc = _br[_y0:_y1, _x0:_x1].astype(np.float32); _sm = MS[_y0:_y1, _x0:_x1]
_lx = np.linspace(1.14, 0.84, _sm.shape[1], dtype=np.float32)[None, :, None]       # light from the left
_sc = np.clip(_sc * _lx, 0, 255)
STATUE = rgba_surface(_sc, _sm)
KNEE = (455 - 30) * 2                                                              # knee line inside the crop
_yy = np.arange(_sm.shape[0], dtype=np.float32)[:, None]; _xx = np.arange(_sm.shape[1], dtype=np.float32)[None, :]
_jag = KNEE + 9 * np.sin(_xx * 0.11) + 7 * np.sign(np.sin(_xx * 0.053))            # jagged break
TOPS = rgba_surface(_sc, _sm * (_yy < _jag)); LEGSS = rgba_surface(_sc, _sm * (_yy >= _jag))
SW, SH = _sm.shape[1], _sm.shape[0]


def cut(c, surf, x, y, h, ang=0.0, px=0.5, py=1.0, alpha=1.0, glow=0.0):
    """draw a statue cut-out; (x, y) = screen position of the pivot (px, py in 0..1 of the cut-out); h = full statue height"""
    s = h / SH; c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s); c.translate(-px * SW, -py * SH)
    c.set_source_surface(surf, 0, 0); c.get_source().set_filter(cairo.FILTER_GOOD); c.paint_with_alpha(alpha)
    if glow > 0: c.set_operator(cairo.OPERATOR_ADD); c.set_source_surface(surf, 0, 0); c.paint_with_alpha(glow)
    c.restore()


# ---------------- camera over a print ----------------
_VIEW = [0, 0, 1]
def pr(c, img, t, k, a, b, vign=0.35, shake=0.0):
    """a, b = (cx, cy, height) in polygon units; the crop is clamped inside the sheet"""
    e = ease(k); cx, cy, h = (lerp(p, q, e) for p, q in zip(a, b)); w = h * W / H; iw, ih = img.size[0] / 2, img.size[1] / 2
    cx += shake * math.sin(t * 47); cy += shake * math.cos(t * 39)
    cx = min(max(cx, w / 2), iw - w / 2); cy = min(max(cy, h / 2), ih - h / 2)
    im = img.resize((W, H), Image.BICUBIC, box=((cx - w / 2) * 2, (cy - h / 2) * 2, (cx + w / 2) * 2, (cy + h / 2) * 2))
    to_ctx(c, finish(np.asarray(im, np.float32), t, vign=vign)); _VIEW[:] = [cx, cy, H / h]


def pv(x, y): cx, cy, s = _VIEW; return W / 2 + (x - cx) * s, H / 2 + (y - cy) * s


def ph(c, photo, t, d, z0=1.0, z1=1.12, f0=(0.5, 0.5), f1=(0.5, 0.5), vign=0.3):
    to_ctx(c, finish(photo.kb(min(1, max(0, t) / max(d, 0.1)), z0, z1, f0, f1), t, vign=vign))


_BL = {}
def bg(c, key, fn, t):
    if key not in _BL: _BL[key] = blur(_finish(fn(), 0), 14, 0.8)
    to_ctx(c, haze(_BL[key], t, amt=34).astype(np.uint8))


# ---------------- the real harbour entrance, with sky and sea extended ----------------
COLL, COLR, QUAY = 163, 917, 1232
def _harbour():
    im = Image.open(Mf("3759260")).convert("RGB"); k = 0.82; im = im.resize((int(1280 * k), int(853 * k)), Image.LANCZOS)
    a = np.asarray(im, np.float32); h, w = a.shape[:2]; rng = np.random.default_rng(3)
    out = np.zeros((H, w, 3), np.float32); y0 = QUAY - int(0.80 * h)                # quay top sits at ~80 % of the photo
    out[y0:min(H, y0 + h)] = a[:H - y0]
    top = a[:40].mean((0, 1)); yy = np.linspace(0, 1, y0)[:, None, None]
    n = fbm(y0, w, octaves=6, seed=21, base=3); n = (n - n.min()) / (n.max() - n.min())
    cl = np.clip((n - 0.45) * 2.4, 0, 1)[..., None]
    sky = (np.array([38, 120, 190]) * (1 - yy) + top * yy); sky = sky * (1 - 0.55 * cl * (1 - yy ** 3)) + np.array([255, 250, 240]) * 0.55 * cl * (1 - yy ** 3)
    out[:y0] = sky
    for j in range(60): k_ = j / 60; out[y0 + j] = out[y0 + j] * k_ + sky[-1] * (1 - k_)
    yb = y0 + h - 70                                                             # sea below the photo = real water from the FORT photo,
    m = H - yb; f = Image.open(Mf("7462448")).convert("RGB"); fw, fh = f.size   # colour-matched to this harbour
    f = np.asarray(f.crop((0, int(fh * 0.72), int(fw * 0.60), int(fh * 0.97))).resize((w, m), Image.LANCZOS), np.float32)
    ref = a[h - 130:h - 70, 60:560]; f = (f - f.mean((0, 1))) / f.std((0, 1)) * np.array([17, 19, 21]) + ref.mean((0, 1)) * np.linspace(1.0, 0.66, m)[:, None, None]
    g = np.clip(np.arange(m) / 70, 0, 1)[:, None, None]; base = np.concatenate([out[yb:y0 + h], f[y0 + h - yb:]])
    out[yb:] = base * (1 - g) + f * g
    out = (out - 118) * 1.12 + 124; out[..., 2] *= 1.04; out[..., 0] *= 1.02         # a bit more contrast + warmth
    big = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))
    return big.crop(((w - W) // 2 if w > W else 0, 0, (w - W) // 2 + W if w > W else w, H)).resize((W, H)) if w >= W else big.resize((W, H), Image.LANCZOS)


HB = _harbour()


def harbour(c, t, z=1.0, sx=0.0, sy=0.0, vign=0.2):
    w, h = W / z, H / z; x = (W - w) / 2 + sx; y = (H - h) * 0.6 + sy; x = min(max(x, 0), W - w); y = min(max(y, 0), H - h)
    to_ctx(c, finish(np.asarray(HB.resize((W, H), Image.BICUBIC, box=(x, y, x + w, y + h)), np.float32), t, vign=vign))


FEET = 1250; SHT = 900        # statue foot line / height on the harbour shot
def statue_on_harbour(c, dy=0.0, sq=1.0, glow=0.0):
    # soft reflection on the water, then the bronze statue
    c.save(); c.translate(W / 2, FEET + 26); c.scale(1, -0.34); cut(c, STATUE, 0, 0, SHT, py=1.0, alpha=0.22); c.restore()
    cut(c, STATUE, W / 2, FEET + dy, SHT * sq, glow=glow)


def splash(c, x, y, t, s=1.0):
    if not 0 <= t < 0.9: return
    rng = np.random.default_rng(9)
    for j in range(60):
        a = rng.uniform(-2.8, -0.35); v = rng.uniform(250, 900) * s; px = x + math.cos(a) * v * t; py = y + math.sin(a) * v * t + 950 * t * t
        if py < y + 60: c.set_source_rgba(1, 1, 1, 0.9 * (1 - t / 0.9)); c.arc(px, py, rng.uniform(4, 15) * s, 0, 2 * math.pi); c.fill()
    c.set_source_rgba(1, 1, 1, 0.6 * (1 - t / 0.9)); c.set_line_width(9); c.save(); c.translate(x, y); c.scale(1, 0.22); c.arc(0, 0, 120 + 520 * t * s, 0, 2 * math.pi); c.restore(); c.stroke()


def series_bug(c, x=56, y=284):
    c.save(); c.translate(x, y); c.set_source_rgba(*INK, 0.88); rrect(c, 0, 0, 500, 60, 30); c.fill()
    c.set_source_rgb(*BRONZE); rrect(c, 6, 6, 388, 48, 24); c.fill()
    text(c, "ANCIENT 7 WONDERS", 200, 40, 32, col=INK); text(c, "2/7", 446, 41, 32, col=WHITE); c.restore()


def card(c, x, y, w, h, t, ang=0.0, col=CREAM, r=34):
    if t <= 0: return False
    k = back(min(1, t / 0.3)); c.save(); c.translate(x, y); c.rotate(ang); c.scale(k, k)
    c.set_source_rgba(0, 0, 0, 0.35); rrect(c, -w / 2 + 10, -h / 2 + 14, w, h, r); c.fill()
    c.set_source_rgb(*col); rrect(c, -w / 2, -h / 2, w, h, r); c.fill(); return True


def hoodie(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND)
    col = hexc("7D8CA3"); dk = hexc("59667C")
    c.set_source_rgb(*dk); c.move_to(-60, -70); c.curve_to(-70, -150, 70, -150, 60, -70); c.close_path(); c.fill()
    c.set_source_rgb(*col); c.move_to(-60, -80); c.line_to(-115, -50); c.line_to(-150, 90); c.line_to(-104, 104); c.line_to(-84, 20); c.line_to(-84, 130); c.line_to(84, 130)
    c.line_to(84, 20); c.line_to(104, 104); c.line_to(150, 90); c.line_to(115, -50); c.line_to(60, -80); c.curve_to(30, -50, -30, -50, -60, -80); c.close_path(); c.fill()
    c.set_source_rgb(*dk); c.move_to(-46, 60); c.line_to(46, 60); c.line_to(62, 108); c.line_to(-62, 108); c.close_path(); c.fill()
    c.set_source_rgb(1, 1, 1); c.set_line_width(5); c.move_to(-16, -54); c.line_to(-18, 6); c.move_to(16, -54); c.line_to(18, -4); c.stroke(); c.restore()


def tower(c, x, y, h, ang=0.0):
    """the museum model of the siege tower, cut out (polygon in the 1920x2560 photo)"""
    s = h / 2460; c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s); c.translate(-TX, -TH_)
    c.set_source_surface(TOWER, 0, 0); c.get_source().set_filter(cairo.FILTER_GOOD); c.paint(); c.restore()


_hp = Image.open(Mf("Helepolis")).convert("RGB")
TPOLY = [(985, 60), (1290, 110), (1420, 1060), (1495, 1900), (1270, 2545), (215, 2060), (205, 2000), (560, 1640), (640, 1000), (700, 160)]
_tm = mask(_hp.size, [TPOLY], 1.0, feather=2)
TOWER = rgba_surface(np.clip(np.asarray(_hp, np.float32) * 1.22 + 6, 0, 255), _tm); TX, TH_ = 900, 2500


def title(c, t, y=905):
    ribbon(c, "PAID FOR BY", W / 2, y, 84, t, bg=INK, fg=WHITE)
    ribbon(c, "THE ENEMY?!", W / 2, y + 130, 128, t, bg=SUN, fg=INK)


MYTH = "Statue: Heemskerck print, 1572 (this pose is a myth) · Photo: manfredrichter / Pixabay"


# ---------------- scenes ----------------
def s0(c, t, d):   # M "This giant statue was paid for by the enemy. By accident."
    TP = PRE + wt(0, "paid") - 0.1; TE = PRE + wt(0, "enemy") - 0.1; TA = PRE + wt(0, "by", 1) - 0.08
    land = 0.34; fall = max(0, 1 - t / land) ** 1.6; sh = 16 * math.exp(-(t - land) * 7) if t > land else 0
    z = 1.0 + 0.05 * t / d
    harbour(c, t, z, sx=sh * math.sin(t * 60), sy=sh * math.cos(t * 51))
    sq = 1 - 0.05 * math.exp(-(t - land) * 9) * math.cos((t - land) * 26) if t > land else 1
    c.save(); c.translate(W / 2, FEET); c.scale(z, z); c.translate(-W / 2, -FEET); statue_on_harbour(c, -110 * fall, sq, glow=0.25 * max(0, 1 - t / 0.6)); c.restore()
    for xx in (COLL + 90, COLR - 90): splash(c, xx, FEET + 10, t - land)
    title(c, 1 + t)
    if t > TP and t < TE + 0.05: stamp(c, "PAID", 800, 640, t - TP, col=MINT, fg=INK, size=90, ang=0.1)
    if t > TA: stamp(c, "BY ACCIDENT", W / 2 + 60, 700, t - TA, col=RED, size=100, ang=-0.07)
    if t > 0.45: series_bug(c)
    source_tag(c, MYTH, 1, y=1268, size=18)


def s1(c, t, d):   # M "They attacked Rhodes with a hundred-foot siege tower, gave up... and left it all behind."
    TR = wt(1, "rhodes") - 0.1; TH = wt(1, "hundred-foot") - 0.12; TG = wt(1, "gave") - 0.12; TL = wt(1, "left") - 0.12
    if t < TH:
        ph(c, WALL, t, TH, 1.25, 1.1, (0.6, 0.5), (0.45, 0.5), vign=0.25)
        tower(c, lerp(1500, 800, eout(t / 1.1)), 1330, 900, 0.015 * math.sin(t * 14))
        if t > TR: pill(c, "RHODES, GREECE · 305 BC", W / 2, 430, 56, t - TR, bgc=INK, fg=SUN)
        src = "Photo: manfredrichter / Pixabay (Rhodes today) · tower: model, see next shot"
    elif t < TG:
        tt = t - TH; w_ = 1920; a = np.asarray(_hp.resize((W, H), Image.BICUBIC, box=_hbox(tt / (TG - TH))), np.float32)
        to_ctx(c, finish(np.clip(a * 1.15, 0, 255), t, vign=0.25))
        k = eout(min(1, tt / 0.6)); c.set_source_rgba(*INK, 0.7); rrect(c, 78, 430, 30, 800, 15); c.fill()
        c.set_source_rgb(*BRONZE); rrect(c, 78, 430 + 800 * (1 - k), 30, 800 * k, 15); c.fill()
        for j in range(11): c.set_source_rgb(*WHITE); c.rectangle(78, 430 + 80 * j, 54 if j % 5 == 0 else 38, 5); c.fill()
        stamp(c, f"{int(100 * k)} FT TALL", 590, 470, tt, col=BRONZE, fg=INK, size=104, ang=-0.04)
        src = "Siege tower \"Helepolis\", model · Photo: Gts-tg, CC BY-SA 4.0"
    else:
        tt = t - TG; ph(c, FORT, tt, d - TG, 1.0, 1.1, (0.35, 0.5), (0.4, 0.52), vign=0.2)
        q = ease(tt / 0.6); tower(c, 560, 1330, 860, -0.05 * q)
        if t < TL + 0.1: stamp(c, "GAVE UP", W / 2, 450, tt, col=RED, size=120, ang=-0.05)
        if t > TL and card(c, 700, 980, 470, 330, t - TL, ang=0.06, col=hexc("D9A86A")):
            text(c, "FREE", 0, -35, 130, col=INK); text(c, "1 SIEGE TOWER", 0, 40, 48, col=INK); text(c, "slightly used", 0, 100, 42, col=RED); c.restore()
        src = "Photos: dimitrisvetsikas1969 / Pixabay; Gts-tg, CC BY-SA 4.0 · sign = a joke"
    series_bug(c); source_tag(c, src, 1, y=1268, size=20)


def _hbox(k):
    e = ease(k); h = lerp(2500, 2150, e); w = h * W / H; cx, cy = 960, lerp(1300, 1200, e); return (cx - w / 2, max(0, cy - h / 2), cx + w / 2, max(0, cy - h / 2) + h)


def listing(c, t, sold, y=760, ang=-0.015):
    if card(c, W / 2 - 20, y, 780, 780, t, ang=ang, col=WHITE):
        c.set_source_rgb(*hexc("E4EBF2")); rrect(c, -350, -350, 700, 420, 26); c.fill(); hoodie(c, 0, -135, 1.35)
        text(c, "EX'S HOODIE", -345, 145, 64, col=INK, align="left"); text(c, "smells like excuses", -345, 205, 42, col=GREY, align="left")
        text(c, "1 bid. From his mom.", -345, 262, 42, col=GREY, align="left")
        if sold > 0: text(c, "$4", 345, 190, 130 * back(min(1, sold / 0.25)) + 1, col=RED, align="right")
        c.restore()


def s2(c, t, d):   # F "[laughs softly] My ex left a hoodie. I got four dollars."
    TF = wt(2, "four") - 0.1
    bg(c, "fort", lambda: FORT.kb(0, 1.1, 1.1, (0.4, 0.5), (0.4, 0.5)), t)
    listing(c, t + (1 if LEADS == 2 else 0.15), t - TF)
    if LEADS == 2: ribbon(c, "SOLD MY EX'S HOODIE", W / 2, 1165, 80, 1 + t, bg=PINK, fg=INK)
    if t > wt(2, "dollars") - 0.05: stamp(c, "SOLD", 250, 560, t - wt(2, "dollars") + 0.05, col=MINT, fg=INK, size=110, ang=-0.2)
    series_bug(c); source_tag(c, "Listing = a joke · Photo: dimitrisvetsikas1969 / Pixabay", t - 0.1, y=1268, size=20)


def s3(c, t, d):   # M "Rhodes sold everything, and built a bronze giant."
    TS = wt(3, "sold") - 0.1; TB = wt(3, "built") - 0.2; TG = wt(3, "giant") - 0.12
    if t < TB:
        ph(c, MOLT, t, TB, 1.0, 1.22, (0.5, 0.45), (0.5, 0.5), vign=0.2)
        rows = (("SIEGE TOWER", TS), ("SWORDS + SHIELDS", TS + 0.28), ("ARMOUR", TS + 0.56))
        for j, (s_, st) in enumerate(rows):
            if t > st:
                k = back(min(1, (t - st) / 0.25)); c.save(); c.translate(W / 2 - 20, 440 + j * 118); c.scale(k, k); c.set_source_rgba(*INK, 0.9); rrect(c, -400, -50, 800, 100, 24); c.fill()
                text(c, s_, -370, 19, 52, col=CREAM, align="left"); c.set_source_rgb(*MINT); rrect(c, 205, -36, 175, 72, 18); c.fill(); text(c, "SOLD", 292, 18, 48, col=INK); c.restore()
        src = "Photo: MarPockStudios / Pixabay · Facts: National Geographic"
    else:
        tt = t - TB; pr(c, HEEM_PLAIN, t, tt / (d - TB), (1010, 420, 900), (1018, 345, 730))
        k = eout(min(1, tt / 1.0)); x0, y0 = pv(820, 30); x1, y1 = pv(1270, 645); yl = y1 - (y1 - y0) * k
        c.save(); c.rectangle(0, yl, W, H - yl); c.clip(); cut(c, STATUE, (x0 + x1) / 2, y1, y1 - y0); c.restore()
        if k < 0.995:
            g = cairo.LinearGradient(0, yl - 26, 0, yl + 46); g.add_color_stop_rgba(0, 1, .9, .4, 0); g.add_color_stop_rgba(.4, 1, .85, .35, .95); g.add_color_stop_rgba(1, 1, .4, .05, 0)
            c.set_source(g); c.rectangle(x0 + 60, yl - 26, x1 - x0 - 120, 72); c.fill()
        pill(c, "12 YEARS TO BUILD", 350, 430, 50, tt - 0.15, bgc=INK, fg=SUN)
        if t > TG: stamp(c, "≈108 FEET", W / 2, 1150, t - TG, col=BRONZE, fg=INK, size=120, ang=-0.04)
        src = "Print: Heemskerck / Galle, 1572, Rijksmuseum (coloured by us) · NatGeo"
    series_bug(c); source_tag(c, src, 1, y=1268, size=20)


def sparkle(c, x, y, r, t):
    k = abs(math.sin(t * 4)); c.save(); c.translate(x, y); c.rotate(t); c.set_source_rgba(1, 1, 1, 0.95 * k); r *= k + 0.2
    c.move_to(0, -r)
    for j in range(8): a = -math.pi / 2 + (j + 1) * math.pi / 4; rr = r if j % 2 else r * 0.18; c.line_to(rr * math.cos(a), rr * math.sin(a))
    c.close_path(); c.fill(); c.restore()


def s4(c, t, d):   # F "Now THAT is a revenge body!"
    TT = wt(4, "that") - 0.12; TR = wt(4, "revenge") - 0.12
    pr(c, HEEM, t, t / d, (1050, 190, 385), (1058, 165, 320))
    for j, (x, y) in enumerate(((1000, 150), (1105, 180), (1060, 60), (900, 140), (1030, 260))): sparkle(c, *pv(x, y), 70, t * 1.3 + j * 1.1)
    if t < TR:
        if t > TT: pill(c, "POST-BREAKUP GLOW-UP", W / 2, 1120, 60, t - TT, bgc=PINK, fg=INK)
    else: pass
    if t > TR: stamp(c, "REVENGE BODY", W / 2 - 10, 1120, t - TR, col=PINK, fg=INK, size=122, ang=-0.05)
    if t > TT and (t - TT) < 0.12: c.set_source_rgba(1, 1, 1, 0.65 * (1 - (t - TT) / 0.12)); c.paint()
    series_bug(c); source_tag(c, "Print: Heemskerck / Galle, 1572, Rijksmuseum (coloured by us)", 1, y=1268, size=20)


def s5(c, t, d):   # M "Fifty-six years later, an earthquake snapped him... at the knees."
    TE = wt(5, "earthquake") - 0.1; TS = wt(5, "snapped") - 0.05; TK_ = wt(5, "knees") - 0.1
    sh = 0.0
    if t > TE: sh = 15 if t < TS else 24 * math.exp(-(t - TS) * 2.2)
    sx, sy = sh * math.sin(t * 61), sh * math.cos(t * 53); harbour(c, t, 1.05, sx, sy)
    c.save(); c.translate(W / 2 + sx, FEET + sy); c.scale(1.05, 1.05); c.translate(-W / 2, -FEET)
    if t < TS: statue_on_harbour(c)
    else:
        tt = t - TS; cut(c, LEGSS, W / 2, FEET, SHT)
        ky = FEET - SHT * (1 - KNEE / SH); ang = min(2.1, 0.18 * tt + 1.5 * tt * tt); drop = 620 * max(0, tt - 0.62) ** 2 * 2
        if tt < 1.75:
            c.save(); c.rectangle(-200, -400, W + 400, FEET + 80 + 400); c.clip()
            cut(c, TOPS, W / 2 - 60 - 40 * tt, ky + drop, SHT, ang=min(1.8, ang), px=0.5, py=KNEE / SH); c.restore()
        rng = np.random.default_rng(4)
        if tt < 0.8:
            for j in range(40):
                a = rng.uniform(-3.1, 0); v = rng.uniform(120, 560); x = W / 2 + (-150 if j % 2 else 150) + math.cos(a) * v * tt; y = ky + math.sin(a) * v * tt + 900 * tt * tt
                c.set_source_rgba(*(BRONZE if j % 3 else SUN), 1); c.rectangle(x, y, rng.uniform(8, 22), rng.uniform(8, 20)); c.fill()
    c.restore()
    if t > TS: splash(c, 860, FEET + 30, t - TS - 0.95, 1.4)
    if t < TE - 0.05:
        n = int(56 * eout(min(1, t / 0.9))); c.save(); c.set_source_rgba(*INK, 0.92); rrect(c, 190, 900, 700, 190, 40); c.fill(); text(c, f"+ {n} YEARS", W / 2, 1030, 116, col=SUN); c.restore()
    elif t < TS: stamp(c, "EARTHQUAKE!", W / 2, 1000, t - TE, col=RED, size=118, ang=-0.04)
    if t > TK_: stamp(c, "THE KNEES!", W / 2, 620, t - TK_, col=RED, size=124, ang=-0.05)
    series_bug(c); source_tag(c, MYTH, 1, y=1268, size=18)


def s6(c, t, d):   # F "Not the legs! They were his best feature!"
    TB = wt(6, "best") - 0.15
    pr(c, TEMP, t, t / d, (745, 420, 760), (745, 355, 520))
    if t < TB:
        x, y = pv(745, 330); c.set_source_rgb(*RED); c.set_line_width(12); c.save(); c.translate(x, y); c.scale(1, 1.15); c.arc(0, 0, 330 * back(min(1, t / 0.3)) + 1, 0, 2 * math.pi); c.restore(); c.stroke()
        pill(c, "ALL THAT WAS LEFT STANDING", W / 2, 430, 50, t - 0.3, bgc=INK, fg=SUN)
    else:
        stamp(c, "LEG DAY: CANCELLED", W / 2, 470, t - TB, col=PINK, fg=INK, size=88, ang=-0.05)
    series_bug(c); source_tag(c, "Print: Antonio Tempesta, c. 1608, LACMA (coloured by us)", 1, y=1268, size=20)


def s7(c, t, d):   # M "He lay there for centuries. Tourists hugged his thumb."
    TC = wt(7, "centuries") - 0.1; TT = wt(7, "tourists") - 0.15; TH = wt(7, "thumb") - 0.1
    if t < TT:
        pr(c, HEEM, t, t / TT, (660, 900, 620), (640, 930, 500))
        if t > TC: stamp(c, "FOR CENTURIES", W / 2, 470, t - TC, col=TEAL, size=104, ang=-0.04)
        src = "Print: Heemskerck / Galle, 1572, Rijksmuseum (coloured by us)"
    else:
        tt = t - TT; pr(c, TEMP, t, tt / 0.9, (1080, 530, 470), (1075, 535, 330))
        if card(c, W / 2 - 10, 530, 800, 330, tt - 0.1, ang=-0.02, col=WHITE):
            text(c, "GIANT THUMB, RHODES", -360, -85, 52, col=INK, align="left")
            for j in range(5):
                c.save(); c.translate(-335 + j * 62, -25); c.set_source_rgb(*(BRONZE if j < 3 else hexc("D5DADA")))
                for q in range(10): a = -math.pi / 2 + q * math.pi / 5; r = 28 if q % 2 == 0 else 12; (c.move_to if q == 0 else c.line_to)(r * math.cos(a), r * math.sin(a))
                c.close_path(); c.fill(); c.restore()
            text(c, "\"Huge thumb. Great hugger.", -360, 65, 46, col=INK, align="left"); text(c, "No legs. Three stars.\"", -360, 122, 46, col=INK, align="left"); c.restore()
        if t > TH:
            x, y = pv(1052, 563); c.set_source_rgb(*RED); c.set_line_width(12); c.arc(x, y, 120 * back(min(1, (t - TH) / 0.3)) + 1, 0, 2 * math.pi); c.stroke()
        src = "Pliny: \"few men can clasp the thumb in their arms\" · review = a joke"
    series_bug(c); source_tag(c, src, 1, y=1268, size=20)


def s8(c, t, d):   # M "Then, the story goes, nine hundred camels hauled him off... as scrap."
    TN = wt(8, "nine") - 0.12; TH = wt(8, "hauled") - 0.1; TA = wt(8, "as") - 0.15; TS = wt(8, "scrap") - 0.1
    if t < TN:
        pr(c, TEMP, t, t / TN, (1010, 640, 700), (1030, 690, 480)); src = "Print: Antonio Tempesta, c. 1608, LACMA (coloured by us)"
        if t > wt(8, "story") - 0.1: pill(c, "SO THE STORY GOES...", W / 2, 440, 54, t - wt(8, "story") + 0.1, bgc=INK, fg=CREAM)
    elif t < TA:
        tt = t - TN; to_ctx(c, finish(CAMV.at(tt).astype(np.float32), t, vign=0.2)); n = int(900 * eout(min(1, tt / 1.2)))
        k = 1 + 0.06 * math.sin(min(1, max(0, tt - 1.2) / 0.3) * math.pi); c.save(); c.translate(W / 2, 500); c.scale(k, k); c.set_source_rgba(*INK, 0.92); rrect(c, -380, -110, 760, 220, 44); c.fill()
        text(c, f"{n} CAMELS", 0, 38, 118, col=SUN); c.restore(); src = "Video: Eaktas06 / Pixabay · 900 camels: Byzantine sources (NatGeo)"
    else:
        tt = t - TA; pr(c, TEMP, t, tt / (d - TA), (745, 560, 640), (760, 590, 520)); src = "Print: Antonio Tempesta, c. 1608, LACMA (coloured by us)"
        if t > TS: stamp(c, "SOLD FOR SCRAP", W / 2, 470, t - TS, col=RED, size=104, ang=-0.05)
    series_bug(c); source_tag(c, src, 1, y=1268, size=20)


def s9(c, t, d):   # F "And I got four dollars."
    TF = wt(9, "four") - 0.12
    bg(c, "camel", lambda: CAMV.at(0.5).astype(np.float32), t)
    if card(c, W / 2 - 20, 760, 860, 640, t + 0.2, ang=0.012, col=WHITE):
        text(c, "STUFF EXES LEFT BEHIND", 0, -235, 54, col=INK); c.set_source_rgb(*hexc("E1E6E6")); c.rectangle(-3, -190, 6, 450); c.fill()
        text(c, "RHODES", -210, -135, 50, col=GREY); text(c, "ME", 210, -135, 50, col=GREY)
        cut(c, STATUE, -210, 190, 290); hoodie(c, 210, 45, 1.0)
        text(c, "108 FT GIANT", -210, 255, 48, col=BRONZE)
        if t > TF: text(c, "$4", 210, 262, 100 * back(min(1, (t - TF) / 0.25)) + 1, col=RED)
        c.restore()
    series_bug(c); source_tag(c, "Scoreboard = a joke · Video: Eaktas06 / Pixabay", 1, y=1268, size=20)


def follow_card(c, y, t, sub):
    if card(c, W / 2, y, 900, 250, t, col=INK):
        c.set_source_rgb(*BRONZE); rrect(c, -450, 105, 900, 20, 10); c.fill()
        text(c, "FOLLOW HOW ON EARTH", 0, -20, 64, col=WHITE); text(c, sub, 0, 62, 40, col=SUN); c.restore()


def s10(c, t, d):   # M "How on Earth? Follow How On Earth for more. Next: what's hiding... under Antarctica's ice."
    TF = wt(10, "follow") + 0.1; TN = wt(10, "next") - 0.12; TH = wt(10, "hiding") - 0.1; TU = wt(10, "antarctica's") - 0.15
    if t < TF:
        pr(c, HEEM, t, t / TF, (1060, 250, 420), (1060, 200, 330), vign=0.45)
        for s_, yy, key, n, col in (("HOW", 560, "how", 0, WHITE), ("ON", 720, "on", 0, WHITE), ("EARTH?", 910, "earth", 0, SUN)):
            if t > wt(10, key, n) - 0.06: text(c, s_, W / 2, yy, 170 if s_ != "ON" else 130, col=col, stroke=22)
        src = "Print: Heemskerck / Galle, 1572, Rijksmuseum (coloured by us)"
    elif t < TN:
        ph(c, MILL, t - TF, TN - TF, 1.15, 1.03, (0.5, 0.45), (0.5, 0.5), vign=0.2)
        follow_card(c, 760, t - TF, "A NEW WONDER EVERY DAY"); src = "Photo: dimitrisvetsikas1969 / Pixabay · Rhodes today"
    else:
        tt = t - TN; ph(c, ICEP, tt, d - TN, 1.0, 1.15, (0.45, 0.5), (0.5, 0.5), vign=0.2)
        ribbon(c, "WHAT'S HIDING", W / 2, 440, 96, tt, bg=ICE, fg=INK)
        if t > TH:      # a torch beam sweeping under the ice line
            x = W / 2 + 260 * math.sin((t - TH) * 2.4); c.save(); c.rectangle(0, 0, W, H); c.arc(x, 900, 230, 0, 2 * math.pi); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.set_source_rgba(0.01, 0.08, 0.16, 0.5 * min(1, (t - TH) / 0.3)); c.fill(); c.restore()
            text(c, "?", x, 1000, 290, col=SUN, stroke=24)
        if t > TU: stamp(c, "UNDER ANTARCTICA?", W / 2, 1165, t - TU, col=INK, size=84, ang=-0.04)
        src = "Photo: girlart39 / Pixabay"
    if t < TN: series_bug(c)
    source_tag(c, src, 1, y=1268, size=20)


def s_end(c, t, d):   # same picture as frame 0 -> loops (the statue is back up)
    harbour(c, t, 1.0); statue_on_harbour(c)
    follow_card(c, 905, t + 0.1, "NEXT: UNDER ANTARCTICA'S ICE"); series_bug(c); source_tag(c, MYTH, 1, y=1268, size=18)


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s_end]
SD = 0.36
_PREV = {}


def bronze_pour(c, i, t):
    """look v27 transition: the previous shot is covered by a curtain of molten bronze that runs down and off the frame"""
    q = t / SD
    if i not in _PREV: _PREV[i] = [(0.5 + 0.5 * math.sin(j * 1.7 + i), 0.8 + 0.5 * math.sin(j * 2.9 + i * 1.3)) for j in range(13)]
    top = lerp(-300, H + 250, ease(q) ** 1.25); n = 12; cw = W / n
    def edge(y, amp):
        pts = []
        for j in range(n + 1): a, b = _PREV[i][j]; pts.append((j * cw, y + amp * a * b))
        c.move_to(*pts[0])
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]): c.curve_to(x0 + cw / 2, y0, x1 - cw / 2, y1, x1, y1)
        return pts
    c.save(); edge(top, 320); pts = []
    for j in range(n, -1, -1): a, b = _PREV[i][j]; pts.append((j * cw, top + 620 + 420 * b))
    c.line_to(*pts[0])
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]): c.curve_to(x0 - cw / 2, y0, x1 + cw / 2, y1, x1, y1)
    c.close_path(); g = cairo.LinearGradient(0, top, 0, top + 1150)
    for k, col in ((0, "7A2A05"), (.25, "E8641A"), (.55, "FFB52E"), (.8, "FFF0A0"), (1, "FF8A1F")): g.add_color_stop_rgb(k, *hexc(col))
    c.set_source(g); c.fill_preserve(); c.clip()
    rng = np.random.default_rng(i)
    for _ in range(90):
        x = rng.uniform(0, W); y = top + rng.uniform(0, 1100); c.set_source_rgba(*(CREAM if rng.random() < .5 else hexc("8A3208")), 0.28); rrect(c, x, y, rng.uniform(5, 14), rng.uniform(60, 240), 5); c.fill()
    c.restore()


def frame(c, gt, surf):
    i = max((j for j in range(len(STARTS)) if STARTS[j] <= gt + 1e-9), key=lambda j: STARTS[j])
    t = gt - STARTS[i]; d = DURS[i]; c.set_source_rgb(*INK); c.paint()
    SCENES[i](c, t, d)
    if i != LEADS and t < SD: bronze_pour(c, i, t)
    badge(c, gt)
    if i < NL:
        lt = t - (PRE if i == 0 else 0)
        if lt >= 0:
            spk = meta[i]["speaker"]
            if FIRST.get(spk) == i: flat.name_tag(c, spk, lt + 0.2)
            captions(c, meta[i]["cap"], meta[i]["dur"], lt, speaker=spk, words=meta[i].get("words"))


def events():
    s = STARTS; p = PRE; w = lambda i, k, n=0: s[i] + (p if i == 0 else 0) + wt(i, k, n)
    ev = [("swipe", s[k]) for k in range(12) if k != LEADS]
    ev += [("boom", s[0] + 0.32), ("splash", s[0] + 0.36), ("ding", w(0, "paid")), ("scratch", w(0, "by", 1) - 0.3)]
    ev += [("thunk", w(1, "rhodes")), ("thunk", w(1, "hundred-foot")), ("trombone", w(1, "up") + 0.02), ("pop", w(1, "left") - 0.1)]
    ev += [("pop", s[2] + 0.1), ("kaching", w(2, "dollars") - 0.35)]
    ev += [("kaching", w(3, "sold") - 0.1), ("pop", w(3, "sold") + 0.2), ("pop", w(3, "sold") + 0.48), ("bubble", w(3, "built") - 0.2), ("boom", w(3, "giant") - 0.1)]
    ev += [("flash", w(4, "that") - 0.1), ("flash", w(4, "is")), ("match", w(4, "revenge") - 0.1)]
    ev += [("tick", s[5] + 0.1 * j) for j in range(9)] + [("quake", w(5, "earthquake") - 0.1), ("crack", w(5, "snapped") - 0.05), ("boom", w(5, "snapped") + 0.1), ("splash", w(5, "snapped") + 0.92)]
    ev += [("scratch", s[6] - 0.05), ("pop", w(6, "best") - 0.15)]
    ev += [("thunk", w(7, "centuries") - 0.1), ("pop", w(7, "tourists")), ("ding", w(7, "hugged") - 0.1)]
    ev += [("pop", w(8, "story"))] + [("tick", w(8, "nine") + 0.1 * j) for j in range(11)] + [("clank", w(8, "scrap") - 0.1), ("clank", w(8, "scrap") + 0.12)]
    ev += [("pop", s[9] + 0.05), ("kaching", w(9, "four") + 0.02)]
    ev += [("pop", w(10, "follow") + 0.1), ("whoosh", w(10, "next") - 0.1), ("thunder", w(10, "hiding")), ("boom", w(10, "antarctica's") - 0.15), ("outro", s[11] + 0.15)]
    return ev


if __name__ == "__main__":
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    if sys.argv[1] == "stills":
        for x in sys.argv[3:]: frame(c, float(x), surf); surf.write_to_png(f"{sys.argv[2]}_{x}.png")
    elif sys.argv[1] == "beats":
        for i in range(NL): print(i, round(STARTS[i], 2), round(DURS[i], 2), meta[i]["cap"])
        print("TOTAL", round(TOTAL, 2))
    else:
        json.dump({"total": TOTAL, "events": [e for e in events() if 0 <= e[1] < TOTAL], "voice_offset": PRE, "music_style": "swing", "music_fade": 2.4}, open("events.json", "w"))
        a, b = (int(v) for v in sys.argv[2:4]) if len(sys.argv) > 3 else (0, int(math.ceil(TOTAL * FPS)))
        out = sys.argv[4] if len(sys.argv) > 4 else "video.mp4"
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for f in range(a, b): frame(c, f / FPS, surf); p.stdin.write(surf.get_data())
        p.stdin.close(); p.wait(); print("frames", a, b, "total", TOTAL)

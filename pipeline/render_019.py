"""Video 019 — Denali's Pretty Rocks landslide + the bridge over it (teased in 018: "the road that slid off a mountain").
Posts Tue 8 Dec 2026 10:00 Sydney (US evening). Hook: "Alaska spent $230 million... because a road kept walking away."
Facts: NPS Denali news release 2026-09-03 "Pretty Rocks bridge complete" (~475-ft steel truss, ~$230 million, road closed
Aug 2021, near mile 45, assembled on the east side, launched across the slide in 2025 and lowered into place, 23
thermosiphons keep the permafrost under the east end frozen); NPS "Pretty Rocks Landslide" (inches/year before 2014 ->
month 2017 -> week 2018 -> day 2019 -> up to 0.65 in/hour 2021; "most accurately described as a rock glacier", ice-rich
permafrost thawing; up to 100 truckloads of gravel per week in summer 2021).
FIRST FULL VIDEO IN LOOK v16 "FLAT ILLUSTRATED STORY" (PLAYBOOK 2g, pipeline/flat.py): calm flat Alaska scenes, the
road itself is the character (dot eyes + stick legs, NO mouth), keyword labels that pop on the spoken word, a dark year
tag, a persistent 2-line title, real NPS/FHWA photos cut in as rounded proof cards or full-bleed proof shots, a sound on
nearly every beat. No speakers on screen (PLAYBOOK 2f + "faces both-or-neither"): colour-coded captions (Brian blue,
Laura pink) + a name tag on each speaker's first line. Transition: a soft page push (new scene slides in from the right).
usage (work dir with meta.json, media/):  python render_019.py stills <prefix> t1 t2 ... | beats | full [a b out]"""
import cairo, json, math, os, sys, glob, subprocess
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine
from engine import *
from photo import Photo, to_ctx, haze
from photo import finish as _finish
import flat
from flat import (sky, ground, person, label, tag_card, year_tag, title_bar, arrow, clouds_top, snow, road_char, proof,
                  pill, stamp, name_tag, INK, CREAM, GOLDT, RED, NAVYT)

flat.use_speaker_colours(engine)
engine.CAP_ACCENT = hexc("FFD23F")
SLOPE = hexc("B98B5E"); SLOPE2 = hexc("A77B50"); RUBBLE = hexc("8A6646"); ROADC = hexc("5E5E5E"); ICE = hexc("9ED8F0")
TRUSS = hexc("9C4A2A"); SNOWC = hexc("F7FAFC"); PEAK1 = hexc("C9D6E0"); PEAK2 = hexc("B7C7D3"); BLUE = hexc("3E7CB1")


def finish(a, t, **kw): return _finish(haze(a, t), t, **kw)


meta = json.load(open("meta.json"))
ORIG = [m.get("orig", i) for i, m in enumerate(meta)]   # short cut: lines keep their full-script numbers
MO = {o: m for o, m in zip(ORIG, meta)}
NLINES = 14
PRE, END = 0.6, 2.8
STARTS = [-100.0] * (NLINES + 1); DURS = [0.0] * (NLINES + 1); _t = PRE
for o in ORIG: STARTS[o] = _t; DURS[o] = MO[o]["dur"]; _t += MO[o]["dur"]
STARTS[NLINES] = _t; DURS[NLINES] = END
TOTAL = _t + END
STARTS[ORIG[0]] = 0.0; DURS[ORIG[0]] += PRE
ORDER = ORIG + [NLINES]
FIRST = {}
for o in ORIG: FIRST.setdefault(MO[o]["speaker"], o)


def wt(i, key, default):
    if i not in MO: return default
    for w in MO[i]["words"]:
        if w[0].lower().strip(".,!?'\":").startswith(key.lower()): return w[1] + (PRE if i == ORIG[0] else 0)
    return default


LOGO = cairo.ImageSurface.create_from_png(os.path.join(os.path.dirname(os.path.abspath(__file__)), "logo.png"))


def M(prefix):
    fs = [f for f in sorted(glob.glob(f"media*/{prefix}*")) if os.path.getsize(f) > 0]
    return fs[0] if fs else None


BRIDGE = Photo(M("nps_DSC_4888"), maxz=1.25)          # NPS photo (PD) — the finished bridge, Sept 2026
AERIAL = Photo(M("nps_20250922-FHWA"), maxz=1.25)     # FHWA photo (US gov, PD) — the truss spanning the slide
DRILL = Photo(M("nps_Pretty-Rocks-Drilling"), maxz=1.25)  # NPS photo (PD) — the road crossing the slide
TRUCK = Photo(M("pixabay_photo_1978262"), maxz=1.25)  # dimitrisvetsikas1969 / Pixabay
MACHU = Photo(M("pixabay_photo_43387"), maxz=1.25)    # LoggaWiggler / Pixabay
P_PR1 = M("nps_PR-1_1"); P_THERMO = M("nps_2025_16"); P_PUP = M("pixabay_photo_2706672"); P_DRILL = M("nps_Pretty-Rocks-Drilling")


def ph(c, photo, t, d, z0=1.0, z1=1.12, f0=(0.5, 0.5), f1=(0.5, 0.5), vign=0.3):
    to_ctx(c, finish(photo.kb(min(1, max(0, t) / max(d, 0.1)), z0, z1, f0, f1), t, vign=vign))


# ---------------- the flat Denali world ----------------
def roady(x): return 1110 + x * 170 / W           # road centre line on the slope
SX0, SX1 = 400, 720                                 # the Pretty Rocks slide zone


def world(c, gt, slip=0.0, bridge=0.0, flow=0.0, cam=1.0, snowy=False):
    """flat Alaska: sky, snowy peaks (Denali the tallest), the brown slope, the park road; slip = px the road section
    inside the slide has dropped; bridge 0..1 = truss launched across from the east (right) side; flow = rubble motion"""
    c.save()
    if cam != 1.0: c.translate(W / 2, 1150); c.scale(cam, cam); c.translate(-W / 2, -1150)
    sky(c, hexc("8EC5E8"), hexc("DCEFF7"))
    for x0, h, col in ((-160, 640, PEAK1), (120, 1000, PEAK2), (620, 760, PEAK1)):
        top = 1150 - h * 0.62
        c.set_source_rgb(*col); c.move_to(x0, 1150); c.line_to(x0 + 330, top); c.line_to(x0 + 700, 1150); c.close_path(); c.fill()
        c.set_source_rgb(*SNOWC); c.move_to(x0 + 250, top + 70); c.line_to(x0 + 330, top); c.line_to(x0 + 412, top + 74)
        c.line_to(x0 + 370, top + 60); c.line_to(x0 + 330, top + 84); c.line_to(x0 + 290, top + 58); c.close_path(); c.fill()
    c.set_source_rgb(*SLOPE); c.move_to(0, 1010); c.line_to(W, 1190); c.line_to(W, H); c.line_to(0, H); c.close_path(); c.fill()
    # slide scar: a paler fan of rubble running down the slope
    c.set_source_rgb(*hexc("CDB089")); c.move_to(SX0 - 30, 1060); c.line_to(SX1 + 20, 1100); c.line_to(SX1 + 140, H); c.line_to(SX0 - 160, H); c.close_path(); c.fill()
    import random; r = random.Random(4)
    for k in range(70):
        x = r.uniform(SX0 - 120, SX1 + 120); y0 = r.uniform(1080, 1900); sp = r.uniform(10, 40)
        y = 1080 + ((y0 - 1080 + flow * sp) % 840)
        if x < SX0 - 30 - (y - 1060) * 0.15 or x > SX1 + 20 + (y - 1100) * 0.15: continue
        c.set_source_rgb(*(RUBBLE if k % 3 else SLOPE2)); c.arc(x, y, r.uniform(7, 20), 0, 2 * math.pi); c.fill()
    ground(c, 1560, SLOPE)
    # the road (broken + dropped inside the slide zone)
    def band(x0, x1, dy):
        c.move_to(x0, roady(x0) - 24 + dy); c.line_to(x1, roady(x1) - 24 + dy); c.line_to(x1, roady(x1) + 24 + dy); c.line_to(x0, roady(x0) + 24 + dy); c.close_path()
    c.set_source_rgb(*ROADC); band(-10, SX0, 0); c.fill(); band(SX1, W + 10, 0); c.fill()
    if bridge < 1:
        c.save(); c.translate((SX0 + SX1) / 2, roady((SX0 + SX1) / 2)); c.rotate(0.08 * min(1, slip / 60)); c.translate(-(SX0 + SX1) / 2, -roady((SX0 + SX1) / 2))
        c.set_source_rgb(*ROADC); band(SX0 + 6, SX1 - 6, slip); c.fill(); c.restore()
    c.set_source_rgb(1, 0.85, 0.3); c.set_dash([30, 26]); c.set_line_width(5)
    c.move_to(0, roady(0)); c.line_to(SX0, roady(SX0)); c.stroke(); c.move_to(SX1, roady(SX1)); c.line_to(W, roady(W)); c.stroke(); c.set_dash([])
    if slip > 4 and bridge < 1:   # cracks at both ends of the dropped section
        c.set_source_rgb(*INK); c.set_line_width(6)
        for x in (SX0, SX1):
            c.move_to(x, roady(x) - 26); c.line_to(x + 12, roady(x) - 6); c.line_to(x - 8, roady(x) + 8); c.line_to(x + 6, roady(x) + 26 + slip * 0.5); c.stroke()
    if bridge > 0: truss(c, bridge)
    if snowy: snow(c, gt)
    c.restore()
    clouds_top(c, gt)   # outside the camera zoom so the top band always stays textured (edge check)


def truss(c, k):
    """the steel truss: assembled on the east (right) side, launched west across the slide (NPS)"""
    x1 = SX1 + 60; x0 = lerp(x1, SX0 - 60, ease(k)); y = lambda x: roady(x) - 22
    c.save(); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_source_rgba(0, 0, 0, 0.18); c.move_to(x0, y(x0) + 14); c.line_to(x1, y(x1) + 14); c.set_line_width(14); c.stroke()
    c.set_source_rgb(*TRUSS); c.set_line_width(12)
    c.move_to(x0, y(x0)); c.line_to(x1, y(x1)); c.stroke()
    c.move_to(x0, y(x0) - 110); c.line_to(x1, y(x1) - 110); c.stroke()
    n = max(1, int((x1 - x0) / 60))
    for j in range(n + 1):
        xa = lerp(x0, x1, j / n); c.set_line_width(8); c.move_to(xa, y(xa)); c.line_to(xa, y(xa) - 110); c.stroke()
        if j < n:
            xb = lerp(x0, x1, (j + 1) / n); c.move_to(xa, y(xa) - 110 if j % 2 else y(xa)); c.line_to(xb, y(xb) if j % 2 else y(xb) - 110); c.stroke()
    c.set_source_rgb(*hexc("D8D2C8"))   # concrete abutments
    for x in (SX0 - 80, SX1 + 40):
        c.rectangle(x, roady(x) - 10, 40, 70); c.fill()
    c.restore()


def tsign(c, x, y, t):
    """ROAD CLOSED barrier (red/white stripes)"""
    if t <= 0: return
    k = back(min(1, t / 0.3)); c.save(); c.translate(x, y); c.scale(k, k)
    c.set_source_rgb(*INK); c.set_line_width(10); c.move_to(-150, 0); c.line_to(-150, 130); c.stroke(); c.move_to(150, 0); c.line_to(150, 130); c.stroke()
    c.save(); rrect(c, -220, -70, 440, 90, 10); c.clip()
    for j in range(-6, 8):
        c.set_source_rgb(*(RED if j % 2 else (1, 1, 1))); c.move_to(-220 + j * 70, 20); c.line_to(-180 + j * 70, -70); c.line_to(-110 + j * 70, -70); c.line_to(-150 + j * 70, 20); c.close_path(); c.fill()
    c.restore()
    c.set_source_rgb(*INK); c.set_line_width(5); rrect(c, -220, -70, 440, 90, 10); c.stroke()
    c.set_source_rgb(1, 1, 1); rrect(c, -230, -180, 460, 92, 14); c.fill(); c.set_source_rgb(*RED); c.set_line_width(7); rrect(c, -230, -180, 460, 92, 14); c.stroke()
    text(c, "ROAD CLOSED", 0, -114, 54, col=RED); c.restore()


def gauge(c, x, y, r, level, t, labels=("YEAR", "MONTH", "WEEK", "DAY")):
    """speedometer: needle steps from 'a year' to 'a day'"""
    if t <= 0: return
    k = back(min(1, t / 0.3)); c.save(); c.translate(x, y); c.scale(k, k)
    c.set_source_rgba(0, 0, 0, 0.18); c.arc(8, 10, r, math.pi, 2 * math.pi); c.fill()
    c.set_source_rgb(*CREAM); c.arc(0, 0, r, math.pi, 2 * math.pi); c.close_path(); c.fill()
    for j, col in enumerate(("8DB36B", "F2C14E", "F28C38", "C8423B")):
        c.set_source_rgb(*hexc(col)); c.set_line_width(26); c.arc(0, 0, r - 30, math.pi + j * math.pi / 4 + 0.02, math.pi + (j + 1) * math.pi / 4 - 0.02); c.stroke()
    for j, s in enumerate(labels):
        a = math.pi + (j + 0.5) * math.pi / 4
        text(c, s, math.cos(a) * (r - 90), math.sin(a) * (r - 90) + 10, 26, col=INK)
    a = math.pi + (level + 0.5) * math.pi / 4 + 0.05 * math.sin(t * 30) * (level > 2.5)
    c.set_source_rgb(*INK); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(0, 0); c.line_to(math.cos(a) * (r - 50), math.sin(a) * (r - 50)); c.stroke()
    c.arc(0, 0, 18, 0, 2 * math.pi); c.fill()
    c.set_source_rgb(*INK); c.set_line_width(6); c.arc(0, 0, r, math.pi, 2 * math.pi); c.close_path(); c.stroke()
    text(c, "ROAD SPEED", 0, 56, 30, col=INK); c.restore()


def eyes(c, x, y, s, t, look=0.0, col=(1, 1, 1)):
    """simple drawn eyes on a real photo (the WONDER's personality; no mouth, no lip-sync)"""
    for k in (-1, 1):
        c.set_source_rgba(0, 0, 0, 0.25); c.arc(x + k * 46 * s + 4, y + 6, 34 * s, 0, 2 * math.pi); c.fill()
        c.set_source_rgb(*col); c.arc(x + k * 46 * s, y, 34 * s, 0, 2 * math.pi); c.fill()
        c.set_source_rgb(*INK); c.set_line_width(5 * s); c.arc(x + k * 46 * s, y, 34 * s, 0, 2 * math.pi); c.stroke()
        c.arc(x + k * 46 * s + look * 14 * s, y + 4 * s, 13 * s, 0, 2 * math.pi); c.fill()


def truck_icon(c, x, y, s, t, dump=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgb(*GOLDT); rrect(c, -60, -50, 70, 40, 6); c.fill()
    c.save(); c.translate(-60, -10); c.rotate(-0.6 * dump); c.set_source_rgb(*hexc("D98C2B")); rrect(c, 0, -50, 80, 44, 6); c.fill()
    if dump > 0.3:
        c.set_source_rgb(*RUBBLE)
        for j in range(6): c.arc(-8 - j * 6, -10 + j * 9 * dump, 7, 0, 2 * math.pi); c.fill()
    c.restore()
    c.set_source_rgb(*hexc("3F6E8C")); rrect(c, 20, -48, 44, 38, 8); c.fill()
    c.set_source_rgb(*INK)
    for wx in (-40, 0, 44): c.arc(wx, -6, 13, 0, 2 * math.pi); c.fill()
    c.restore()


def fridge(c, x, y, t, k):
    c.save(); c.translate(x, y); s = back(min(1, k / 0.3)); c.scale(s, s)
    c.set_source_rgba(0, 0, 0, 0.2); rrect(c, -160 + 10, -260 + 14, 320, 520, 30); c.fill()
    c.set_source_rgb(*hexc("EEF3F6")); rrect(c, -160, -260, 320, 520, 30); c.fill()
    c.set_source_rgb(*hexc("CFE9F5")); rrect(c, -130, -230, 260, 460, 18); c.fill()
    c.set_source_rgb(*RUBBLE)
    import random; r = random.Random(2)
    for _ in range(26): c.arc(r.uniform(-110, 110), r.uniform(30, 210), r.uniform(10, 22), 0, 2 * math.pi); c.fill()
    c.set_source_rgb(*hexc("8EC5E8"))
    for j in range(5):
        a = t * 1.5 + j; c.arc(-80 + j * 40, -150 + 30 * math.sin(a), 8, 0, 2 * math.pi); c.fill()
    c.set_source_rgb(*hexc("9AA7B0")); c.set_line_width(8); rrect(c, -160, -260, 320, 520, 30); c.stroke()
    text(c, "DIRT", 0, -30, 60, col=RUBBLE)
    c.restore()


def chrome(c, gt, year=None, yt=0.0):
    """per-scene layer: optional year tag (the 2-line title is drawn once in frame(), so it stays still during pushes)"""
    if year: year_tag(c, year, yt)


# ---------------- scenes (one per line) ----------------
def s0(c, t, d):   # M "Alaska spent two hundred thirty million dollars... because a road kept walking away."
    gt = t; TW = wt(0, "walking", 5.2) - 0.1; TM = wt(0, "two", 1.4)
    if t < TW:
        ph(c, BRIDGE, t, TW, 1.0, 1.12, (0.52, 0.5), (0.56, 0.48))
        stamp(c, "A ROAD THAT WALKS?!", W / 2, 560, t + 1.0, col=GOLDT, fg=INK, size=84, ang=-0.04)
        if t > TM:
            u = min(1, (t - TM) / 1.2); v = int(230 * eout(u))
            pill(c, f"${v} MILLION", W / 2, 760, 90, t - TM, bgc=NAVYT, fg=GOLDT)
        source_tag(c, "Photo: NPS (public domain) · Pretty Rocks bridge, Denali", t - 0.3, y=1250, size=20)
    else:
        tt = t - TW
        world(c, gt, slip=10, flow=gt)
        road_char(c, lerp(560, 760, min(1, tt / 1.6)), roady(560) - 60, 1.3, gt, walk=1.0, look=1)
        label(c, "WALKING AWAY...", 540, 640, tt, col=(1, 1, 1), size=64)
        source_tag(c, "NPS: the Denali Park Road, near mile 45", tt - 0.2, y=1250, size=20)
    chrome(c, gt)


def s1(c, t, d):   # F "[curious] Roads can't walk."
    gt = STARTS[1] + t
    world(c, gt, slip=10, flow=gt, cam=1.25)
    road_char(c, 700, roady(700) - 80, 1.7, gt, walk=0.0, look=-1 if t < 0.8 else 0, mood="shock" if t > 0.9 else "calm")
    for j, (x, y) in enumerate(((360, 720), (520, 640), (700, 700))): label(c, "?", x, y, t - 0.25 - 0.18 * j, col=GOLDT, size=120, stroke=10)
    tag_card(c, "ROADS: NO LEGS (USUALLY)", W / 2, 900, t - 0.6, size=34)
    chrome(c, gt)


def s2(c, t, d):   # M "This one did. Inches a year... then a month, a week, a day."
    gt = STARTS[2] + t
    T = [wt(2, "inches", 0.8), wt(2, "month", 3.2), wt(2, "week", 4.3), wt(2, "day", 5.4)]
    lv = sum(1 for x in T if t >= x) - 1
    slip = [6, 16, 30, 50][max(0, lv)] + 4 * math.sin(t * 2)
    world(c, gt, slip=slip, flow=gt * (1 + max(0, lv) * 2))
    road_char(c, 840, roady(840) - 70, 1.0, gt, walk=0.3 + 0.4 * max(0, lv), look=-1)
    gauge(c, W / 2, 880, 250, max(0, lv), t - 0.1)
    yrs = ["BEFORE 2014", "2017", "2018", "2019"]; lab = ["INCHES A YEAR", "INCHES A MONTH", "INCHES A WEEK", "INCHES A DAY"]
    if lv >= 0:
        year_tag(c, yrs[lv], t - T[lv] + 0.3)
        label(c, lab[lv], W / 2, 560, t - T[lv], col=GOLDT if lv < 3 else RED, size=60)
    source_tag(c, "NPS: inches/year before 2014 -> /month 2017 -> /week 2018 -> /day 2019", t - 0.3, y=1250, size=19)


def s3(c, t, d):   # F "[sarcastic] Great. It's getting fitter."
    gt = STARTS[3] + t
    world(c, gt, slip=50, flow=gt * 6, cam=1.2)
    # flat treadmill under the jogging road
    c.set_source_rgb(*INK); rrect(c, 250, 1130, 600, 50, 20); c.fill()
    c.set_source_rgb(*hexc("444444"))
    for j in range(12): c.rectangle(260 + ((j * 52 - t * 300) % 580), 1140, 26, 30); c.fill()
    c.set_source_rgb(*INK); c.set_line_width(12); c.move_to(820, 1130); c.line_to(860, 900); c.stroke(); rrect(c, 800, 870, 120, 50, 10); c.fill()
    road_char(c, 540, 1088, 1.5, gt, walk=2.2, mood="calm", band=RED)
    label(c, "NEW PERSONAL BEST", W / 2, 640, t - 0.7, col=GOLDT, size=62)
    tag_card(c, "TRAINING SINCE 2014", W / 2, 760, t - 1.0, size=34)
    chrome(c, gt)


def s4(c, t, d):   # M "By 2021, over half an inch... every hour."
    gt = STARTS[4] + t; TH = wt(4, "half", 1.7); TE = wt(4, "every", 3.1)
    world(c, gt, slip=80, flow=gt * 14)
    proof(c, P_PR1, t - 0.1, W / 2, 760, 820, ang=0.02)
    if t > TH: pill(c, "UP TO 0.65 INCHES", W / 2, 1010, 58, t - TH, bgc=RED, fg=(1, 1, 1))
    if t > TE:
        clock(c, 860, 1110, 90, gt * 4, spin=3.0); label(c, "AN HOUR!", 600, 1130, t - TE, col=GOLDT, size=64)
    chrome(c, gt, "2021", t)
    source_tag(c, "Image: NPS (public domain) · NPS: up to 0.65 inches per hour in 2021", t - 0.3, y=1250, size=19)


def s5(c, t, d):   # F "So why was the mountain moving?"
    gt = STARTS[5] + t; TM = wt(5, "mountain", 1.6)
    ph(c, DRILL, t, d, 1.05, 1.15, (0.45, 0.35), (0.5, 0.33))
    eyes(c, 470, 800, 1.4, t, look=-1 if t < TM else 1)
    stamp(c, "SO WHY?", W / 2, 560, t - 0.4, col=NAVYT, size=110, ang=0.04)
    if t > TM: label(c, "*nervous mountain noises*", W / 2, 960, t - TM, col=(1, 1, 1), size=40)
    chrome(c, gt)
    source_tag(c, "Photo: NPS (public domain) — Pretty Rocks, the road on the slide", t - 0.3, y=1250, size=20)


def s6(c, t, d):   # M "It's rubble glued together by ice... and the ice was thawing."
    gt = STARTS[6] + t; TR = wt(6, "rubble", 0.3); TI = wt(6, "ice", 1.7); TT = wt(6, "thawing", 3.3)
    sky(c, hexc("8EC5E8"), hexc("DCEFF7")); clouds_top(c, gt); ground(c, 1330, SLOPE)
    melt = min(1, max(0, (t - TT + 0.4) / 1.0))
    # sun on "thawing"
    if melt > 0:
        c.set_source_rgba(1, 0.82, 0.3, melt); c.arc(860, 560, 70, 0, 2 * math.pi); c.fill()
        c.set_source_rgba(1, 0.82, 0.3, 0.4 * melt); c.arc(860, 560, 100 + 8 * math.sin(gt * 5), 0, 2 * math.pi); c.fill()
    # cut-away block of the slope
    c.save(); rrect(c, 90, 640, 900, 600, 30); c.clip()
    c.set_source_rgb(*lerpc(ICE, hexc("5BA7CF"), melt)); c.paint()
    import random; r = random.Random(9)
    for k in range(70):
        x = r.uniform(100, 980); y = r.uniform(650, 1230); rr = r.uniform(22, 46)
        if t < TR + 0.05 * (k % 10): continue
        y += melt * (30 + (k % 5) * 18) + 6 * melt * math.sin(gt * 4 + k)
        c.set_source_rgb(*(RUBBLE if k % 3 else hexc("7A7A72"))); c.arc(x, y, rr, 0, 2 * math.pi); c.fill()
    if melt > 0:
        c.set_source_rgba(*hexc("2E6E99"), 0.6 * melt)
        for k in range(16): c.arc(120 + k * 56, 1200 - 20 * math.sin(gt * 3 + k), 14, 0, 2 * math.pi); c.fill()
    c.restore()
    c.set_source_rgb(*INK); c.set_line_width(8); rrect(c, 90, 640, 900, 600, 30); c.stroke()
    label(c, "RUBBLE", 300, 610, t - TR, col=(1, 1, 1), size=56)
    label(c, "+ ICE", 720, 610, t - TI, col=ICE, size=56)
    tag_card(c, "NPS: A 'ROCK GLACIER'", W / 2, 760, t - TI - 0.4, size=34)
    if t > TT: stamp(c, "THAWING", W / 2, 960, t - TT, col=RED, size=90, ang=-0.05)
    chrome(c, gt)
    source_tag(c, "NPS: ice-rich permafrost under the road is thawing", t - 0.3, y=1250, size=20)


def s7(c, t, d):   # F "[laughs] The glue melted."
    gt = STARTS[7] + t; TM = wt(7, "melted", 0.7)
    world(c, gt, slip=60, flow=gt * 10, cam=1.15)
    k = min(1, max(0, (t - TM + 0.2) / 0.8))
    c.save(); c.translate(W / 2, 860)
    c.set_source_rgba(*ICE, 0.9); c.save(); c.scale(1 + 1.4 * k, 0.35 + 0.1 * k); c.arc(0, 380 / (0.35 + 0.1 * k) * 0.35, 120, 0, 2 * math.pi); c.restore(); c.fill()
    c.save(); c.scale(1, 1 - 0.55 * k); c.set_source_rgb(1, 1, 1); rrect(c, -110, -200, 220, 330, 40); c.fill()
    c.set_source_rgb(*ICE); rrect(c, -110, -60, 220, 120, 10); c.fill()
    c.set_source_rgb(*hexc("F28C38")); c.move_to(-40, -200); c.line_to(0, -280); c.line_to(40, -200); c.close_path(); c.fill()
    text(c, "ICE GLUE", 0, 18, 44, col=NAVYT); c.restore(); c.restore()
    if t > TM: stamp(c, "OOPS.", W / 2, 600, t - TM, col=RED, size=120, ang=0.06)
    chrome(c, gt)


def s8(c, t, d):   # M "Crews fed it up to a hundred truckloads of gravel a week."
    gt = STARTS[8] + t; TH = wt(8, "hundred", 1.3); TG = wt(8, "gravel", 2.3)
    ph(c, TRUCK, t, d, 1.05, 1.15, (0.5, 0.55), (0.45, 0.55))
    if t > TH:
        u = min(1, (t - TH) / 0.9); pill(c, f"UP TO {int(100 * eout(u))} TRUCKLOADS", W / 2, 560, 66, t - TH, bgc=NAVYT, fg=GOLDT)
    if t > TG:
        label(c, "OF GRAVEL... A WEEK", W / 2, 700, t - TG, col=(1, 1, 1), size=60)
        for j in range(5): truck_icon(c, 200 + j * 170, 1000, 0.9, gt, dump=min(1, max(0, (t - TG - 0.1 * j) / 0.4)))
    chrome(c, gt, "2021", t)
    source_tag(c, "Photo: dimitrisvetsikas1969 / Pixabay · NPS: up to 100 truckloads a week, summer 2021", t - 0.3, y=1250, size=18)


def s9(c, t, d):   # F "That's not a road. That's a pet."
    gt = STARTS[9] + t; TP = wt(9, "pet", 1.9)
    world(c, gt, slip=60, flow=gt * 8, cam=1.2)
    proof(c, P_PUP, t - 0.1, 330, 700, 440, ang=-0.06)
    road_char(c, 700, 1110, 1.3, gt, walk=0.0, look=-1, mood="chill" if t > TP else "calm")
    c.set_source_rgb(*RED); c.move_to(840, 1110); c.line_to(1000, 1110); c.line_to(965, 1175); c.line_to(875, 1175); c.close_path(); c.fill()
    c.set_source_rgb(*RUBBLE); [c.arc(865 + j * 22, 1104, 14, 0, 2 * math.pi) or c.fill() for j in range(6)]
    text(c, "GRAVEL", 920, 1160, 28, col=(1, 1, 1))
    if t > TP: stamp(c, "GOOD ROAD.", 700, 820, t - TP, col=GOLDT, fg=INK, size=70, ang=0.05)
    chrome(c, gt)
    source_tag(c, "Photo: jagdprinzessin / Pixabay", t - 0.3, y=1250, size=20)


def s10(c, t, d):  # M "So they closed it... and built a 475-foot bridge right over the slide."
    gt = STARTS[10] + t; TC = wt(10, "closed", 0.5); TB = wt(10, "built", 1.6); TBR = wt(10, "bridge", 3.8)
    if t < TBR:
        bk = min(1, max(0, (t - TB) / (TBR - TB)))
        world(c, gt, slip=90, bridge=max(0.001, bk) if t > TB else 0, flow=gt * 10)
        tsign(c, 220, 860, t - TC)
        if t > TB: label(c, "BUILT ON THE EAST SIDE...", W / 2 + 40, 600, t - TB, col=(1, 1, 1), size=48)
        if t > TB + 0.8: label(c, "...PUSHED ACROSS (2025)", W / 2 + 40, 680, t - TB - 0.8, col=GOLDT, size=48)
        chrome(c, gt, "AUG 2021", t - TC)
        source_tag(c, "NPS: road closed Aug 2021; bridge launched across the slide in 2025", t - 0.3, y=1250, size=19)
    else:
        tt = t - TBR
        ph(c, AERIAL, tt, d - TBR, 1.05, 1.15, (0.5, 0.45), (0.5, 0.42))
        stamp(c, "475-FT STEEL BRIDGE", W / 2, 560, tt, col=TRUSS, size=76, ang=-0.03)
        chrome(c, gt)
        source_tag(c, "Photo: FHWA (public domain) · NPS: ~475-ft steel truss", tt - 0.2, y=1250, size=20)


def s11(c, t, d):  # F "So the road just... hovers over its own problem."
    gt = STARTS[11] + t; TP = wt(11, "problem", 2.7)
    world(c, gt, slip=0, bridge=1, flow=gt * 14, cam=1.15)
    road_char(c, 600, roady(600) - 150, 0.9, gt, mood="chill", shades=True)
    # grumpy cloud over the slide = the problem
    cx, cy = 560, 1350
    c.set_source_rgb(*hexc("6B6B78"))
    for dx, dy, rr in ((-70, 0, 60), (0, -30, 75), (70, 0, 60), (0, 20, 60)): c.arc(cx + dx, cy + dy, rr, 0, 2 * math.pi); c.fill()
    if t > TP: label(c, "THE PROBLEM", cx, cy - 130, t - TP, col=RED, size=56)
    label(c, "HOVERING", 540, 620, t - 1.0, col=GOLDT, size=70)
    chrome(c, gt)
    source_tag(c, "NPS: the bridge spans the active landslide", t - 0.3, y=1250, size=20)


def s12(c, t, d):  # M "23 thermosiphons keep one end frozen. A fridge... for dirt."
    gt = STARTS[12] + t; TT = wt(12, "thermosiphons", 0.6); TF = wt(12, "frozen", 2.3); TFR = wt(12, "fridge", 3.4)
    if t < TFR:
        sky(c, hexc("8EC5E8"), hexc("DCEFF7")); clouds_top(c, gt); ground(c, 1300, SLOPE)
        proof(c, P_THERMO, t - 0.05, W / 2, 860, 860, ang=0.015)
        if t > TT:
            pill(c, "23 THERMOSIPHONS", W / 2, 560, 62, t - TT, bgc=BLUE, fg=(1, 1, 1))
            arrow(c, [(380, 600), (330, 660), (300, 720)], min(1, (t - TT) / 0.4), col=GOLDT)
        if t > TF: label(c, "KEEP THE GROUND FROZEN", W / 2, 1180, t - TF, col=ICE, size=50)
        snow(c, gt, n=40)
        src = "Photo: FHWA (public domain) · NPS: 23 thermosiphons keep the permafrost frozen"
    else:
        tt = t - TFR
        world(c, gt, slip=0, bridge=1, flow=gt * 4, snowy=True)
        fridge(c, W / 2, 870, gt, tt)
        label(c, "A FRIDGE... FOR DIRT", W / 2, 540, tt - 0.2, col=GOLDT, size=64)
        src = "NPS: under the bridge's east end"
    chrome(c, gt)
    source_tag(c, src, t - 0.3, y=1250, size=19)


def s13(c, t, d):  # F "Follow How On Earth! Next: Seven Wonders, number one... the city that's mostly underground!"
    gt = STARTS[13] + t; TN = wt(13, "next", 1.8) - 0.1; TC = wt(13, "city", 4.4) - 0.1
    if t < TN:
        ph(c, BRIDGE, t, TN, 1.1, 1.16, (0.55, 0.5), (0.56, 0.5), vign=0.2)
        k = back(min(1, t / 0.35)); c.save(); c.translate(W / 2, 640); c.scale(k, k)
        c.set_source_rgba(*NAVYT, 0.96); rrect(c, -420, -110, 840, 220, 30); c.fill()
        text(c, "FOLLOW", 0, -10, 96, col=(1, 1, 1)); text(c, "HOW ON EARTH", 0, 70, 50, col=GOLDT); c.restore()
        src = "Photo: NPS (public domain)"
    else:
        tt = t - TN
        ph(c, MACHU, tt, d - TN, 1.05, 1.15, (0.5, 0.45), (0.5, 0.42))
        pill(c, "NEXT: 7 WONDERS · 1/7", W / 2, 560, 64, tt, bgc=NAVYT, fg=GOLDT)
        if t > TC:
            label(c, "THE CITY THAT'S", W / 2, 720, t - TC, col=(1, 1, 1), size=60)
            stamp(c, "MOSTLY UNDERGROUND?!", W / 2, 840, t - TC - 0.25, col=GOLDT, fg=INK, size=72, ang=0.03)
        src = "Photo: LoggaWiggler / Pixabay"
    source_tag(c, src, t - 0.3, y=1250, size=20)


def s_end(c, t, d):
    ph(c, BRIDGE, t, d, 1.0, 1.06, (0.55, 0.5), (0.55, 0.5), vign=0.2)
    c.set_source_rgba(*INK, 0.2); c.paint()
    end_card_logo(c, t, W / 2, 600, 210, LOGO)
    k = back(min(1, (t + 0.4) / 0.35))
    c.save(); c.translate(W / 2, 1030); c.scale(k, k)
    c.set_source_rgba(*CREAM, 0.97); rrect(c, -460, -120, 920, 250, 36); c.fill()
    c.set_source_rgba(*NAVYT, 1); c.set_line_width(10); rrect(c, -445, -105, 890, 220, 28); c.stroke()
    text(c, "FOLLOW HOW ON EARTH", 0, -15, 62, col=NAVYT)
    text(c, "NEXT: 7 WONDERS #1/7", 0, 62, 46, col=INK)
    c.restore()
    source_tag(c, "Photo: NPS (public domain)", t - 0.3, y=1340, size=20)


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s_end]
assert len(SCENES) == len(STARTS), (len(SCENES), len(STARTS))
PUSH = 0.3


def frame(c, gt, surf):
    i = max((j for j in ORDER if STARTS[j] <= gt + 1e-9), key=lambda j: STARTS[j])
    t = gt - STARTS[i]; d = DURS[i]
    c.set_source_rgb(*INK); c.paint()
    k = ORDER.index(i)
    if k > 0 and t < PUSH:   # soft page push: the old scene slides left, the new one comes in from the right
        p = ORDER[k - 1]; u = ease(t / PUSH)
        c.save(); c.rectangle(0, 0, W * (1 - u), H); c.clip(); c.translate(-W * u, 0); SCENES[p](c, DURS[p] + t, DURS[p]); c.restore()
        c.save(); c.rectangle(W * (1 - u), 0, W * u, H); c.clip(); c.translate(W * (1 - u), 0); SCENES[i](c, t, d); c.restore()
        c.set_source_rgba(*CREAM, 0.9); c.rectangle(W * (1 - u) - 6, 0, 12, H); c.fill()
    else:
        SCENES[i](c, t, d)
    if i != NLINES: title_bar(c, "The Road That Walked Away", "Denali, Alaska")   # persistent title (look v16)
    badge(c, gt)
    if i in MO:
        lt = t - (PRE if k == 0 else 0)
        spk = MO[i].get("speaker")
        if lt >= 0:
            if FIRST.get(spk) == i: name_tag(c, spk, lt + 0.2)
            captions(c, MO[i]["cap"], MO[i]["dur"], lt, speaker=spk, words=MO[i].get("words"))


def events():
    s = STARTS[:]
    ev = [("whoosh", s[k] - 0.05) for k in ORDER[1:] if k in (2, 5, 8, 10, 13, NLINES) and s[k] > 0]
    ev += [("pop", s[k] + 0.05) for k in ORDER[1:] if k not in (2, 5, 8, 10, 13, NLINES)]
    ev += [("thunk", 0.08), ("ding", wt(0, "two", 1.4)), ("tick", wt(0, "million", 2.6)), ("tick", wt(0, "million", 2.6) + 0.12),
           ("crack", wt(0, "walking", 5.2))]
    ev += [("pop", s[1] + 0.3 + 0.18 * j) for j in range(3)] + [("scratch", s[1] + 0.9)]
    ev += [("tick", s[2] + wt(2, w, x)) for w, x in (("inches", 0.8), ("month", 3.2), ("week", 4.3))] + [("thunk", s[2] + wt(2, "day", 5.4))]
    ev += [("ding", s[3] + 0.8), ("buzz", s[3] + 1.2)]
    ev += [("ding", s[4] + wt(4, "half", 1.7))] + [("tick", s[4] + wt(4, "every", 3.1) + 0.1 * j) for j in range(6)]
    ev += [("pop", s[5] + 0.45), ("trombone", s[5] + wt(5, "mountain", 1.6) + 0.2)]
    ev += [("thunk", s[6] + wt(6, "rubble", 0.3)), ("bubble", s[6] + wt(6, "ice", 1.7)), ("bubble", s[6] + wt(6, "thawing", 3.3) + 0.15)]
    ev += [("bubble", s[7] + 0.4), ("trombone", s[7] + wt(7, "melted", 0.7) + 0.1)]
    ev += [("clank", s[8] + wt(8, "hundred", 1.3))] + [("thunk", s[8] + wt(8, "gravel", 2.3) + 0.12 * j) for j in range(5)]
    ev += [("pop", s[9] + 0.2), ("ding", s[9] + wt(9, "pet", 1.9))]
    ev += [("clank", s[10] + wt(10, "closed", 0.5)), ("thunk", s[10] + wt(10, "built", 1.6)), ("boom", s[10] + wt(10, "bridge", 3.8))]
    ev += [("whoosh", s[11] + 1.0), ("thunder", s[11] + wt(11, "problem", 2.7))]
    ev += [("ding", s[12] + wt(12, "thermosiphons", 0.6)), ("pop", s[12] + wt(12, "fridge", 3.4)), ("clank", s[12] + wt(12, "fridge", 3.4) + 0.2)]
    ev += [("ding", s[13] + 0.1), ("pop", s[13] + 0.3), ("ding", s[13] + wt(13, "next", 1.8)), ("boom", s[13] + wt(13, "city", 4.4))]
    ev += [("outro", s[NLINES] + 0.2)]
    return [e for e in ev if e[1] >= 0]


if __name__ == "__main__":
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    if sys.argv[1] == "stills":
        for x in sys.argv[3:]:
            frame(c, float(x), surf); surf.write_to_png(f"{sys.argv[2]}_{x}.png")
    elif sys.argv[1] == "beats":
        for i in ORDER: print(i, round(STARTS[i], 2), round(DURS[i], 2), MO[i]["cap"] if i in MO else "END")
        print("TOTAL", round(TOTAL, 2))
    else:
        json.dump({"total": TOTAL, "events": [e for e in events() if 0 <= e[1] < TOTAL], "voice_offset": PRE, "music_style": "default", "music_fade": 2.6}, open("events.json", "w"))
        a, b = (int(v) for v in sys.argv[2:4]) if len(sys.argv) > 3 else (0, int(math.ceil(TOTAL * FPS)))
        out = sys.argv[4] if len(sys.argv) > 4 else "video.mp4"
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for f in range(a, b):
            frame(c, f / FPS, surf); p.stdin.write(surf.get_data())
        p.stdin.close(); p.wait(); print("frames", a, b, "total", TOTAL)

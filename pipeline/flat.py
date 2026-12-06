"""flat.py (added 2026-12-06, Bidhan's reference video "The Ten Pound Poms") — FLAT ILLUSTRATED STORY look (look v16).
Reference traits (studied 2026-12-06): flat 2-D vector scenes in calm muted colours, tiny faceless characters (round heads,
dot eyes, NO talking mouths -> no lip-sync, nothing "AI-looking"), simple buildings / ships / props, flat maps, small
labels that pop onto key words, a dark year tag top-left, a persistent 2-line title at the top, gentle camera moves,
sound effects on every beat, and a story told as a mystery (surprising hook -> "So why...?" -> back in time -> cause ->
twist -> answer). Ours: original drawings only (never copy that channel's characters, colours or layouts exactly).
Primitives (cairo, 1080x1920):
  sky(c, top, bottom) · ground(c, y, col) · person(c, x, y, s, body, t, wave=0, hat=None, look=0) · crowd(c, x0, x1, y, n, t)
  house(c, x, y, s, wall, roof) · terrace(c, x0, x1, y, h) · label(c, text, x, y, t, col) · year_tag(c, text, t)
  title_bar(c, line1, line2) · tag_card(c, text, x, y, t) · ticket(c, x, y, s, big, small, t) · arrow(c, pts, k)
Real photos still count: cut to a real photo in a rounded frame for proof moments (PLAYBOOK prefers real imagery)."""
import math, cairo
from engine import text, text_w, rrect, hexc, ease, eout, back, lerp, W, H

INK = hexc("2B2B2B"); CREAM = hexc("F3E6C8"); GOLDT = hexc("F2C14E"); RED = hexc("C8423B"); NAVYT = hexc("2F3E4E")
SKYA, SKYB = hexc("8EC5E8"), hexc("D9EEF7"); SAND = hexc("E4C99A"); GRASS = hexc("8DB36B"); SEA = hexc("3F7FA6")
BODY = [hexc(h) for h in ("4E5D6C", "8C4B4B", "6B7F4E", "A0703A", "5B5F8C", "B05A6C", "7A6A58")]
SKIN = [hexc(h) for h in ("F2D3B5", "E0B48E", "C68E63", "9C6B47", "F5E0CC")]


def sky(c, top=SKYA, bottom=SKYB, y1=H):
    g = cairo.LinearGradient(0, 0, 0, y1); g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *bottom)
    c.set_source(g); c.rectangle(0, 0, W, y1); c.fill()


def ground(c, y, col=SAND, edge=None):
    c.set_source_rgb(*col); c.rectangle(0, y, W, H - y); c.fill()
    import random; r = random.Random(int(y))   # flat speckles / tufts so the bottom band isn't flat (edge-band check)
    for _ in range(240):   # 2026-12-06 (019): stronger speckles — +-0.08 gave std ~5 in the bottom 150 px (edge check FAIL)
        x_, y_ = r.uniform(0, W), r.uniform(y + 20, H); d = r.uniform(-0.17, 0.17)
        c.set_source_rgb(*[max(0, min(1, v + d)) for v in col]); c.arc(x_, y_, r.uniform(6, 22), 0, 2 * math.pi); c.fill()
    if edge: c.set_source_rgb(*edge); c.rectangle(0, y, W, 10); c.fill()


def person(c, x, y, s=1.0, body=0, t=0.0, wave=0.0, hat=None, look=0.0, skin=0, scarf=None, walk=0.0):
    """tiny faceless character standing at (x, y = feet): round head, dot eyes, coat, stick legs. No mouth."""
    c.save(); c.translate(x, y); c.scale(s, s)
    bob = 2 * math.sin(t * 3 + x) * walk
    c.set_source_rgb(*INK); c.set_line_width(5); c.set_line_cap(cairo.LINE_CAP_ROUND)
    sw = 10 * math.sin(t * 8 + x) * walk
    c.move_to(-9, -40); c.line_to(-11 - sw, 0); c.stroke(); c.move_to(9, -40); c.line_to(11 + sw, 0); c.stroke()
    bc = BODY[body % len(BODY)] if isinstance(body, int) else body
    c.set_source_rgb(*bc); rrect(c, -22, -110 + bob, 44, 74, 14); c.fill()
    c.set_source_rgba(0, 0, 0, 0.12); c.rectangle(0, -108 + bob, 3, 70); c.fill()
    if wave:   # one arm up waving
        a = -2.2 + 0.4 * math.sin(t * 9)
        c.set_source_rgb(*bc); c.set_line_width(9); c.move_to(18, -95 + bob); c.line_to(18 + 34 * math.cos(a), -95 + bob + 34 * math.sin(a)); c.stroke()
    if scarf: c.set_source_rgb(*scarf); rrect(c, -20, -114 + bob, 40, 12, 5); c.fill()
    hy = -136 + bob
    c.set_source_rgb(*SKIN[skin % len(SKIN)]); c.arc(0, hy, 26, 0, 2 * math.pi); c.fill()
    c.set_source_rgb(*INK); c.set_line_width(3); c.arc(0, hy, 26, 0, 2 * math.pi); c.stroke()
    blink = (t * 0.7 + x * 0.01) % 3.3 < 0.1
    for ex in (-9, 9):
        if blink: c.move_to(ex + 4 * look - 3, hy - 2); c.line_to(ex + 4 * look + 3, hy - 2); c.stroke()
        else: c.arc(ex + 4 * look, hy - 2, 3.2, 0, 2 * math.pi); c.fill()
    if hat == "cap": c.set_source_rgb(*NAVYT); c.arc(0, hy - 8, 26, math.pi, 2 * math.pi); c.fill(); c.rectangle(-4, hy - 12, 40, 8); c.fill()
    elif hat == "hard": c.set_source_rgb(*GOLDT); c.arc(0, hy - 6, 28, math.pi, 2 * math.pi); c.fill(); c.rectangle(-34, hy - 8, 68, 7); c.fill()
    elif hat == "bun": c.set_source_rgb(0.3, 0.2, 0.12); c.arc(0, hy - 30, 11, 0, 2 * math.pi); c.fill(); c.arc(0, hy - 6, 27, math.pi, 2 * math.pi); c.fill()
    c.restore()


def crowd(c, x0, x1, y, n, t, s=0.9, seed=0, walk=0.0):
    for k in range(n):
        x = lerp(x0, x1, (k + 0.5) / n) + 8 * math.sin(k * 7 + seed)
        person(c, x, y + 6 * ((k + seed) % 2), s * (0.85 + 0.15 * ((k * 3 + seed) % 3) / 2), body=k + seed, t=t, skin=k * 2 + seed,
               hat=["cap", None, "bun", None][(k + seed) % 4], walk=walk)


def house(c, x, y, s=1.0, wall=CREAM, roof=RED, door=hexc("6B4A3A")):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgb(*wall); c.rectangle(-120, -150, 240, 150); c.fill()
    c.set_source_rgb(*roof); c.move_to(-145, -150); c.line_to(0, -235); c.line_to(145, -150); c.close_path(); c.fill()
    c.set_source_rgb(*door); c.rectangle(-22, -80, 44, 80); c.fill()
    c.set_source_rgb(*hexc("A9D3EA"))
    for wx in (-80, 50): c.rectangle(wx, -115, 34, 34); c.fill()
    c.restore()


def terrace(c, x0, x1, y, h=230, col=hexc("8E4A3A")):
    c.set_source_rgb(*col); c.rectangle(x0, y - h, x1 - x0, h); c.fill()
    c.set_source_rgba(1, 1, 1, 0.15)
    for xx in range(int(x0) + 20, int(x1) - 20, 46):
        for yy in range(int(y - h) + 20, int(y) - 30, 56): c.rectangle(xx, yy, 24, 32); c.fill()


def label(c, s, x, y, t, col=GOLDT, size=40, stroke=6):
    """small keyword label that pops in (the reference's signature)"""
    if t <= 0: return
    k = back(min(1, t / 0.22)); c.save(); c.translate(x, y); c.scale(k, k)
    text(c, s, 0, 0, size, col=col, stroke=stroke); c.restore()


def tag_card(c, s, x, y, t, size=30):
    if t <= 0: return
    k = back(min(1, t / 0.22)); w = text_w(c, s, size) + 36
    c.save(); c.translate(x, y); c.scale(k, k)
    c.set_source_rgb(1, 1, 1); rrect(c, -w / 2, -size, w, size * 1.6, 10); c.fill()
    c.set_source_rgb(*INK); c.set_line_width(3); rrect(c, -w / 2, -size, w, size * 1.6, 10); c.stroke()
    text(c, s, 0, size * 0.25, size, col=INK); c.restore()


def year_tag(c, s, t, x=70, y=440):
    if t <= 0: return
    a = ease(t / 0.2); w = text_w(c, s, 40) + 30
    c.set_source_rgba(*NAVYT, 0.92 * a); rrect(c, x, y - 36, w, 56, 8); c.fill()
    text(c, s, x + 15, y + 6, 40, col=(1, 1, 1), align="left", alpha=a)


def title_bar(c, line1, line2):
    """persistent 2-line title at the top (inside the safe zone, below the platform UI)"""
    text(c, line1, W / 2, 300, 46, col=(1, 1, 1), stroke=8)   # below the channel badge (y 190)
    text(c, line2, W / 2, 356, 40, col=GOLDT, stroke=8)


def ticket(c, x, y, s, big, small, t, ang=-0.05):
    if t <= 0: return
    k = back(min(1, t / 0.25)); c.save(); c.translate(x, y); c.rotate(ang); c.scale(s * k, s * k)
    c.set_source_rgba(0, 0, 0, 0.2); rrect(c, -150 + 8, -85 + 10, 300, 170, 14); c.fill()
    c.set_source_rgb(*CREAM); rrect(c, -150, -85, 300, 170, 14); c.fill()
    c.set_source_rgb(*INK); c.set_line_width(5); rrect(c, -150, -85, 300, 170, 14); c.stroke()
    c.set_dash([8, 8]); c.move_to(80, -85); c.line_to(80, 85); c.stroke(); c.set_dash([])
    text(c, big, -35, 25, 70, col=RED); text(c, small, -35, -45, 20, col=INK); c.restore()


def arrow(c, pts, k, col=RED, width=8):
    if k <= 0: return
    n = max(2, int(len(pts) * min(1, k)))
    c.set_source_rgb(*col); c.set_line_width(width); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(*pts[0])
    for p in pts[1:n]: c.line_to(*p)
    c.stroke()
    if k >= 1 and len(pts) > 1:
        (x0, y0), (x1, y1) = pts[-2], pts[-1]; a = math.atan2(y1 - y0, x1 - x0)
        c.move_to(x1, y1); c.line_to(x1 - 30 * math.cos(a - 0.5), y1 - 30 * math.sin(a - 0.5))
        c.line_to(x1 - 30 * math.cos(a + 0.5), y1 - 30 * math.sin(a + 0.5)); c.close_path(); c.fill()


# ---------------- added 2026-12-06 (video 019, first full video in look v16) ----------------
import numpy as _np
from PIL import Image as _Image


def clouds_top(c, t, col=(1, 1, 1), alpha=0.95, y=60, seed=3):
    """a drifting row of flat clouds along the top edge — keeps the top 150 px textured on flat-sky scenes
    (edge-band check: a plain gradient sky fails with std < 6)"""
    import random; r = random.Random(seed)
    for k in range(9):
        x = (k * 150 + t * (14 + 6 * (k % 3)) + r.uniform(0, 90)) % (W + 300) - 150
        yy = y + r.uniform(-30, 50); s = r.uniform(0.7, 1.3)
        c.set_source_rgba(*col, alpha)
        for dx, dy, rr in ((0, 0, 46), (50, -18, 56), (105, 0, 44), (52, 14, 50)):
            c.arc(x + dx * s, yy + dy * s, rr * s, 0, 2 * math.pi); c.fill()
    c.set_source_rgba(*hexc("6E9FC2"), 0.35); c.rectangle(0, 0, W, 8); c.fill()


def snow(c, t, n=60, seed=5, alpha=0.8):
    import random; r = random.Random(seed)
    for _ in range(n):
        x0, y0, sp, ph = r.uniform(0, W), r.uniform(0, H), r.uniform(40, 90), r.uniform(0, 6)
        x = (x0 + 25 * math.sin(t + ph)) % W; y = (y0 + t * sp) % H
        c.set_source_rgba(1, 1, 1, alpha); c.arc(x, y, 3 + 3 * (ph % 1), 0, 2 * math.pi); c.fill()


def road_char(c, x, y, s, t, walk=0.0, look=0.0, mood="calm", band=None, shades=False):
    """the personified road (look v16): a grey slab with a dashed centre line, dot eyes (NO mouth) and stick legs.
    walk = leg swing speed (0 = standing); mood: calm / shock (wide eyes) / guilty (eyes to the side) / chill (shut)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    sw = 14 * math.sin(t * 9) * walk; bob = 4 * abs(math.sin(t * 9)) * walk
    c.set_source_rgb(*INK); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for lx, ph in ((-70, 1), (-25, -1), (25, 1), (70, -1)):
        c.move_to(lx, -4 - bob); c.line_to(lx + sw * ph, 46 - bob); c.stroke()
        c.move_to(lx + sw * ph, 46 - bob); c.line_to(lx + sw * ph + 14, 46 - bob); c.stroke()
    c.set_source_rgba(0, 0, 0, 0.2); rrect(c, -112, -66 - bob, 230, 74, 18); c.fill()
    c.set_source_rgb(*hexc("5E5E5E")); rrect(c, -118, -74 - bob, 236, 74, 18); c.fill()
    c.set_source_rgb(*GOLDT); c.set_line_width(6); c.set_dash([24, 18]); c.move_to(-100, -37 - bob); c.line_to(100, -37 - bob); c.stroke(); c.set_dash([])
    if band: c.set_source_rgb(*band); rrect(c, -118, -86 - bob, 236, 18, 8); c.fill()
    ey = -112 - bob; ex = 6 * look
    for k in (-26, 26):
        c.set_source_rgb(1, 1, 1); c.arc(k, ey, 22 if mood == "shock" else 17, 0, 2 * math.pi); c.fill()
        c.set_source_rgb(*INK); c.set_line_width(3); c.arc(k, ey, 22 if mood == "shock" else 17, 0, 2 * math.pi); c.stroke()
        if mood == "chill": c.set_line_width(5); c.move_to(k - 10, ey); c.line_to(k + 10, ey); c.stroke()
        else:
            off = 9 if mood == "guilty" else 0
            c.arc(k + ex + off, ey + 2, 7, 0, 2 * math.pi); c.fill()
    if shades:
        c.set_source_rgb(*INK); rrect(c, -50, ey - 14, 44, 26, 8); c.fill(); rrect(c, 6, ey - 14, 44, 26, 8); c.fill()
        c.rectangle(-8, ey - 6, 16, 5); c.fill()
    c.restore()


_PC = {}


def proof(c, path, t, x, y, w, ang=-0.03, crop=None, col=(1, 1, 1)):
    """real photo as a rounded 'proof' card (look v16: real photos cut in as framed evidence); crop=(x0,y0,x1,y1) fractions"""
    if t <= 0: return 0
    key = (path, int(w), crop)
    if key not in _PC:
        im = _Image.open(path).convert("RGB")
        if crop: im = im.crop((int(crop[0] * im.width), int(crop[1] * im.height), int(crop[2] * im.width), int(crop[3] * im.height)))
        h = int(im.height * w / im.width); a = _np.asarray(im.resize((int(w), h), _Image.LANCZOS))
        buf = _np.zeros((h, int(w), 4), _np.uint8); buf[..., 0] = a[..., 2]; buf[..., 1] = a[..., 1]; buf[..., 2] = a[..., 0]; buf[..., 3] = 255
        buf = _np.ascontiguousarray(buf); _PC[key] = (buf, cairo.ImageSurface.create_for_data(memoryview(buf), cairo.FORMAT_ARGB32, int(w), h), h)
    _, surf, h = _PC[key]
    k = back(min(1, t / 0.3)); z = 1 + 0.04 * min(1, t / 3)
    c.save(); c.translate(x, y); c.scale(k * z, k * z); c.rotate(ang)
    c.set_source_rgba(0, 0, 0, 0.3); rrect(c, -w / 2 + 12, -h / 2 + 16, w, h, 22); c.fill()
    c.save(); rrect(c, -w / 2, -h / 2, w, h, 22); c.clip(); c.set_source_surface(surf, -w / 2, -h / 2); c.paint(); c.restore()
    c.set_source_rgb(*col); c.set_line_width(12); rrect(c, -w / 2, -h / 2, w, h, 22); c.stroke()
    c.restore(); return h


def pill(c, s, x, y, size, t, bgc=NAVYT, fg=(1, 1, 1), alpha=0.95):
    if t <= 0: return
    a = ease(t / 0.25); w = text_w(c, s, size) + 50
    if w > 1000: size *= 1000 / w; w = 1000
    c.set_source_rgba(*bgc, alpha * a); rrect(c, x - w / 2, y - size * 0.85, w, size * 1.4, size * 0.7); c.fill()
    text(c, s, x, y + size * 0.3, size, col=fg, alpha=a)


def stamp(c, s, x, y, t, col=RED, size=100, ang=-0.06, fg=(1, 1, 1)):
    if t <= 0: return
    k = min(1, t / 0.16); sc = lerp(1.6, 1.0, eout(k)); w = text_w(c, s, size) + 70
    if w > 980: size *= 980 / w; w = 980
    h = size * 1.3
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(sc, sc)
    c.set_source_rgba(0, 0, 0, 0.25); rrect(c, -w / 2 + 8, -h / 2 + 10, w, h, 18); c.fill()
    c.set_source_rgb(*col); rrect(c, -w / 2, -h / 2, w, h, 18); c.fill()
    c.set_source_rgb(*fg); c.set_line_width(6); rrect(c, -w / 2 + 12, -h / 2 + 12, w - 24, h - 24, 12); c.stroke()
    text(c, s, 0, size * 0.36, size, col=fg); c.restore()


# colour-coded speakers (PLAYBOOK 2f): each voice gets its own caption colour + a name tag the first time it speaks
SPEAKERS = {"M": ("BRIAN", "storyteller", hexc("5EC2FF")), "F": ("LAURA", "the sceptic", hexc("FF8CC6"))}


def use_speaker_colours(engine_mod, speakers=None):
    """make engine.captions draw each speaker's plain words in their own colour (keywords stay CAP_ACCENT)"""
    global SPEAKERS
    if speakers: SPEAKERS = speakers
    for k, (_, _, col) in SPEAKERS.items():
        engine_mod.SPK_ACCENT[k] = col                                   # the speaker's keywords: full colour
        engine_mod.SPK_TXT[k] = tuple(0.55 * v + 0.45 for v in col)      # plain words: a light tint of the same colour


def name_tag(c, spk, t, y=1318):
    """small pill 'LAURA · the sceptic' in the speaker's colour above the captions (first line of each speaker)"""
    if t <= 0 or spk not in SPEAKERS: return
    name, role, col = SPEAKERS[spk]; s = f"{name} · {role}"; a = ease(t / 0.2); size = 30
    w = text_w(c, s, size) + 46; x = W / 2 - w / 2
    c.set_source_rgba(*INK, 0.85 * a); rrect(c, x, y - size - 8, w, size + 22, (size + 22) / 2); c.fill()
    c.set_source_rgba(*col, a); c.arc(x + 22, y - size * 0.35 + 2, 8, 0, 2 * math.pi); c.fill()
    text(c, s, W / 2 + 10, y, size, col=col, alpha=a)

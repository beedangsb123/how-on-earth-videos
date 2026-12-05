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
    for _ in range(140):
        x_, y_ = r.uniform(0, W), r.uniform(y + 20, H); d = r.uniform(-0.08, 0.08)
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

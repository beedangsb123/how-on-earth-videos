"""Video 038 — ANCIENT 7 #5/7: the Temple of Artemis at Ephesus, "the man who burned a wonder... to get famous" (teased in
037). Posts Sun 27 Dec 2026 10:00 Sydney. ONE cut. Narrator PATRICK (Irish, eleven_v4) + JESSICA (American, reactions).
RELATABLE running gag: the clout-chaser who does something dramatic for attention -> "first influencer" -> "bold content
strategy" -> the city's "we don't say his name" law = my group chat's rule about my ex -> we still know it -> 24 centuries of
attention and I can't get one text back.
Facts: see script_038.json note (Wikipedia Herostratus; World History Encyclopedia Temple of Artemis at Ephesus).
NEW LOOK v35 "clout fire": a drawn reconstruction of the temple (labelled) over real Ephesus photos, REAL fire footage
screen-blended over the drawing (flames rise from the bottom of the frame), a 127-column counter, an influencer profile card
with a follower counter, a content-strategy checklist, a decree card with a redacted name, a pinned group-chat rule, a
BC->AD year odometer, the redaction bar torn off the name, a left-on-read chat, the real lone column that stands today.
NEW transition: EMBER BURN (charred overlay with a glowing ragged edge burns away upward).
No faces: colour-coded captions + name tags. No jokes about Artemis or faith; spice only on the clout-chaser and the reactor.
usage (work dir with meta.json, media/):  python render_038.py stills <prefix> t1 t2 ... | beats | full [a b out]"""
import cairo, json, math, os, sys, glob, subprocess
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine
from engine import *
from photo import Photo, to_ctx, blur, haze
from photo import finish as _finish
from clips import extract, Clip
import flat

Image.MAX_IMAGE_PIXELS = None
INK = hexc("1A1012"); FIRE = hexc("FF7A1A"); EMBER = hexc("D8361E"); GOLDY = hexc("FFC94A"); MARBLE = hexc("F3EBDD")
CREAM = hexc("FFF4E2"); TEAL = hexc("2EC4B6"); PINK = hexc("FF6FA8"); GREY = hexc("8A8079"); STONE = hexc("C9B79C")
engine.CAP_ACCENT = GOLDY


def finish(a, t, **kw): return _finish(haze(a, t), t, **kw)


meta = json.load(open("meta.json")); NL = len(meta); assert NL == 11
PRE, END = 0.2, 2.5
STARTS, DURS = [], []; _t = PRE
for m in meta: STARTS.append(_t); DURS.append(m["dur"]); _t += m["dur"]
STARTS.append(_t); DURS.append(END); TOTAL = _t + END
STARTS[0] = 0.0; DURS[0] += PRE


def wt(i, key, nth=0):
    k = 0
    for w in meta[i]["words"]:
        x = w[0].lower().strip(".,!?'\":")
        if x == key.lower() or (len(key) > 2 and x.startswith(key.lower())):
            if k == nth: return w[1]
            k += 1
    raise KeyError(f"wt: line {i} has no word {key!r} (nth {nth})")


def M(p): return [f for f in sorted(glob.glob(f"media/{p}*")) if os.path.isfile(f) and os.path.getsize(f) > 100][0]


FIRE0 = Clip(extract(M("fire2"), 0.0, 5.5, "clip_fire0", crop=(656, 0, 607, 1080)))    # olenchic 215434 / Pixabay
FIRE1 = Clip(extract(M("fire."), 2.0, 8.0, "clip_fire1", crop=(1312, 0, 1215, 2160)))  # JoshuaWoroniecki 257593 / Pixabay
SITE = Photo(M("site"), maxz=1.2)           # LoggaWiggler 61086 — the lone re-erected column at the temple site
CELSUS = Photo(M("celsus"), maxz=1.2)       # LoggaWiggler 61084 — Library of Celsus, Ephesus
COLUMN = Photo(M("column"), maxz=1.2)       # FlyerBine 213643 — Ephesus columns
INSCR = Photo(M("inscr"), maxz=1.2)         # Trapuzarra 2574310 — Greek inscription, Ephesus
THEATRE = Photo(M("theatre"), maxz=1.2)     # 12019 95558 — Ephesus from the air (theatre)
CAPITAL = Photo(M("capital"), maxz=1.2)     # YvM 629812 — column capital, Ephesus
EVEREST = Photo(M("everest"), maxz=1.2)     # peteranta 3297562 — Mount Everest (teaser)
pill, stamp = flat.pill, flat.stamp
SURF = None

flat.use_speaker_colours(engine, {"M": ("PATRICK", "storyteller", GOLDY), "F": ("JESSICA", "still waiting for a text", PINK)})
FIRST = {}
for _o, m in enumerate(meta): FIRST.setdefault(m["speaker"], _o)


def ph(c, photo, t, d, z0=1.0, z1=1.12, f0=(0.5, 0.5), f1=(0.5, 0.5), vign=0.25, dim=1.0, soft=0):
    k = min(1, max(0, t) / max(d, 0.1)); a = photo.kb(k, z0, z1, f0, f1)
    if soft: a = blur(np.clip(a, 0, 255).astype(np.uint8), soft, dim=1.0).astype(np.float32)
    if dim != 1.0: a = a * dim
    to_ctx(c, finish(a, t, vign=vign))


def fire_over(cl, t, amt=1.0, speed=1.0):
    """screen-blend REAL fire footage over everything drawn so far (black in the clip = no change)"""
    SURF.flush()
    arr = np.ndarray((H, W, 4), np.uint8, SURF.get_data())
    f = cl.at(t % 5.0, speed)[:, :, ::-1].astype(np.float32) * amt
    b = arr[:, :, :3].astype(np.float32)
    arr[:, :, :3] = np.clip(b + f - b * f / 255.0, 0, 255).astype(np.uint8)
    SURF.mark_dirty()


def series_bug(c, x=56, y=284):
    c.save(); c.translate(x, y); c.set_source_rgba(*INK, 0.9); rrect(c, 0, 0, 330, 60, 30); c.fill()
    c.set_source_rgb(*GOLDY); rrect(c, 6, 6, 210, 48, 24); c.fill()
    text(c, "ANCIENT 7", 111, 41, 32, col=INK); text(c, "5/7", 272, 42, 32, col=WHITE); c.restore()


def card(c, x, y, w, h, t, ang=0.0, col=WHITE, r=34):
    if t <= 0: return False
    k = back(min(1, t / 0.3)); c.save(); c.translate(x, y); c.rotate(ang); c.scale(k, k)
    c.set_source_rgba(0, 0, 0, 0.35); rrect(c, -w / 2 + 10, -h / 2 + 14, w, h, r); c.fill()
    c.set_source_rgb(*col); rrect(c, -w / 2, -h / 2, w, h, r); c.fill(); return True


def src(c, s): source_tag(c, s, 1, y=1268, size=20)


def temple(c, cx, by, w, n_cols=8, shown=1.0, char=0.0, t=0.0):
    """drawn reconstruction (Ionic temple front): steps, n columns, entablature, pediment. shown 0..1 builds columns left
    to right; char 0..1 scorches it."""
    colw = w / (n_cols * 1.7); gap = (w - colw * n_cols) / (n_cols - 1); h = w * 0.62
    base = lerpc(MARBLE, (0.16, 0.1, 0.08), char * 0.85); shade = lerpc(STONE, (0.1, 0.06, 0.05), char * 0.85)
    c.save()
    for s in range(3):   # steps
        c.set_source_rgb(*[v * (0.92 - 0.06 * s) for v in base]); c.rectangle(cx - w / 2 - 40 + s * 14, by - 22 * (s + 1), w + 80 - s * 28, 22); c.fill()
    top = by - 66 - h
    for j in range(n_cols):
        if j / n_cols > shown: break
        x = cx - w / 2 + j * (colw + gap)
        g = cairo.LinearGradient(x, 0, x + colw, 0); g.add_color_stop_rgb(0, *shade); g.add_color_stop_rgb(0.45, *base); g.add_color_stop_rgb(1, *shade)
        c.set_source(g); c.rectangle(x, top, colw, h); c.fill()
        c.set_source_rgba(0, 0, 0, 0.12)
        for f in range(1, 4): c.rectangle(x + f * colw / 4 - 1, top + 10, 2, h - 20); c.fill()
        c.set_source_rgb(*base)   # Ionic capital scrolls
        c.rectangle(x - 8, top - 16, colw + 16, 16); c.fill()
        for sx in (x - 4, x + colw + 4): c.arc(sx, top - 6, 11, 0, 2 * math.pi); c.fill()
    if shown >= 1:
        c.set_source_rgb(*shade); c.rectangle(cx - w / 2 - 30, top - 70, w + 60, 54); c.fill()
        c.set_source_rgb(*base); c.rectangle(cx - w / 2 - 30, top - 82, w + 60, 14); c.fill()
        c.move_to(cx - w / 2 - 40, top - 82); c.line_to(cx, top - 82 - w * 0.22); c.line_to(cx + w / 2 + 40, top - 82); c.close_path(); c.fill()
        c.set_source_rgb(*shade); c.move_to(cx - w / 2 + 20, top - 92); c.line_to(cx, top - 82 - w * 0.22 + 22); c.line_to(cx + w / 2 - 20, top - 92); c.close_path(); c.fill()
    if char > 0:   # soot streaks + glowing cracks
        rng = np.random.default_rng(3)
        for k in range(26):
            x = cx + (rng.random() - 0.5) * w; y = top + rng.random() * h
            c.set_source_rgba(*EMBER, 0.6 * char * (0.5 + 0.5 * math.sin(t * 7 + k))); c.set_line_width(3)
            c.move_to(x, y); c.line_to(x + rng.normal() * 18, y + 30 + rng.random() * 40); c.stroke()
    c.restore()


def counter(c, label, val, t, y=440, sub=None, col=GOLDY):
    if not card(c, W / 2, y, 860, 170, t, col=INK): return
    text(c, label, -395, -30, 32, col=CREAM, align="left")
    if sub: text(c, sub, 395, -30, 32, col=FIRE, align="right")
    s = val if isinstance(val, str) else f"{int(val):,}"
    text(c, s, -395, 54, min(84, 84 * 790 / max(1, text_w(c, s, 84))), col=col, align="left")
    c.restore()


def title(c, t):
    ribbon(c, "HE BURNED A WONDER", W / 2, 430, 78, t, bg=INK, fg=WHITE)
    ribbon(c, "TO GET FAMOUS?!", W / 2, 555, 98, t, bg=FIRE, fg=INK)


# ---------------- scenes ----------------
def s0(c, t, d):   # M "Over two thousand years ago, a man burned down one of the Seven Wonders... just to get famous."
    TB = PRE + wt(0, "burned") - 0.1; TS = PRE + wt(0, "seven") - 0.1; TF = PRE + wt(0, "famous") - 0.1
    ph(c, THEATRE, t, d, 1.0, 1.15, (0.5, 0.4), (0.5, 0.5), vign=0.3, dim=0.55)
    temple(c, W / 2, 1230, 760, char=min(1, max(0, t - TB) / 2.5), t=t)
    fire_over(FIRE0, t, amt=0.55 + 0.45 * min(1, max(0, t - TB) / 1.0))
    if t < TS: title(c, 1 + t)
    else: pill(c, "1 OF THE 7 WONDERS · 356 BC", W / 2, 470, 54, t - TS, bgc=INK, fg=WHITE)
    if t > TF: stamp(c, "FOR THE FAME", W / 2, 1150, t - TF, col=EMBER, size=96, ang=-0.05)
    series_bug(c); src(c, "Temple = drawing · fire: olenchic / Pixabay · Ephesus: 12019 / Pixabay")


def s1(c, t, d):   # F "Ah. The first influencer."
    TF = wt(1, "first") - 0.1; TI = wt(1, "influencer") - 0.1
    ph(c, COLUMN, t, d, 1.05, 1.18, (0.5, 0.5), (0.5, 0.45), vign=0.4, dim=0.55)
    if card(c, W / 2, 800, 780, 760, t + 0.15, ang=-0.015, col=CREAM):
        c.set_source_rgb(*FIRE); rrect(c, -390, -380, 780, 230, 34); c.fill(); c.rectangle(-390, -200, 780, 50); c.fill()
        c.set_source_rgb(*INK); c.arc(0, -150, 92, 0, 2 * math.pi); c.fill()
        c.set_source_rgb(*FIRE); c.move_to(-34, -110); c.curve_to(-50, -170, 0, -180, -6, -230); c.curve_to(40, -190, 50, -150, 34, -110); c.close_path(); c.fill()
        text(c, "@herostratus", 0, 0, 54, col=INK); text(c, "Ephesus · 356 BC", 0, 54, 34, col=GREY)
        fol = 0 if t < TF else int(min(1, (t - TF) / 1.2) ** 2 * 2400)
        text(c, f"{fol:,}", -190, 170, 64, col=FIRE); text(c, "YEARS FAMOUS", -190, 214, 28, col=GREY)
        text(c, "1", 190, 170, 64, col=FIRE); text(c, "POST", 190, 214, 28, col=GREY)
        c.set_source_rgb(*INK); rrect(c, -300, 270, 600, 76, 38); c.fill(); text(c, "FOLLOW", 0, 322, 38, col=WHITE)
        c.restore()
    if t > TI: stamp(c, "FIRST INFLUENCER", W / 2, 1150, t - TI, col=PINK, size=88, ang=-0.05)
    series_bug(c); src(c, "Profile = a joke · Photo: FlyerBine / Pixabay (Ephesus)")


def s2(c, t, d):   # M "The Temple of Artemis. A hundred and twenty-seven marble columns... torched, for attention."
    TH = wt(2, "hundred") - 0.1; TC = wt(2, "columns") - 0.1; TT = wt(2, "torched") - 0.1; TA = wt(2, "attention") - 0.1
    ph(c, CAPITAL, t, d, 1.0, 1.1, (0.5, 0.5), (0.5, 0.55), vign=0.3, dim=0.6, soft=10)
    n = 0 if t < TH else int(min(1, (t - TH) / max(0.3, TC - TH + 0.2)) * 127)
    temple(c, W / 2, 1220, 800, shown=n / 127 if t < TC + 0.3 else 1.0, char=0 if t < TT else min(1, (t - TT) / 0.6), t=t)
    if t > TT: fire_over(FIRE0, t - TT, amt=min(1, (t - TT) / 0.3))
    counter(c, "THE TEMPLE OF ARTEMIS", n, t + 0.4, sub="MARBLE COLUMNS")
    if t > TA: stamp(c, "FOR ATTENTION", W / 2, 1150, t - TA, col=EMBER, size=96, ang=-0.05)
    series_bug(c); src(c, "Pliny: 127 columns · reconstruction = drawing · fire: olenchic / Pixabay")


def s3(c, t, d):   # F "Bold content strategy."
    TC = wt(3, "content") - 0.1; TS = wt(3, "strategy") - 0.1
    ph(c, SITE, t, d, 1.1, 1.2, (0.5, 0.5), (0.5, 0.45), vign=0.45, dim=0.5)
    if card(c, W / 2, 800, 800, 620, t + 0.12, ang=0.012, col=CREAM):
        text(c, "CONTENT STRATEGY", 0, -220, 50, col=INK)
        rows = (("post daily", 0.0, False), ("engage with comments", 0.2, False), ("burn a Wonder of the World", TC, True))
        for j, (s_, st, chk) in enumerate(rows):
            if t < st: continue
            yy = -110 + j * 120; q = ease((t - st) / 0.2)
            c.set_source_rgba(*INK, q); c.set_line_width(5); c.rectangle(-340, yy - 30, 56, 56); c.stroke()
            text(c, s_, -255, yy + 12, 40 if j < 2 else 38, col=EMBER if chk else GREY, align="left", alpha=q)
            if chk and t > st + 0.25:
                c.set_source_rgb(*EMBER); c.set_line_width(9); c.move_to(-330, yy); c.line_to(-312, yy + 20); c.line_to(-276, yy - 34); c.stroke()
        c.restore()
    if t > TS: stamp(c, "BOLD", W / 2, 1150, t - TS, col=EMBER, size=130, ang=-0.06)
    series_bug(c); src(c, "Checklist = a joke · Photo: LoggaWiggler / Pixabay (temple site)")


def decree(c, t, rip=0.0, y=760, name_alpha=0.0):
    if not card(c, W / 2, y, 860, 640, t, ang=-0.01, col=hexc("EADBC0")): return
    c.set_source_rgba(0.45, 0.3, 0.15, 0.25); c.set_line_width(6); rrect(c, -400, -290, 800, 580, 22); c.stroke()
    text(c, "BY ORDER OF EPHESUS", 0, -200, 42, col=hexc("5A3A1E"))
    text(c, "Nobody may ever say", 0, -90, 46, col=INK); text(c, "the name of", 0, -30, 46, col=INK)
    q = ease(rip)
    text(c, "HEROSTRATUS", 0, 80, 84, col=EMBER, alpha=max(name_alpha, q))
    if q < 1:   # the redaction bar, torn off sideways when rip goes 0 -> 1
        c.save(); c.translate(q * 900, -q * 120); c.rotate(q * 0.5); c.set_source_rgb(*INK); rrect(c, -330, 20, 660, 90, 10); c.fill(); c.restore()
    text(c, "Penalty: you're the problem now", 0, 200, 30, col=hexc("7A5A3A"))
    c.restore()


def s4(c, t, d):   # M "So the city passed a law. Nobody was allowed to say his name. Ever."
    TL = wt(4, "law") - 0.1; TN = wt(4, "nobody") - 0.1; TE = wt(4, "ever") - 0.1
    ph(c, INSCR, t, d, 1.0, 1.12, (0.45, 0.4), (0.5, 0.45), vign=0.35, dim=0.7)
    if t > TL - 0.1: decree(c, t - TL + 0.3)
    if TL - 0.1 > t: pill(c, "THE CITY'S FIX", W / 2, 560, 60, t + 1, bgc=INK, fg=WHITE)
    if t > TE: stamp(c, "EVER.", W / 2, 1150, t - TE, col=EMBER, size=130, ang=-0.05)
    series_bug(c); src(c, "Ephesus banned his name (damnatio memoriae) · real inscription: Trapuzarra / Pixabay")


def s5(c, t, d):   # F "Oh, that's my group chat's rule about my ex."
    TG = wt(5, "group") - 0.1; TR = wt(5, "rule") - 0.1; TX = wt(5, "ex") - 0.1
    ph(c, INSCR, 3 + t, d, 1.12, 1.2, (0.5, 0.45), (0.5, 0.5), vign=0.45, dim=0.5, soft=8)
    if card(c, W / 2 - 10, 800, 840, 720, t + 0.12, ang=-0.012, col=CREAM):
        c.set_source_rgb(*TEAL); rrect(c, -420, -360, 840, 110, 34); c.fill(); c.rectangle(-420, -300, 840, 50); c.fill()
        text(c, "THE GIRLS (4)", 0, -290, 46, col=WHITE)
        if t > TG:
            c.set_source_rgb(*hexc("FFF0B8")); rrect(c, -380, -210, 760, 210, 26); c.fill()
            text(c, "PINNED RULE", -350, -160, 30, col=GREY, align="left")
            text(c, "we do NOT say", -350, -100, 46, col=INK, align="left"); text(c, "his name. ever.", -350, -40, 46, col=INK, align="left")
        for j, (s_, st) in enumerate((("who are we talking about?", TR), ("we know who", TR + 0.35), ("don't.", TX))):
            if t < st: continue
            k = back(min(1, (t - st) / 0.2)); w = min(740, text_w(c, s_, 40) + 70); me = j == 0; x = 370 - w if me else -370
            c.save(); c.translate(x + w / 2, 70 + j * 100); c.scale(k, k); c.set_source_rgb(*(PINK if me else WHITE)); rrect(c, -w / 2, -38, w, 76, 34); c.fill()
            text(c, s_, 0, 14, 40, col=WHITE if me else INK); c.restore()
        c.restore()
    if t > TX: stamp(c, "SAME RULE", W / 2, 1150, t - TX, col=PINK, size=100, ang=-0.05)
    series_bug(c); src(c, "Chat = a joke · Photo: Trapuzarra / Pixabay")


def s6(c, t, d):   # M "Didn't work. A historian wrote it down... and twenty-four centuries later, we still know it."
    TD = wt(6, "didn't") - 0.1; TH = wt(6, "historian") - 0.1; TT = wt(6, "twenty-four") - 0.1; TS = wt(6, "still") - 0.1
    ph(c, CELSUS, t, d, 1.0, 1.15, (0.5, 0.55), (0.5, 0.4), vign=0.3, dim=0.7)
    if t < TT:
        if t > TH:
            if card(c, W / 2, 760, 820, 460, t - TH, ang=0.02, col=hexc("EADBC0")):
                text(c, "THEOPOMPUS, HISTORIAN:", 0, -120, 40, col=hexc("5A3A1E"))
                k = min(1, (t - TH) / 1.0); s_ = "\"The man who burned it:\""
                c.save(); c.rectangle(-380, -60, 760 * k, 200); c.clip(); text(c, s_, 0, 14, 44, col=INK)
                c.set_source_rgb(*INK); rrect(c, -260, 60, 520, 70, 10); c.fill(); text(c, "NAME WRITTEN DOWN", 0, 108, 30, col=WHITE); c.restore()
                c.set_source_rgb(*INK); c.set_line_width(5); px = -380 + 760 * k; c.move_to(px, 40); c.line_to(px + 30, -30); c.stroke()
                c.restore()
        if t > TD: pill(c, "DIDN'T WORK", W / 2, 470, 64, t - TD, bgc=EMBER, fg=WHITE)
    else:
        yr = roll(-356, 2026, (t - TT) / 1.4)
        counter(c, "THE YEAR", f"{abs(int(yr))} {'BC' if yr < 0 else 'AD'}", 1, y=700, sub="24 CENTURIES LATER")
        if t > TS: stamp(c, "WE STILL KNOW IT", W / 2, 1150, t - TS, col=EMBER, size=82, ang=-0.04)
    series_bug(c); src(c, "Theopompus recorded the name (Philippica) · Library of Celsus, Ephesus: LoggaWiggler / Pixabay")


def roll(a, b, k): return lerp(a, b, ease(max(0, min(1, k))))


def s7(c, t, d):   # F "Don't you dare say it."
    TD = wt(7, "dare") - 0.1
    ph(c, SITE, t, d, 1.15, 1.25, (0.5, 0.5), (0.5, 0.45), vign=0.5, dim=0.45)
    shake = 8 * math.sin(t * 40) if t > TD else 0
    c.save(); c.translate(shake, 0); decree(c, 1, rip=0.0); c.restore()
    if t > TD: stamp(c, "DON'T.", W / 2, 1150, t - TD, col=PINK, size=130, ang=-0.06)
    series_bug(c); src(c, "Photo: LoggaWiggler / Pixabay (temple site)")


def s8(c, t, d):   # M "Herostratus."
    TH = wt(8, "herostratus") - 0.05
    ph(c, SITE, 2 + t, d, 1.25, 1.3, (0.5, 0.45), (0.5, 0.45), vign=0.5, dim=0.5)
    decree(c, 1, rip=0 if t < TH else min(1, (t - TH) / 0.25), name_alpha=0)
    if t > TH: fire_over(FIRE1, t - TH, amt=min(0.7, (t - TH) / 0.3))
    series_bug(c); src(c, "\"Herostratic fame\" = fame at any cost · fire: JoshuaWoroniecki / Pixabay")


def s9(c, t, d):   # F "Twenty-four centuries of attention... and I can't get one text back."
    TA = wt(9, "attention") - 0.1; TC = wt(9, "can't") - 0.1; TB = wt(9, "back") - 0.1
    ph(c, COLUMN, 3 + t, d, 1.15, 1.22, (0.5, 0.45), (0.5, 0.5), vign=0.45, dim=0.5, soft=8)
    if t < TC:
        counter(c, "HEROSTRATUS", "2,382 YEARS", t + 0.3, y=640, sub="OF ATTENTION", col=FIRE)
        if t > TA: pill(c, "STILL TRENDING", W / 2, 860, 60, t - TA, bgc=FIRE, fg=INK)
    else:
        if card(c, W / 2, 780, 800, 560, t - TC + 0.2, ang=-0.012, col=CREAM):
            text(c, "HIM (do not text)", 0, -200, 44, col=INK)
            c.set_source_rgb(*PINK); rrect(c, -60, -90, 420, 84, 38); c.fill(); text(c, "hey :)", 150, -36, 42, col=WHITE)
            c.set_source_rgb(*PINK); rrect(c, -150, 20, 510, 84, 38); c.fill(); text(c, "you up?", 105, 74, 42, col=WHITE)
            text(c, "Read 9:41 pm", 350, 150, 30, col=GREY, align="right")
            dots = int(t * 3) % 4
            text(c, "." * dots, -300, 230, 60, col=GREY, align="left")
            c.restore()
        if t > TB: stamp(c, "LEFT ON READ", W / 2, 1150, t - TB, col=PINK, size=92, ang=-0.05)
    series_bug(c); src(c, "356 BC -> 2026 · chat = a joke · Photo: FlyerBine / Pixabay")


def follow_card(c, y, t, sub):
    if card(c, W / 2, y, 940, 250, t, col=INK):
        c.set_source_rgb(*GOLDY); rrect(c, -470, 105, 940, 20, 10); c.fill()
        text(c, "FOLLOW HOW ON EARTH", 0, -20, 66, col=WHITE); text(c, sub, 0, 64, min(42, 42 * 880 / text_w(c, sub, 42)), col=GOLDY); c.restore()


def s10(c, t, d):   # M "How on Earth? Follow How On Earth for more. Next: what if you dropped Everest in the ocean?"
    TF = wt(10, "follow") - 0.12; TN = wt(10, "next") - 0.12; TD = wt(10, "dropped") - 0.12; TO = wt(10, "ocean") - 0.3
    if t < TN:
        ph(c, SITE, t, d, 1.0, 1.12, (0.5, 0.5), (0.5, 0.4), vign=0.25)
        if t < TF:
            for s_, yy, key, col in (("HOW", 560, "how", WHITE), ("ON", 720, "on", WHITE), ("EARTH?", 910, "earth", GOLDY)):
                if t > wt(10, key) - 0.06: text(c, s_, W / 2, yy, 170 if s_ != "ON" else 130, col=col, stroke=24)
            pill(c, "TODAY: ONE COLUMN LEFT", W / 2, 1120, 54, t, bgc=INK, fg=WHITE)
        else: follow_card(c, 760, t - TF, "A NEW WONDER EVERY DAY")
        src(c, "The temple site today (re-erected column): LoggaWiggler / Pixabay"); series_bug(c)
    else:
        tt = t - TN; ph(c, EVEREST, tt, d - TN, 1.0, 1.1, (0.55, 0.45), (0.6, 0.4), vign=0.2)
        ribbon(c, "NEXT", W / 2, 430, 66, tt, bg=GOLDY, fg=INK)
        if t > TD: pill(c, "WHAT IF YOU DROPPED EVEREST...", W / 2, 560, 56, t - TD, bgc=INK, fg=WHITE)
        if t > TO: stamp(c, "IN THE OCEAN?", W / 2 - 10, 1150, t - TO, col=hexc("1E6FD8"), size=100, ang=-0.04)
        src(c, "Photo: peteranta / Pixabay · Mount Everest")


def s_end(c, t, d):   # same framing as frame 0 -> loops
    ph(c, THEATRE, 0, 1, 1.0, 1.15, vign=0.3, dim=0.55); temple(c, W / 2, 1230, 760, char=0.3, t=t); fire_over(FIRE0, 1 + t, amt=0.6)
    title(c, 2); follow_card(c, 1120, t + 0.1, "NEXT: WHAT IF YOU DROPPED EVEREST IN THE OCEAN?"); series_bug(c)
    src(c, "Temple = drawing · fire: olenchic / Pixabay")


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s_end]
SD = 0.4


def ember_burn(c, t):
    """look v35 transition: a charred overlay with a glowing ragged edge burns away upward, embers drifting"""
    q = ease(t / SD); edge = H * (1 - q)
    if edge <= 0: return
    pts = [(x, edge + 26 * math.sin(x * 0.021 + t * 9) + 14 * math.sin(x * 0.057 - t * 13)) for x in range(0, W + 40, 40)]
    c.move_to(0, 0); c.line_to(W, 0)
    for x, y in reversed(pts): c.line_to(x, y)
    c.close_path()
    g = cairo.LinearGradient(0, 0, 0, max(1, edge)); g.add_color_stop_rgb(0, 0.38, 0.17, 0.09); g.add_color_stop_rgb(1, 0.46, 0.15, 0.05)
    c.set_source(g); c.fill_preserve(); c.new_path()
    rng = np.random.default_rng(int(t * 100) % 7)
    for j in range(int(edge // 11)):   # charred grain lines (edge-band check: no flat band at the top)
        c.set_source_rgba(0.08, 0.03, 0.02, 0.25 + 0.3 * ((j * 37) % 7) / 7); c.rectangle(0, j * 11, W, 4); c.fill()
    for k in range(220):   # texture: ember specks so the overlay is never a flat band
        x = rng.random() * W; y = rng.random() * edge
        c.set_source_rgba(*FIRE, 0.25 + 0.5 * rng.random()); c.arc(x, y, 2 + 4 * rng.random(), 0, 2 * math.pi); c.fill()
    for wdt, col, a in ((26, EMBER, 0.5), (12, FIRE, 0.9), (4, GOLDY, 1.0)):
        c.set_source_rgba(*col, a); c.set_line_width(wdt); c.move_to(*pts[0])
        for p in pts[1:]: c.line_to(*p)
        c.stroke()


def frame(c, gt, surf):
    global SURF
    SURF = surf
    i = max((j for j in range(len(STARTS)) if STARTS[j] <= gt + 1e-9), key=lambda j: STARTS[j]); t = gt - STARTS[i]; d = DURS[i]
    c.set_source_rgb(*INK); c.paint(); SCENES[i](c, t, d)
    if i > 0 and t < SD and i not in (3, 7, 8): ember_burn(c, t)
    badge(c, gt)
    if i < NL:
        lt = t - (PRE if i == 0 else 0)
        if lt >= 0:
            spk = meta[i]["speaker"]
            if FIRST.get(spk) == i: flat.name_tag(c, spk, lt + 0.2)
            captions(c, meta[i]["cap"], meta[i]["dur"], lt, speaker=spk, words=meta[i].get("words"))


def events():
    s = STARTS; p = PRE; ev = [("whoosh", s[k] + 0.05) for k in (1, 2, 4, 6, 9, 10, 11)]
    ev += [("boom", p + wt(0, "burned")), ("crack", p + wt(0, "burned") + .3), ("pop", p + wt(0, "seven")), ("thunk", p + wt(0, "famous"))]
    ev += [("pop", s[1] + .1)] + [("tick", s[1] + wt(1, "first") + 0.12 * j) for j in range(8)] + [("ding", s[1] + wt(1, "influencer"))]
    ev += [("tick", s[2] + wt(2, "hundred") + 0.1 * j) for j in range(10)] + [("boom", s[2] + wt(2, "torched")), ("thunk", s[2] + wt(2, "attention"))]
    ev += [("pop", s[3] + .05), ("pop", s[3] + .25), ("pop", s[3] + wt(3, "content")), ("scratch", s[3] + wt(3, "strategy"))]
    ev += [("pop", s[4] + wt(4, "law")), ("thunk", s[4] + wt(4, "ever"))]
    ev += [("pop", s[5] + wt(5, "group")), ("pop", s[5] + wt(5, "rule")), ("pop", s[5] + wt(5, "rule") + .35), ("ding", s[5] + wt(5, "ex"))]
    ev += [("buzz", s[6] + wt(6, "didn't")), ("pop", s[6] + wt(6, "historian"))] + [("tick", s[6] + wt(6, "twenty-four") + 0.14 * j) for j in range(9)] + [("boom", s[6] + wt(6, "still"))]
    ev += [("thunk", s[7] + wt(7, "dare"))]
    ev += [("scratch", s[8] + wt(8, "herostratus")), ("boom", s[8] + wt(8, "herostratus") + .1)]
    ev += [("ding", s[9] + wt(9, "attention")), ("pop", s[9] + wt(9, "can't")), ("trombone", s[9] + wt(9, "back"))]
    ev += [("pop", s[10] + wt(10, "follow") - .1), ("whoosh", s[10] + wt(10, "next") - .1), ("splash", s[10] + wt(10, "ocean") - .3), ("outro", s[11] + .15)]
    return ev


if __name__ == "__main__":
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    if sys.argv[1] == "stills":
        for x in sys.argv[3:]: frame(c, float(x), surf); surf.write_to_png(f"{sys.argv[2]}_{x}.png")
    elif sys.argv[1] == "beats":
        for i in range(NL): print(i, round(STARTS[i], 2), round(DURS[i], 2), meta[i]["cap"])
        print("TOTAL", round(TOTAL, 2))
    else:
        json.dump({"total": TOTAL, "events": sorted([e for e in events() if 0 <= e[1] < TOTAL], key=lambda e: e[1]), "voice_offset": PRE,
                   "music_style": "arabic", "music_fade": 2.4, "hf_shelf": [4500, -6.0]}, open("events.json", "w"))
        a, b = (int(v) for v in sys.argv[2:4]) if len(sys.argv) > 3 else (0, int(math.ceil(TOTAL * FPS)))
        out = sys.argv[4] if len(sys.argv) > 4 else "video.mp4"
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for f in range(a, b): frame(c, f / FPS, surf); p.stdin.write(surf.get_data())
        p.stdin.close(); p.wait(); print("frames", a, b, "total", TOTAL)

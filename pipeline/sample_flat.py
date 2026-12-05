import sys, math, cairo
sys.path.insert(0, "/home/claude/how-on-earth-videos/pipeline")
from engine import *
from flat import *
def frame(t, out, variant):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    sky(c, hexc("9CC9E6"), hexc("E2F0F7"))
    # far snowy peaks
    for x0, h, col in ((-100, 760, "C9D6E0"), (300, 900, "B7C7D3"), (700, 720, "C9D6E0")):
        c.set_source_rgb(*hexc(col)); c.move_to(x0, 1250); c.line_to(x0 + 300, 1250 - h * 0.6); c.line_to(x0 + 650, 1250); c.close_path(); c.fill()
        c.set_source_rgb(1, 1, 1); c.move_to(x0 + 230, 1250 - h * 0.6 + 50); c.line_to(x0 + 300, 1250 - h * 0.6); c.line_to(x0 + 370, 1250 - h * 0.6 + 50); c.close_path(); c.fill()
    # the slope with the road
    c.set_source_rgb(*hexc("B98B5E")); c.move_to(0, 1050); c.line_to(W, 1250); c.line_to(W, H); c.line_to(0, H); c.close_path(); c.fill()
    ground(c, 1420, hexc("B98B5E"))
    slide = 40 * math.sin(t * 1.5) if variant else 0
    c.set_source_rgb(*hexc("8A6646"))
    for k in range(40): c.arc(380 + (k * 37) % 360, 1180 + (k * 53) % 260 + slide * 0.3, 10 + k % 4 * 4, 0, 2 * math.pi); c.fill()
    c.set_source_rgb(*hexc("5E5E5E")); c.move_to(0, 1150); c.line_to(W, 1350); c.line_to(W, 1390); c.line_to(0, 1190); c.close_path(); c.fill()
    c.set_source_rgb(1, 0.85, 0.3); c.set_dash([30, 30]); c.set_line_width(5); c.move_to(0, 1170); c.line_to(W, 1370); c.stroke(); c.set_dash([])
    # crack in the road
    c.set_source_rgb(*INK); c.set_line_width(6); c.move_to(520, 1230); c.line_to(545, 1260); c.line_to(530, 1290); c.line_to(560, 1330); c.stroke()
    # green park bus (generic)
    c.save(); c.translate(230, 1175); c.rotate(0.18)
    c.set_source_rgb(*hexc("4F7A4C")); rrect(c, -110, -90, 220, 90, 14); c.fill()
    c.set_source_rgb(*hexc("CFE6F2"));
    for k in range(4): c.rectangle(-95 + k * 50, -75, 36, 30); c.fill()
    c.set_source_rgb(*INK); [c.arc(x, 0, 18, 0, 2 * math.pi) or c.fill() for x in (-60, 60)]; c.restore()
    person(c, 760, 1340, 1.1, body=2, t=t, hat="cap", look=-1, scarf=GOLDT)
    person(c, 860, 1370, 1.0, body=4, t=t, hat="hard", look=-1, wave=1)
    title_bar(c, "The Road That Kept Sliding", "Denali, Alaska")
    year_tag(c, "2021", 1)
    label(c, "INCHES A YEAR...", 380, 700, 1, col=WHITE)
    label(c, "0.65 INCHES AN HOUR", 560, 780, 1, col=GOLDT, size=50)
    tag_card(c, "100 TRUCKLOADS OF GRAVEL A WEEK", 540, 920, 1, size=28)
    captions(c, "the ROAD was SLIDING", 3, 1.0, speaker="F")
    badge(c, t)
    s.write_to_png(out)
frame(1.0, "flat_sample.png", 1)

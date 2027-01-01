"""blender_flood.py (2027-01-01, video 044) — a real-scale American street corner standing in N metres of water, rendered in Blender Cycles on the CPU.
Needs: pip install --break-system-packages bpy==5.3.1 (Blender as a Python module, GPL tool; renders are ours). It HAS the OpenImageDenoise denoiser that the apt Blender
4.0.2 lacks: 16 samples look like 48, ~10 s a frame at 540x960 instead of ~33 s. Sky + light = a Poly Haven HDRI (CC0, api.polyhaven.com), which is what makes it look real.
Everything is in metres; water surface is z=0, the street is z=-depth, so the scale is honest. Always tag it "3D illustration" on screen.
usage: python blender_flood.py sky.hdr depth_m out_prefix first last width height samples [skyrot_deg] [frame_step]"""
import bpy, math, random, sys  # bpy must come before addon_utils
import addon_utils
hdr, DEPTH, out, f0, f1, w, h, spp = sys.argv[1], float(sys.argv[2]), sys.argv[3], *map(int, sys.argv[4:9]); ROT = float(sys.argv[9]) if len(sys.argv) > 9 else 100
bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; addon_utils.enable("cycles"); s.render.engine = "CYCLES"; c = s.cycles
c.device = "CPU"; c.samples = spp; c.use_adaptive_sampling = True; c.max_bounces = 6; c.use_denoising = True; c.denoiser = "OPENIMAGEDENOISE"; c.sample_clamp_indirect = 6; s.render.use_persistent_data = True
s.render.resolution_x, s.render.resolution_y, s.render.fps = w, h, 30; s.view_settings.view_transform = "AgX"; s.view_settings.look = "AgX - Medium High Contrast"; s.view_settings.exposure = .35
G = -DEPTH; rnd = random.Random(4)
W = bpy.data.worlds.new("w"); s.world = W; W.use_nodes = True; n, l = W.node_tree.nodes, W.node_tree.links; e = n.new("ShaderNodeTexEnvironment"); e.image = bpy.data.images.load(hdr)
tc, mp = n.new("ShaderNodeTexCoord"), n.new("ShaderNodeMapping"); mp.inputs["Rotation"].default_value = (0, 0, math.radians(ROT)); l.new(tc.outputs["Generated"], mp.inputs[0]); l.new(mp.outputs[0], e.inputs[0]); l.new(e.outputs[0], n["Background"].inputs[0]); n["Background"].inputs[1].default_value = 1.0


def mat(name, col, rough=.5, metal=0., var=.25, scale=14., bump=.0):
    """a painted/real surface is never one colour: noise drives a little colour and roughness variation (dirt, sun-fade)"""
    m = bpy.data.materials.new(name); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; b = N["Principled BSDF"]; b.inputs["Metallic"].default_value = metal
    t, o = N.new("ShaderNodeTexNoise"), N.new("ShaderNodeTexCoord"); t.inputs["Scale"].default_value = scale; t.inputs["Detail"].default_value = 9; L.new(o.outputs["Object"], t.inputs["Vector"])
    r = N.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].position = .32; r.color_ramp.elements[1].position = .68; r.color_ramp.elements[0].color = (*[v * (1 - var) for v in col], 1); r.color_ramp.elements[1].color = (*col, 1); L.new(t.outputs[0], r.inputs[0]); L.new(r.outputs[0], b.inputs["Base Color"])
    q = N.new("ShaderNodeMapRange"); q.inputs["To Min"].default_value = max(.03, rough - .14); q.inputs["To Max"].default_value = min(1, rough + .14); L.new(t.outputs[0], q.inputs[0]); L.new(q.outputs[0], b.inputs["Roughness"])
    if bump: u = N.new("ShaderNodeBump"); u.inputs["Strength"].default_value = bump; u.inputs["Distance"].default_value = .01; L.new(t.outputs[0], u.inputs["Height"]); L.new(u.outputs[0], b.inputs["Normal"])
    return m


STEEL = mat("steel", (.42, .43, .44), .45, .9, .35, 30); WOOD = mat("wood", (.16, .10, .065), .85, 0, .5, 9, .6); WHITE = mat("white", (.78, .78, .75), .4, 0, .12, 6); RED = mat("red", (.50, .012, .016), .38, 0, .22, 9)
ORANGE = mat("orange", (.72, .10, .01), .45, 0, .25, 20); BALL = mat("ball", (.52, .13, .025), .62, 0, .25, 90, .5); BLACK = mat("black", (.015, .015, .015), .5); ROAD = mat("road", (.07, .07, .07), .9, 0, .4, 3); YELLOW = mat("yellow", (.75, .42, .02), .4, 0, .2, 9)


def add(kind, M, loc, rot=(0, 0, 0), scale=None, bevel=0, **k):
    getattr(bpy.ops.mesh, f"primitive_{kind}_add")(location=loc, rotation=rot, **k); o = bpy.context.object; o.data.materials.append(M)
    if scale: o.scale = scale; bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if bevel: b = o.modifiers.new("b", "BEVEL"); b.width = bevel; b.segments = 3
    if kind in ("cylinder", "uv_sphere", "torus"): bpy.ops.object.shade_smooth_by_angle(angle=.6)
    return o


def pole(M, x, y, r, top, r2=None): return add("cone", M, (x, y, (G + top) / 2), radius1=r, radius2=r2 or r, depth=top - G, vertices=32)


def label(t, M, loc, rot, size):
    bpy.ops.object.text_add(location=loc, rotation=rot); o = bpy.context.object; o.data.body = t; o.data.size = size; o.data.align_x = "CENTER"; o.data.align_y = "CENTER"; o.data.extrude = .002; o.data.offset = .004; o.data.materials.append(M); return o


# --- street furniture at true size, standing on the street at z=G
HX, HY = -.55, 6.2                                                                     # basketball hoop: rim 3.05 m above the street
pole(STEEL, HX - .25, HY + 1.25, .075, G + 3.3); add("cylinder", STEEL, (HX - .12, HY + .68, G + 3.28), (math.radians(90), 0, math.radians(-12)), radius=.045, depth=1.25)
add("cube", WHITE, (HX, HY, G + 3.45), scale=(1.83, .035, 1.07), size=1, bevel=.012)
for dx, dz, sx, sz in ((0, .215, .61, .05), (0, -.215, .61, .05), (-.28, 0, .05, .45), (.28, 0, .05, .45)): add("cube", RED, (HX + dx, HY - .022 - .002 * (sx < .1), G + 3.38 + dz), scale=(sx, .006, sz), size=1)
for dx, dz, sx, sz in ((0, .51, 1.83, .05), (0, -.51, 1.83, .05), (-.89, 0, .05, 1.07), (.89, 0, .05, 1.07)): add("cube", RED, (HX + dx, HY - .021 - .002 * (sx < .1), G + 3.45 + dz), scale=(sx, .005, sz), size=1)
add("torus", ORANGE, (HX, HY - .40, G + 3.05), major_radius=.229, minor_radius=.011, major_segments=48); add("cube", ORANGE, (HX, HY - .09, G + 3.05), scale=(.12, .16, .03), size=1)
cu = bpy.data.curves.new("net", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = .004; cu.materials.append(WHITE)
for k in range(12):
    for d in (1, -1):
        sp = cu.splines.new("POLY"); sp.points.add(8)
        for j in range(9): r = .225 - .095 * math.sin(j / 8 * 1.4); a = k / 12 * 2 * math.pi + d * j * math.pi / 12; sp.points[j].co = (HX + r * math.cos(a), HY - .40 + r * math.sin(a), G + 3.05 - j * .052, 1)
s.collection.objects.link(bpy.data.objects.new("net", cu))
SX, SY = 1.15, 5.1                                                                     # stop sign: bottom edge 2.13 m above the street (US standard height in towns)
pole(STEEL, SX, SY + .03, .03, G + 2.95); add("cylinder", WHITE, (SX, SY, G + 2.51), (math.radians(90), math.radians(22.5), math.radians(-7)), vertices=8, radius=.412, depth=.008); add("cylinder", RED, (SX - .0008, SY - .0035, G + 2.51), (math.radians(90), math.radians(22.5), math.radians(-7)), vertices=8, radius=.388, depth=.008)
label("STOP", WHITE, (SX - .001, SY - .0105, G + 2.51), (math.radians(90), 0, math.radians(-7)), .262)
PX = 3.1; pts = []                                                                     # wooden utility poles walking away, with wires
for i in range(9):
    y = 13 + i * 27; x = PX + i * 1.3; pole(WOOD, x, y, .17, G + 10.4, .12); add("cube", WOOD, (x, y - .12, G + 9.6), scale=(2.5, .1, .13), size=1)
    for dx in (-1.05, -.45, .45, 1.05): add("cylinder", STEEL, (x + dx, y - .12, G + 9.74), radius=.035, depth=.14); pts.append((i, dx, x, y))
    if i == 1: add("cylinder", STEEL, (x + .36, y, G + 8.3), radius=.24, depth=.85)
wi = bpy.data.curves.new("wires", "CURVE"); wi.dimensions = "3D"; wi.bevel_depth = .012; wi.materials.append(BLACK)
for dx in (-1.05, -.45, .45, 1.05):
    P = [(PX - 1.3, -14)] + [(x, y) for i, d, x, y in pts if d == dx]
    for (xa, ya), (xb, yb) in zip(P, P[1:]):
        sp = wi.splines.new("POLY"); sp.points.add(14)
        for j in range(15): u = j / 14; sp.points[j].co = (xa + (xb - xa) * u + dx, ya + (yb - ya) * u - .12, G + 9.82 - 3.0 * u * (1 - u) * 1.1, 1)
s.collection.objects.link(bpy.data.objects.new("wires", wi))
add("plane", ROAD, (0, 0, G), size=900)
ball = add("uv_sphere", BALL, (.05, 2.55, .045), segments=48, ring_count=24, radius=.121)
for a in (0, 90): q = add("torus", BLACK, (0, 0, 0), (math.radians(90), 0, math.radians(a)), major_radius=.1205, minor_radius=.0022, major_segments=64); q.parent = ball
q = add("torus", BLACK, (0, 0, 0), major_radius=.1205, minor_radius=.0022, major_segments=64); q.parent = ball

# --- the water: small wind ripples, clear near the surface, blue-green with depth
def ocean(rep, res, size, waves, chop, seed):
    bpy.ops.mesh.primitive_plane_add(size=1); o = bpy.context.object; m = o.modifiers.new("o", "OCEAN"); m.geometry_mode = "GENERATE"; m.repeat_x = m.repeat_y = rep; m.resolution = m.viewport_resolution = res; m.spatial_size = size; m.wave_scale = waves; m.choppiness = chop; m.wind_velocity = 3.2; m.wave_scale_min = .01; m.random_seed = seed
    o.location = (-size * rep / 2, -12, 0); m.time = 1; m.keyframe_insert("time", frame=0); m.time = 1 + 150 / 30 * .8; m.keyframe_insert("time", frame=150)
    try: F = o.animation_data.action.fcurves
    except AttributeError: F = [f for L in o.animation_data.action.layers for st in L.strips for cb in st.channelbags for f in cb.fcurves]
    for f in F:
        for k in f.keyframe_points: k.interpolation = "LINEAR"
    bpy.ops.object.shade_smooth(); return o


wat = ocean(10, 16, 32, .055, .6, 3); M = bpy.data.materials.new("water"); M.use_nodes = True; N, L = M.node_tree.nodes, M.node_tree.links; b = N["Principled BSDF"]
b.inputs["Base Color"].default_value = (.014, .060, .070, 1); b.inputs["Roughness"].default_value = .035; b.inputs["IOR"].default_value = 1.33; b.inputs["Transmission Weight"].default_value = .0
tr = N.new("ShaderNodeBsdfTransparent"); tr.inputs[0].default_value = (.34, .52, .50, 1); fr = N.new("ShaderNodeFresnel"); fr.inputs[0].default_value = 1.33; mx = N.new("ShaderNodeMixShader"); mr = N.new("ShaderNodeMapRange"); mr.inputs["From Max"].default_value = .28; mr.inputs["To Min"].default_value = .62; mr.inputs["To Max"].default_value = 1
bp = N.new("ShaderNodeBump"); nz = N.new("ShaderNodeTexNoise"); cc = N.new("ShaderNodeTexCoord"); nz.inputs["Scale"].default_value = 5.5; nz.inputs["Detail"].default_value = 5; bp.inputs["Strength"].default_value = .10; bp.inputs["Distance"].default_value = .03
L.new(cc.outputs["Object"], nz.inputs["Vector"]); L.new(nz.outputs[0], bp.inputs["Height"]); L.new(bp.outputs[0], b.inputs["Normal"]); L.new(fr.outputs[0], mr.inputs[0]); L.new(mr.outputs[0], mx.inputs[0]); L.new(tr.outputs[0], mx.inputs[1]); L.new(b.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], N["Material Output"].inputs[0]); wat.data.materials.append(M)

cd = bpy.data.cameras.new("c"); cd.lens = 27; cd.sensor_fit = "VERTICAL"; cd.sensor_height = 36; cd.clip_end = 3000; cd.dof.use_dof = True; cd.dof.focus_distance = 5.3; cd.dof.aperture_fstop = 5.6; cam = bpy.data.objects.new("c", cd); s.collection.objects.link(cam); s.camera = cam
N_ = 100
for f in range(0, N_ + 31, 5):                                                         # a slow push in at chin height, breathing a little like a hand-held camera
    u = f / N_; cam.location = (.18 - .22 * u + .008 * math.sin(f * .11), .15 + .75 * u, .46 + .012 * math.sin(f * .17)); cam.rotation_euler = (math.radians(95.5 + .25 * math.sin(f * .09)), math.radians(.3 * math.sin(f * .07)), math.radians(-.6)); cam.keyframe_insert("location", frame=f); cam.keyframe_insert("rotation_euler", frame=f)
    ball.location = (.05 + .05 * u, 2.55, .045 + .010 * math.sin(f * .16)); ball.rotation_euler = (.5 + .06 * math.sin(f * .12), .3 + .004 * f, .4); ball.keyframe_insert("location", frame=f); ball.keyframe_insert("rotation_euler", frame=f)
s.render.use_motion_blur = True; s.render.motion_blur_shutter = .4
s.frame_start, s.frame_end, s.frame_step = f0, f1, int(sys.argv[10]) if len(sys.argv) > 10 else 1; s.render.image_settings.file_format = "JPEG"; s.render.image_settings.quality = 96; s.render.filepath = out; bpy.ops.render.render(animation=True)

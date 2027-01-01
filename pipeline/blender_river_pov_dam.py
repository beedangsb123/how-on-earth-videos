"""River's-eye view down the rock cut, true size in metres: 160 ft (49 m) wide, water near the bottom of ~11 m walls. Photo-scanned CC0 textures + HDRI from Poly Haven."""
import bpy, math, random, sys, mathutils, addon_utils
hdr,out,frame,w,h,spp,rot=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]),float(sys.argv[7]); D="/home/claude/w045/pov/"
bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; addon_utils.enable("cycles"); s.render.engine="CYCLES"; c=s.cycles; c.device="CPU"; c.samples=spp; c.use_denoising=True; c.denoiser="OPENIMAGEDENOISE"; c.max_bounces=6; c.sample_clamp_indirect=4
s.render.resolution_x,s.render.resolution_y=w,h; s.view_settings.view_transform="AgX"; s.view_settings.look="AgX - Medium High Contrast"; s.view_settings.exposure=.3
W=bpy.data.worlds.new("w"); s.world=W; W.use_nodes=True; n,l=W.node_tree.nodes,W.node_tree.links; e=n.new("ShaderNodeTexEnvironment"); e.image=bpy.data.images.load(D+hdr); tc,mp=n.new("ShaderNodeTexCoord"),n.new("ShaderNodeMapping"); mp.inputs["Rotation"].default_value=(0,0,math.radians(rot)); l.new(tc.outputs["Generated"],mp.inputs[0]); l.new(mp.outputs[0],e.inputs[0]); l.new(e.outputs[0],n["Background"].inputs[0])
HAZE=(.60,.56,.52)
def haze(m,far=230):
    N,K=m.node_tree.nodes,m.node_tree.links; o=[x for x in N if x.type=="OUTPUT_MATERIAL"][0]; src=o.inputs[0].links[0].from_socket; cd=N.new("ShaderNodeCameraData"); mr=N.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value=8; mr.inputs["From Max"].default_value=far; mr.inputs["To Max"].default_value=.93; mr.interpolation_type="SMOOTHSTEP"; em=N.new("ShaderNodeEmission"); em.inputs[0].default_value=(*HAZE,1); mx=N.new("ShaderNodeMixShader"); K.new(cd.outputs["View Distance"],mr.inputs[0]); K.new(mr.outputs[0],mx.inputs[0]); K.new(src,mx.inputs[1]); K.new(em.outputs[0],mx.inputs[2]); K.new(mx.outputs[0],o.inputs[0])
def scan(name,a,size,tint=(1,1,1),snow=0):
    m=bpy.data.materials.new(name); m.use_nodes=True; N,K=m.node_tree.nodes,m.node_tree.links; b=N["Principled BSDF"]; g=N.new("ShaderNodeNewGeometry"); mp=N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value=(1/size,)*3; K.new(g.outputs["Position"],mp.inputs[0])
    def im(k,cs=False): t=N.new("ShaderNodeTexImage"); t.image=bpy.data.images.load(D+f"{a}_{k}.jpg"); t.projection="BOX"; t.projection_blend=.25; K.new(mp.outputs[0],t.inputs[0]); t.image.colorspace_settings.name="sRGB" if not cs else "Non-Color"; return t
    d,r,x=im("Diffuse"),im("Rough",1),im("Displacement",1); hv=N.new("ShaderNodeMix"); hv.data_type="RGBA"; hv.blend_type="MULTIPLY"; hv.inputs[0].default_value=1; hv.inputs[7].default_value=(*tint,1); K.new(d.outputs[0],hv.inputs[6]); col=hv.outputs[2]
    if snow:  # snow lies where the surface faces up, broken up by noise
        sp=N.new("ShaderNodeSeparateXYZ"); K.new(g.outputs["Normal"],sp.inputs[0]); nz=N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value=.9; nz.inputs["Detail"].default_value=8; K.new(g.outputs["Position"],nz.inputs["Vector"]); ad=N.new("ShaderNodeMath"); ad.operation="MULTIPLY_ADD"; ad.inputs[1].default_value=.9; K.new(nz.outputs[0],ad.inputs[0]); K.new(sp.outputs["Z"],ad.inputs[2]); mr=N.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value=1.55-snow; mr.inputs["From Max"].default_value=1.72-snow; K.new(ad.outputs[0],mr.inputs[0]); q=N.new("ShaderNodeMix"); q.data_type="RGBA"; q.inputs[7].default_value=(.80,.83,.88,1); K.new(mr.outputs[0],q.inputs[0]); K.new(col,q.inputs[6]); col=q.outputs[2]
    K.new(col,b.inputs["Base Color"]); K.new(r.outputs[0],b.inputs["Roughness"]); u=N.new("ShaderNodeBump"); u.inputs["Strength"].default_value=.9; u.inputs["Distance"].default_value=.12*size/3; K.new(x.outputs[0],u.inputs["Height"]); K.new(u.outputs[0],b.inputs["Normal"]); haze(m); return m
ROCK=scan("rock","rock_face_03",5.5,(.72,.70,.66),.55); BANK=scan("bank","rocky_terrain_02",7,(.85,.83,.8),.95)
noi=mathutils.noise
def grid(name,nu,nv,f,M):
    V=[f(i/nu,j/nv) for i in range(nu+1) for j in range(nv+1)]; F=[(i*(nv+1)+j,(i+1)*(nv+1)+j,(i+1)*(nv+1)+j+1,i*(nv+1)+j+1) for i in range(nu) for j in range(nv)]; m=bpy.data.meshes.new(name); m.from_pydata(V,[],F); m.shade_smooth(); o=bpy.data.objects.new(name,m); s.collection.objects.link(o); o.data.materials.append(M); return o
HALF,TOP,LEN=14.,10.5,420.
for sd in (-1,1):
    def wall(u,v):  # channelled rock: vertical drill benches, blocky relief
        y=-8+LEN*u**1.9; z=-2+(TOP+2)*v; b=.9*noi.noise((y*.16,z*.33,sd*9))+.45*noi.noise((y*.6,z*.9,sd*5))+.16*noi.noise((y*2.1,z*2.6,sd)); st=.55*math.floor(v*3.2)/3
        return (sd*(HALF+st+b),y,z+.25*noi.noise((y*.3,sd*3,0)))
    grid("wall",900,70,wall,ROCK)
    def bank(u,v): y=-8+LEN*u**1.9; x=HALF+.5+34*v; z=TOP+5.5*math.sin(min(1,v*1.5)*math.pi)**.8*(.8+.5*noi.noise((y*.05,v*2,sd)))+.5*noi.noise((y*.4,x*.4,1))-.3; return (sd*x,y,z)
    grid("bank",500,60,bank,BANK)
# water: ocean modifier, real metres
bpy.ops.mesh.primitive_plane_add(size=1); o=bpy.context.object; oc=o.modifiers.new("o","OCEAN"); oc.geometry_mode="GENERATE"; oc.repeat_x=2; oc.repeat_y=8; oc.resolution=13; oc.spatial_size=45; oc.wave_scale=.42; oc.choppiness=1.15; oc.wind_velocity=5.5; oc.wave_scale_min=.03; oc.wave_alignment=.55; oc.wave_direction=math.radians(90); oc.time=frame/30*1.5; oc.use_foam=True; oc.foam_coverage=.12; oc.foam_layer_name="foam"; o.location=(-45,-20,0)
m=bpy.data.materials.new("water"); m.use_nodes=True; N,K=m.node_tree.nodes,m.node_tree.links; b=N["Principled BSDF"]; b.inputs["Base Color"].default_value=(.030,.038,.030,1); b.inputs["Roughness"].default_value=.07; b.inputs["IOR"].default_value=1.33; b.inputs["Specular IOR Level"].default_value=.6
fa=N.new("ShaderNodeAttribute"); fa.attribute_name="foam"; mr=N.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value=.35; mr.inputs["From Max"].default_value=1.3; K.new(fa.outputs["Fac"],mr.inputs[0]); q=N.new("ShaderNodeMix"); q.data_type="RGBA"; q.inputs[6].default_value=(.030,.038,.030,1); q.inputs[7].default_value=(.55,.57,.55,1); K.new(mr.outputs[0],q.inputs[0]); K.new(q.outputs[2],b.inputs["Base Color"])
g=N.new("ShaderNodeNewGeometry"); t=N.new("ShaderNodeTexNoise"); t.inputs["Scale"].default_value=7; t.inputs["Detail"].default_value=7; K.new(g.outputs["Position"],t.inputs["Vector"]); u=N.new("ShaderNodeBump"); u.inputs["Strength"].default_value=.22; u.inputs["Distance"].default_value=.03; K.new(t.outputs[0],u.inputs["Height"]); K.new(u.outputs[0],b.inputs["Normal"]); haze(m,260); o.data.materials.append(m); bpy.ops.object.shade_smooth()
# timber derricks on the rim, 1890s style
WD=bpy.data.materials.new("wood"); WD.use_nodes=True; WD.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value=(.035,.026,.02,1); WD.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value=.9; haze(WD)
def beam(a,b,r=.17):
    a,b=mathutils.Vector(a),mathutils.Vector(b); bpy.ops.mesh.primitive_cylinder_add(vertices=8,radius=r,depth=(b-a).length,location=(a+b)/2); z=bpy.context.object; z.rotation_euler=(b-a).to_track_quat("Z","Y").to_euler(); z.data.materials.append(WD)
def derrick(x,y,k,sd):
    b=TOP+1.5; beam((x,y,b),(x,y,b+15*k),.24); beam((x,y,b+1),(x-sd*13*k,y+2,b+11*k),.16)
    for dx,dy in ((6,5),(6,-5),(-1,8)): beam((x,y,b+15*k),(x+sd*dx*k*1.3,y+dy*k*1.3,b-.5),.06)
    beam((x,y,b+15*k),(x-sd*13*k,y+2,b+11*k),.05); beam((x-sd*13*k,y+2,b+11*k),(x-sd*13*k,y+2,b+2*k),.04)
derrick(20,44,1,1); derrick(-21,78,1.1,-1); derrick(22,125,1,1)

MUD=scan("mud","brown_mud_leaves_01",5,(.75,.68,.60),.9)
fb=lambda p: noi.noise(mathutils.Vector(p))+.5*noi.noise(mathutils.Vector(p)*2.1)+.25*noi.noise(mathutils.Vector(p)*4.3)
def damf(u,v):
    x=-17+34*u; top=6.3+.5*fb((u*7,3,0))-1.1*math.exp(-((u-.55)/.1)**2); q=v*2
    if q<1: y=74-7.5*q; z=-1+(top+1)*q      # face toward us
    else: y=66.5+6*(q-1)+0; z=top
    y=(66.5+9*(1-q)*-1) if q<1 else 66.5+8*(q-1); return (x,y+.9*fb((u*14,v*9,1)),z+.5*fb((u*16,v*8,4)))
grid("dam",220,90,damf,MUD)
LOG=scan("log","brown_mud_leaves_01",1.6,(.42,.33,.27),.62); SNOW=scan("snw","snow_02",3,(1,1,1),0); r2=random.Random(3)
def log(x,y,z1,r,tilt):
    bpy.ops.mesh.primitive_cylinder_add(vertices=14,radius=r,depth=z1+3,location=(x,y,(z1-3)/2)); o=bpy.context.object; o.rotation_euler=(tilt[0],tilt[1],r2.random()*3); o.data.materials.append(LOG); bpy.ops.object.shade_smooth_by_angle(angle=.7)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=12,ring_count=8,radius=r*1.15,location=(x-(0),y-tilt[0]*z1*.5,z1+.02)); c_=bpy.context.object; c_.scale=(1,1,.55); c_.data.materials.append(SNOW); bpy.ops.object.shade_smooth()
x=-13.6
while x<13.6:
    r=r2.uniform(.24,.38); log(x+r,58.4+r2.uniform(-.12,.12),4.3+1.0*noi.noise((x*.45,1,0))+r2.uniform(-.25,.35),r,(r2.uniform(-.05,.02),r2.uniform(-.018,.018))); x+=2*r*.97
for z in (1.3,3.3):
    for k in range(6): bpy.ops.mesh.primitive_cylinder_add(vertices=12,radius=.2,depth=5.2,location=(-12+k*4.9,57.85,z+.1*noi.noise((k,z,0))),rotation=(0,math.radians(90+r2.uniform(-1.2,1.2)),0)); bpy.context.object.data.materials.append(LOG)
cd=bpy.data.cameras.new("c"); cam=bpy.data.objects.new("c",cd); s.collection.objects.link(cam); s.camera=cam; cd.lens=23; cd.dof.use_dof=True; cd.dof.focus_distance=30; cd.dof.aperture_fstop=8
import os
f0,f1,st=[int(v) for v in os.environ["FR"].split(",")]
for f in range(f0,f1+1,st):
    T=f/30; oc.time=T*1.9; y=-4+9*T+1.6*T*T; cam.location=(1.4-.5*T,y,.66+.10*math.sin(T*5.2)+.04*math.sin(T*11)); cam.rotation_euler=(mathutils.Vector((-.6,y+52,5.6))-cam.location).to_track_quat("-Z","Y").to_euler(); cam.rotation_euler.rotate_axis("Z",.022*math.sin(T*3.1)); s.render.filepath=f"{out}{f:04d}.png"; bpy.ops.render.render(write_still=True)

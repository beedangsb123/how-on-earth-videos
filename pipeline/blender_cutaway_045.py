"""blender_cutaway_045.py - a museum-model slice through the ground: lake (near) | city | the canal floor falling away from the lake. Water runs in, frame by frame.
Everything here is a model: the slope is hugely exaggerated, tag it on screen. usage: python cut.py sky.hdr outprefix first last w h spp step"""
import bpy, math, random, sys
import numpy as np, addon_utils
hdr,out=sys.argv[1:3]; f0,f1,w,h,spp,step=map(int,sys.argv[3:9])
bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; addon_utils.enable("cycles"); s.render.engine="CYCLES"; c=s.cycles
c.device="CPU"; c.samples=spp; c.use_adaptive_sampling=True; c.max_bounces=7; c.use_denoising=True; c.denoiser="OPENIMAGEDENOISE"; c.sample_clamp_indirect=5; s.render.use_persistent_data=True
s.render.resolution_x,s.render.resolution_y=w,h; s.view_settings.view_transform="AgX"; s.view_settings.look="AgX - Medium High Contrast"; s.view_settings.exposure=.25
W=bpy.data.worlds.new("w"); s.world=W; W.use_nodes=True; n,l=W.node_tree.nodes,W.node_tree.links; e=n.new("ShaderNodeTexEnvironment"); e.image=bpy.data.images.load(hdr)
tc,mp=n.new("ShaderNodeTexCoord"),n.new("ShaderNodeMapping"); mp.inputs["Rotation"].default_value=(0,0,math.radians(215)); l.new(tc.outputs["Generated"],mp.inputs[0]); l.new(mp.outputs[0],e.inputs[0]); l.new(e.outputs[0],n["Background"].inputs[0]); n["Background"].inputs[1].default_value=1.0
L=15.; CY=-1.3; BACK=7.; LAKE=-9.                 # L = canal length, cut plane at y=CY (front), block goes back to y=BACK
rnd=random.Random(3)
def floor(x): return -2.0-3.9*max(0,x)/L           # canal floor: falls away from the lake (exaggerated)
def ridge(x): return 1.0*math.exp(-((x-9.5)/3.2)**2) # the low ridge the canal had to cut through
def mesh(name,V,F,M,smooth=False):
    m=bpy.data.meshes.new(name); m.from_pydata(V,[],F); m.update(); o=bpy.data.objects.new(name,m); s.collection.objects.link(o); o.data.materials.append(M)
    if smooth: m.shade_smooth()
    return o
def ramp(name,stops,scale,rough=.9,bump=.3,strata=False):
    m=bpy.data.materials.new(name); m.use_nodes=True; N,K=m.node_tree.nodes,m.node_tree.links; b=N["Principled BSDF"]; b.inputs["Roughness"].default_value=rough
    o=N.new("ShaderNodeNewGeometry"); t=N.new("ShaderNodeTexNoise"); t.inputs["Scale"].default_value=scale; t.inputs["Detail"].default_value=11; t.inputs["Roughness"].default_value=.65; K.new(o.outputs["Position"],t.inputs["Vector"])
    r=N.new("ShaderNodeValToRGB"); r.color_ramp.elements.remove(r.color_ramp.elements[0])
    r.color_ramp.elements[0].position=stops[0][0]; r.color_ramp.elements[0].color=(*stops[0][1],1)
    for p,q in stops[1:]: z=r.color_ramp.elements.new(p); z.color=(*q,1)
    if strata:      # layers by height, wobbled by noise
        sep=N.new("ShaderNodeSeparateXYZ"); K.new(o.outputs["Position"],sep.inputs[0]); a=N.new("ShaderNodeMath"); a.operation="MULTIPLY_ADD"; a.inputs[1].default_value=-1/13.; a.inputs[2].default_value=-.03; K.new(sep.outputs["Z"],a.inputs[0])
        t2=N.new("ShaderNodeTexNoise"); t2.inputs["Scale"].default_value=.35; t2.inputs["Detail"].default_value=6; K.new(o.outputs["Position"],t2.inputs["Vector"])
        q=N.new("ShaderNodeMath"); q.operation="MULTIPLY_ADD"; q.inputs[1].default_value=.16; K.new(t2.outputs[0],q.inputs[0]); K.new(a.outputs[0],q.inputs[2]); K.new(q.outputs[0],r.inputs[0])
        mx=N.new("ShaderNodeMix"); mx.data_type="RGBA"; mx.blend_type="OVERLAY"; mx.inputs[0].default_value=.75; K.new(r.outputs[0],mx.inputs[6]); wv=N.new("ShaderNodeTexWave"); wv.bands_direction="Z"; wv.inputs["Scale"].default_value=.42; wv.inputs["Distortion"].default_value=9; wv.inputs["Detail"].default_value=6; wv.inputs["Detail Scale"].default_value=.35; K.new(o.outputs["Position"],wv.inputs["Vector"]); m2=N.new("ShaderNodeMix"); m2.data_type="FLOAT"; m2.inputs[0].default_value=.30; K.new(t.outputs[0],m2.inputs[2]); K.new(wv.outputs["Fac"],m2.inputs[3]); K.new(m2.outputs[0],mx.inputs[7]); K.new(mx.outputs[2],b.inputs["Base Color"])
    else: K.new(t.outputs[0],r.inputs[0]); K.new(r.outputs[0],b.inputs["Base Color"])
    u=N.new("ShaderNodeBump"); u.inputs["Strength"].default_value=bump; u.inputs["Distance"].default_value=.12; K.new(t.outputs[0],u.inputs["Height"]); K.new(u.outputs[0],b.inputs["Normal"]); return m
GRASS=ramp("grass",[(.3,(.035,.06,.012)),(.5,(.09,.13,.03)),(.7,(.17,.17,.06))],3.5,.95,.5)
EARTH=ramp("earth",[(0,(.05,.032,.018)),(.10,(.13,.08,.045)),(.30,(.26,.17,.095)),(.42,(.30,.23,.15)),(.46,(.36,.34,.29)),(.70,(.50,.47,.40)),(.78,(.38,.35,.30)),(.86,(.52,.49,.43)),(1,(.30,.28,.26))],2.2,.95,.45,True)
CONC=ramp("rock",[(.3,(.24,.22,.18)),(.7,(.46,.43,.36))],4,.9,.7)
xs=np.linspace(0,L,131)
def strip(a,b,M,name):                              # quad strip between two polylines
    V=list(a)+list(b); k=len(a); return mesh(name,V,[(i,i+1,k+i+1,k+i) for i in range(k-1)],M)
CB=1.3                                              # canal back wall y
strip([(x,CY,floor(x)) for x in xs],[(x,CY,-24) for x in xs],EARTH,"face")                # section face under the floor
strip([(x,CY,floor(x)) for x in xs],[(x,CB,floor(x)) for x in xs],CONC,"floor")
strip([(x,CB,floor(x)) for x in xs],[(x,CB,ridge(x)) for x in xs],EARTH,"wall")
gy=np.linspace(CB,BACK+8,60); V=[];F=[]             # land behind the canal
import mathutils
for x in xs:
    for y in gy: V.append((x,y,ridge(x)+.10*mathutils.noise.noise((x*.5,y*.5,0))*min(1,(y-CB))))
k=len(gy)
for i in range(len(xs)-1):
    for j in range(k-1): F.append((i*k+j,i*k+j+1,(i+1)*k+j+1,(i+1)*k+j))
mesh("land",V,F,GRASS,True)
# lake bed + lake end wall
def bed(x): return -2.2-3.4*min(1,(-x)/7.)**.8 if x<0 else -2.2
xl=np.linspace(LAKE-14,0,60); strip([(x,CY,bed(x)) for x in xl],[(x,CY,-24) for x in xl],EARTH,"lface"); strip([(x,CY,bed(x)) for x in xl],[(x,BACK+8,bed(x)) for x in xl],CONC,"lbed")
strip([(0,y,-2.2) for y in gy],[(0,y,.02) for y in gy],EARTH,"shore")
# water
wm=bpy.data.materials.new("water"); wm.use_nodes=True; N,K=wm.node_tree.nodes,wm.node_tree.links; b=N["Principled BSDF"]; b.inputs["Base Color"].default_value=(.10,.42,.50,1); b.inputs["Transmission Weight"].default_value=.72; b.inputs["Roughness"].default_value=.06; b.inputs["IOR"].default_value=1.33
g=N.new("ShaderNodeNewGeometry"); mpn=N.new("ShaderNodeMapping"); t=N.new("ShaderNodeTexNoise"); t.inputs["Scale"].default_value=2.2; t.inputs["Detail"].default_value=5; K.new(g.outputs["Position"],mpn.inputs[0]); K.new(mpn.outputs[0],t.inputs["Vector"]); u=N.new("ShaderNodeBump"); u.inputs["Strength"].default_value=.35; u.inputs["Distance"].default_value=.08; K.new(t.outputs[0],u.inputs["Height"]); K.new(u.outputs[0],b.inputs["Normal"])
def box(name,ps,y0,y1,M):                           # ps = [(x,zbottom,ztop)]: closed water body
    V=[];F=[]
    for x,a,z in ps: V+=[(x,y0,a),(x,y0,z),(x,y1,z),(x,y1,a)]
    for i in range(len(ps)-1):
        p=4*i
        for q in range(4): F.append((p+q,p+(q+1)%4,p+4+(q+1)%4,p+4+q))
    F+=[(0,3,2,1),tuple(4*(len(ps)-1)+q for q in range(4))]; return mesh(name,V,F,M)
WL=-.35
box("lake",[(x,bed(x)+.01,WL) for x in xl],CY+.002,BACK+8,wm)
canal=None
def fill(front):
    global canal
    if canal: m=canal.data; bpy.data.objects.remove(canal); bpy.data.meshes.remove(m)
    ps=[]
    for x in np.linspace(0,max(.3,min(L,front)),90):
        top=WL-3.0*x/L; q=max(0,(front-x)); nose=min(1,q/2.3)**.5 if front<L+4 else 1
        ps.append((x,floor(x)+.01,floor(x)+.03+(top-floor(x))*nose+.028*math.sin(x*1.7-front*1.4)*nose))
    canal=box("canal",ps,CY+.002,CB-.002,wm)
# a small city by the lake, trees along the canal
GL=[ramp(f"b{i}",[(.3,tuple(v*.75 for v in q)),(.7,q)],6,.55,.05) for i,q in enumerate(((.33,.15,.09),(.42,.34,.24),(.24,.12,.08),(.5,.45,.38)))]
DK=bpy.data.materials.new("win"); DK.use_nodes=True; DK.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value=(.03,.035,.04,1); DK.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value=.2
def cube(x,y,z,a,b_,c_,M): bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z)); o=bpy.context.object; o.scale=(a,b_,c_); o.data.materials.append(M); return o
for i in range(6):
    for j in range(4):
        x=.75+i*.95; y=CB+.75+j*1.05; H=rnd.uniform(.7,2.3)*(1 if i<5 else .6); a=rnd.uniform(.5,.7); cube(x,y,H/2,a,a,H,GL[rnd.randrange(4)])
        for k_ in range(int(H/.24)):
            z=.16+k_*.24
            if z<H-.08: cube(x,y,z,a+.012,a*.8,.085,DK); cube(x,y,z,a*.8,a+.012,.085,DK)
TR=ramp("tree",[(.3,(.02,.045,.01)),(.7,(.07,.12,.03))],8,1,.8)
for i in range(60):
    x=rnd.uniform(6.6,L-.1); y=CB+.35+rnd.random()**1.5*6; r=rnd.uniform(.13,.30); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=r,location=(x,y,ridge(x)+r*.8)); o=bpy.context.object; o.scale=(1,1,rnd.uniform(1,1.5)); o.data.materials.append(TR)
# a lake steamer
WH=ramp("wh",[(.3,(.6,.6,.57)),(.7,(.8,.79,.75))],5,.4,.02); cube(-2.3,1.4,WL+.1,1.7,.42,.34,GL[2]); cube(-2.2,1.4,WL+.38,1.15,.34,.26,WH); cube(-2.4,1.4,WL+.72,.16,.16,.5,DK)
sun=bpy.data.lights.new("s","SUN"); sun.energy=4.2; sun.angle=.02; so=bpy.data.objects.new("s",sun); so.rotation_euler=(math.radians(52),math.radians(8),math.radians(-38)); s.collection.objects.link(so)
cd=bpy.data.cameras.new("c"); cam=bpy.data.objects.new("c",cd); s.collection.objects.link(cam); s.camera=cam; cd.lens=38
def look(p,q): cam.location=p; cam.rotation_euler=(mathutils.Vector(q)-mathutils.Vector(p)).to_track_quat("-Z","Y").to_euler()
N_=f1 if f1>10 else 116
for f in range(f0,f1+1,step):
    u_=f/116; e_=u_*u_*(3-2*u_); look((-4.2+3.0*e_,-18.6+1.6*e_,4.3-.7*e_),(2.6+2.0*e_,0,-1.9-.6*e_)); fill(.4+L*1.02*min(1,max(0,(u_-.10)/.86))**1.1)
    mpn.inputs["Location"].default_value=(-f*.05,0,f*.01); s.render.filepath=f"{out}{f:04d}.png"; bpy.ops.render.render(write_still=True)

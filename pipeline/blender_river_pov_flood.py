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

FL=scan("fl","rock_wall_10",6,(.62,.57,.50),.02); grid("floor",700,70,lambda u,v:(-16+32*v,-12+LEN*u**1.9,-.05+.22*noi.noise((u*260,v*9,0))+.12*noi.noise((u*700,v*25,1))),FL)
wm=bpy.data.materials.new("water"); wm.use_nodes=True; N,K=wm.node_tree.nodes,wm.node_tree.links; b=N["Principled BSDF"]; b.inputs["Roughness"].default_value=.06; b.inputs["IOR"].default_value=1.33
fa=N.new("ShaderNodeAttribute"); fa.attribute_name="foam"; g=N.new("ShaderNodeNewGeometry"); mp=N.new("ShaderNodeMapping"); K.new(g.outputs["Position"],mp.inputs[0]); fz=N.new("ShaderNodeTexNoise"); fz.inputs["Scale"].default_value=1.7; fz.inputs["Detail"].default_value=12; fz.inputs["Roughness"].default_value=.72; K.new(mp.outputs[0],fz.inputs["Vector"])
ad=N.new("ShaderNodeMath"); ad.operation="ADD"; K.new(fa.outputs["Fac"],ad.inputs[0]); K.new(fz.outputs[0],ad.inputs[1]); mr=N.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value=.98; mr.inputs["From Max"].default_value=1.22; K.new(ad.outputs[0],mr.inputs[0])
q=N.new("ShaderNodeMix"); q.data_type="RGBA"; q.inputs[6].default_value=(.055,.062,.050,1); q.inputs[7].default_value=(.72,.73,.70,1); K.new(mr.outputs[0],q.inputs[0]); K.new(q.outputs[2],b.inputs["Base Color"]); rr=N.new("ShaderNodeMapRange"); rr.inputs["To Min"].default_value=.06; rr.inputs["To Max"].default_value=.75; K.new(mr.outputs[0],rr.inputs[0]); K.new(rr.outputs[0],b.inputs["Roughness"])
t=N.new("ShaderNodeTexNoise"); t.inputs["Scale"].default_value=1.9; t.inputs["Detail"].default_value=9; K.new(mp.outputs[0],t.inputs["Vector"]); u=N.new("ShaderNodeBump"); u.inputs["Strength"].default_value=.55; u.inputs["Distance"].default_value=.22; K.new(t.outputs[0],u.inputs["Height"]); K.new(u.outputs[0],b.inputs["Normal"]); haze(wm,260)
wob=None
def sheet(T):
    global wob
    if wob: m_=wob.data; bpy.data.objects.remove(wob); bpy.data.meshes.remove(m_)
    nu,nv=520,90; V=[];FO=[]
    for i in range(nu+1):
        for j in range(nv+1):
            x=-16+32*j/nv; fr=7+13*T+2.2*T*T+2.6*noi.noise((x*.16,T*1.3,0))+1.0*noi.noise((x*.55,T*2.6,3))-.016*x*x; y=-10+(fr+10)*(i/nu)**.62; d=fr-y; hgt=min(2.3,.16+.50*max(0,d)**.5)*min(1,(d+.02)/.5)**.5
            V.append((x,y,-.12+hgt+(.10+.14*min(1,d/12))*(noi.noise((x*.35,y*.35-T*5,T*1.5))+.5*noi.noise((x*.9,y*.9-T*9,T*2)))*min(1,d))); FO.append(.95*math.exp(-d/7)+.20)
    F=[(i*(nv+1)+j,(i+1)*(nv+1)+j,(i+1)*(nv+1)+j+1,i*(nv+1)+j+1) for i in range(nu) for j in range(nv)]; m_=bpy.data.meshes.new("w"); m_.from_pydata(V,[],F); m_.shade_smooth(); at=m_.attributes.new("foam","FLOAT","POINT"); at.data.foreach_set("value",FO); wob=bpy.data.objects.new("w",m_); s.collection.objects.link(wob); m_.materials.append(wm); mp.inputs["Location"].default_value=(0,-T*9,0)
# timber derricks on the rim, 1890s style
WD=bpy.data.materials.new("wood"); WD.use_nodes=True; WD.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value=(.035,.026,.02,1); WD.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value=.9; haze(WD)
def beam(a,b,r=.17):
    a,b=mathutils.Vector(a),mathutils.Vector(b); bpy.ops.mesh.primitive_cylinder_add(vertices=8,radius=r,depth=(b-a).length,location=(a+b)/2); z=bpy.context.object; z.rotation_euler=(b-a).to_track_quat("Z","Y").to_euler(); z.data.materials.append(WD)
def derrick(x,y,k,sd):
    b=TOP+1.5; beam((x,y,b),(x,y,b+15*k),.24); beam((x,y,b+1),(x-sd*13*k,y+2,b+11*k),.16)
    for dx,dy in ((6,5),(6,-5),(-1,8)): beam((x,y,b+15*k),(x+sd*dx*k*1.3,y+dy*k*1.3,b-.5),.06)
    beam((x,y,b+15*k),(x-sd*13*k,y+2,b+11*k),.05); beam((x-sd*13*k,y+2,b+11*k),(x-sd*13*k,y+2,b+2*k),.04)
derrick(20,44,1,1); derrick(-21,78,1.1,-1); derrick(22,125,1,1)

cd=bpy.data.cameras.new("c"); cam=bpy.data.objects.new("c",cd); s.collection.objects.link(cam); s.camera=cam; cd.lens=22
import os
f0,f1,st=[int(v) for v in os.environ["FR"].split(",")]
for f in range(f0,f1+1,st):
    T=f/30; sheet(T); y=-6+5.5*T; cam.location=(-1.2+.3*T,y,5.4); cam.rotation_euler=(mathutils.Vector((1,y+40,2.6))-cam.location).to_track_quat("-Z","Y").to_euler(); s.render.filepath=f"{out}{f:04d}.png"; bpy.ops.render.render(write_still=True)

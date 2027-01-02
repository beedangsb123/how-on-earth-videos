import sys,json,math; sys.path.insert(0,'/home/claude/how-on-earth-videos/pipeline')
import terrain3d as t, numpy as np
BOX={'sal':(-117.0,31.75,-114.2,34.05),'big':(-117.2,30.9,-113.4,34.05)}
UN={'sal':json.load(open('/home/claude/w046/t3d/info.json'))['unit_per_m'],'big':json.load(open('/home/claude/w046/t3d/big.json'))['unit_per_m']}
def D(m,b='sal'): return (m+60)*UN[b]
def XY(lon,lat,b='sal'):
    B=BOX[b]; x0,y0=t._px(B[0],B[3],9); x1,y1=t._px(B[2],B[1],9); x,y=t._px(lon,lat,9); s=2/(x1-x0); return (x-x0)*s-1,(y-y0)*s-(y1-y0)*s/2
def key(tt,p,py,l,ly,w,b='sal'): a,c=XY(*p,b),XY(*l,b); return dict(t=tt,pos=[a[0],py,a[1]],look=[c[0],ly,c[1]],water=D(w,b))
K={'A':[key(0,(-115.35,32.72),.30,(-115.95,33.45),-.02,-83),key(1,(-115.47,32.82),.25,(-115.97,33.45),-.02,-60)],
   'C':[key(0,(-115.05,32.75),.16,(-115.9,33.42),-.02,-78),key(1,(-115.25,32.78),.20,(-115.95,33.42),-.02,-60)],
   'B':[key(0,(-116.55,34.35),1.0,(-115.02,32.72),-.05,-87,'big'),key(.48,(-116.50,34.27),.95,(-115.03,32.73),-.05,-87,'big'),key(1,(-116.42,34.16),.88,(-115.05,32.75),-.05,-73,'big')]}
TER={'A':'sal','C':'sal','B':'big'}
def project(n,u,lon,lat,h=0.,W=1080,H=1920):
    """screen position of a real place for camera n at time u (same maths as terrain3d.html)"""
    u=min(1,max(0,u)); ks=K[n]; i=0
    while i<len(ks)-2 and u>ks[i+1]['t']: i+=1
    a,b=ks[i],ks[i+1]; u=(u-a['t'])/(b['t']-a['t']); u=u*u*(3-2*u); P=np.array(a['pos'])*(1-u)+np.array(b['pos'])*u; L=np.array(a['look'])*(1-u)+np.array(b['look'])*u
    f=L-P; f/=np.linalg.norm(f); r=np.cross(f,[0,1,0]); r/=np.linalg.norm(r); up=np.cross(r,f); x,z=XY(lon,lat,TER[n]); q=np.array([x,D(h,TER[n]),z])-P; d=q@f; k=(H/2)/math.tan(math.radians(22))
    return W/2+k*(q@r)/d, H/2-k*(q@up)/d
if __name__=='__main__':
    n=sys.argv[1]; d=TER[n]
    if sys.argv[2]=='s': t.render(d,f'{n}-%d.jpg',K[n],3,frames=[float(x) for x in sys.argv[3:]],w=540,h=960)
    else: t.render(d,f'{n}.mp4',K[n],float(sys.argv[2]))

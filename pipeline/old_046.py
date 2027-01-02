import cv2,numpy as np,sys
sys.path.insert(0,'/home/claude/w046/src')
W,H=1200,2100   # working size (margin for camera moves)
rng=np.random.default_rng(4)
def page(n): return cv2.imread(f'/home/claude/w046/src/bwb_S0-ELC-903/bwb_S0-ELC-903_0{n}.jp2')
def descreen(a):
    g=cv2.cvtColor(a,6).astype(np.float32); g=cv2.GaussianBlur(g,(0,0),2.1); g=cv2.bilateralFilter(g,7,18,5)
    return g
def tone(g,lo=1,hi=99,gam=.92):
    a,b=np.percentile(g,(lo,hi)); g=np.clip((g-a)/(b-a),0,1)**gam
    return g
def clean_sky(g,hor,lo=.42,hi=.60,keep=()):
    """the print on the back of the page shines through the plain sky: replace only bright sky pixels above hor(x) by a smooth sky; masts, hats and smoke stay"""
    h,w=g.shape; y=np.arange(h)[:,None]/h; line=np.interp(np.arange(w)/w,[q[0] for q in hor],[q[1] for q in hor])[None]; reg=np.clip((line-y)*40,0,1)
    m=(g>hi)*reg; num=cv2.GaussianBlur((g*m).astype(np.float32),(0,0),70); den=cv2.GaussianBlur(m.astype(np.float32),(0,0),70)+1e-3; bg=num/den
    lo=np.full(g.shape,lo,np.float32); hi=np.full(g.shape,hi,np.float32)
    for x0,y0,x1,y1 in keep: a=np.zeros(g.shape,np.float32); a[int(y0*h):int(y1*h),int(x0*w):int(x1*w)]=1; a=cv2.GaussianBlur(a,(0,0),8); lo=lo*(1-a)+.80*a; hi=hi*(1-a)+.93*a
    k=np.clip((g-lo)/(hi-lo),0,1)*reg*(den>.03); return (g*(1-k)+np.minimum(1,bg)*k).astype(np.float32)
def make(name,g,ph,top,fx,skyfade=60,warm=(.86,.95,1.03)):
    """g 0..1 gray photo; ph = height on canvas; top = y; fx = focus x 0..1"""
    k=ph/g.shape[0]; p=cv2.resize(g,None,fx=k,fy=k,interpolation=cv2.INTER_LANCZOS4 if k>1 else cv2.INTER_AREA)
    b=cv2.GaussianBlur(p,(0,0),2.2*max(1,k)); p=np.clip(p+.9*(p-b),0,1)
    x0=int(np.clip(fx*p.shape[1]-W/2,0,p.shape[1]-W)); p=p[:,x0:x0+W]; assert p.shape[1]==W,(name,p.shape)
    o=np.zeros((H,W),np.float32); y1=min(H,top+ph); o[top:y1]=p[:y1-top]
    n=cv2.GaussianBlur(rng.normal(0,1,(H,W)).astype(np.float32),(0,0),1.6); n/=n.std(); sm=cv2.resize(rng.normal(0,1,(12,8)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)
    if top>0:   # the plain sky goes on upwards
        row=cv2.GaussianBlur(p[8:40].mean(0)[None],(0,0),60)[0]; ext=row[None]*np.linspace(.86,1,top)[:,None]+(.02*sm[:top])*np.linspace(1,0,top)[:,None]; o[:top]=ext
        f=np.linspace(0,1,skyfade)[:,None]; o[top:top+skyfade]=o[top:top+skyfade]*f+row[None]*(1-f)
    if y1<H:    # below: the ground fades into dark paper, no mirror
        m=H-y1; row=cv2.GaussianBlur(p[-60:].mean(0)[None],(0,0),90)[0]; o[y1:]=row[None]*np.linspace(.62,.34,m)[:,None]+.03*sm[y1:]+.012*n[y1:]
        L=260; f=(np.linspace(1,0,L)[:,None])**.8; o[y1-L:y1]=o[y1-L:y1]*f+(row[None]*.62+.03*sm[y1-L:y1])*(1-f)
    o=np.clip(o,0,1)*225+14; rgb=np.stack([o*warm[0],o*warm[1],o*warm[2]],2); cv2.imwrite(f'/home/claude/w046/img/{name}.png',np.clip(rgb,0,255).astype(np.uint8))
def cory(n,x,y,w,h,rot=0,m=26,ml=None):
    a=page(n); c=(x+w/2,y+h/2); a=cv2.warpAffine(a,cv2.getRotationMatrix2D(c,rot,1),(a.shape[1],a.shape[0])); return tone(descreen(a[y+m:y+h-m,x+(m if ml is None else ml):x+w-m]))
def kennan(n,m=12):
    g=cv2.cvtColor(cv2.imread(f'/home/claude/w046/src/pg/{n:03d}.jpg'),6).astype(np.float32); g=cv2.GaussianBlur(g,(0,0),.9); return tone(g[m:-m,m:-m])
if __name__=='__main__':
    C=clean_sky
    make('gate01',C(cory(129,150,1660,1469,930,.2),[(0,.19),(1,.17)],.35,.6,[(.5,.0,.64,.24)]),1500,330,.55)
    make('fail46',C(cory(269,228,590,1462,770,.5,26,6),[(0,.45),(.25,.45),(.3,.33),(1,.36)],.42,.6,[(0,.17,.1,.5),(.085,.17,.165,.5)]),1480,330,.25)
    make('rails34',C(cory(243,109,330,1462,1050,0),[(0,.28),(.4,.3),(1,.33)],.5,.66,[(.5,0,1,.35)]),1500,330,.55)
    make('roar33',C(cory(239,129,1365,1470,1300,.0),[(0,0),(.12,0),(.6,.42),(1,.44)]),1640,300,.42)
    make('break35',C(cory(243,109,1670,1462,935,0),[(0,.34),(1,.33)]),1480,330,.72)
    make('fall32',C(cory(239,136,325,1467,845,0),[(0,.25),(1,.23)]),1400,420,.55)
    make('town28',C(cory(217,185,1190,1466,605,.3),[(0,.27),(1,.27)]),1420,380,.30)
    make('matt30',C(cory(233,150,455,1462,850,.6),[(0,.2),(1,.2)]),1480,330,.45)
    make('chan13',kennan(13),1450,380,.62)
    make('sea02',kennan(2),1750,120,.47)
    make('dam50',kennan(17),1450,330,.62)

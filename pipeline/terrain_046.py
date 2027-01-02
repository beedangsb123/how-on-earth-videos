import sys,json; sys.path.insert(0,'/home/claude/how-on-earth-videos/pipeline')
import terrain3d as t, cv2, numpy as np
LON0,LAT0,LON1,LAT1=-117.0,31.75,-114.2,34.05
# 1) basin model. The satellite picture shows today's water, so the lake is painted over with the salt flat around it; the floor is a simple bowl to the real deepest point (-84.4 m / -277 ft)
_m=t.mosaic; LV=-60.0
def mosaic(tpl,a,b,c,d,z):
    im=_m(tpl,a,b,c,d,z); A=a
    if 'terrarium' in tpl:
        h=im[...,2].astype(np.float32)*256+im[...,1]+im[...,0]/256.-32768; h=cv2.medianBlur(h.astype(np.float32),5)
        m=(np.abs(h-np.median(h[(h<-66)&(h>-78)]))<1.2).astype(np.uint8); n,l,s,_=cv2.connectedComponentsWithStats(m); k=1+np.argmax(s[1:,4]); lake=(l==k).astype(np.uint8); lake=cv2.morphologyEx(lake,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8))
        dt=cv2.distanceTransform(lake,cv2.DIST_L2,5); dt/=dt.max(); print('lake level',np.median(h[lake>0]),'px',lake.sum()); h2=np.where(lake>0,np.median(h[lake>0])-(84.4+np.median(h[lake>0]))*np.clip(dt*1.6,0,1)**.8,h)
        np.save('lake.npy',lake); q=h2+32768; im=np.stack([np.round((q%1)*255.9),np.floor(q)%256,np.floor(q)//256],2).astype(np.uint8); return im
    b_,g,r=[im[...,i].astype(int) for i in range(3)]; w=((r<60)&(g<75)&(b_<95)).astype(np.uint8); n,l,s,_=cv2.connectedComponentsWithStats(w); X0,Y0=t._px(a,d,z); sx,sy=t._px(-115.85,33.3,z); k=l[int(sy-Y0),int(sx-X0)]; w=(l==k).astype(np.uint8); w=cv2.dilate(cv2.morphologyEx(w,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8)),np.ones((9,9),np.uint8))
    im=im.astype(np.float32); hsv=cv2.cvtColor((im/255).astype(np.float32),cv2.COLOR_BGR2HSV)
    # playa: pale salt and sand with soft drainage streaks
    rng=np.random.default_rng(5); H,W=w.shape; tex=sum(cv2.resize(rng.normal(0,1,(max(2,H//s),max(2,W//s))).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)*a for s,a in ((2,4),(9,6),(40,8),(150,12)))[...,None]
    e=np.clip(cv2.distanceTransform(w,cv2.DIST_L2,5)/90,0,1)[...,None]; play=np.float32([150,184,206])*(1-e)+np.float32([196,214,224])*e+tex
    gr=((hsv[...,0]>38)&(hsv[...,0]<170)&(hsv[...,1]>.16)|(hsv[...,2]<.42)).astype(np.float32); lat=np.linspace(0,1,H)[:,None]; xx=np.linspace(0,1,W)[None]
    # today's farm fields are toned back to desert: in 1904 most of this valley was bare
    val=cv2.GaussianBlur(cv2.fillPoly(np.zeros((H,W),np.float32),[np.int32([[(t._px(lo,la,z)[0]-X0),(t._px(lo,la,z)[1]-Y0)] for lo,la in ((-116.45,33.85),(-116.1,33.8),(-115.5,33.25),(-115.2,33.15),(-115.1,32.75),(-114.45,32.8),(-114.5,32.3),(-115.0,31.9),(-115.5,32.3),(-115.75,32.65),(-115.85,33.05),(-116.1,33.3),(-116.35,33.55))])],1),(0,0),14)
    nm=(1-gr)*(1-w); base=cv2.GaussianBlur(im*nm[...,None],(0,0),40)/(cv2.GaussianBlur(nm,(0,0),40)[...,None]+1e-3); lum=im.mean(2,keepdims=True); tan=base*.55+np.float32([150,186,212])*.45+(lum-cv2.GaussianBlur(lum,(0,0),25)[...,None])*.10+tex*.8
    q=(val*.93)[...,None]; im=im*(1-q)+tan*q
    a=cv2.GaussianBlur(w.astype(np.float32),(0,0),5)[...,None]; im=im*(1-a)+play*a
    return np.clip(im,0,255).astype(np.uint8)
t.mosaic=mosaic
if __name__=='__main__':
    V=dict(size=2.0,lake=(LV,-115.85,33.3),sat='eox',bright=1.0,sky='#d8c6ab',skyTop='#4f7fb5',fov=44,base=-.1,sunDir=[-1,.5,.3],sun=3.0,ambient=1.1,waterColor=[.02,.24,.34],waterAlpha=.95,exposure=1.0)
    if 'big' in sys.argv: i=t.build('big',-117.2,30.9,-113.4,34.05,9,8,exag=14,grid=900,smooth=.9,fog=[2.2,5.5],waveK=60.,waveAmp=.02,**V)
    else: i=t.build('sal',LON0,LAT0,LON1,LAT1,10,9,exag=6,grid=900,smooth=1.1,fog=[1.9,5.0],waveK=90.,waveAmp=.03,**V)
    print(i); json.dump(i,open('big.json' if 'big' in sys.argv else 'info.json','w'))

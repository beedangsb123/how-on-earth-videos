# Orbit Gossip promo "real sounds of space" (1 Jan 2027). python3 space_promo.py mix ; python3 space_promo.py full ; then mux pic.mp4 + mix.wav
# Sources: Jupiter NASA SVS 12021 (Hubble OPAL) · Saturn PIA06193 · Mars PIA24264 + M2020_Audio_B_002 · ISS iss066e079547..081311 · M51 STScI 2005-12
# black holes NASA SVS 13831 · Jupiter chorus space-audio.org (CC BY 4.0) · Saturn radio SKR-03-324 · GW150914_H1_shifted.wav gwosc.org (CC BY 4.0)
import cv2,numpy as np,math,subprocess,sys,glob,wave
from PIL import Image,ImageDraw,ImageFont
Image.MAX_IMAGE_PIXELS=None
W,H,F=1080,1920,30
T=[0,4.6,8.4,14.4,17.6,22.8,26.2,29.0]  # jupiter saturn mars station galaxy holes card end
FN='/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
Y=(255,214,64);WH=(255,255,255)
sm=lambda x:0 if x<0 else 1 if x>1 else x*x*(3-2*x)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
jf=sorted(glob.glob('jf/*.jpg'));JC={}
def jim(i):
    i%=len(jf)
    if i not in JC:
        if len(JC)>6: JC.pop(next(iter(JC)))
        JC[i]=cv2.imread(jf[i]).astype(np.float32)
    return JC[i]
jcap={}
def place(im,cx,cy,k,sx,sy,th=0):   # src point (cx,cy) at screen (sx,sy); k = screen px per src px
    c,s=math.cos(th)*k,math.sin(th)*k
    M=np.float32([[c,-s,sx-(c*cx-s*cy)],[s,c,sy-(s*cx+c*cy)]])
    return cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_AREA if k<.5 else cv2.INTER_CUBIC)
JV=cv2.VideoCapture('src/jup.mp4');jn=[-1,None]
def jupiter(s):
    want=min(1438,int(s/(T[1]+.35)*1438))
    while jn[0]<want: JV.grab();jn[0]+=1
    ok,f=JV.retrieve(); return place(f,1920,1080,(1500-95*s)/1840,540,1120)
SAT=cv2.resize(cv2.imread('cand/PIA06193.jpg'),None,fx=.45,fy=.45,interpolation=cv2.INTER_AREA)
def saturn(s): return place(SAT,2030-95*s,1010,.50+.045*s,540,1080,math.radians(-24+2.2*s))
MARS=cv2.copyMakeBorder(cv2.imread('cand/PIA24264.jpg'),0,0,0,0,cv2.BORDER_CONSTANT)

def seam(m,n=1100,b=90):   # the two ends of the mosaic have different brightness: ease them to the same level, no content added
    m=m.astype(np.float32); L=cv2.GaussianBlur(m[:,:b].mean(1),(1,0) if 0 else (1,201),0); R=cv2.GaussianBlur(m[:,-b:].mean(1),(1,201),0); M=(L+R)/2; x=np.linspace(0,1,n); w=(1-x*x*(3-2*x))[None,:,None]
    gl=np.clip(M/np.maximum(L,4),.5,2)[:,None];gr=np.clip(M/np.maximum(R,4),.5,2)[:,None]
    m[:,:n]*=1+(gl-1)*w; m[:,-n:]*=1+(gr-1)*w[:,::-1]; return np.clip(m,0,255).astype(np.uint8)
MARS=seam(MARS)
PW=MARS.shape[1];PPD=PW/360.;HOR=190
def mview(yaw):
    f=(W/2)/math.tan(math.radians(29)); top=520; cy=top+700; p=math.radians(-25)
    x=(xx-W/2)/f;y=-(yy-cy)/f;z=np.ones_like(x)
    Yv=y*math.cos(p)+z*math.sin(p);Zv=-y*math.sin(p)+z*math.cos(p)
    lon=np.degrees(np.arctan2(x,Zv))+yaw;lat=np.degrees(np.arctan2(Yv,np.hypot(x,Zv)))
    u=(lon*PPD)%PW;v=HOR-lat*PPD
    a=cv2.remap(MARS,u.astype(np.float32),np.clip(v,0,MARS.shape[0]-1).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP).astype(np.float32)
    al=np.clip((v-2)/150,0,1)[...,None]; return a*al*al*(3-2*al)
def mars(s):
    d=T[3]-T[2]+.3; g=lambda q:150+360*(.8*q/d+.2*sm(q/d)); return sum(mview(g(s+e/420)) for e in range(6))/6
ISS=[cv2.resize(cv2.imread(f),None,fx=.62,fy=.62,interpolation=cv2.INTER_AREA) for f in ['iss/%s.jpg'%i for i in open('iss/ids.txt').read().split()]]
IC=[(.50,.52),(.50,.45),(.50,.47),(.50,.47),(.74,.5),(.52,.46),(.50,.45),(.50,.47),(.49,.57),(.49,.56)]
def iss(s):
    d=(T[4]-T[3])/len(ISS); i=max(0,min(len(ISS)-1,int(s/d))); a=ISS[i];h,w=a.shape[:2]; k=H/h*(1.0+.035*(s/d-i)); cx=IC[i][0]*w; cx=min(max(cx,540/k),w-540/k); return place(a,cx,h*.5,k,540,960)
M51=cv2.imread('src/m51.jpg');mh,mw=M51.shape[:2]
MC=None
def m51c():
    global MC
    if MC is None:
        g=cv2.GaussianBlur(cv2.cvtColor(M51,cv2.COLOR_BGR2GRAY),(0,0),25); g[:, :int(mw*.5)]=np.where(True,g[:, :int(mw*.5)],0); e=g.copy().astype(float); e[:, :int(mw*.15)]=0
        MC=CEN
    return MC
CEN=(0,0)
def ang(s): return -math.pi/2+2*math.pi*s/(T[5]-T[4])
def galaxy(s):
    k=1.13+.015*s; a=place(M51,CEN[0],CEN[1],k,540,1040).astype(np.float32)
    if 0<=s<=T[5]-T[4]:
        th=ang(s);dx,dy=xx-540,yy-1040; along=dx*math.cos(th)+dy*math.sin(th);off=np.abs(-dx*math.sin(th)+dy*math.cos(th)); g=(along>0)*(np.exp(-(off/2.2)**2)*.85+np.exp(-(off/26)**2)*.28)*np.clip(1.15-along/1300,0,1)
        a=a+g[...,None]*np.float32([255,250,230])
    return a
BV=cv2.VideoCapture('src/bin.mp4');BF=BV.get(5);bn=[-1,None]
def holes(s):
    want=int((26.0+s*1.9)*BF)
    if bn[0]<0: BV.set(1,want);bn[0]=want-1
    while bn[0]<want: BV.grab();bn[0]+=1
    ok,f=BV.retrieve(); return place(f,1024,1024,.84+.01*s,540,1080)
LG=cv2.imread('card.png')
def logo(a,q,cy=720):
    R=int(262*(.8+.2*q)); y0,x0=LOGO[1]-R0,LOGO[0]-R0; cr=cv2.resize(LG[y0:y0+2*R0,x0:x0+2*R0],(2*R,2*R),interpolation=cv2.INTER_AREA).astype(np.float32)
    Yy,Xx=np.mgrid[0:2*R,0:2*R]; m=(np.clip(R-1-np.hypot(Xx-R,Yy-R),0,1)*q)[...,None]; s=a[cy-R:cy+R,540-R:540+R]; s[:]=s*(1-m)+cr*m
LOGO=(540,758);R0=252
fonts={}
def text(im,t,y,size,col,al=1):
    if al<=0: return im
    f=fonts.setdefault(size,ImageFont.truetype(FN,size)); L=Image.new('RGBA',(W,int(size*1.7)),(0,0,0,0));d=ImageDraw.Draw(L); w=d.textlength(t,font=f); assert w<1010,(t,w)
    d.text(((W-w)/2,size*.2),t,font=f,fill=col+(255,),stroke_width=max(3,size//12),stroke_fill=(8,8,20,255))
    if al<1: L.putalpha(L.getchannel('A').point(lambda v:int(v*al)))
    im.alpha_composite(L,(0,int(y-size*.7))); return im
def pill(im,q):
    L=Image.new('RGBA',(W-60,112),(0,0,0,0)); ImageDraw.Draw(L).rounded_rectangle((0,0,W-61,111),26,fill=(6,8,18,int(150*q))); im.alpha_composite(L,(30,1466))
TX=[ # (title, line2, credit)
('THIS IS WHAT','JUPITER SOUNDS LIKE','Real Hubble pictures, one full turn','Radio waves as sound: Voyager 1, 1979 · NASA / Univ. of Iowa'),
('SATURN','HAUNTED. OBVIOUSLY.','Real photo: Cassini · NASA/JPL/Space Science Institute','Radio from its auroras, shifted to hear it · NASA / Univ. of Iowa'),
('MARS, ALL THE WAY ROUND','THAT IS REAL MARS WIND','Real 360° photo: Perseverance rover, Feb 2021','Recorded by the rover\'s own microphone · NASA/JPL-Caltech'),
('THE SPACE STATION','*AWKWARD SILENCE*','Real photos: astronauts flying around it, Nov 2021 · NASA','No air out there. No sound.'),
('THE WHIRLPOOL GALAXY','WE TURNED IT INTO MUSIC','Real photo: Hubble · NASA, ESA, S. Beckwith (STScI)','Our own sound: brighter = louder, further out = higher'),
('TWO BLACK HOLES','GOING "BLOOP"','Picture: NASA simulation (J. Schnittman, B. Powell)','Real signal, pitch raised: LIGO, 2015 · GWOSC')]
SH=[jupiter,saturn,mars,iss,galaxy,holes,holes]
def frame(t):
    i=max(k for k in range(7) if t>=T[k]-1e-6); s=t-T[i]
    a=np.array(holes(t-T[5]) if i==6 else SH[i](s),np.float32)
    if i and i<6 and s<.12: a=a*(.55+.45*s/.12)
    a[:620]*= (1-.42*np.clip((620-np.arange(620))/420,0,1))[:,None,None]; a[1400:1760]*=(1-.35*np.sin(np.linspace(0,math.pi,360)))[:,None,None]
    if i==6: a*=1-.72*sm(s/.3); logo(a,sm(s/.35))
    im=Image.fromarray(np.clip(a,0,255).astype(np.uint8)[:,:,::-1]).convert('RGBA')
    if i<6:
        A,B,C,D=TX[i]; q=1 if i==0 else sm(s/.18); q2=1 if i==0 else sm((s-(.9 if i in(3,1,2) else .5))/.2)
        text(im,A,330,72 if len(A)<20 else 62,WH,q); text(im,B,430,84 if len(B)<18 else 68,Y,q2)
        pill(im,q); text(im,C,1500,27,WH,q); text(im,D,1545,25,(225,230,245),q)
    else:
        text(im,'FOLLOW ORBIT GOSSIP',1090,74,WH,sm((s-.15)/.25)); text(im,'The universe makes noise. We repeat it.',1185,42,Y,sm((s-.45)/.25))
    return np.asarray(im.convert('RGB'))
def sonify(d,sr):
    g=cv2.GaussianBlur(cv2.cvtColor(M51,cv2.COLOR_BGR2GRAY),(0,0),6).astype(np.float32)/255; n=22; sc=[0,3,5,7,10]; f=[110*2**((12*(j//5)+sc[j%5])/12) for j in range(n)]; N=int(d*sr);t=np.arange(N)/sr;o=np.zeros((N,2)); st=np.linspace(0,d,int(d*50)); rs=np.linspace(40,900,n); rng=np.random.default_rng(3)
    for j,(r,fq) in enumerate(zip(rs,f)):
        b=np.array([cv2.getRectSubPix(g,(1,1),(float(CEN[0]+r*math.cos(ang(x))),float(CEN[1]+r*math.sin(ang(x)))))[0,0] for x in st]); b=np.clip(b-.12,0,1)**1.6; e=np.interp(t,st,np.convolve(b,np.ones(5)/5,'same'))
        ph=rng.random()*6; w=np.sin(2*np.pi*fq*t+ph)+.35*np.sin(4*np.pi*fq*t)+.5*np.sin(2*np.pi*fq*1.003*t); p=.5+.42*np.cos([ang(x) for x in t[::441]]); p=np.interp(t,t[::441],p); g_=.9/(1+j*.10)
        o[:,0]+=w*e*g_*(1-p);o[:,1]+=w*e*g_*p
    return o/np.abs(o).max()
def load(f,ss,d,sr=44100,af='anull'):
    r=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-t',str(d),'-i',f,'-af',af,'-f','f32le','-ac','2','-ar',str(sr),'-'],capture_output=True).stdout; return np.frombuffer(r,np.float32).reshape(-1,2).copy()
def mix():
    sr=44100;o=np.zeros((int(T[7]*sr),2))
    def put(a,t0,d,rms,fi=.03,fo=.25):
        a=a[:int(d*sr)]; a=a/np.sqrt((a**2).mean()+1e-9)*rms; n=len(a);e=np.minimum(1,np.minimum(np.arange(n)/(fi*sr),(n-np.arange(n))/(fo*sr))); i=int(t0*sr);a=a[:len(o)-i];o[i:i+len(a)]+=a*e[:len(a),None]
    put(load('src/jov-chor.mp3',29,5),0,T[1]+.2,.12,.01); put(load('src/skr1.wav',9,5),T[1],T[2]-T[1]+.2,.11,.2)
    w_=load('src/20210222.mp4',0,20,af='highpass=f=170,highpass=f=170,lowpass=f=2600,volume=18dB,acompressor=threshold=-24dB:ratio=3:attack=40:release=300,afftdn=nf=-40'); cuts=[(5.9,8.55),(10.25,12.0),(6.9,8.55)]; z=np.zeros((int(6.6*sr),2)); p_=0; x_=int(.25*sr)
    for a_,b_ in cuts:   # the quiet gaps between real gusts are trimmed
        q_=w_[int(a_*sr):int(b_*sr)].copy(); r_=np.linspace(0,1,x_)[:,None]; q_[:x_]*=r_; q_[-x_:]*=r_[::-1]; q_=q_[:len(z)-p_]; z[p_:p_+len(q_)]+=q_; p_+=len(q_)-x_
    put(z,T[2],min(T[3]-T[2],p_/sr),.13,.1,.15)
    put(sonify(T[5]-T[4],sr),T[4],T[5]-T[4]+.01,.13,.05,.2)
    for k,tt in enumerate((T[5]+.15,T[5]+1.25,T[5]+2.35)):
        put(load('src/GW150914_H1_shifted.wav',CH[0],CH[1]),tt,CH[1],.16,.05,.1)
    N=int(2.8*sr);t=np.arange(N)/sr; c=sum(np.sin(2*np.pi*f*t)*np.exp(-t*(1.1+k*.25))/(k+1) for k,f in enumerate((110,220,329.6,440,659.3))); put(np.stack([c,c],1),T[6],2.8,.09,.01,.4)
    o=np.tanh(o*1.1); w=wave.open('mix.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(o,-1,1)*32000).astype('<i2').tobytes());w.close()
CH=(1.3,.95)
g=cv2.GaussianBlur(cv2.cvtColor(M51,cv2.COLOR_BGR2GRAY),(0,0),30)
import os
cut=slice(None); 
# main core: brightest smoothed point away from the companion (found per image below)
half=g[int(mh*.35):] if mh>mw*.5 else g
_,_,_,p=cv2.minMaxLoc(half); CEN=(p[0],p[1]+(mh-half.shape[0]))
if __name__=='__main__':
    if sys.argv[1]=='st':
        for x in sys.argv[2:]: cv2.imwrite('v/s_%05.1f.png'%float(x),frame(float(x))[:,:,::-1])
        print(CEN,M51.shape)
    elif sys.argv[1]=='mix': mix()
    else:
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','medium','-crf','15','-pix_fmt','yuv420p','pic.mp4'],stdin=subprocess.PIPE)
        for i in range(int(T[7]*F)): p.stdin.write(frame(i/F).tobytes())
        p.stdin.close();p.wait()

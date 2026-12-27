# The Creation of Kevin. After Michelangelo's Creation of Adam (c. 1512). Idea by Pixie, painted by Kehai.
# Every form is a flat shape blown up into a height field, lit from the upper left, and hatched like fresco.
import sys, math, numpy as np, cv2, cairocffi as C
S=float(sys.argv[1]) if len(sys.argv)>1 else .5
OUT=sys.argv[2] if len(sys.argv)>2 else '/tmp/c.jpg'
W0,H0=2400,1160; W,H=int(W0*S),int(H0*S)
rng=np.random.default_rng(1512)
def hx(s):
    if len(s)==4:s='#'+''.join(c*2 for c in s[1:])
    return np.array([int(s[i:i+2],16) for i in (1,3,5)],np.float32)/255
L=np.array([-.52,-.62,.59],np.float32); L/=np.linalg.norm(L)
def noise(sx,sy,seed,amp=1):
    r=np.random.default_rng(seed).normal(size=(H,W)).astype(np.float32)
    r=cv2.GaussianBlur(r,(0,0),sigmaX=max(.4,sx*S),sigmaY=max(.4,sy*S)); return r/r.std()*amp
def rot(img,deg):
    M=cv2.getRotationMatrix2D((W/2,H/2),deg,1.5); return cv2.warpAffine(img,M,(W,H),borderMode=cv2.BORDER_REFLECT)
HATCH=rot(noise(16,.9,2),38); HATCH2=rot(noise(11,.8,3),-52); MOT=noise(26,26,4); FINE=noise(1.1,1.1,5)
img=np.zeros((H,W,3),np.float32)

def spline(p,n=14,closed=True):
    p=np.asarray(p,float);N=len(p);o=[]
    for i in range(N if closed else N-1):
        a,b,c,d=[p[(i+k)%N] if closed else p[min(max(i+k,0),N-1)] for k in(-1,0,1,2)]
        for t in np.linspace(0,1,n,endpoint=False):
            o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    if not closed:o.append(p[-1])
    return np.array(o)
def limb(p,w):
    q=spline([(*a,b) for a,b in zip(p,w)],16,False);xy=q[:,:2];ww=np.maximum(q[:,2],1)/2
    t=np.gradient(xy,axis=0);t/=np.linalg.norm(t,axis=1)[:,None]+1e-9;n=np.c_[-t[:,1],t[:,0]]
    a0=math.atan2(-t[0,1],-t[0,0]);a1=math.atan2(t[-1,1],t[-1,0])
    e=[xy[-1]+ww[-1]*np.array([math.cos(a1+k),math.sin(a1+k)]) for k in np.linspace(math.pi/2,-math.pi/2,9)]
    s=[xy[0]+ww[0]*np.array([math.cos(a0+k),math.sin(a0+k)]) for k in np.linspace(math.pi/2,-math.pi/2,9)]
    return np.vstack([xy+n*ww[:,None],e,(xy-n*ww[:,None])[::-1],s]),(xy,t,n,ww)
def raster(draw,x0,y0,w,h):
    s=C.ImageSurface(C.FORMAT_A8,w,h);c=C.Context(s);c.translate(-x0,-y0);c.scale(S,S);c.set_line_cap(1);c.set_line_join(1);draw(c);s.flush()
    return np.frombuffer(bytes(s.get_data()),np.uint8).reshape(h,s.get_stride())[:,:w].astype(np.float32)/255
def trace(c,p,close=True):
    c.move_to(*p[0]);[c.line_to(*q) for q in p[1:]]
    if close:c.close_path()
def strokes(ls):
    def f(c):
        for l,w,a in ls:
            c.set_source_rgba(0,0,0,a);c.set_line_width(w);trace(c,l,False);c.stroke()
    return f
def shape(p,base,shadow,light,R=60,relief=None,k=1.,cut=None,hatch=.058,line=.55,cast=.35,paint=None,alpha=1,tint=None,soft=None):
    """relief: list of (polyline,width,height) raised ridges (negative = creases). paint: [(poly,colour,alpha,blur)] glazes"""
    p=np.asarray(p,float);pad=26
    x0=max(0,int((p[:,0].min()-pad)*S));y0=max(0,int((p[:,1].min()-pad)*S));x1=min(W,int((p[:,0].max()+pad)*S)+1);y1=min(H,int((p[:,1].max()+pad)*S)+1)
    w,h=x1-x0,y1-y0
    if w<3 or h<3:return
    def f(c):
        c.set_source_rgba(0,0,0,1);trace(c,p);c.fill()
    m=raster(f,x0,y0,w,h)
    if cut is not None:
        def g(c):c.set_source_rgba(0,0,0,1);trace(c,cut);c.fill()
        m=m*(1-raster(g,x0,y0,w,h))
    d=cv2.distanceTransform(np.pad((m>.5).astype(np.uint8),1),cv2.DIST_L2,5)[1:-1,1:-1]
    r=R*S;u=np.clip(d/r,0,1);z=np.sqrt(np.maximum(0,1-(1-u)**2))*r*.8
    z=cv2.GaussianBlur(z,(0,0),max(.6,(soft if soft else R*.10)*S))
    if relief:
        for ls,b,amp in relief:
            z=z+cv2.GaussianBlur(raster(strokes(ls),x0,y0,w,h),(0,0),max(.4,b*S))*amp*S
    gx=cv2.Sobel(z,cv2.CV_32F,1,0,scale=1/8);gy=cv2.Sobel(z,cv2.CV_32F,0,1,scale=1/8)
    nz=1/np.sqrt(1+(gx*gx+gy*gy)*k*k);t=(-gx*k*L[0]-gy*k*L[1]+L[2])*nz
    sl=np.s_[y0:y1,x0:x1]
    t=t+(HATCH[sl]+.6*HATCH2[sl])*hatch*(1.15-np.clip(t,0,1))+MOT[sl]*.025
    B,D,I=[np.broadcast_to(q,(h,w,3)) for q in (hx(base),hx(shadow),hx(light))]
    B=B.copy()
    if paint:
        for pp,col,a,bl in paint:
            def g(c,pp=pp):c.set_source_rgba(0,0,0,1);trace(c,pp);c.fill()
            mm=raster(g,x0,y0,w,h)
            if bl:mm=cv2.GaussianBlur(mm,(0,0),bl*S)
            B+= (hx(col)-B)*(mm*a)[...,None]
    a=np.clip(t/.62,0,1);a=a*a*(3-2*a);b=np.clip((t-.62)/.38,0,1)**1.3
    col=D+(B-D)*a[...,None];col=col+(I-col)*(b*.85)[...,None]
    # reflected light along the shadow edge
    col+= (hx('#c9b08e')-col)*(np.clip(1-d/(9*S),0,1)*np.clip(.45-t,0,1)*.55)[...,None]
    if line:
        e=np.clip(1-np.abs(d-1.2*S)/(2.6*S),0,1)*line*np.clip(1.15-t,.25,1);col+= (hx('#3a2018')-col)*e[...,None]
    if cast:
        sh=cv2.GaussianBlur(m,(0,0),11*S);sh=cv2.warpAffine(sh,np.float32([[1,0,9*S],[0,1,13*S]]),(w,h))
        img[sl]*=1-(sh*cast)[...,None]*np.array([.8,.95,1.],np.float32)
    ma=(m*alpha)[...,None];img[sl]=img[sl]*(1-ma)+np.clip(col,0,1)*ma
def oval(x,y,a,b,r=0,n=40):
    t=np.linspace(0,2*math.pi,n,endpoint=False);X,Y=a*np.cos(t),b*np.sin(t);return np.c_[x+X*math.cos(r)-Y*math.sin(r),y+X*math.sin(r)+Y*math.cos(r)]
def feather(x,y,ang,l,w,base,shadow,light,bend=0,**k):
    t=np.linspace(0,1,9);cx=l*t;cy=bend*l*t*t;c,s=math.cos(ang),math.sin(ang);pts=np.c_[x+cx*c-cy*s,y+cx*s+cy*c]
    ww=w*np.array([.35,.7,.92,1,1,.95,.84,.62,.26]);p,(xy,_,_,_)=limb(pts,ww)
    shape(p,base,shadow,light,R=w*.42,relief=[([(xy[:int(len(xy)*.9)],max(1.6,w*.07),1)],.8,-3.2)],cast=k.pop('cast',.3),line=k.pop('line',.45),**k)
def folds(cs,w,h,b=6):return [([(spline(c,10,False),w,1) for c in cs],b,h)]

# ---- the wall, the sky, the hill
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)/S
sky=hx('#ddd5bf')+(hx('#b9c4bd')-hx('#ddd5bf'))*np.clip((xx/2400*.55+(1-yy/1160)*.45),0,1)[...,None]
img[:]=sky+ (MOT*.012+HATCH*.008)[...,None]
shape(spline([(-80,430),(120,470),(300,600),(520,700),(760,800),(980,900),(1200,1010),(1330,1200),(-80,1220)]),'#7f9a9c','#4c6670','#b9c7bd',R=170,k=.8,relief=folds([[(60,520),(240,680),(420,800)],[(0,640),(200,800),(420,930)],[(330,680),(520,800),(700,900)]],34,14,14),cast=0,line=.25)
shape(spline([(-80,870),(130,880),(330,900),(520,880),(680,800),(800,712),(920,668),(1010,694),(1052,790),(1120,900),(1175,1000),(1290,1080),(1420,1230),(-80,1240)]),'#6f8450','#3c4a34','#b3b67c',R=120,k=.9,relief=folds([[(860,740),(900,900),(1010,1130)],[(960,720),(1000,880),(1130,1080)],[(700,860),(780,990),(840,1140)],[(260,980),(420,1040),(560,1140)],[(60,960),(180,1050),(260,1150)]],26,18,9),cast=.25,line=.4)

# ---- the fish, reclining
G,GD,GL='#4f9a72','#1c4438','#c9dfae'
def fin(root,tips,base='#5f9f7c',rays=True,R=16,**k):
    p=[root[0]]+tips+[root[1]];n=len(tips);rl=[]
    for i,t in enumerate(tips):
        a=np.array(root[0])+(np.array(root[1])-np.array(root[0]))*(i/(max(1,n-1)));rl.append(np.array([a,a+(np.array(t)-a)*.5+[0,4],t]))
    shape(spline(p,10),base,'#23463c','#d5dcae',R=R,relief=folds([r.tolist() for r in rl],7,8,2.2),**k)
fin(((352,800),(350,890)),[(250,730),(150,690),(85,700),(130,790),(165,850),(140,920),(90,990),(180,985),(275,945)],R=22)
fin(((560,690),(845,480)),[(560,600),(600,555),(660,505),(715,455),(770,415),(820,425)],R=18)
bp=[(335,846),(430,842),(560,808),(690,730),(800,625),(900,540),(1000,497),(1080,482),(1112,478)]
bw=[74,128,214,272,280,250,190,104,46]
body,(xy,tn,nn,ww)=limb(bp,bw)
N=len(xy);gill=int(N*.665)
sc=[];rows=0
i=6
while i<gill-4:
    r=max(7,ww[i]*.135);m=int(ww[i]*2/(r*2))+1
    for j in range(m):
        v=(j+.5*(rows%2)-m/2+.25)*r*2
        if abs(v)>ww[i]*.97:continue
        c=xy[i]+nn[i]*v;a=math.atan2(tn[i,1],tn[i,0])
        # scales open toward the tail
        th=np.linspace(math.pi/2,3*math.pi/2,9);q=np.c_[np.cos(th)*r*.95,np.sin(th)*r]
        sc.append((np.c_[c[0]+q[:,0]*math.cos(a)-q[:,1]*math.sin(a),c[1]+q[:,0]*math.sin(a)+q[:,1]*math.cos(a)],3.2,1))
    rows+=1;d=np.linalg.norm(xy-xy[i],axis=1);nx=np.where((np.arange(N)>i)&(d>r*1.05))[0];i=nx[0] if len(nx) else N
g0=xy[gill];gn,gt=nn[gill],tn[gill];gw=ww[gill]
gl=[g0+gn*v*gw+gt*(1-v*v)*-46 for v in np.linspace(-.94,.94,13)]
belly=np.vstack([xy+nn*(ww*.42)[:,None],(xy+nn*(ww*1.3)[:,None])[::-1]])
# mouth: a small, polite, open line from the snoot
mouth=spline([(1104,496),(1068,510),(1032,524),(1004,522)],10,False)
shape(body,G,GD,GL,R=125,k=1.0,relief=[(sc,1.3,-5.5),([(np.array(gl),13,1)],3,-17),([(np.array(gl)+gt*13,10,1)],5,11),([(mouth,4,1)],1.2,-3)],paint=[(belly,'#d9d3a6',.75,26)],cast=.42)
shape(limb([tuple(q) for q in mouth[::6]],[5]*len(mouth[::6]))[0],'#173a30','#0d211b','#2f5a4a',R=4,cast=0,line=0)
# far nostril, eye, sleepy lid, one brow
shape(oval(1064,466,5,3.4,.2),'#1c3a30','#10241e','#335555',R=4,cast=0,line=0)
shape(oval(985,452,35,33),'#efe6c4','#a99c72','#fffbe8',R=30,cast=.3)
shape(oval(996,452,19,20),'#1a1412','#0c0908','#4a3a30',R=14,cast=0,line=0)
shape(oval(990,444,5.5,5),'#fffdf0','#fffdf0','#fff',R=4,cast=0,line=0,hatch=0)
lid=np.vstack([oval(985,452,37,35)[20:40],[(1022,449),(1004,441),(985,438),(966,441),(948,450)]])
shape(lid,'#5aa67d','#235041','#cfe0b0',R=13,cast=.35)
# an elbow on the rock, and one fin just resting
fin(((742,770),(820,735)),[(712,850),(690,905),(700,940),(745,948),(790,940),(822,905),(838,840),(850,780)],base='#74ab7f',R=20,cast=.5)
fin(((520,800),(590,770)),[(470,875),(455,930),(500,925),(560,890),(600,840)],base='#6aa57c',R=16,cast=.4)

# ---- the cloak and the company
CL,CD,CLt='#a2464a','#481a26','#e39a80'
cx0,cy0=1890,470
def billow(k,seed,amp,n=34):
    o=[]
    for i in range(n):
        a=i/n*2*math.pi;x=450*math.cos(a);y=402*math.sin(a)
        f=1+amp*(math.sin(a*7+seed)+.6*math.sin(a*11+2*seed))+(.07 if -.5<math.cos(a+.7)-.6<.4 else 0)
        o.append((cx0+x*f*k+18*math.sin(3*a),cy0+y*f*k*.99))
    return spline(o,8)
# loose ends of cloth, blown behind
shape(spline([(1500,260),(1420,170),(1400,90),(1470,70),(1560,100),(1660,60),(1700,150),(1600,230)]),CL,CD,CLt,R=36,relief=folds([[(1430,100),(1500,170),(1600,200)],[(1480,90),(1560,140),(1650,120)]],12,16,7),cast=.2)
shape(spline([(2200,700),(2330,690),(2395,760),(2380,850),(2320,830),(2290,910),(2200,900),(2130,840)]),CL,CD,CLt,R=36,relief=folds([[(2200,740),(2290,770),(2370,830)],[(2180,800),(2240,840),(2290,890)]],12,16,7),cast=.2)
cloak=billow(1.03,1.7,.017)
ff=[]
for i in range(26):
    a=i/26*2*math.pi+.1*math.sin(i*5);r0=.72+.1*math.sin(i*3.1);r1=1.06
    ff.append([(cx0+450*math.cos(a+d)*r,cy0+402*math.sin(a+d)*r) for d,r in((.34,r0),(.16,(r0+r1)/2),(0,r1))])
shape(cloak,CL,CD,CLt,R=52,k=1,relief=folds(ff,15,15,7),cast=.28)
inner=billow(.80,2.9,.022)
fi=[]
for i in range(15):
    a=i/15*2*math.pi;fi.append([(cx0+450*math.cos(a+d)*r,cy0+402*math.sin(a+d)*r) for d,r in((.5,.42),(.26,.62),(.05,.8))])
shape(inner,'#742d37','#2c1018','#b8655a',R=54,k=-.75,cast=0,line=.35,relief=folds(fi,20,-14,10))
# the green scarf
def ribbon(p,w,b,d,l):
    q,(a,_,n,ww_)=limb(p,w);shape(q,b,d,l,R=22,relief=[([(a+n*ww_[:,None]*.35,7,1),(a-n*ww_[:,None]*.3,6,1)],3,8)],cast=.25)
shape(spline([(1660,770),(1700,870),(1790,960),(1900,985),(2010,955),(2090,965),(2150,1030),(2235,1075),(2330,1065),(2300,1010),(2250,980),(2210,900),(2110,850),(2000,868),(1910,880),(1840,830),(1800,760)]),'#6f9c8c','#2e5148','#d6e2bd',R=34,relief=folds([[(1700,790),(1780,900),(1900,950),(2020,910),(2120,930),(2200,1010),(2300,1050)],[(1750,790),(1830,890),(1930,920),(2060,880),(2150,900),(2230,1000)],[(1690,840),(1790,945),(1890,970)],[(2100,880),(2180,930),(2260,1030)]],10,15,5),cast=.32)
YB,YD,YL='#e3b64c','#8a5a22','#fbe9a6'
def chick(x,y,r,look=(-1,.2),ang=0,squint=0):
    shape(spline([(x-r*.98,y-r*.1),(x-r*.6,y-r*.86),(x+r*.1,y-r*1.02),(x+r*.8,y-r*.6),(x+r*1.05,y+r*.15),(x+r*.7,y+r*.85),(x,y+r),(x-r*.75,y+r*.7)]),YB,YD,YL,R=r*.8,cast=.45,hatch=.13)
    for k in(-.3,0,.3):feather(x+r*.05+k*r*.4,y-r*.95,-math.pi/2+k+.35,r*.42,r*.16,YB,YD,YL,cast=0)
    bx,by=x-r*.62,y+r*.12
    shape(np.array([(bx+r*.16,by-r*.2),(bx-r*.5,by+r*.02),(bx+r*.14,by+r*.24)]),'#d67a2c','#7c3a14','#ffd08a',R=r*.12,cast=.3)
    for ex in(-.42,.16):
        if squint:
            shape(limb([(x+ex*r-r*.12,y-r*.2),(x+ex*r,y-r*.13),(x+ex*r+r*.12,y-r*.21)],[3,5,3])[0],'#2a1712','#2a1712','#2a1712',R=3,cast=0,line=0)
        else:
            shape(oval(x+ex*r,y-r*.2,r*.13,r*.15),'#1d120e','#0f0907','#3a2a20',R=3,cast=0,line=0);shape(oval(x+ex*r-r*.04,y-r*.25,r*.045,r*.045),'#fff','#fff','#fff',R=2,cast=0,line=0,hatch=0)
def egg(x,y,r,a=0,c='#e9dcc2'):shape(spline([(x+p[0]*math.cos(a)-p[1]*math.sin(a),y+p[0]*math.sin(a)+p[1]*math.cos(a)) for p in[(0,-1.3*r),(.72*r,-.6*r),(r,.25*r),(.6*r,.95*r),(0,1.12*r),(-.6*r,.95*r),(-r,.25*r),(-.72*r,-.6*r)]]),c,'#8d6f55','#fffaf0',R=r*.85,cast=.45)
egg(2050,205,40,.35);chick(1700,212,50);chick(1950,182,46);chick(2150,268,54);chick(1818,168,58);egg(2235,560,42,-.4,'#d9b793')

WB,WD,WL='#e6ddca','#7f7468','#fffdf4'
# the other wing, going back round the company
for i in range(8):
    f=i/7;feather(1960+f*200,430-f*40,.15+f*.25-.2*(1-f)+.75*(1-f),190-60*f,52,WB,WD,WL,bend=.12)
q,_=limb([(1830,440),(1960,395),(2080,372),(2180,392)],[130,96,72,44]);shape(q,WB,WD,WL,R=44)
# the crown, waiting
def crown(cx,cy,s,a,PB='#e0578a',PD='#7c1c46',PL='#ffc4cf'):
    c,sn=math.cos(a),math.sin(a);T=lambda P:np.array([(cx+(x*c-y*sn)*s,cy+(x*sn+y*c)*s) for x,y in P])
    shape(T([(-50,34),(-62,-30),(-36,4),(-22,-48),(0,0),(26,-52),(34,4),(64,-26),(50,36),(0,46)]),PB,PD,PL,R=16*s,cast=.5)
# legs, crossed at the ankle, trailing
YF,YFD,YFL='#d9a04a','#7a4718','#ffe0a0'
def leg(p,foot):
    q,_=limb(p,[44,30,24,24]);shape(q,YF,YFD,YFL,R=13,cast=.4)
    x,y=p[-1]
    for a in foot:
        t,_=limb([(x,y),(x+38*math.cos(a),y+38*math.sin(a)),(x+74*math.cos(a+.18),y+74*math.sin(a+.18))],[22,17,7]);shape(t,YF,YFD,YFL,R=9,cast=.3)
leg([(1960,640),(2060,690),(2130,742),(2190,760)],(-.5,.1,.7));leg([(1930,668),(2030,728),(2120,745),(2205,725)],(-.75,-.1,.5))
# tail
for i in range(7):
    a=-.42+i*.19;feather(1975,530+i*13,a,185-abs(i-3)*14,54,WB,WD,WL,bend=.14*(1 if i>2 else -1))
# the tunic
crown(2196,418,1.35,.2)
for i,a in enumerate((1.9,1.62,1.35)):feather(2120+i*34,356+i*10,a,92-i*8,28,WB,WD,WL,bend=-.14)
tun=spline([(1560,430),(1660,372),(1800,366),(1930,410),(2020,500),(2062,600),(2040,668),(1985,650),(1960,706),(1890,680),(1850,722),(1770,694),(1690,694),(1590,630),(1530,540)])
sw=[[(1600,452),(1720,452),(1850,476),(1960,540),(2046,630)],[(1575,520),(1690,545),(1800,570),(1900,630),(1955,695)],[(1590,470),(1660,510),(1760,500),(1900,520)],[(1620,600),(1720,630),(1800,650),(1850,705)],[(1840,400),(1930,450),(1990,540),(1990,640)]]
shape(tun,'#dba6a2','#7c4654','#fff2e2',R=95,k=1,relief=folds(sw,17,24,9)+folds([[(1610,495),(1700,500),(1800,530),(1900,575),(1990,640)],[(1600,560),(1700,590),(1790,620),(1880,680)]],9,-15,7),cast=.5)
chick(1640,706,54,squint=1);chick(1812,752,60,squint=1)
# neck
for r in range(6):
    n=5+r//2
    for j in range(n):
        f=r/5;cx=1500+f*92;cy=355+f*110;v=(j/(n-1)-.5)*(116+f*84)
        feather(cx+v*.72-20,cy-v*.62-14,.72+(j/(n-1)-.5)*-.5,82,40,WB,WD,WL,cast=.22)
# comb, blown back
shape(spline([(1428,262),(1412,205),(1440,176),(1462,206),(1476,150),(1512,142),(1520,190),(1552,142),(1592,152),(1576,204),(1622,186),(1646,214),(1606,254),(1560,282),(1490,290)]),'#c23a34','#5e1418','#ff9c80',R=22,cast=.35)
# head
shape(spline([(1404,300),(1430,246),(1486,226),(1546,244),(1574,300),(1566,362),(1516,400),(1450,392),(1412,356)]),WB,WD,WL,R=74,cast=.35,hatch=.1)
# wattles and the beard, streaming
for i in range(9):
    feather(1440+i*13,384+ (i%3)*7,1.12-i*.11,175+ (i*37%60),25,'#d8d2c6','#726a64','#fffdf6',bend=-.22,cast=.18)
shape(spline([(1424,362),(1452,366),(1486,392),(1512,432),(1490,440),(1452,424),(1424,396)]),'#c23a34','#5e1418','#ff9c80',R=15,cast=.35)
# beak
shape(spline([(1428,292),(1390,298),(1352,326),(1340,350),(1368,346),(1400,346),(1432,346)]),'#dc9a3e','#7a4416','#ffe2a0',R=20,cast=.35)
shape(spline([(1430,346),(1396,350),(1370,362),(1392,372),(1430,368)]),'#c07f30','#6a3812','#f0c078',R=11,cast=.25)
# eye, and a brow that means it
shape(oval(1462,300,27,25),'#d8622e','#7a2a12','#ffb070',R=16,cast=.2)
shape(oval(1459,302,18,18),'#f6efdc','#b8a888','#fff',R=14,cast=0)
shape(oval(1452,304,9.5,10),'#18100d','#0c0806','#40302a',R=7,cast=0,line=0);shape(oval(1449,300,3,3),'#fff','#fff','#fff',R=2,cast=0,line=0,hatch=0)
for i in range(5):feather(1428+i*13,284-i*4,-.42+i*.05,48,14,'#d8d2c6','#726a64','#fffdf6',bend=.2,cast=.3)

# ---- the wing
arm=[(1640,498),(1530,528),(1420,512),(1320,484),(1262,476)];aw=[150,112,84,64,46]
q,(ax,at,an,aww)=limb(arm,aw)
for row,(ln,wd,off) in enumerate(((205,62,.35),(140,52,.1),(82,42,-.2))):
    m=9+row
    for i in range(m):
        f=i/(m-1);k=int((.06+f*.88)*(len(ax)-1));b=ax[k]-an[k]*aww[k]*off*-1
        l=ln*(1-.42*f);base=b if an[k][1]>0 else b
        feather(base[0],base[1],1.35+.34*f,l,wd*(1-.2*f),WB,WD,WL,bend=.18,cast=.28)
shape(q,WB,WD,WL,R=46,cast=.3,hatch=.1)
for r in range(3):
    for i in range(12):
        f=i/11;k=int((.04+f*.86)*(len(ax)-1));b=ax[k]+an[k]*aww[k]*(-.55+r*.45)*(1 if an[k][1]>0 else -1)
        feather(b[0]+16,b[1]-8,math.pi-.25+.35*r-.1,54-14*f,30-8*f,WB,WD,WL,cast=.12,line=.3)
# relaxed fingers, then the one that matters
for (x,y,a,l,w,bn) in((1290,500,2.25,98,30,-.2),(1276,494,2.5,104,30,-.24),(1266,486,2.76,104,29,-.26)):feather(x,y,a,l,w,WB,WD,WL,bend=bn)
feather(1290,474,math.pi+.04,133,31,WB,WD,WL,bend=-.05)

# ---- five hundred years
g=cv2.GaussianBlur(img,(0,0),1.1*S);img=img+(img-g)*.25
lum=img.mean(2,keepdims=True);img=lum+(img-lum)*.93
img=img*np.array([1.02,.995,.94],np.float32)+np.array([.022,.018,.012],np.float32)
pl=noise(2.2,2.2,9)+.7*noise(7,7,10);e=cv2.Sobel(pl,cv2.CV_32F,1,1,ksize=3);e/=e.std()
img*=1+(e*.018+FINE*.012+noise(90,60,11)*.022)[...,None]
def crack(x,y,a,n,w):
    P=[(x,y)]
    for i in range(n):
        a+=rng.normal()*.34;x+=math.cos(a)*11;y+=math.sin(a)*11;P.append((x,y))
        if rng.random()<.035 and n>14 and w>.8:crack(x,y,a+rng.choice([-1,1])*rng.uniform(.6,1.2),n//3,w*.65)
    c=raster(strokes([(P,w,1)]),0,0,W,H);hl=np.roll(c,(max(1,int(1.6*S)),max(1,int(1.2*S))),(0,1))
    img[:]=img*(1-c[...,None]*.42)+hx('#fff4dc')*0; img[:]+= (1-img)*(hl*(1-c)*.16)[...,None]
for x,y,a,n,w in((1262,-10,1.35,30,1.5),(1240,1165,-1.75,30,1.6),(-10,300,.25,58,1.7),(620,-10,1.2,40,1.5),(2410,860,3.3,42,1.6),(2080,-10,1.7,16,1.3),(330,1165,-1.3,18,1.4)):crack(x,y,a,n,w)
v=1-.16*np.clip(np.hypot((xx-1200)/1500,(yy-560)/800),0,1)[...,None]**2.4;img*=v
# signed
import os
if os.path.exists('mark-ink.png'):
    mk=cv2.imread('mark-ink.png',cv2.IMREAD_UNCHANGED)[...,3].astype(np.float32)/255;s=int(74*S);mk=cv2.resize(mk,(s,s),interpolation=cv2.INTER_AREA)
    X,Y=int(1530*S),int(1052*S);q=img[Y:Y+s,X:X+s];q+=(hx('#4a2a1e')-q)*(mk*(.74+.1*MOT[Y:Y+s,X:X+s]).clip(0,1))[...,None]
out=(np.clip(img,0,1)*255+.5).astype(np.uint8);cv2.imwrite(OUT,out[:,:,::-1],[cv2.IMWRITE_JPEG_QUALITY,93])

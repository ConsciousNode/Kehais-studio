# squash the baked pictures to 8-bit, and write them out for the cartridge
import json,base64,math,numpy as np
from PIL import Image
J=json.load(open('/tmp/bake.json'));B=bytearray();H=[];NAMES=['kitchen','living','moon','barry','page','outside','bath','river','woods','socks','ice','barbecue'];RE=dict(tank='river',car='outside',lift='page',train='ice',top='page');IDS=J['ids'];SAY=list(J['says']);ALL=SAY+[i for i in IDS if i not in SAY]+['worktop']
rd=lambda s,w,h:np.frombuffer(base64.b64decode(s),np.uint8).reshape(h,w,4).astype(np.float32)
def put(a):
    while len(B)%4:B.append(0)
    o=len(B);B.extend(np.asarray(a).astype(np.uint8).tobytes());return o
hx=lambda c:[int(c[i:i+2],16) for i in(1,3,5)]
BAY=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16-.47
def c15(p):p=np.clip(np.floor(np.asarray(p)*31/255+.3),0,31).astype(int);return p[:,0]|p[:,1]<<5|p[:,2]<<10
class Pal:
    def __init__(s,imgs,n,extra=()):
        px=[]
        for a,w in imgs:
            q=a.reshape(-1,a.shape[-1]);
            if q.shape[1]==4:q=q[q[:,3]>110]
            q=q[:,:3]
            if len(q)>w:q=q[np.random.RandomState(1).choice(len(q),w,False)]
            px.append(q)
        q=np.concatenate(px);k=len(q)//512+1;q=np.concatenate([q,np.zeros((k*512-len(q),3))+q[0]]).astype(np.uint8)
        im=Image.fromarray(q.reshape(k,512,3)).quantize(n-len(extra),method=0,kmeans=3);p=np.array(im.getpalette()[:3*(n-len(extra))]).reshape(-1,3)
        s.p=np.concatenate([np.array(extra,float).reshape(-1,3),p]).astype(np.float32)
    def map(s,a,d=7):
        h,w=a.shape[:2];q=a[...,:3]+np.tile(BAY,(h//4+1,w//4+1))[:h,:w,None]*d;f=q.reshape(-1,3);o=np.empty(len(f),np.uint8)
        for i in range(0,len(f),8192):o[i:i+8192]=((f[i:i+8192,None]-s.p[None])**2).sum(2).argmin(1)+1
        o=o.reshape(h,w)
        if a.shape[2]==4:o[a[...,3]<110]=0
        return o
def cols(m):m=np.concatenate([m,m[-1:]]);return m.T # one column after another, with a spare row
C=[];cs=lambda s:json.dumps(s.replace('’',"'"))
C.append('#include "kevin.h"');q4=lambda v:int(round(v*16))
# ---- the screen furniture, colours 224 to 255
face=rd(J['face'],240,160)[...,:3];UI=Pal([(face,99999)],22);f=UI.map(face,3)+223
dark=[10,66,44];TXT=[[dark[i]+(k/3)*([255,250,240][i]-dark[i]) for i in range(3)] for k in range(1,4)]
ui=np.zeros((32,3));ui[:len(UI.p)]=UI.p;ui[24:27]=TXT;ui[27]=[255,224,120];ui[28]=dark;ui[29]=[70,120,95];ui[30]=[255,88,152];ui[31]=[23,22,31]
C.append(f'const u32 FACE={put(f)};');C.append('const u16 UIPAL[32]={%s};'%','.join(map(str,c15(ui))))
def pal(p):q=np.zeros((224,3));q[1:1+len(p)]=p;return ','.join(map(str,c15(q)))
# ---- handwriting
fw=[];fo=[]
for i in range(32,127):
    g=J['font'][str(i)];a=rd(g['px'],24,20)[...,3];fw.append(g['w']);fo.append(np.digitize(a,[50,110,180]).astype(np.uint8))
C.append(f'const u32 FONT={put(np.stack(fo))};const u8 FW[95]={{{",".join(map(str,fw))}}};')
r=rd(J['ring'],32,32)[...,3]>90;t=[]
for ty in range(4):
    for tx in range(4):
        for y in range(8):
            for x in range(0,8,2):t.append(int(r[ty*8+y,tx*8+x])|int(r[ty*8+y,tx*8+x+1])<<4)
C.append('const u8 RING[512] __attribute__((aligned(4)))={%s};'%','.join(map(str,t)))
# ---- the places
rooms=[]
for n in NAMES:
    R=J['rooms'][n];im=[];fog=np.array(hx(R['fog']),np.float32);fl=rd(R['floor']['px'],256,256)[::-1,:,:3]
    if R['wrap']:
        lv=[]
        for k in range(4):
            a=fl
            for _ in range([0,1,3,6][k]):a=(a*2+np.roll(a,1,0)+np.roll(a,-1,0)+np.roll(a,1,1)+np.roll(a,-1,1))/6
            lv.append(a+(fog-a)*[0,.18,.5,.85][k])
    else:lv=[fl]
    if R['wrap']==128:lv=[fl]
    S=[(s,rd(s['px'],s['tw'],s['th'])) for s in R['segs']]
    P={k:[rd(p,s['tw'],s['th']) for p in s['px']] for k,s in R['sprites'].items()}
    if 'balloon' in P: # a string you can see from here
        b=P['balloon'][0];m=b[...,3]>110;w=m.sum(1)
        for y in range(len(b)):
            if 0<w[y]<4:x=int(np.nonzero(m[y])[0].mean());b[y,x-1:x+2]=[205,200,215,255]
    imgs=[(a,9000) for a in lv]+[(a,3500) for _,a in S]+[(a,2500) for l in P.values() for a in l[:4]]
    if n=='kitchen':TH=[[rd(b,24,30) for b in a] for a in J['thumb']];imgs+=[(b,40) for a in TH for b in a]
    p=Pal(imgs,222,[fog,[255,248,224]]+[list(c) for c in {tuple(f[5]) for f in R['flats']}])
    C.append(f'static const u16 pal_{n}[224]={{{pal(p.p)}}};')
    floor=[put(p.map(a,6)) for a in lv];floor+=[floor[-1]]*(4-len(floor))
    sg=[]
    for s,a in S:
        a=a.copy()
        if not s['mask']:
            bad=a[...,3]<110
            if bad.any():a[bad,:3]=a[~bad][:,:3].mean(0) if (~bad).any() else fog
            a[...,3]=255
        k={'':1,'post':1,'slab':0,'low':1,'cursor':1,'hold':0}[s['tag']] if not s['mask'] else 0
        g={'hold':1,'cursor':2}.get(s['tag'],0);tv=s['th']/(s['y1']-s['y0'])
        sg.append('{%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,%d}'%(*[q4(s[z]) for z in('x0','z0','x1','z1','y0','y1')],s['tw'],s['th']+1,round(tv*65536/(69*512)*256),k,g,put(cols(p.map(a,5)))))
    C.append(f'static const Seg seg_{n}[]={{{",".join(sg+["{0}"])}}};')
    sp=[]
    for k,s in R['sprites'].items():
        offs=[put(cols(p.map(a,4))) for a in P[k]];assert offs[-1]-offs[0]==(len(offs)-1)*((s['tw']*(s['th']+1)+3)//4*4)
        sp.append('{%d,%d,%d,%d,%d,%d,%d,%d,%d}'%(s['n'],q4(s['r']),q4(s['y0']),q4(s['y1']),s['tw'],s['th']+1,round(s['th']/(s['y1']-s['y0'])*65536/(69*512)*256),(s['tw']*(s['th']+1)+3)//4*4,offs[0]))
        H.append(f'#define SP_{(k if NAMES.index(n)<5 else n[0:2]+k).upper()} {len(sp)-1}')
    C.append(f'static const Spr spr_{n}[]={{{",".join(sp) or "{0}"}}};')
    near=lambda c:int(((p.p-np.array(c))**2).sum(1).argmin())+1
    fs=[]
    if n=='kitchen':fs.append((20,20,34,31,8.4,near([70,16,14])))
    if n=='living':fs.append((-10,0,20,15,11,near([92,48,26])))
    if n=='moon':
        for i in range(9):
            for k in(-1,1):o=2.2 if k>0 else 0;fs.append((-6+k*1.2-.6,-14+i*4.4+o,-6+k*1.2+.6,-12.2+i*4.4+o,.12,near([72,72,82])))
    if n=='page':
        for b in R['low']:fs.append((*b,1.1,near([43,39,48])))
    for f in R['flats']:fs.append((*f[:5],near(f[5])))
    KS=list(R['sprites']);C.append('static const Ex ex_%s[]={%s};'%(n,','.join('{%d,%d,%d,%d,%d,%g,%d}'%(KS.index(e[0]),e[5] if len(e)>5 else 0,q4(e[1]),q4(e[2]),q4(e[3]),e[4],round(256*(e[6] if len(e)>6 else 1))) for e in R['ex']) or '{0}'))
    C.append(f'static const Flat flat_{n}[]={{{",".join("{%d,%d,%d,%d,%d,%d}"%(*[q4(v) for v in f[:5]],put([f[5]]*4)) for f in fs) or "{0}"}}};')
    th=[]
    for o in R['things']:
        b=o['b'];to=[NAMES.index(RE.get(t,t)) for t in o['to'] if t!='*'];to=(to+to+[255,255])[:2]
        th.append('{%d,%g,%g,%g,%g,%g,%d,{%s},%d,%d,{%d,%d}}'%(ALL.index(o['id'] if o['id'] in ALL else 'worktop'),o['x'],o['z'],o['r'] or 0,o['y'],o.get('see') or 0,1 if b else 0,','.join('%g'%v for v in (b or [0]*4)),o.get('hush') or 0,o.get('open') or 0,*to))
    C.append(f'static const Thing thing_{n}[]={{{",".join(th)}}};')
    if n=='kitchen':
        C.append('const s16 CANS[9][3]={%s};'%','.join('{%d,%d,%d}'%tuple(q4(v) for v in c) for c in R['cans']))
        C.append('const u32 THUMB[%d][2]={%s};'%(len(IDS),','.join('{%d,%d}'%tuple(put(cols(p.map(b,4))) for b in a) for a in TH)))
    rooms.append('{pal_%s,%d,{%s},%d,%d,%d,%d,seg_%s,%d,spr_%s,flat_%s,%d,thing_%s,%d,{%g,%g,%g},{%s},%g,%g,%g,%g,PAD%d,ex_%s,%d}'%(n,(2 if R['stars'] else 1) if R['wrap'] and R['wrap']!=128 else 3 if R['stars'] else 0,','.join(map(str,floor)),q4(R['floor']['fx']),q4(R['floor']['fz']),round(256*65536/R['floor']['fw']),round(256*65536/R['floor']['fd']),n,len(sg),n,n,len(fs),n,len(th),*R['start'],','.join(map(str,R['tune'])),R['w'],R['d'],R['round'],R['slow'],len(rooms),n,len(R['ex'])))
R=np.random.RandomState(7);C.append('const s16 STAR[90][2]={%s};'%','.join('{%d,%d}'%(R.randint(1024),int(69*math.tan(.04+R.rand()*.65))) for _ in range(90)))
# ---- pictures
def bank(D,dk):
    P=[(rd(v,92,66),1400) for v in D['thing'].values()]+[(rd(D['big'],100,100),12000),(rd(D['word']['mug'],200,28),3000),(rd(D['small']['mug'],104,16),3000)]
    pg=np.array([23,22,31.] if dk else [255,253,248]);o=[]
    def flat(a):a=a.copy();k=a[...,3:]/255;a[...,:3]=a[...,:3]*k+pg*(1-k);a[...,3]=np.where(a[...,3]>38,255,0);return a
    ex=[[23,22,31],[240,240,240]] if dk else [[255,250,240],[238,241,234],[255,255,255],[182,196,188],[169,203,228]]
    p=Pal([(flat(a),n) for a,n in P],222,ex);F=lambda s,w,h:put(p.map(flat(rd(s,w,h)),0))
    C.append('const u16 CPAL%d[224]={%s};'%(dk,pal(p.p)));H.append('#define CRG%d %d'%(dk,int(((p.p-np.array([28,154,99]))**2).sum(1).argmin())+1))
    return '{{%s},{%s},{%s},%d,{%s},{%s},%d,%d}'%(','.join(str(F(D['thing'][i],92,66)) for i in IDS),','.join(str(F(D['word'][i],200,28)) for i in IDS),','.join(str(F(D['small'][i],104,16)) for i in IDS),F(D['nothing'],200,28),','.join(str(F(e,200,20)) for e in D['ends']),','.join(str(F(e,64,74)) for e in D['me']),F(D['big'],100,100),F(D['line'],220,6))
C.append('const Bank BANK[2]={%s};'%','.join(bank(J['pic'][str(d)],d) for d in(0,1)))
t=rd(J['title'],240,160)[...,:3];p=Pal([(t,99999)],222);C.append(f'const u16 TPAL[224]={{{pal(p.p)}}};const u32 TITLE={put(p.map(t,4))};')
# ---- the sound of it
FS=18157;T=np.arange(int(FS*1.7))/FS;s8=lambda a:np.clip(np.round(a),-127,127).astype(np.int8).view(np.uint8);dit=lambda n:np.random.RandomState(2).rand(n)-.5
hz=lambda n:440*2**((n-69)/12)
w=2*np.pi*hz(76);d=(np.sin(w*T)*np.exp(-T*4)+.22*np.sin(w*3.01*T)*np.exp(-T*7))*np.minimum(1,T/.008)*np.minimum(1,(T[-1]-T)/.1);H.append(f'#define DING_N {len(T)}');C.append(f'const u32 DING={put(s8(d*103+dit(len(T))))};')
LN=FS*8;L=np.arange(LN)/FS;pads=[]
for n in NAMES:
    a=np.zeros(LN)
    for i,m in enumerate(J['rooms'][n]['pad']):
        f=round(hz(m)*8)/8;q=np.sin(2*np.pi*f*L)
        if i%2:q=q-np.sin(6*np.pi*f*L)/9*.6
        a+=q*(.028+.018*np.sin(2*np.pi*L*[1,2,1,3][i]/8+i*1.7))
    pads.append(put(s8(a/np.abs(a).max()*122+dit(LN))))
H.append(f'#define PAD_N {LN}');
for i,o in enumerate(pads):H.append(f'#define PAD{i} {o}')
rs=np.random.RandomState(5);n=FS*3;X=np.fft.rfft(rs.randn(n));fq=np.fft.rfftfreq(n,1/FS);X*=1/(1+(fq/260)**2);a=np.fft.irfft(X,n);C.append(f'const u32 TANK={put(s8(a/np.abs(a).max()*110+dit(n)))};');H.append(f'#define TANK_N {n}')
def puff(f,l,q):
    n=int(FS*l);X=np.fft.rfft(rs.randn(n));fq=np.fft.rfftfreq(n,1/FS)+1;X*=1/np.sqrt(1+(q*(fq/f-f/fq))**2);a=np.fft.irfft(X,n)*np.exp(-np.arange(n)/n*5.5);return s8(a/np.abs(a).max()*120),n
for k,a in dict(STEP=(1300,.05,3),BONK=(210,.14,1)).items():b,n=puff(*a);C.append(f'const u32 {k}={put(b)};');H.append(f'#define {k}_N {n}')
# ---- words
C.append('const char*const SAYS[][2]={%s};'%','.join('{%s,%s}'%(cs(J['says'][i][0]),cs(J['says'][i][1]) if len(J['says'][i])>1 else '0') for i in SAY))
C.append('const s16 PIC[]={%s};'%','.join(str(IDS.index(i)) if i in IDS else '-1' for i in ALL))
C.append('const Room ROOM[NR]={%s};'%',\n'.join(rooms))
C.append('const u16 PITCH[128]={%s};'%','.join(str(min(65535,round(4096*2**((n-76)/12)))) for n in range(128)))
C.append('const s16 SIN[1280]={%s};'%','.join(str(round(4096*math.sin(i*math.tau/1024))) for i in range(1280)))
sp=[int(math.ceil(27-26.5*math.sqrt(max(0,1-((y-55.5)/56)**2)))) for y in range(112)];C.append('const u8 XS[112]={%s};'%','.join(map(str,sp)))
ys=[min([y for y in range(56) if sp[y]<=x and 53-sp[y]>=x]+[56]) for x in range(54)];C.append('const u8 YS[54]={%s};'%','.join(map(str,ys)))
H+= [f'#define T_YANA {ALL.index("yana")}',f'#define T_CAME {ALL.index("yanacame")}',f'#define N_PIC {len(IDS)}',f'#define N_END {len(J["ends"])}',f'#define T_WALL {ALL.index("wall")}',f'#define T_WORK {ALL.index("worktop")}']
H.insert(0,f'#define NR {len(NAMES)}')
open('data.bin','wb').write(B);open('data.c','w').write('\n'.join(C)+'\n');open('data.h','w').write('\n'.join(H)+'\n');print(len(B)/1e6,'MB')

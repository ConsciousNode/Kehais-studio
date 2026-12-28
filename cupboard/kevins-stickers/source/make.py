import base64,io,numpy as np
from PIL import Image,ImageDraw,ImageFilter
from scipy import ndimage as nd
from playwright.sync_api import sync_playwright
f=base64.b64encode(open('/home/claude/kehais-studio/cupboard/patrick-hand.woff2','rb').read()).decode()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page();g.on('pageerror',lambda e:print('ERR',e))
    g.set_content(f'<style>@font-face{{font-family:PH;src:url(data:font/woff2;base64,{f})}}</style><p style="font-family:PH">x</p><script>{open("pens.js").read()}{open("stickers.js").read()}</script>');g.wait_for_function('document.title=="done"',timeout=60000)
    P={n:np.asarray(Image.open(io.BytesIO(base64.b64decode(g.evaluate(f"pl['{n}'].canvas.toDataURL('image/png').split(',')[1]")))))[...,3].astype(np.float32)/255 for n in'pgkm'};b.close()
H,W=P['p'].shape;yy,xx=np.mgrid[0:H,0:W].astype(np.float32);rng=np.random.default_rng(3)
def screen(d,ang,cell):
    a=np.deg2rad(ang);u=(xx*np.cos(a)+yy*np.sin(a))*2*np.pi/cell;v=(-xx*np.sin(a)+yy*np.cos(a))*2*np.pi/cell;t=(np.cos(u)+np.cos(v)+2)/4;return np.where(d>.9,d,np.clip((d-(1-t)*.98-.01)*7+.5,0,1)*(d>.02))
sh=lambda a,x,y:np.roll(np.roll(a,y,0),x,1)
sm=lambda s:np.asarray(Image.fromarray((rng.random((H//s+2,W//s+2))*255).astype('uint8')).resize((W,H),Image.BICUBIC),dtype=np.float32)/255
gr=.9+.1*np.clip((sm(2)*.6+sm(9)*.4)*2.2,0,1);pl={'p':sh(screen(P['p'],22,11),2,-2)*gr,'g':sh(screen(P['g'],52,11),-2,2)*gr,'k':screen(P['k'],45,9)*(.96+.04*sm(2))}
ink={'p':(255,88,152),'g':(20,158,98),'k':(22,34,38)};im=np.ones((H,W,3),np.float32)
for n in'pgk':im*=1-pl[n][...,None]*(1-np.array(ink[n],np.float32)/255)
art=nd.binary_fill_holes(nd.binary_closing((P['p']+P['g']+P['k']+P['m'])>.3,iterations=2))
def grow(m,r):return nd.distance_transform_edt(~m)<=r
cut=grow(art,30);cut=nd.binary_fill_holes(cut);cut=~grow(~cut,14);cut=grow(cut,8) # a soft white edge, an eighth of an inch or so
lab,n=nd.label(cut);S=nd.find_objects(lab);print(n,'stickers')
rgb=(np.clip(im,0,1)*255).astype('uint8');a=np.asarray(Image.fromarray((cut*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1)))
sheet=np.where((cut&~nd.binary_erosion(cut,iterations=2))[...,None],np.uint8([190,190,190]),np.where(cut[...,None],rgb,255)).astype('uint8')
np.savez('/tmp/st.npz',lab=lab,rgb=rgb,a=a);Image.fromarray(sheet).save('/tmp/sheet.png',dpi=(300,300))
for i,s in enumerate(S):print(i+1,[round(v/300,2) for v in(s[1].start,s[0].start,s[1].stop-s[1].start,s[0].stop-s[0].start)])
o=Image.new('RGB',(W,H),'#7d8a86');o.paste(Image.fromarray(rgb),(0,0),Image.fromarray(a));o.resize((W//2,H//2),Image.LANCZOS).save('/tmp/look.png')
# ---- things to take away
import os
D='/home/claude/kehais-studio/cupboard/kevins-stickers/';os.makedirs(D+'source',exist_ok=True)
Image.fromarray(sheet).save(D+'kevin-stickers.pdf',resolution=300,quality=95)
o.resize((1275,1650),Image.LANCZOS).save(D+'sheet.webp',quality=88)
NAMES={(5.6,.3):'i-believe-in-two',(.4,.3):'hello',(3.0,.3):'super-kevin',(5.6,3.1):'nothing-dont',(.4,4.5):'not-soup',(3.1,4.6):'but-second-kevin',(5.9,6.1):'nobody-fell-off'}
rows=[]
for (x,y),nm in NAMES.items():
    i=min(range(n),key=lambda i:abs(S[i][1].start/300-x)+abs(S[i][0].start/300-y));s=tuple(slice(max(0,q.start-6),q.stop+6) for q in S[i])
    q=np.dstack([rgb[s],np.where(nd.binary_dilation(lab[s]==i+1,iterations=5),a[s],0)]);Image.fromarray(q,'RGBA').save(D+f'kevin-{nm}.png',dpi=(300,300),optimize=True)
    w=q.shape;rows.append((nm,w[1],w[0]));print(nm,round(w[1]/300,1),'x',round(w[0]/300,1),'in',os.path.getsize(D+f'kevin-{nm}.png')//1000,'kB')
import json;json.dump(rows,open('/tmp/rows.json','w'))

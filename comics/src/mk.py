import base64,io,sys,numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
f=base64.b64encode(open('node_modules/@fontsource/patrick-hand/files/patrick-hand-latin-400-normal.woff2','rb').read()).decode()
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page();g.on('pageerror',lambda e:print('ERR',e));g.set_content(f'<style>@font-face{{font-family:PH;src:url(data:font/woff2;base64,{f})}}</style><p style="font-family:PH">x</p><script>{open("draw.js").read()}</script>');g.wait_for_function('document.title=="done"',timeout=120000)
    P={}
    for n in'pgk':P[n]=np.asarray(Image.open(io.BytesIO(base64.b64decode(g.evaluate(f"pl['{n}'].canvas.toDataURL('image/png').split(',')[1]")))))[...,3].astype(np.float32)/255
    b.close()
H,W=P['p'].shape;yy,xx=np.mgrid[0:H,0:W].astype(np.float32);rng=np.random.default_rng(3)
def screen(d,ang,cell):
    a=np.deg2rad(ang);u=(xx*np.cos(a)+yy*np.sin(a))*2*np.pi/cell;v=(-xx*np.sin(a)+yy*np.cos(a))*2*np.pi/cell
    t=(np.cos(u)+np.cos(v)+2)/4;return np.where(d>.9,d,np.clip((d-(1-t)*.98-.01)*7+.5,0,1)*(d>.02))
def shift(a,dx,dy):return np.roll(np.roll(a,dy,0),dx,1)
sm=lambda s:np.asarray(Image.fromarray((rng.random((H//s+2,W//s+2))*255).astype('uint8')).resize((W,H),Image.BICUBIC),dtype=np.float32)/255
grain=.86+.14*np.clip((sm(2)*.6+sm(9)*.4)*2.2,0,1)
pl={'p':shift(screen(P['p'],22,9),3,-2)*grain,'g':shift(screen(P['g'],52,9),-3,2)*(.88+.12*np.clip(sm(2)*2.2,0,1)),'k':screen(P['k'],45,7)*(.94+.06*sm(2))}
inks={'p':(255,88,152),'g':(20,158,98),'k':(22,34,38)};img=np.ones((H,W,3),np.float32)*np.array((250,245,232),np.float32)/255*(.985+.03*sm(3)[...,None]-.015)
for n in'pgk':img*=1-pl[n][...,None]*(1-np.array(inks[n],np.float32)/255)
im=Image.fromarray((np.clip(img,0,1)*255).astype('uint8'));im.save('full.png');im.resize((W*2//3,H*2//3),Image.LANCZOS).save('strip.jpg',quality=90)
im.resize((W//4,H//4),Image.LANCZOS).save('small.png')

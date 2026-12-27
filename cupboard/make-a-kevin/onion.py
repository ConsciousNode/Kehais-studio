# His onion. It comes apart in the middle, and it's got a skin. Same rule as Kevin: every seam's measured and every stitch counted before anything's printed.
from sew import *
import sys;sys.path.insert(0,'../2026-12-27_creation-of-kevin')
import yarn as Y
from mark3 import st as SK,kev,svg,UP,INK as IK,P as PK,C as CR
# onion, 1 inch across: (r, height), root to neck
pr=spl([(0,0),(.2,.025),(.4,.16),(.5,.41),(.455,.63),(.3,.8),(.15,.92),(.075,1.05)],24);pr[:,0]=np.clip(pr[:,0],0,None)
H=pr[-1,1]
def petal(k=1.):
    """one of six. The sewn edge is as long as the onion's real outline, so it fits the flat face exactly."""
    w=pr[:,0]*math.pi/6*k;d=np.hypot(*np.diff(pr*k,axis=0).T);dw=np.diff(w);v=np.r_[0,np.cumsum(np.sqrt(d*d-dw*dw))];return np.c_[w,v[-1]-v]
pe=petal();face=np.vstack([pr,(pr*[-1,1])[::-1]]);face[:,1]=H-face[:,1]
full=lambda e:np.vstack([e,(e*[-1,1])[::-1]])
SKN=1.06;sk=petal(SKN)
C1=[('petal edge / side of the face',ln(pe),ln(pr)),('three petal tops / half the neck',3*2*pe[-1,0],math.pi*pr[-1,0]),('six skin petals round / the onion x 1.06',6*2*sk[:,0].max(),2*math.pi*pr[:,0].max()*SKN)]
for n,x,y in C1:print(f'{n:42s}{x:7.4f}{y:8.4f}');assert abs(x-y)<.004,n
rings=[]
for f in(.82,.64,.46,.28):
    z=np.linspace(.03+(1-f)*.2,H*.93,60);r=np.interp(z,pr[:,1],pr[:,0]);r0=1-np.exp(-(z-z[0])/.07);x=r*f*r0**.6;rings.append(np.vstack([np.c_[-x,H-z][::-1],np.c_[x,H-z]]))
top=np.array([(-.065,0),(-.13,-.2),(-.17,-.42),(-.06,-.24),(0,-.5),(.06,-.24),(.17,-.42),(.13,-.2),(.065,0)])
OS={'Big':(4.5,.375),'Little':(3.,.25)}
def lay_onion(pg):
    Q=[]
    for z,(D,sa) in OS.items():
        for n,p,a,lab,ex in ((f'{z} onion: petal',full(pe),sa,['White or cream. Cut 6.'],[('t','root',(0,pe[0,1]-.13)),('t','neck',(0,.12))]),(f'{z} onion: face',face,sa,['White. Cut 2. Dotted lines are the rings.'],[('l',r) for r in rings]),(f'{z} onion: skin petal',full(sk),sa,['Brown or gold. Cut 7.'],[('t','root',(0,sk[0,1]-.13)),('t','neck',(0,.12))]),(f'{z} onion: green top',np.vstack([top,[(.065,.09),(-.065,.09)]]),0,['Green fleece. Cut 2.','Tuck in below the line.'],[('l',np.array([(-.065,0),(.065,0)]))])):
            s=np.asarray(p)*D*72;P_=Polygon(s).buffer(0);o=P_.buffer(a*72,join_style=2,mitre_limit=2.2) if a else P_;b=o.bounds;Q.append((n,s,o,lab,ex,a,b[2]-b[0],b[3]-b[1],b[0],b[1],D))
    Q.sort(key=lambda q:-q[7]);pages=[]
    for q in Q:
        w=max(q[6],5.6*max(len(q[0]),*[len(x)*.82 for x in q[3]]));h=q[7]+18+13*len(q[3])+10
        for Pn in pages+[None]:
            if Pn is None:Pn=([],np.full(138,98.));pages.append(Pn)
            y_=Pn[1];nw=int(math.ceil((w+6)/4));best=None
            for i in range(0,138-nw+1):
                y=y_[i:i+nw].max()
                if y+h<=778 and(best is None or y<best[0]):best=(y,i)
            if best:y,i=best;y_[i:i+nw]=y+h+6;Pn[0].append((q,30+i*4,y));break
    for j,(it,_) in enumerate(pages):
        pg.new(f'Kevin\'s onion. Pieces, page {j+1} of {len(pages)}');pg.t('Print at 100% (actual size). Check the inch.',36,64,11);pg.t('Solid line: cut.  Dashed line: sew.',36,79,11)
        for (n,s,o,lab,ex,a,w,h,x0,y0,D),X,Yy in it:
            d=np.array([X-x0,Yy-y0]);pg.poly(np.array(o.exterior.coords)+d,1.3)
            if a:pg.poly(s+d,.8,(4,3))
            for e in ex:
                if e[0]=='l':pg.poly(e[1]*D*72+d,.9,(1.5,2),False)
                else:pg.t(e[1],*(np.array(e[2])*D*72+d+[0,3]),9,mid=True,col=(.35,.4,.38))
            y=Yy+h+14;pg.t(n,X,y,13)
            for l in lab:y+=13;pg.t(l,X,y,10.5)
    return len(pages)
WARN="Onion's poisonous to dogs and cats. So if you've got one of those and you want an onion lying about, it's got to be this kind."
STEPS=[('1. The rings',"Backstitch them on to both faces while they're flat, along the dotted lines. Purple's nice. If your white is thin, put a second layer behind it, so the face stays flat when it's stuffed."),
 ('2. The petals',"Three petals to each half. Right sides together, sew them in a row, root to neck, two seams. It wants to be a bowl. Do it again for the other half."),
 ('3. The green top',"Tack one to the neck of each face, pointing down over the rings, so it's out of the way."),
 ('4. Faces on',"Right sides together, sew a bowl to a face. The two outside edges of the petals fit the two sides of the face. Go from the neck, down to the root and up the other side, and leave about two inches open on one side. Turn it, stuff it, sew up the gap."),
 ('5. Roots',"A few short stitches in brown at the bottom of each half. Small ones, pulled down tight."),
 ('6. The skin',"Sew all seven skin petals in one long row. Six go round the onion, and the seventh's spare. Don't close the ring. Turn in the two outside edges and stitch them, unless it's fleece and won't fray. Now overlap the first petal and the last one completely, right sides out, and sew them together for the first inch at the root and the first inch at the neck. The slit that's left closes like a pillowcase. Close the root by hand. At the neck, turn the raw edge in and leave it open, so the green can stick out."),
 ('7. Peel it',"Put the two halves together, and put them in the skin.")]
def words_onion(pg):
    pg.new();pg.t("Kevin's Onion",36,72,38);pg.t('It splits in half, so you can give half away. By Kehai Interim, for Kham.',36,94,13);y=118
    for h,l in (('Two sizes',["Big, about 4 1/2 inches across. Kevin asked for the big one.","Little, about 3 inches across, if your Kevin's a smaller Kevin."]),
     ('What you need',['White or cream fabric for the onion, brown or gold for the skin, a scrap of green fleece. Fleece is easiest, because it stretches round the curves and it doesn\'t fray.','Stuffing. Purple and brown embroidery thread.','Dried catnip, if it\'s going to a cat.'])):
        pg.t(h,36,y,19);y+=19
        for q in l:y=pg.wrap(q,48,y,520,12)+3
        y+=5
    pg.t("If it's for an animal",36,y,19);y+=19
    for q in (WARN,"Leave off the green top, or sew it down flat. Sew every seam twice. Make the big one, so nobody can swallow it. No Velcro, no buttons, no string.","For somebody who eats everything, leave out the skin and give them half each day. Stay with them while they play."):y=pg.wrap(q,48,y,520,12)+3
    y+=4;pg.t('Making it',36,y,19);y+=20
    for h,q in STEPS:pg.t(h,48,y,14);y=pg.wrap(q,48,y+15,520,11.5)+3
    y=pg.wrap("Nobody's made this one yet. The seams match on paper: Big has 3/8 inch seams and Little has 1/4 inch. If it looks wrong, believe your hands.",36,y+4,530,12);print('onion words end',round(y));assert y<775
# ---- in yarn: cut round the middle, so the rings are rings
face_c=['(6 sc, dec) x 6','(5 sc, dec) x 6','(4 sc, dec) x 6','(3 sc, dec) x 6','(2 sc, dec) x 6','(1 sc, dec) x 6','dec in all']
R="<b>The face</b> starts at round 13. Work that round into the <i>back loops only,</i> so it turns a sharp corner. Change colour every round, white and pale purple, and there's your rings. Stuff it before the hole gets too small. Thread the yarn through the last 6 stitches and pull it shut."
CO=[('The root half','White, or pale gold.','6 sc in a magic ring. (6)',6,['inc in all','(1 sc, inc) x 6','(2 sc, inc) x 6','(3 sc, inc) x 6','(4 sc, inc) x 6','(5 sc, inc) x 6','(6 sc, inc) x 6',('sc in all',4)]+face_c,R+" Then a few short brown stitches at the bottom, for roots.",6),
 ('The top half','White, or pale gold. It starts with its neck.','6 sc in a magic ring. (6)',6,[('sc in all',3),'inc in all','(1 sc, inc) x 6','(2 sc, inc) x 6','(3 sc, inc) x 6','(4 sc, inc) x 6','(5 sc, inc) x 6','(6 sc, inc) x 6',('sc in all',3)]+face_c,'The face starts at round 15. Do it the same way as the other one.',6),
 ('The skin','Brown or gold. A little bag, open at the top.','6 sc in a magic ring. (6)',6,['inc in all','(1 sc, inc) x 6','(2 sc, inc) x 6','(3 sc, inc) x 6','(4 sc, inc) x 6','(5 sc, inc) x 6','(6 sc, inc) x 6','(7 sc, inc) x 6',('sc in all',9),'(7 sc, dec) x 6','(6 sc, dec) x 6','(5 sc, dec) x 6'],'Fasten off. Put the halves in one at a time, sideways.',36)]
kf=['p all','(k4, k2tog) x 8','k all','(k3, k2tog) x 8','k all','(k2, k2tog) x 8','k all','(k1, k2tog) x 8','k all','k2tog all']
def dome(n):
    o=['kfb all','k all','(k1, kfb) x 6']
    for i in range(2,n):o+=['k all',f'(k{i}, kfb) x 6']
    return o
KR="<b>The face</b> starts at the purl round, and that's the sharp corner. Change colour every two rounds after it, white and pale purple, and there's your rings. Stuff it before the hole gets too small. Thread the yarn through the last 8 stitches and pull it shut."
KO=[('The root half','White, or pale gold. Cast on 6 and join in the round.','',6,dome(7)+[('k all',3)]+kf,KR+" Close the hole at the bottom with the cast-on end, then a few short brown stitches for roots.",8),
 ('The top half','White, or pale gold. Cast on 6 and join in the round. It starts with its neck.','',6,[('k all',4)]+dome(7)+[('k all',2)]+kf,'The same as the other one from the purl round on. Close up the neck with the cast-on end.',8),
 ('The skin','Brown or gold. Cast on 6 and join in the round. It\'s a little bag, open at the top.','',6,dome(8)+[('k all',8),'(k7, k2tog) x 6','k all','(k6, k2tog) x 6','k all','(k5, k2tog) x 6',('(k1, p1) x 18',3)],'<b>p1</b> is purl one. Bind off loosely. Put the halves in one at a time, sideways.',36)]
# ---- pictures
def path(p,X,Yy,k):return 'M'+'L'.join(f'{X+x*k:.1f} {Yy+y*k:.1f}' for x,y in p[::3])+'Z'
def cutface(X,Yy,k,w=13,t=True):
    s=f'<path d="{path(top[[0,1,2,3,4,5,6,7,8]].repeat(3,0),X,Yy+4,k)}" fill="#1fa36f" {SK(w*.8)}/>' if t else ''
    s+=f'<path d="{path(face,X,Yy,k)}" fill="#fffaf0" {SK(w)}/>'
    return s+''.join('<path d="M'+'L'.join(f'{X+x*k:.1f} {Yy+y*k:.1f}' for x,y in r[::4])+f'" fill="none" {SK(w*.55,"#b06ac0")}/>' for r in rings)+''.join(f'<path d="M{X+a*k*.03:.1f} {Yy+H*k:.1f}l{a*k*.03:.1f} {k*.09:.1f}" fill="none" {SK(w*.5,"#8a5a2c")}/>' for a in(-1,0,1))
def whole(X,Yy,k,w=8):
    s=f'<path d="{path(top.repeat(3,0),X,Yy+4,k)}" fill="#1fa36f" {SK(w*.8)}/><path d="{path(face,X,Yy,k)}" fill="#dba24a" {SK(w)}/>'
    for f in(-.62,-.2,.2,.62):
        q=np.c_[pr[:,0]*f,H-pr[:,1]][::4];s+='<path d="M'+'L'.join(f'{X+x*k:.1f} {Yy+y*k:.1f}' for x,y in q)+f'" fill="none" {SK(w*.4,"#8a5a2c")}/>'
    return s
def back(X,Yy,k,w=8):
    s=f'<path d="{path(top.repeat(3,0),X,Yy+4,k)}" fill="#1fa36f" {SK(w*.8)}/><path d="{path(face,X,Yy,k)}" fill="#fffaf0" {SK(w)}/>'
    for f in(-.36,.36):s+='<path d="M'+'L'.join(f'{X+x*k:.1f} {Yy+y*k:.1f}' for x,y in np.c_[pr[:,0]*f,H-pr[:,1]][::4])+f'" fill="none" {SK(w*.4)}/>'
    return s
tx=lambda x,y,s:f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Patrick Hand,Comic Neue,sans-serif" font-size="25" fill="{IK}">{s}</text>'
FIG=f'''<svg class="fig" viewBox="0 0 760 330" role="img" aria-label="Three onions. One is whole, in its brown skin. The other two are the halves with the skin off: one from the front, showing white rings outlined in purple, and one from the back, showing three petals sewn side by side.">{whole(125,95,165)}{cutface(380,95,165,8)}{back(635,95,165)}{tx(125,318,'in its skin')}{tx(380,318,'one half, from the front')}{tx(635,318,'the other, from the back')}</svg>'''
KEVO=kev(pose=UP,item=f'<g transform="rotate(10 590 480)">{cutface(590,262,235,13)}</g>')
CRO='<p>About 2 1/2 to 3 inches across. Same yarn, same hook and same tight stitches as Kevin.</p>'.replace(' 1/2','½')+Y.out(CO)
KNI='<p>About 2½ to 3 inches across. Same yarn and same needles as Kevin.</p>'+Y.out(KO)
if __name__=='__main__':
    pg=Pg('onion-to-sew.pdf');words_onion(pg);print('piece pages',lay_onion(pg));pg.S.finish()
    for z,(D,sa) in OS.items():print(z,'petal',round(pe[0,1]*D,2),'x',round(2*pe[:,0].max()*D,2),'face',D,'x',round(H*D,2))
    from pic import shot
    shot(f'<div style="background:#faf5e8;width:1200px">{FIG.replace("<svg","<svg width=760")}{svg(KEVO,310,480,"-10 -10 740 960")}</div>',1200,820,'/tmp/on.png')

# Kevin, to sew. Three sizes from one drawing. Inches. Every seam pair is measured against its partner before anything's printed.
import math, numpy as np, cairocffi as C
from shapely.geometry import Polygon, box
from shapely.ops import unary_union
from shapely import affinity as AF
def spl(p,n=16,closed=False):
    p=np.asarray(p,float);N=len(p);o=[]
    for i in range(N if closed else N-1):
        a,b,c,d=[p[(i+k)%N] if closed else p[min(max(i+k,0),N-1)] for k in(-1,0,1,2)]
        for t in np.linspace(0,1,n,endpoint=False):o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    if not closed:o.append(p[-1])
    return np.array(o)
ln=lambda p:float(np.hypot(*np.diff(np.asarray(p),axis=0).T).sum())
def cum(p):return np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]
def at(p,s):c=cum(p);return np.array([np.interp(s,c,p[:,0]),np.interp(s,c,p[:,1])])
def cut(p,a,b):c=cum(p);k=(c>a)&(c<b);return np.vstack([at(p,a),p[k],at(p,b)])
RN=1.15
prof=spl([(0,0),(.95,.13),(1.95,.62),(2.75,1.55),(3.02,2.75),(2.75,4.1),(2.1,5.45),(1.45,6.6),(RN,7.3)],20)   # (r, height), bottom to neck
S=cum(prof);half=prof[:,0]*math.pi/4;TOT=S[-1]
edge=np.c_[half,TOT-S]               # right edge, bottom (pole) to neck; y down
body=np.vstack([edge,(edge*[-1,1])[::-1]])
E=ln(edge);es=lambda z:float(np.interp(np.interp(z,prof[:,1],S),S,cum(edge)))
WING_W,LEG_W=1.5,1.8
wing_c=es(5.25);leg_c=es(.5)
# head
o=spl([(.35,2.6),(.75,1.35),(2,.45),(3.7,.2),(5.3,.75),(6.55,1.7),(7.35,2.6),(7.22,3.2),(6.5,3.95),(5.4,4.65),(4,5.05),(2.45,4.95),(1.1,4.2)],20,True)
o=np.vstack([o,o[0]]);O=ln(o);c=cum(o);need=math.pi*RN
mid=c[np.argmin(np.hypot(o[:,0]-3.3,o[:,1]-5.03))];sA,sB=mid-need/2,mid+need/2      # A front of neck, B back of neck
sN=c[np.argmax(o[:,0])]                                                            # snout
tm=1.05                                                                            # middle of the tail
back=cut(o,tm+1.2/2,sN)                                                            # from the top of the tail, over the head, to the snout
LG=ln(back)
def gus(L,w=1.05,n=121):t=np.linspace(0,1,n);return np.c_[w*np.sin(math.pi*t)**.8,L*t]
a,b=LG*.8,LG
for _ in range(50):
    m=(a+b)/2;a,b=(m,b) if ln(gus(m))<LG else (a,m)
ge=gus(m);gusset=np.vstack([ge,(ge*[-1,1])[::-1]])
def limb(w,L,bend=0):
    t=np.linspace(0,1,30);P=np.c_[bend*t**2.2,-L*t];d=np.gradient(P,axis=0);d/=np.hypot(*d.T)[:,None];d[0]=(0,-1);n=np.c_[-d[:,1],d[:,0]];r=(w/2*(1-.12*t))[:,None]
    a=math.atan2(*n[-1][::-1]);th=np.linspace(a,a-math.pi,19);return np.vstack([P+n*r,(P[-1]+r[-1]*np.c_[np.cos(th),np.sin(th)])[1:-1],(P-n*r)[::-1]])
wing=limb(WING_W,2.9,.55)
leg=np.array([(LEG_W/2,0),(.47,1.6),(-.47,1.6),(-LEG_W/2,0)])
k=unary_union([box(-.47,0,.47,.62),Polygon(np.c_[.45+.52*np.cos(np.linspace(0,2*math.pi,60)),.72+.52*np.sin(np.linspace(0,2*math.pi,60))]),Polygon(np.c_[-.45+.52*np.cos(np.linspace(0,2*math.pi,60)),.72+.52*np.sin(np.linspace(0,2*math.pi,60))])])
bone=np.array(k.buffer(.05).buffer(-.05).exterior.coords)
TB=1.2;tail=np.vstack([[(TB/2,0)],spl([(TB/2,0),(1.05,-1),(.75,-1.9),(-.25,-2.55),(-.95,-1.75),(-1,-.85),(-TB/2,0)],14)])
CB=2.7;crown=np.array([(CB/2,0),(1.62,-1.5),(.8,-.85),(.55,-1.95),(-.05,-.95),(-.75,-2.05),(-.85,-.8),(-1.6,-1.4),(-CB/2,0)])
RC=1.2;CL=2*math.pi*RC;pt=[];hts=[1.75,2.15,1.65,2.1,1.8]
for i,h in enumerate(hts):x=CL*i/5;pt+=[(x,-.75),(x+CL/10+.12*(-1)**i,-h)]
band=np.array([(0,0)]+pt+[(CL,-.75),(CL+.5,-.75),(CL+.5,0)])
circ=lambda r,x=0,y=0,n=72:np.c_[x+r*np.cos(np.linspace(0,2*math.pi,n)),y+r*np.sin(np.linspace(0,2*math.pi,n))]
# ---- check the seams
chk=[('neck: four body tops / disc',4*2*half[-1],2*math.pi*RN),('neck: two head sides / disc',2*(sB-sA),2*math.pi*RN),('head top: side / gusset',LG,ln(ge)),('leg to bone',.94,.94),('legs clear of wings',wing_c-WING_W/2-(leg_c+LEG_W/2),None),('leg starts above the pole',leg_c-LEG_W/2,None)]
for n,x,y in chk:
    print(f'{n:34s}{x:7.3f}'+('' if y is None else f'{y:8.3f}'));assert y is None and x>.2 or y is not None and abs(x-y)<.02,n
hh=prof[-1,1]
SZ={'Large':(.88,.375,'for people'),'Medium':(.66,.25,'for dogs'),'Small':(.45,.25,'for cats')}
INK=(.08,.14,.11)
class Pg:
    def __init__(s,path):s.S=C.PDFSurface(path,612,792);s.c=C.Context(s.S);s.first=True
    def new(s,title=''):
        if not s.first:s.S.show_page()
        s.first=False;c=s.c;c.identity_matrix();c.set_source_rgb(*INK)
        if title:
            s.t(title,36,46,17);c.set_line_width(.8);c.rectangle(504,14,72,72);c.stroke();s.t('1 inch',540,54,11,mid=True)
            s.n=getattr(s,'n',0)
    def t(s,x,X,Y,z=11,mid=False,col=INK):
        c=s.c;c.set_source_rgb(*col);c.select_font_face('Patrick Hand');c.set_font_size(z)
        if mid:X-=c.text_extents(x)[4]/2
        c.move_to(X,Y);c.show_text(x)
    def wrap(s,x,X,Y,W,z=12,lead=1.32):
        c=s.c;c.select_font_face('Patrick Hand');c.set_font_size(z);l=''
        for w in x.split():
            q=(l+' '+w).strip()
            if c.text_extents(q)[4]>W:s.t(l,X,Y,z);Y+=z*lead;l=w
            else:l=q
        s.t(l,X,Y,z);return Y+z*lead
    def poly(s,p,w=1,dash=(),close=True,fill=None):
        c=s.c;c.new_path();[c.line_to(*q) for q in p]
        if close:c.close_path()
        if fill:c.set_source_rgb(*fill);c.fill_preserve()
        c.set_source_rgb(*INK);c.set_line_width(w);c.set_dash(list(dash));c.stroke();c.set_dash([])
def piece(sz):
    """name, stitch line, seam allowance?, label lines, marks[(kind,pts)]"""
    k,sa,_=SZ[sz];P=[];flat=sz=='Small';big=sz=='Large'
    ey=lambda s:at(edge,s)
    def pair(s,w):return [ey(s-w/2),ey(s+w/2)]
    L=lambda s:ey(s)*[-1,1]
    gap=(es(1.5),es(4.1)) if big else (es(1.8),es(4.6))
    bm=[('n',q,(1,0)) for q in pair(wing_c,WING_W)+pair(leg_c,LEG_W)]+[('n',L(s),(-1,0)) for s in gap]
    bt=[('wing',ey(wing_c)-[.62,0]),('leg',ey(leg_c)-[.45,.05]),('gap',L(sum(gap)/2)+[.35,0]),('side',ey(es(3))-[.35,0]),('middle',L(es(6.2))+[.42,0])]
    P.append(('Body',body,sa,['Pink. Cut 4:','2, then 2 flipped over.'],bm,bt))
    gi=spl([(2.35,.95),(1.95,2.3),(2.0,3.6),(2.45,4.55)],12);ex,eyy=5.0,1.95
    hm=[('n',at(o,sA),(0,1)),('n',at(o,sB),(0,1)),('l',gi),('d',circ(.62,ex,eyy)),('d',circ(.29,ex+.14,eyy+.03)),('l',spl([(7.2,2.95),(6.75,2.95),(6.3,3.1)],8))]
    for r in range(3):
        for j in range(5):
            x=1.72-r*.5+.05*j*(j<3);y=1.35+j*.72+(r%2)*.36
            if Polygon(o).buffer(-.25).contains(box(x-.2,y-.3,x+.1,y+.3)):hm.append(('d',np.c_[x-.3*np.sin(np.linspace(0,math.pi,12)),y+.34*np.cos(np.linspace(0,math.pi,12))],False))
    ht=[('neck',(3.3,4.75)),('eye',(ex-.95,eyy-.35)),('gill',(2.75,3.1))]
    if not big:
        cm=c[np.argmin(np.hypot(o[:,0]-3.55,o[:,1]-.2))]
        hm+=[('n',at(o,s),(0,-1)) for s in(cm-CB/2,cm+CB/2)];ht+=[('crown',(3.6,.62))]
    hm+=[('n',at(o,s),(-1,-.3)) for s in(tm-TB/2,tm+TB/2)];ht+=[('tail',(1.0,1.95))]
    if big:hm.append(('n',at(o,sN),(1,-.2)));ht.append(('snout',(6.75,2.5)))
    P.append(('Head side',o[:-1],sa,['Green. Cut 2:','1, then 1 flipped over.'],hm,ht))
    if big:
        P.append(('Head top',gusset,sa,['Green. Cut 1.'],[],[('snout',(0,.85)),('tail',(0,m-.75))]))
        P.append(('Neck disc',circ(RN)[:-1],sa,['Cut 1 pink, 1 green.'],[('x',(q*.62*math.cos(a),q*.62*math.sin(a))) for q in(1,) for a in(.8,2.4,4,5.5)],[]))
        P.append(('Brain pocket',np.array([(0,0),(2.35,0),(2.35,ln(cut(edge,*gap))),(0,ln(cut(edge,*gap)))]),sa,['Anything soft. Cut 2.','The long side matches the gap.'],[],[('gap edge',(.5,1.35))]))
        P.append(('Crown band',band[:,::-1]*[1,1],0,['Bright pink felt. Cut 2.','No seam allowance.'],[],[]))
        P.append(('Eye',circ(.62)[:-1],0,['White felt. Cut 2.'],[],[]));P.append(('Pupil',circ(.29)[:-1],0,['Black felt. Cut 2.'],[],[]))
    tab=lambda p,w,down:np.array(unary_union([Polygon(p),box(-w/2,min(0,down),w/2,max(0,down))]).exterior.coords)[:-1]
    T=sa/k
    def add(n,p,w,down,lab):P.append((n,tab(p,w,down*T) if flat else p,0 if flat else sa,lab,[('d',np.array([(-w/2,0),(w/2,0)]),False)] if flat else [],[]))
    add('Wing',wing,WING_W,1,['Pink. Cut 4:','2, then 2 flipped.'])
    add('Leg',leg,LEG_W,-1,['Pink. Cut 4.']);
    if flat:P.append(('Bone',np.array(unary_union([Polygon(bone),box(-.47,-T*.8,.47,.1)]).exterior.coords)[:-1],0,['White. Cut 4.'],[('d',np.array([(-.47,0),(.47,0)]),False)],[]))
    else:P.append(('Bone',bone,sa,['White. Cut 4.'],[],[]))
    add('Tail',tail,TB,1,['Green. Cut 2:','1, then 1 flipped.'])
    if not big:add('Crown',crown,CB,1,['Bright pink. Cut 2:','1, then 1 flipped.'])
    return P
def lay(pg,sz):
    k,sa,who=SZ[sz];Q=[]
    for n,p,a,lab,mk,tx in piece(sz):
        st=np.asarray(p)*k*72;poly=Polygon(st).buffer(0);out=poly.buffer(a*72,join_style=2,mitre_limit=2.2) if a else poly
        x0,y0,x1,y1=out.bounds;Q.append((n,st,out,lab,mk,tx,a,x1-x0,y1-y0,x0,y0))
    Q.sort(key=lambda q:-q[8]);W=540;top=98;bot=778;pages=[];LH=13
    ins=lambda q:q[0]=='Body' and sz=='Large'
    def need(q):return max(q[7],86),q[8]+(0 if ins(q) else LH*(1+len(q[3]))+16)
    for q in Q:                                   # skyline packing on a coarse grid
        w,h=need(q);done=False
        for P in pages+[None]:
            if P is None:P=([],np.full(136,float(top)));pages.append(P)
            sk=P[1];nw=int(math.ceil((w+14)/4));best=None
            for i in range(0,136-nw+1):
                y=sk[i:i+nw].max()
                if y+h<=bot and(best is None or y<best[0]):best=(y,i)
            if best:
                y,i=best;sk[i:i+nw]=y+h+6;P[0].append((q,36+i*4,y));done=True;break
        assert done,q[0]
    for ii,(items,_) in enumerate(pages):
        pg.new(f'Kevin, {sz}, {who}. Pieces, page {ii+1} of {len(pages)}');pg.t('Print at 100% (actual size). Check the inch.',36,64,11)
        pg.t('Solid line: cut.  Dashed line: sew.' if sz!='Small' else 'Solid line: cut.  Dashed line: sew. Pieces with no dashed edge are cut flat, two layers, stitched near the edge.',36,79,11)
        for (n,st,out,lab,mk,tx,a,w,h,x0,y0),X,Y in items:
            D=np.array([X-x0,Y-y0]);pg.poly(np.array(out.exterior.coords)+D,1.3)
            if a:pg.poly(st+D,.8,(4,3))
            for m_ in mk:
                if m_[0]=='n':
                    q=np.asarray(m_[1])*k*72+D;d=np.asarray(m_[2],float);d/=np.hypot(*d);pg.poly([q-d*2,q+d*(a*72)],1.4,close=False)
                elif m_[0]=='l':pg.poly(m_[1]*k*72+D,.9,(1.5,2),False)
                elif m_[0]=='d':pg.poly(m_[1]*k*72+D,.7,(1.5,2),len(m_)<3)
                elif m_[0]=='x':
                    q=np.array(m_[1])*k*72+D
                    for s in(1,-1):pg.poly([q+[-4,-4*s],q+[4,4*s]],1,close=False)
            for s,p in tx:pg.t(s,*(np.asarray(p)*k*72+D+[0,3]),max(8,11*min(1,k+.12)),mid=True,col=(.35,.4,.38))
            if ins((n,)):X,y=X+w/2-58,Y+h*.5
            else:y=Y+h+14
            pg.t(n,X,y,13)
            for l in lab:y+=LH;pg.t(l,X,y,10.5)
    return len(pages)
def words(pg):
    pg.new();c=pg.c;pg.t('Make Your Own Kevin',36,70,38);pg.t('A sewing pattern, in three sizes. By Kehai Interim, for Kham, who can actually sew.',36,94,13)
    import re,sys;sys.path.insert(0,'../2026-12-27_creation-of-kevin')
    pic=C.ImageSurface.create_from_png('kevin-pic.png');z=250/pic.get_height();c.save();c.translate(400,104);c.scale(z,z);c.set_source_surface(pic,0,0);c.paint();c.restore()
    y=126
    for h,l in (('Three sizes',['Large, for people. About 13 inches with his crown on. He comes apart: crown, fish, chicken. There is a pocket in his back.','Medium, for dogs. About 10 inches. All one piece.','Small, for cats. About 6 inches. All one piece, with catnip.']),
      ('What you need',['Pink fabric with a soft nap, like fleece or minky. Half a yard for Large, a fat quarter for Medium, scraps for Small.','Green fabric, a fat quarter, or scraps for Small. A bit of white. Bright pink and black for the crown and the eyes.','Stuffing. Black and white embroidery thread.','Large only: felt, 8 sew-on snaps, a snap or some velcro for the pocket, and a cup or so of plastic pellets in a sewn-up bag.','Medium only: a squeaker, if you must. Small only: dried catnip.'])):
        pg.t(h,36,y,19);y+=19
        for q in l:y=pg.wrap(q,48,y,335,12)+3
        y+=10
    pg.t('If it is for an animal',36,y,19);y+=19
    for q in ('Nothing on him that comes off. No buttons, snaps, bead eyes, pellets, wire or ribbon. Embroider his face straight on to the fabric.','Sew every seam twice. Use sturdy fabric for a dog: canvas, or two layers of fleece. For the flat bits on the Small one, use fleece, not craft felt, which goes to bits when it is wet.','Stay with them while they play. The moment he has got a hole, he comes in for an operation. If they start eating him, he retires.','The Large one has snaps and pellets in him, so he is not for very small children. Make them a Medium, with no squeaker.'):y=pg.wrap(q,48,y,520,12)+3
    y+=10;pg.t('How the pieces work',36,y,19);y+=19
    for q in ('Print at 100%, not "fit to page", and measure the inch box. The Large has 3/8 inch seams. The others have 1/4 inch.','Marks across the seam are notches. They match the notches on the next piece, or show where a wing, leg, tail or crown goes.','Nobody has sewn this yet. The seams have all been measured against each other and they match on paper. If something is off, believe your hands, and tell me.'):y=pg.wrap(q,48,y,520,12)+3
    pg.new();pg.t('Putting him together',36,60,28);y=88
    st=[('1. Face first',"On each head side, while it is still flat: the eye, the gill line, the mouth, and the scales if you want them. Remember the two sides face opposite ways."),
     ('2. Tail, wings, legs',"Tail and wings: two pieces, right sides together, sew round and leave the straight end open. Clip the curves, turn, stuff lightly. Legs: sew a bone to the narrow end of each pink piece first, then two of those together down the sides and round the knobs. Clip right into the dip between the knobs. Leave the wide end open. The Medium crown goes the same way as the tail. On the Small one, the wings, legs, tail and crown are flat: two layers, stitched round near the edge."),
     ('3. The head, Medium and Small',"Tack the tail and the crown to one head side at their marks, pointing inwards, raw edges together. Put the other side on top, right sides together. Sew from one neck mark, round the back, over the top, round the snout, to the other neck mark. Leave the neck open."),
     ('3. The head, Large',"Tack the tail on at its marks. Sew the two sides together from the back neck mark up to the top of the tail, and from the front neck mark round the chin to the snout. The head top fills the space that is left: one end at the tail, one at the snout. Ease it in."),
     ('4. The front and the back',"Put the four body pieces in pairs, so each pair matches at the middle edge. Sew one pair all the way down: that is his front, and that seam is the crease he is famous for. Sew the other pair, leaving the gap open: that is his back."),
     ('5. Sides',"Tack a wing and a leg to each side edge of the front, at their marks, pointing inwards. Front and back, right sides together. Sew each side from the neck to the point at the bottom, catching the wings and legs. Tuck everything well out of the way of the needle."),
     ('6. Joining up, Medium and Small',"Head the right way out, body inside out. Put the head down inside the body, neck to neck, snout to his front. Line up the head seams with the front and back seams. Sew round the neck twice. Turn him out through the gap in his back. Stuff the head hard and the body softer. The squeaker or the catnip goes in the middle, in its own little bag. Sew up the gap, small stitches, twice."),
     ('6. Finishing, Large',"Pocket: sew one pocket piece to each side of the gap, long edge to long edge, then sew the pieces to each other round the other three sides. It hangs inside. Add the snap or velcro. Turn him out through the neck. Pellets in the bottom, stuffing on top. Stuff the head as well, good and firm. Sew four snap halves to each neck disc at the crosses, then sew the discs over the two necks by hand, with the raw edges turned under."),
     ('7. The crown, Large',"Stitch the two layers of felt together near the edge. Bend it into a ring, overlap the ends half an inch, and sew. A snap under the crown and one on his head will keep it there.")]
    for h,q in st:pg.t(h,36,y,15);y=pg.wrap(q,48,y+16,524,11.5)+6
    print('words end',round(y));assert y<775
if __name__=='__main__':
    pg=Pg('kevin-to-sew.pdf');words(pg);print({z:lay(pg,z) for z in SZ});pg.S.finish()

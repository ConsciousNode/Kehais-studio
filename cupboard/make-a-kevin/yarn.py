# Kevin, in yarn. Every round is counted by the script before it's printed: if a count's wrong, nothing comes out.
import re,html
EAT={'sc':1,'inc':1,'dec':2,'k':1,'kfb':1,'k2tog':2,'p':1};MAKE={'sc':1,'inc':2,'dec':1,'k':1,'kfb':2,'k2tog':1,'p':1}
def run(s,have):
    """returns stitches eaten and made by a round such as '(4 sc, dec) x 6' or 'k all'"""
    s=s.strip()
    m=re.fullmatch(r'(sc|inc|dec|k|p|kfb|k2tog) in all|(k|p|kfb) all|(k2tog) all',s)
    if m:
        o=next(q for q in m.groups() if q);n=have//EAT[o];return n*EAT[o],n*MAKE[o]
    m=re.fullmatch(r'\((.*)\) x (\d+)',s);b,r=(m[1],int(m[2])) if m else (s,1);e=k=0
    for q in b.split(','):
        q=q.strip();a=re.fullmatch(r'(?:(\d+) )?(sc|inc|dec)',q) or re.fullmatch(r'(k2tog|kfb)',q) or re.fullmatch(r'(k|p)(\d+)',q);assert a,q
        g=a.groups()
        if len(g)==1:n,o=1,g[0]
        elif g[1] in EAT:n,o=int(g[0] or 1),g[1]
        else:n,o=int(g[1]),g[0]
        e+=n*EAT[o];k+=n*MAKE[o]
    return e*r,k*r
def piece(start,rows,first=1,label='Round'):
    n=start;i=first;o=[]
    for r in rows:
        rep=1
        if isinstance(r,tuple):r,rep=r
        for _ in range(rep):e,k=run(r,n);assert e==n,(r,'eats',e,'has',n);n=k
        o.append((f'{i}' if rep==1 else f'{i} to {i+rep-1}',r.replace('sc in all','sc in every stitch').replace('inc in all','inc in every stitch').replace('dec in all','dec all the way round').replace('k all','knit').replace('p all','purl').replace('k2tog all','k2tog all the way round').replace('kfb all','kfb in every stitch'),n));i+=rep
    return o,n
C=[('The body','Pink. From the bottom up.','6 sc in a magic ring. (6)',6,['inc in all','(1 sc, inc) x 6','(2 sc, inc) x 6','(3 sc, inc) x 6','(4 sc, inc) x 6','(5 sc, inc) x 6',('sc in all',7),'(5 sc, dec) x 6',('sc in all',2),'(4 sc, dec) x 6',('sc in all',2),'(3 sc, dec) x 6',('sc in all',2)],'Stuff him firmly, with a little bag of something heavy at the very bottom if he\'s for a shelf. Fasten off with a long tail. The open end\'s his neck.',24),
 ('The head','Green. From the snout to the back.','6 sc in a magic ring. (6)',6,['(1 sc, inc) x 3','(2 sc, inc) x 3','(3 sc, inc) x 3','(4 sc, inc) x 3','(2 sc, inc) x 6','sc in all','(3 sc, inc) x 6','sc in all','(4 sc, inc) x 6',('sc in all',6),'(4 sc, dec) x 6','sc in all','(3 sc, dec) x 6','(2 sc, dec) x 6','(1 sc, dec) x 6','dec in all'],'Stuff before it gets too small to. Thread the tail through the last 6 stitches and pull it shut.',6),
 ('The tail','Green.','4 sc in a magic ring. (4)',4,['(1 sc, inc) x 2','(2 sc, inc) x 2','(3 sc, inc) x 2','sc in all','(3 sc, dec) x 2','sc in all'],'Don\'t stuff it. Press it flat and work 4 sc through both layers to close it.',8),
 ('Wings, make 2','Pink.','6 sc in a magic ring. (6)',6,['(2 sc, inc) x 2',('sc in all',8)],'Stuff the end lightly. Press the top flat and work 4 sc through both layers to close it.',8)]
K=[('The body','Pink. From the bottom up. Cast on 6 and join in the round.','',6,['kfb all','k all','(k1, kfb) x 6','k all','(k2, kfb) x 6','k all','(k3, kfb) x 6','k all','(k4, kfb) x 6','k all','(k5, kfb) x 6','k all','(k6, kfb) x 6',('k all',10),'(k6, k2tog) x 6',('k all',2),'(k5, k2tog) x 6',('k all',2),'(k4, k2tog) x 6',('k all',3),'(k3, k2tog) x 6',('k all',2)],'Bind off loosely and leave a long tail. Close the hole at the bottom with the cast-on end. Stuff him.',24),
 ('The head','Green. From the snout to the back. Cast on 6 and join in the round.','',6,['kfb all','k all','(k3, kfb) x 3','k all','(k4, kfb) x 3','k all','(k2, kfb) x 6','k all','(k3, kfb) x 6','k all','(k4, kfb) x 6','k all','(k5, kfb) x 6',('k all',3),'p all',('k all',5),'(k5, k2tog) x 6','k all','(k4, k2tog) x 6','k all','(k3, k2tog) x 6','k all','(k2, k2tog) x 6','k all','(k1, k2tog) x 6','k2tog all'],'The purl round\'s his gill. Stuff him before the last few rounds, then thread the yarn through the last 6 stitches and pull it shut.',6),
 ('The tail','Green. Cast on 8 and join in the round.','',8,[('k all',2),'(k3, kfb) x 2','k all','(k4, kfb) x 2',('k all',2),'(k4, k2tog) x 2','k all','(k3, k2tog) x 2','k all','(k2, k2tog) x 2','k2tog all'],'Pull the yarn through the last 3 stitches. Press it flat. The cast-on end\'s the bit you sew down.',3),
 ('Wings, make 2','Pink. Cast on 10 and join in the round.','',10,[('k all',14),'k2tog all'],'Pull the yarn through the last 5 stitches. Stuff the end lightly. The cast-on end\'s the shoulder.',5),
 ('Legs, make 2','Pink to begin with, and <b>change to white after round 8.</b> Cast on 14 and join in the round.','',14,[('k all',2),'(k5, k2tog) x 2',('k all',2),'(k4, k2tog) x 2','k all','(k3, k2tog) x 2','k all','(k1, kfb) x 4',('k all',3),'k2tog all'],'Pull the yarn through the last 6 stitches. Stuff it, with a tight little ball in the white part. Then wind white yarn over the middle of the white part, front to back, and pull it in hard till it pinches into two knobs.',6)]
def out(L):
    h=''
    for n,sub,s,st,rows,end,want in L:
        r,k=piece(st,rows,2 if s else 1);assert k==want,(n,k)
        li=''.join(f'<tr><th>{a}</th><td>{html.escape(b)}</td><td>{c}</td></tr>' for a,b,c in r)
        if s:li=f'<tr><th>1</th><td>6 sc in a magic ring</td><td>6</td></tr>'.replace('6 sc',s.split(' in')[0]).replace('<td>6<',f'<td>{st}<')+li
        h+=f'<section><h3>{n}</h3><p>{sub}</p><table>{li}</table><p>{end}</p></section>'
    return h
# legs in crochet, by hand: two knobs, joined
a=piece(5,['sc in all'])[1];assert a==5
legs,k=piece(10,['(3 sc, dec) x 2','sc in all','(3 sc, inc) x 2','(4 sc, inc) x 2','sc in all'],4);assert k==12
legs=''.join(f'<tr><th>{x}</th><td>{y}</td><td>{z}</td></tr>' for x,y,z in legs)
CLEG=f'<section><h3>Legs, make 2</h3><p>White first, for the bone, and <b>change to pink after round 4.</b> Each leg starts as two little knobs.</p><table><tr><th>1</th><td>5 sc in a magic ring</td><td>5</td></tr><tr><th>2</th><td>sc in every stitch</td><td>5</td></tr></table><p>Fasten off the first knob. Make a second one and don\'t fasten off.</p><table><tr><th>3</th><td>sc in all 5 stitches of the first knob, then in all 5 of the second</td><td>10</td></tr>{legs}</table><p>Stuff it. Fasten off with a long tail. Sew up the little gap between the knobs.</p></section>'
assert 5*4==20
CCR='<section><h3>The crown</h3><p>Bright pink. Chain 20 and join in a ring with a sl st. Don\'t let it twist.</p><table><tr><th>1</th><td>ch 1, sc in every chain, join</td><td>20</td></tr><tr><th>2</th><td>sc in every stitch, join</td><td>20</td></tr><tr><th>3</th><td>(sl st, 1 hdc and 1 dc in the next, ch 2 and sl st in the 2nd ch from the hook, 1 dc and 1 hdc in the next, sl st) x 5</td><td>5 points</td></tr></table><p>Each point sits on 4 stitches. Fasten off.</p></section>'
KCR='<section><h3>The crown</h3><p>Bright pink. Cast on 30 and join in the round.</p><table><tr><th>1</th><td>knit</td><td>30</td></tr><tr><th>2</th><td>purl</td><td>30</td></tr><tr><th>3</th><td>knit</td><td>30</td></tr></table><p>Now the points, one at a time, back and forth. Work on the next 6 stitches only: k2tog, knit to the end, turn. Keep doing that row till there\'s 1 stitch left (5 rows). Cut the yarn and pull it through. Join the yarn again for the next 6, till there\'s 5 points.</p></section>'
TOG='''<section><h3>Putting him together</h3><ol><li>Sew the head on to the open neck. The neck goes on the <i>underneath</i> of the fish, a bit nearer the back, with his snout pointing forwards.</li><li>Tail on the back of the head, up high. Crown on top. Leave the crown loose if you'd like him to be able to take it off, but sew it on tight if he's for an animal.</li><li>Wings on his sides, just below the neck, sticking up. He's waving.</li><li>Legs at the bottom, knobs down, a bit apart.</li><li>%s</li><li>A long line of black stitching down his front, from the middle to the bottom. That's his crease. A few black specks either side.</li></ol></section>'''
CT=TOG%"The eyes are white: 6 sc in a magic ring, then inc in every stitch (12). Make two. Sew them on and stitch a black pupil in each. Sew a black line for the gill, and a small one for the mouth."
KT=TOG%"The eyes are two circles of white felt, or a lot of white satin stitch, with a black pupil sewn in each. A small black line for the mouth."
CRO=out(C[:3])+CCR+out(C[3:])+CLEG+CT
KNI=out(K[:3])+KCR+out(K[3:])+KT
if __name__=='__main__':print('all counted');[print(n,k) for L in(C,K) for n,_,_,_,_,_,k in L]

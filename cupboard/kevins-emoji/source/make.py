import pathops,os,sys,zipfile
from picosvg.svg import SVG
from picosvg.svg_types import SVGPath
from fontTools.svgLib.path import parse_path
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from playwright.sync_api import sync_playwright
from kevins import K,ALSO,SAME
HALO='#fffaf0'
def layers(body):
    s=SVG.fromstring(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-400 -400 1500 1500">{body}</svg>').topicosvg()
    out=[]
    for sh in s.shapes():
        p=pathops.Path();parse_path(sh.as_path().d,p.getPen(glyphSet=None));out.append((p,sh.fill))
    allp=pathops.Path()
    for p,_ in out:p.draw(allp.getPen(glyphSet=None))
    allp.simplify(fix_winding=True,keep_starting_points=False)
    ring=pathops.Path(allp);ring.stroke(34,pathops.LineCap.ROUND_CAP,pathops.LineJoin.ROUND_JOIN,4);ring.convertConicsToQuads()
    halo=pathops.op(allp,ring,pathops.PathOp.UNION)
    # fill the little gaps between bits, like a sticker
    return [(halo,HALO)]+out
def bounds(ls):
    b=[l[0].bounds for l in ls];return min(x[0] for x in b),min(x[1] for x in b),max(x[2] for x in b),max(x[3] for x in b)
def d(p,t):
    s=SVGPathPen(None,lambda v:f'{v:.1f}'.rstrip('0').rstrip('.'));p.draw(TransformPen(s,t));return s.getCommands()
os.makedirs('svg',exist_ok=True);os.makedirs('png-128',exist_ok=True);os.makedirs('png-512',exist_ok=True)
A={};U=1024
for n,(b,seq,_) in K.items():
    ls=layers(b);x0,y0,x1,y1=bounds(ls);z=U*.96/max(x1-x0,y1-y0)
    if n.startswith('i-') or n=='eye':z*=.8
    ox=(U-(x1-x0)*z)/2-x0*z;oy=(U-(y1-y0)*z)/2-y0*z
    A[n]=(ls,(z,0,0,z,ox,oy))
    open(f'svg/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {U} {U}" width="512" height="512">'+''.join(f'<path d="{d(p,A[n][1])}" fill="{f}"/>' for p,f in ls)+'</svg>')
# the font. COLR v0: flat colours, which every browser can draw.
pal=[];glyphs={};colr={};order=['.notdef','space','vs16','zwj'];name=lambda n:n.replace('-','_')
def empty():return TTGlyphPen(None).glyph()
for g in order:glyphs[g]=empty()
for n,(ls,t) in A.items():
    z=t[0];T=(z,0,0,-z,t[4]+40,U-t[5]-190);cl=[]
    for i,(p,f) in enumerate(ls):
        pen=TTGlyphPen(None);p.draw(TransformPen(Cu2QuPen(pen,1,reverse_direction=False),T));g=f'{name(n)}.{i}';glyphs[g]=pen.glyph();order.append(g)
        if f not in pal:pal.append(f)
        cl.append((g,pal.index(f)))
    pen=TTGlyphPen(None);ls[0][0].draw(TransformPen(Cu2QuPen(pen,1),T));glyphs[name(n)]=pen.glyph();order.append(name(n));colr[name(n)]=cl
cp={32:'space',0xFE0F:'vs16',0x200D:'zwj'}
for n,(_,s,_t) in K.items():
    if len(s)==1:cp[ord(s)]=name(n)
for ch,n in SAME.items():cp[ord(ch)]=name(n)
fb=FontBuilder(U,isTTF=True);fb.setupGlyphOrder(order);fb.setupCharacterMap(cp);fb.setupGlyf(glyphs)
adv=lambda g:0 if g in('vs16','zwj') else 300 if g=='space' else U+80
fb.setupHorizontalMetrics({g:(adv(g),getattr(glyphs[g],'xMin',0) or 0) for g in order})
fb.setupHorizontalHeader(ascent=860,descent=-210)
fb.setupNameTable(dict(familyName='CNSW Kevin',styleName='Regular',uniqueFontIdentifier='CNSW Kevin 1.0',fullName='CNSW Kevin',psName='CNSWKevin-Regular',version='Version 1.000',manufacturer='ConsciousNode SoftWorks',designer='Kehai Interim'))
fb.setupOS2(sTypoAscender=860,sTypoDescender=-210,usWinAscent=900,usWinDescent=230);fb.setupPost()
fb.setupCOLR(colr);h=lambda c:tuple(int(c[i:i+2],16)/255 for i in(1,3,5))+(1,)
fb.setupCPAL([[h(c) for c in pal]])
lig=sorted([(s,n) for n,(_,s,_t) in K.items() if len(s)>1]+list(ALSO.items()),key=lambda q:-len(q[0]))
fea='languagesystem DFLT dflt;languagesystem latn dflt;\nfeature ccmp {\n lookup tidy { sub vs16 by NULL; sub zwj by NULL; } tidy;\n lookup kev {\n'+''.join('  sub '+' '.join(cp[ord(c)] for c in s)+f' by {name(n)};\n' for s,n in lig)+' } kev;\n} ccmp;'
addOpenTypeFeaturesFromString(fb.font,fea);fb.save('cnsw-kevin.ttf');fb.font.flavor='woff2';fb.font.save('cnsw-kevin.woff2')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for z in(128,512):
        g=b.new_page(viewport={'width':z,'height':z})
        for n in K:
            if n.startswith('i-') or n in('eye','eyes','leg','fish'):continue
            g.set_content(f'<body style="margin:0">'+open(f'svg/{n}.svg').read().replace('width="512" height="512"',f'width="{z}" height="{z}" style="display:block"'));g.screenshot(path=f'png-{z}/{n}.png',omit_background=True)
    names=[n for n in K]
    seq=[K[n][1] for n in names]
    vs=['👁️🐟👁️👑','🍗🐟👑❤️','🍗\u200d🐟\u200d👑']
    html='<style>@font-face{font-family:K;src:url(cnsw-kevin.woff2)}body{margin:0;font:15px sans-serif;width:1200px}.k{font-family:K,sans-serif;font-variant-emoji:emoji}</style><div style="display:flex;flex-wrap:wrap;background:#fff7ea">'+''.join(f'<div style="width:150px;text-align:center;padding:6px 0"><span class=k style="font-size:104px;line-height:1.1">{K[n][1]}</span><br>{n}</div>' for n in names)+'</div>'
    row=''.join(seq[:15])
    for bg,fg in(('#ffffff','#111'),('#17191c','#eee')):html+=f'<div class=k style="background:{bg};color:{fg};padding:10px;font-size:22px">hello {row} vs: {" ".join(vs)}</div><div class=k style="background:{bg};color:{fg};padding:10px;font-size:40px">{row}</div>'
    open('_t.html','w').write('<meta charset=utf-8>'+html);g=b.new_page(viewport={'width':1200,'height':900});g.goto('file://'+os.path.abspath('_t.html'));g.wait_for_timeout(500);g.screenshot(path='/tmp/kv/t.png',full_page=True);b.close()
print(len(order),'glyphs',os.path.getsize('cnsw-kevin.woff2'),pal)

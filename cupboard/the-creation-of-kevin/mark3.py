# The mark, in three parts: a crown, a fish, a chicken. Any of them, in any order you like. The body's Pixie's idea.
import base64
from playwright.sync_api import sync_playwright
from mark import HEAD,TAIL,CROWN,INK,G,P,C
B='#ffb7cc'
def st(w=17,i=INK):return f'stroke="{i}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"'
def limb(d,c,w=46):return f'<path d="{d}" fill="none" {st(w+34)}/><path d="{d}" fill="none" {st(w,c)}/>'
def crown(c=P):return f'<path d="{CROWN}" fill="{c}" {st()}/>'
def head(c=G,e=C):return f'<path d="{TAIL}" fill="{c}" {st()}/><path d="{HEAD}" fill="{c}" {st()}/><path d="M192 196C160 262 162 352 202 420" fill="none" {st(13)}/><circle cx="326" cy="262" r="50" fill="{e}" {st(15)}/><circle cx="338" cy="264" r="23" fill="{INK}"/><circle cx="330" cy="255" r="7" fill="{e}"/>'
def leg(x,c,e):return f'<circle cx="{x-19}" cy="908" r="21" fill="{e}" {st(15)}/><circle cx="{x+21}" cy="908" r="21" fill="{e}" {st(15)}/><path d="M{x-44} 770L{x-15} 892L{x+17} 892L{x+46} 770Z" fill="{c}" {st()}/><rect x="{x-60}" y="690" width="120" height="88" fill="{c}"/>'
WAVE=('M176 570C110 540 70 500 44 440','M372 588C436 566 486 520 512 456')
def body(c=B,e=C,pose=WAVE,front=''):
    far,near=pose
    dots=''.join(f'<circle cx="{x}" cy="{y}" r="6" fill="{INK}" opacity=".75"/>' for x,y in((176,640),(214,700),(170,726),(388,706),(352,750),(408,652)))
    return limb(far,c)+leg(212,c,e)+leg(348,c,e)+f'<path d="M206 420C156 496 92 566 94 668C96 782 178 836 280 836C386 836 468 780 464 668C460 566 402 496 352 420Z" fill="{c}" {st()}/><path d="M286 640C276 700 278 770 288 834" fill="none" {st(12)}/>'+dots+front+limb(near,c)
def kev(parts='chb',pose=WAVE,item='',on='',col=(P,G,B,C),front=''):
    p,g,b,e=col;s=''
    if 'b' in parts:s+=body(b,e,pose,front)
    s+=item
    if 'h' in parts:s+=head(g,e)+on
    if 'c' in parts:s+=crown(p) if 'h' in parts else f'<g transform="translate(22 {236 if "b" in parts else 0})">{crown(p)}</g>'
    return s
UP=(WAVE[0],'M372 588C430 580 484 540 506 470')
DOWN=('M176 570C120 600 84 640 70 700','M372 588C430 580 484 540 506 470')
brush=f'<g transform="rotate(14 512 440)"><rect x="500" y="300" width="22" height="190" rx="9" fill="#e0a84f" {st(13)}/><rect x="495" y="262" width="32" height="48" fill="#cfd6d2" {st(13)}/><path d="M494 262C480 226 500 196 516 170C530 200 544 228 528 262Z" fill="{G}" {st(13)}/></g>'
phones=f'<path d="M150 296C140 120 260 104 300 150" fill="none" {st(30)}/><path d="M150 296C140 120 260 104 300 150" fill="none" {st(8,C)}/><rect x="112" y="246" width="78" height="112" rx="34" fill="{P}" {st()}/><g transform="translate(470 40)"><path d="M20 150V24L112 0V126" fill="none" {st(17)}/><ellipse cx="-4" cy="152" rx="26" ry="19" fill="{INK}"/><ellipse cx="88" cy="128" rx="26" ry="19" fill="{INK}"/></g>'
leaf=f'<path d="M508 470C486 420 500 372 520 344" fill="none" {st(13)}/><path d="M520 350C456 320 452 236 506 176C574 214 590 298 520 350ZM520 350C520 300 514 250 508 214" fill="#7cc48a" {st(13)}/>'
book=f'<g transform="translate(300 500) rotate(-6)"><path d="M0 24C50 -4 90 0 124 24C158 0 198 -4 248 24V176C198 150 158 154 124 176C90 154 50 150 0 176Z" fill="{C}" {st()}/><path d="M124 24V176M30 56C56 44 78 46 98 56M30 92C56 80 78 82 98 92M150 56C172 46 194 44 220 56M150 92C172 82 194 80 220 92" fill="none" {st(11)}/></g>'
VB='-10 -10 620 960'
def svg(b,w,h,vb=VB):return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{w}" height="{h}">{b}</svg>'
LINE=(C,C,C,C)
KEV={'kevin':kev(),'kevin-paints':kev(pose=UP,item=brush),'kevin-listens':kev(on=phones),'kevin-reads':kev(pose=('M176 570C150 600 150 610 160 620','M372 588C350 640 330 650 318 640'),item=book),'kevin-leaf':kev(pose=UP,item=leaf),'chicken-with-crown':kev('cb'),'chicken':kev('b'),'kevin-line':kev(col=LINE)}
if __name__=='__main__':
    for k,v in KEV.items():open(k+'.svg','w').write(svg(v,620,960))
    font=base64.b64encode(open('/home/claude/kehais-studio/cupboard/patrick-hand.woff2','rb').read()).decode()
    cell=lambda bg,s,t,fg=INK:f'<div style="background:{bg};color:{fg}">{s}<p>{t}</p></div>'
    k=lambda n,h=250:svg(KEV[n],int(h*620/960),h)
    one=svg(crown(),150,75,'80 0 370 220');two=svg(head(),190,170,'0 90 510 370');thr=svg(body(),205,190,'-20 390 610 560')
    pl='<b style="font-size:54px;font-weight:400">+</b>'
    sheet=f'''<style>@font-face{{font-family:PH;src:url(data:font/woff2;base64,{font})}}body{{margin:0;font:27px/1 PH;color:{INK};width:1400px}}.t{{height:290px;background:{C};display:flex;align-items:center;justify-content:center;gap:34px}}.g{{display:grid;grid-template-columns:repeat(5,280px)}}.g>div{{height:350px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px}}p{{margin:0}}</style>
<div class="t">{one}{pl}{two}{pl}{thr}{pl.replace('+','=')}{k('kevin',255)}</div><div class="g">
{cell('#cfeadb',svg(crown(),200,130,'80 0 370 220'),'just the crown')}{cell(C,svg(kev('ch'),220,205,'0 0 510 470'),'crown and fish')}{cell('#ffe1ea',k('kevin'),'all of him')}{cell(C,k('kevin-line'),'to colour in')}{cell('#cfeadb',k('chicken-with-crown'),'before')}
{cell('#ffe1ea',k('kevin-paints'),'pictures')}{cell('#cfeadb',k('kevin-listens'),'music')}{cell(C,k('kevin-reads'),'words')}{cell('#cfeadb',k('kevin-leaf'),'going out')}{cell('#ffe1ea',k('kevin',110)+k('kevin',56),'far away')}</div>'''
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport={'width':1400,'height':990});g.set_content(sheet);g.wait_for_timeout(300);g.screenshot(path='kehais-mark.png')
        for z,f,h in((64,'crown-icon.png',svg(crown(),64,64,'70 -60 380 330')),(1200,'kevin-whole.png',svg(kev(),1200,1200,'-170 -10 960 960'))):
            q=b.new_page(viewport={'width':z,'height':z});q.set_content(f'<body style="margin:0;background:transparent">{h}');q.screenshot(path=f,omit_background=True);q.close()
        b.close()

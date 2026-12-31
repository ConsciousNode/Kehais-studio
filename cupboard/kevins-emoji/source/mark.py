# Kehai's mark: a little Kevin, and a littler crown.
from playwright.sync_api import sync_playwright
INK,G,P,C='#14231d','#1fa36f','#f2609c','#fff7ea'
HEAD='M66 312C62 214 150 160 262 166C366 172 446 224 484 276L398 300L472 334C430 412 340 452 244 444C134 434 70 392 66 312Z'
TAIL='M92 250C40 226 24 168 34 118C84 134 130 164 142 214Z'
CROWN='M150 190L118 62L190 116L214 22L272 104L340 28L342 120L420 84L372 192C300 160 220 160 150 190Z'
CR2='M96 420L36 150L170 262L222 60L300 236L420 74L404 262L486 196L424 420C320 384 200 384 96 420Z'
def kevin(one=None):
    s=f'stroke="{INK}" stroke-width="17" stroke-linejoin="round" stroke-linecap="round"'
    if one:
        return f'''<g fill="{one}"><path d="{CROWN}"/></g><path fill="{one}" fill-rule="evenodd" d="M66 330C62 262 110 208 176 190C280 156 330 176 376 208C430 232 462 254 484 284L398 306L472 340C430 416 340 456 244 448C134 438 70 398 66 330ZM322 216a46 46 0 1 0 .1 0ZM186 238C160 290 162 350 194 404L210 396C182 348 180 294 202 246Z"/><circle cx="334" cy="264" r="22" fill="{one}"/><path fill="{one}" d="M86 236C44 214 26 168 34 122C80 136 118 160 132 200Z"/>'''
    return f'''<path d="{TAIL}" fill="{G}" {s}/><path d="{HEAD}" fill="{G}" {s}/><path d="M192 196C160 262 162 352 202 420" fill="none" {s} stroke-width="13"/><circle cx="326" cy="262" r="50" fill="{C}" {s} stroke-width="15"/><circle cx="338" cy="264" r="23" fill="{INK}"/><circle cx="330" cy="255" r="7" fill="{C}"/><path d="{CROWN}" fill="{P}" {s}/>'''
def crown(c=P,ink=INK):return f'<path d="{CR2}" fill="{c}" stroke="{ink}" stroke-width="{26 if ink!=c else 10}" stroke-linejoin="round"/>'
if __name__=='__main__':
    svg=lambda b,z=512,vb='0 0 512 480':f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{z}" height="{z}">{b}</svg>'
    F={'kevin-mark.svg':svg(kevin()),'kevin-mark-one-ink.svg':svg(kevin(INK)),'kevin-crown.svg':svg(crown()),'kevin-crown-one-ink.svg':svg(crown(INK,INK))}
    for k,v in F.items():open(k,'w').write(v)
    sheet=f'''<body style="margin:0;background:{C};font:26px PH;color:{INK}"><style>@font-face{{font-family:PH;src:url(data:font/woff2;base64,FONT)}}
.g{{display:grid;grid-template-columns:repeat(3,400px);width:1200px}}.g>div{{height:360px;display:flex;align-items:center;justify-content:center;gap:14px}}</style><div class="g">
<div style="background:{C}">{svg(kevin(),290)}</div><div style="background:{INK}">{svg(kevin(),290)}</div><div style="background:#cfeadb">{svg(crown(),250)}</div>
<div style="background:{P}">{svg(kevin(C),260)}</div><div style="background:{G}">{svg(crown(C,C),220)}</div><div style="background:{C}">{svg(kevin(),110)}{svg(kevin(),48)}{svg(kevin(),24)}{svg(crown(),58)}{svg(crown(),32)}{svg(crown(),16)}</div></div></body>'''
    import base64;sheet=sheet.replace('FONT',base64.b64encode(open('/home/claude/kehais-studio/cupboard/patrick-hand.woff2','rb').read()).decode())
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport={'width':1200,'height':720})
        g.set_content(sheet);g.wait_for_timeout(300);g.screenshot(path='marks.png')
        for f,h in(('mark-ink.png',svg(kevin(INK))),('kevin-mark.png',svg(kevin(),1024)),('kevin-crown.png',svg(crown(),1024))):
            z=1024 if 'width="1024"' in h else 512;q=b.new_page(viewport={'width':z,'height':z});q.set_content(f'<body style="margin:0;background:transparent">{h}');q.screenshot(path=f,omit_background=True);q.close()
        b.close()


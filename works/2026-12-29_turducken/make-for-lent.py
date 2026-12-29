"""The same mech, for Lent. SD Rapp's rule: during Lent you may eat anything that can be packed with fish, so a tr-ducken's all right, provided that the tr is a trout."""
import math
o=[];a=o.append
INK='#2a1a1c'
def P(d,f='none',s=INK,w=5,x=''):a(f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" {x}/>')
def E(x,y,rx,ry,f,s=INK,w=5,x_=''):a(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" stroke="{s}" stroke-width="{w}" {x_}/>')
def T(x,y,t,sz=26,f='#e8c46a',an='start',x_=''):a(f'<text x="{x}" y="{y}" font-family="DejaVu Sans Mono,monospace" font-weight="bold" font-size="{sz}" fill="{f}" text-anchor="{an}" {x_}>{t}</text>')
a('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 1590"><defs>'
'<radialGradient id="sky" cx=".5" cy=".5" r=".8"><stop offset="0" stop-color="#3f6f78"/><stop offset=".55" stop-color="#24404f"/><stop offset="1" stop-color="#14202c"/></radialGradient>'
'<radialGradient id="tk" cx=".4" cy=".25" r=".85"><stop offset="0" stop-color="#e9a55c"/><stop offset=".55" stop-color="#b8662f"/><stop offset="1" stop-color="#733519"/></radialGradient>'
'<radialGradient id="dk" cx=".4" cy=".3" r=".8"><stop offset="0" stop-color="#d98a55"/><stop offset="1" stop-color="#7d3b24"/></radialGradient>'
'<radialGradient id="ck" cx=".5" cy=".45" r=".7"><stop offset="0" stop-color="#ffe2a0"/><stop offset="1" stop-color="#d98a3a"/></radialGradient>'
'<radialGradient id="kv" cx=".4" cy=".3" r=".85"><stop offset="0" stop-color="#ffd9cc"/><stop offset="1" stop-color="#e79f92"/></radialGradient>'
'<linearGradient id="tr" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="#5f7a52"/><stop offset=".16" stop-color="#8fa56a"/><stop offset=".3" stop-color="#e6dcc0"/><stop offset=".5" stop-color="#f6efdc"/><stop offset=".7" stop-color="#e6dcc0"/><stop offset=".84" stop-color="#8fa56a"/><stop offset="1" stop-color="#5f7a52"/></linearGradient>'
'<linearGradient id="fin" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#d98a5a"/><stop offset="1" stop-color="#b9603f"/></linearGradient>'
'<linearGradient id="fi" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#6fae6a"/><stop offset="1" stop-color="#3f7d4b"/></linearGradient>'
'<linearGradient id="fl" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#fff3c0"/><stop offset=".5" stop-color="#f4a43c"/><stop offset="1" stop-color="#d24a2c" stop-opacity="0"/></linearGradient></defs>')
a('<rect width="1200" height="1590" fill="url(#sky)"/>')
import random;R=random.Random(3)
for _ in range(70):a(f'<circle cx="{R.random()*1200:.0f}" cy="{R.random()*800:.0f}" r="{1+R.random()*2.4:.1f}" fill="#e8c46a" opacity="{.3+R.random()*.6:.2f}"/>')
# the river: reeds, a bank, bubbles
for x in range(-10,1230,31):
    if 330<x<870:continue
    h=170+R.random()*260;l=R.uniform(-40,40);P(f'M{x},1410Q{x+l*.2:.0f},{1410-h*.6:.0f} {x+l:.0f},{1410-h:.0f}','none',R.choice(['#1f4a44','#2a5a4c','#183c3c']),R.uniform(9,16))
P('M0,1405Q300,1345 600,1385T1200,1365V1420H0Z','#22333a','#14202c',4)
for x,y,r in((150,980,15),(176,905,9),(140,850,20),(1050,1010,11),(1075,930,18),(1040,880,8),(330,150,13),(300,205,7),(890,160,10),(1010,760,9)):E(x,y,r,r,'none','#bfe0dc',4,'opacity=".7"');P(f'M{x-r*.45:.0f},{y-r*.3:.0f}q{r*.2:.0f},{-r*.35:.0f} {r*.5:.0f},{-r*.35:.0f}','none','#eaf6f2',3,'opacity=".8"')
# legs: a duck's, in waders
for s in(-1,1):
    a(f'<g transform="translate({600+s*150},1010) scale({s},1)">')
    P('M-62,-60L-56,205Q-60,262 -20,264H96Q132,262 118,226Q96,196 48,190L58,-60Z','#6f7f4a');P('M-58,40L-56,205Q-60,262 -20,264H96Q132,262 118,226Q96,196 48,190L53,40Z','#56653a')
    P('M-60,38H54','none',INK,5);P('M-34,244H112','none','#2f3a24',9);P('M-40,-30L-38,170','none','#94a569',9,'opacity=".6"');P('M10,70q20,-8 34,2','none','#2f3a24',5)
    a('</g>')
# fins for arms. One's got the rod, and one's got the lemon
P('M262,640Q120,560 70,640Q48,700 110,716Q70,760 140,772Q200,800 290,760Z','url(#fin)');
for i in range(4):P(f'M{255-i*4},{668+i*22}Q{180-i*8},{640+i*24} {112+i*12},{654+i*30}','none','#8a4530',4)
P('M96,770L150,250','none',INK,22);P('M96,770L150,250','none','#a5774a',13);P('M150,252L188,74','none',INK,9);P('M150,252L188,74','none','#c99a62',4);E(122,560,26,26,'#b9b6bf');E(122,560,8,8,INK,'none',0);P('M146,566h26v14','none',INK,7)
P('M188,74Q240,120 238,330','none','#e6dcc0',3);P('M238,330v22q0,20 -17,20q-13,0 -13,-12','none','#d9d6cf',5);P('M238,340q24,10 20,34M238,340q-6,-20 12,-28','none','#d9447f',6)
P('M938,640Q1080,560 1130,640Q1152,700 1090,716Q1130,760 1060,772Q1000,800 910,760Z','url(#fin)')
for i in range(4):P(f'M{945+i*4},{668+i*22}Q{1020+i*8},{640+i*24} {1088-i*12},{654+i*30}','none','#8a4530',4)
E(1085,545,98,98,'#e8b93a',INK,7);E(1085,545,80,80,'#fbf0c0',INK,4)
for i in range(8):
    t=i*math.pi/4+.2;c,s_=math.cos(t),math.sin(t);u,v=math.cos(t+.3),math.sin(t+.3);w,z=math.cos(t-.3),math.sin(t-.3);P(f'M{1085+c*14:.0f},{545+s_*14:.0f}L{1085+w*66:.0f},{545+z*66:.0f}Q{1085+c*78:.0f},{545+s_*78:.0f} {1085+u*66:.0f},{545+v*66:.0f}Z','#f2cf52','#d9a92e',4)
# the trout. It's stood up
P('M600,196Q800,196 880,420Q965,640 890,870Q820,1080 600,1088Q380,1080 310,870Q235,640 320,420Q400,196 600,196Z','url(#tr)',INK,7)
for s in(-1,1):                                              # his pink stripe, and his spots
    P(f'M{600+s*214},356Q{600+s*322},640 {600+s*224},990Q{600+s*268},640 {600+s*214},356Z','#e58a8f','none',0,'opacity=".75"')
for x,y in((300,560),(292,640),(306,730),(330,820),(322,480),(352,410),(362,895),(402,960),(395,342)):
    for q in(x,1200-x):E(q,y,9,8,'#2f3f33','none',0);E(q+3,y+34,5,5,'#2f3f33','none',0)
for r in range(6):
    for c in range(9-r%2):
        x=432+c*42+(r%2)*21;y=980+r*15
        if abs(x-600)<190-r*26:P(f'M{x-19},{y}q19,18 38,0','none','#c9b98f',3)
# his face. He's a trout about it
for s in(-1,1):
    E(600+s*166,300,46,48,'#f3e6b0');E(600+s*172,304,22,26,INK,'none',0);E(600+s*166,294,7,8,'#fff','none',0);P(f'M{600+s*262},402Q{600+s*214},470 {600+s*238},560','none','#4f6244',8)
P('M478,352Q600,300 722,352Q706,398 600,398Q494,398 478,352Z','#7a3038',INK,7);P('M478,352Q600,330 722,352','none','#f0c9b8',10);P('M494,374Q600,436 706,374','none',INK,6)
# rivets round the hatch
for i in range(28):
    t=i/28*2*math.pi;x,y=600+298*math.cos(t),680+298*math.sin(t);y<395 or E(round(x),round(y),8,8,'#f0c27a',INK,3)
E(600,680,272,272,'#5a2a1a',INK,7);E(600,680,262,262,'url(#dk)',INK,4)
# stuffing
for i in range(44):
    t=i/44*2*math.pi;r=212+R.random()*14;a(f'<circle cx="{600+r*math.cos(t):.0f}" cy="{680+r*math.sin(t):.0f}" r="{15+R.random()*7:.0f}" fill="{R.choice(["#c99a55","#a9793c","#dbb36c","#7c8a45","#b5483a"])}" stroke="{INK}" stroke-width="3"/>')
E(600,680,196,196,'url(#ck)',INK,6)
# Kevin in the middle
a('<clipPath id="c"><circle cx="600" cy="680" r="193"/></clipPath><g clip-path="url(#c)">')
P('M492,850Q470,560 600,560Q730,560 708,850Z','#8a3a44');
E(600,800,92,92,'url(#kv)')
for x,y in((560,790),(640,800),(600,840),(572,825),(628,770)):E(x,y,3,3,'#d08478','none',0)
P('M530,775Q480,790 488,832','none',INK,38);P('M530,775Q480,790 488,832','none','#f3b3a5',28)
P('M670,775Q720,790 712,832','none',INK,38);P('M670,775Q720,790 712,832','none','#f3b3a5',28)
P('M512,735L645,868M688,735L555,868','none','#3b3340',11)
P('M600,585Q690,585 690,665Q690,738 600,742Q510,738 510,665Q510,585 600,585Z','url(#fi)')
for r in range(3):
    for c in range(4-r%2):P(f'M{562+c*22+(r%2)*11},{612+r*15}q9,10 18,0','none','#2f6139',3)
P('M512,680Q470,668 474,700Q492,712 516,702','#4f9058');P('M688,680Q730,668 726,700Q708,712 684,702','#4f9058')
E(518,648,30,33,'#fbf6e6');E(682,648,30,33,'#fbf6e6');E(516,652,15,18,INK,'none',0);E(684,652,15,18,INK,'none',0);E(521,644,5,6,'#fff','none',0);E(689,644,5,6,'#fff','none',0)
P('M572,706Q600,718 628,706','none',INK,6)
P('M540,600L530,530L566,562L600,516L634,562L670,530L660,600Q600,580 540,600Z','#f08fae')
# levers and dash
P('M430,850H770V900H430Z','#3b3340')
for x,c in((488,'#e8c46a'),(712,'#e8c46a')):P(f'M{x},858V826','none',INK,14);E(x,822,17,17,c,INK,4)
a('</g>');E(600,680,196,196,'none',INK,6)
P('M452,590Q480,540 530,515','none','#fff',12,'opacity=".55"');P('M436,640v-10','none','#fff',12,'opacity=".55"')
# labels
def L(x,y,tx,ty,t,sub,an):
    P(f'M{x},{y}L{tx},{ty}','none','#e8c46a',3);E(x,y,6,6,'#e8c46a','none',0)
    k=8 if an=='start' else -8;T(tx+k,ty+4,t,27,an=an);T(tx+k,ty+32,sub,19,'#d9c9b0',an)
L(330,960,205,1118,'TURKEY','(armour)','end') if 0 else None
P('M478,232L455,92L536,160L600,56L664,160L745,92L722,232Q600,190 478,232Z','#f08fae',INK,7);P('M480,212Q600,172 720,212','none','#c9607f',8)
a('<rect y="1400" width="1200" height="190" fill="#1c1622"/>');T(600,1580,'(permitted)',19,'#8fb3ae','middle');T(1170,56,'FOR LENT',26,'#f6dfa6','end')
for y,p,q in((1440,'TR','trout'),(1484,'DUCK','suspension'),(1528,'EN','him')):T(585,y,p,32,'#f08fae' if p=='EN' else '#e8c46a','end');T(615,y,q,32,'#f08fae' if p=='EN' else '#d9c9b0')
a('</svg>');open('tr-ducken.svg','w').write('\n'.join(o))

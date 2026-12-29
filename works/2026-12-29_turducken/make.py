import math
o=[];a=o.append
INK='#2a1a1c'
def P(d,f='none',s=INK,w=5,x=''):a(f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" {x}/>')
def E(x,y,rx,ry,f,s=INK,w=5,x_=''):a(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" stroke="{s}" stroke-width="{w}" {x_}/>')
def T(x,y,t,sz=26,f='#e8c46a',an='start',x_=''):a(f'<text x="{x}" y="{y}" font-family="DejaVu Sans Mono,monospace" font-weight="bold" font-size="{sz}" fill="{f}" text-anchor="{an}" {x_}>{t}</text>')
a('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 1590"><defs>'
'<radialGradient id="sky" cx=".5" cy=".55" r=".75"><stop offset="0" stop-color="#6b3a4a"/><stop offset=".55" stop-color="#33233c"/><stop offset="1" stop-color="#181420"/></radialGradient>'
'<radialGradient id="tk" cx=".4" cy=".25" r=".85"><stop offset="0" stop-color="#e9a55c"/><stop offset=".55" stop-color="#b8662f"/><stop offset="1" stop-color="#733519"/></radialGradient>'
'<radialGradient id="dk" cx=".4" cy=".3" r=".8"><stop offset="0" stop-color="#d98a55"/><stop offset="1" stop-color="#7d3b24"/></radialGradient>'
'<radialGradient id="ck" cx=".5" cy=".45" r=".7"><stop offset="0" stop-color="#ffe2a0"/><stop offset="1" stop-color="#d98a3a"/></radialGradient>'
'<radialGradient id="kv" cx=".4" cy=".3" r=".85"><stop offset="0" stop-color="#ffd9cc"/><stop offset="1" stop-color="#e79f92"/></radialGradient>'
'<linearGradient id="fi" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#6fae6a"/><stop offset="1" stop-color="#3f7d4b"/></linearGradient>'
'<linearGradient id="fl" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#fff3c0"/><stop offset=".5" stop-color="#f4a43c"/><stop offset="1" stop-color="#d24a2c" stop-opacity="0"/></linearGradient></defs>')
a('<rect width="1200" height="1590" fill="url(#sky)"/>')
import random;R=random.Random(3)
for _ in range(70):a(f'<circle cx="{R.random()*1200:.0f}" cy="{R.random()*800:.0f}" r="{1+R.random()*2.4:.1f}" fill="#e8c46a" opacity="{.3+R.random()*.6:.2f}"/>')
# little town
for x in range(-20,1240,74):
    h=50+R.random()*70;y=1310-h;P(f'M{x},1400V{y}l37,-34l37,34V1400Z','#1c1622','#0f0c14',3)
    a(f'<rect x="{x+26}" y="{y+22}" width="20" height="22" fill="#e8c46a" opacity="{R.choice([.25,.9,.9])}"/>')
# rocket legs: drumsticks
for s in(-1,1):
    a(f'<g transform="translate({600+s*235},960) rotate({-s*13})">')
    P('M-42,215Q-58,300 0,390Q58,300 42,215Z','url(#fl)','none',0)
    P('M-22,215Q-26,270 0,320Q26,270 22,215Z','#fff3c0','none',0)
    P('M-26,95L-24,195Q-58,190 -52,222Q-30,240 0,226Q30,240 52,222Q58,190 24,195L26,95Z','#f1e6d2')
    P('M-95,-60Q-120,50 -30,118Q0,132 30,118Q120,50 95,-60Q0,-130 -95,-60Z','url(#tk)')
    # paper frill
    P('M-40,92'+''.join(f'l8,20l8,-20' for _ in range(5))+'V78H-40Z','#f7f1e4',INK,4)
    P('M-55,-30Q-65,20 -30,60','none','#f6c98a',9,'opacity=".6"')
    a('</g>')
# wing arms with onion cannon / spatula
a('<g>');P('M250,640Q120,600 90,470Q80,420 130,420Q180,430 200,500Q240,560 330,590Z','url(#tk)');P('M108,440L70,300','none','#6e6a72',22);P('M108,440L70,300','none','#a9a6ae',12)
P('M30,300L18,150Q60,120 108,138L112,290Q70,318 30,300Z','#b9b6bf');
for i in range(3):P(f'M{44+i*22},270L{38+i*22},172','none',INK,7)
a('</g><g>');P('M950,640Q1080,600 1110,500Q1120,450 1070,450Q1020,460 1000,520Q960,570 870,590Z','url(#tk)')
P('M1030,470L1035,360Q1080,335 1128,362L1120,470Q1075,495 1030,470Z','#6e6a72');E(1081,358,48,16,'#2a2530')
E(1096,205,60,54,'#d9b46a');P('M1096,152Q1090,126 1104,112M1096,152Q1108,132 1122,128','none',INK,5);P('M1062,165Q1040,205 1064,246M1086,153Q1072,205 1088,258M1110,153Q1122,205 1106,258','none','#a87a35',4)
for dx in(-26,0,26):P(f'M{1088+dx},320v-34','none','#f4a43c',6)
a('</g>')
# turkey body
P('M600,300Q900,300 965,620Q1000,900 800,1010Q600,1080 400,1010Q200,900 235,620Q300,300 600,300Z','url(#tk)',INK,7)
P('M330,470Q290,560 292,660','none','#f6d09a',16,'opacity=".55"');P('M292,712v14','none','#f6d09a',16,'opacity=".55"')
for x,y in((300,820),(345,905),(905,800),(860,900),(880,520),(400,400),(800,390)):E(x,y,6,5,'#6b3015','none',0)
# rivets round the hatch
for i in range(28):
    t=i/28*2*math.pi;x,y=600+298*math.cos(t),680+298*math.sin(t);E(round(x),round(y),8,8,'#f0c27a',INK,3)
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
# giant paper crown for the turkey
P('M440,322L415,165L505,240L600,120L695,240L785,165L760,322Q600,270 440,322Z','#f08fae',INK,7);P('M441,300Q600,248 759,300','none','#c9607f',8)
# labels
def L(x,y,tx,ty,t,sub,an):
    P(f'M{x},{y}L{tx},{ty}','none','#e8c46a',3);E(x,y,6,6,'#e8c46a','none',0)
    k=8 if an=='start' else -8;T(tx+k,ty+4,t,27,an=an);T(tx+k,ty+32,sub,19,'#d9c9b0',an)
L(330,960,205,1118,'TURKEY','(armour)','end') if 0 else None
a('<rect y="1400" width="1200" height="190" fill="#1c1622"/>');T(600,78,'THE TURDUCKEN',58,'#f6dfa6','middle')
for y,p,q in((1440,'TUR','armour'),(1484,'DUCK','suspension'),(1528,'EN','him')):T(585,y,p,32,'#f08fae' if p=='EN' else '#e8c46a','end');T(615,y,q,32,'#f08fae' if p=='EN' else '#d9c9b0')
a('</svg>');open('turducken.svg','w').write('\n'.join(o))

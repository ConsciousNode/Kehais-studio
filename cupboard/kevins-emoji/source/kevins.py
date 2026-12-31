# Kevin's emoji. The same three parts as the mark (crown, fish, chicken), with things done to them.
from mark3 import *
def P_(d,f,w=17):return f'<path d="{d}" fill="{f}" {st(w)}/>'
def L_(d,w=17,c=INK):return f'<path d="{d}" fill="none" {st(w,c)}/>'
def O_(x,y,r,f,w=15):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" {st(w)}/>'
EYE=O_(326,262,50,C)+f'<circle cx="338" cy="264" r="23" fill="{INK}"/><circle cx="330" cy="255" r="7" fill="{C}"/>'
SHUT=L_('M278 256C298 292 352 292 374 256',19)
GLAD=L_('M280 284C298 232 354 232 374 284',21)
HALF=O_(326,262,50,C)+f'<circle cx="338" cy="280" r="21" fill="{INK}"/>'+P_('M276 262A50 50 0 0 1 376 262Z',G,15)
WIDE=HEAD.replace('L398 300L472 334','L352 312L458 366')
def hd(eye=EYE,h=HEAD):return P_(TAIL,G)+P_(h,G)+L_('M192 196C160 262 162 352 202 420',13)+eye
def tr(s,t):return f'<g transform="{t}">{s}</g>'
HEART=P_('M100 500C40 452 10 416 14 374C18 330 74 322 100 366C126 322 182 330 186 374C190 416 160 452 100 500Z',P)
two='M64 398C66 352 136 352 136 396C136 424 92 440 66 472H140'
TWO=O_(100,418,82,P,17)+L_(two,24,C)
ASK=O_(100,418,82,C,17)+L_('M68 394C70 348 134 350 132 392C130 418 100 420 100 446',22)+f'<circle cx="100" cy="474" r="13" fill="{INK}"/>'
ZZ=L_('M446 34H506L446 100H506',19)+L_('M452 142H492L452 186H492',16)
note=f'<g transform="translate(424 26)">'+phones.split('<g transform="translate(470 40)">')[1]
cans=phones.split('<g')[0]
BOOK=tr(book,'translate(-326 -150)')
BRUSH=tr(brush,'rotate(-62 100 418) translate(-452 6)')
LEAF=tr(leaf,'translate(-30 -60)')
THERM=tr(f'<rect x="-15" y="-120" width="30" height="130" rx="15" fill="{C}" {st(13)}/>'+L_('M0 -4V-64',11,P),'translate(436 318) rotate(38)')
BLANKET=P_('M6 366C70 334 130 388 200 360C270 334 330 388 400 360C440 346 474 350 506 366V492C340 512 170 512 6 492Z',C)+''.join(L_(f'M{x} {y}V{b}',18,P) for x,y,b in((74,370,488),(172,386,494),(270,366,496),(368,388,492),(450,370,488)))+L_('M24 438C180 456 330 456 488 438',14,P)+L_('M6 366C70 334 130 388 200 360C270 334 330 388 400 360C440 346 474 350 506 366V492C340 512 170 512 6 492Z')
STAR='M0 -58C8 -16 16 -8 58 0C16 8 8 16 0 58C-8 16 -16 8 -58 0C-16 -8 -8 -16 0 -58Z'
SPARK=tr(P_(STAR,'#ffd45e',14),'translate(470 66)')+tr(P_(STAR,'#ffd45e',18),'translate(20 60) scale(.7)')
ROUND='M258 160C370 160 420 236 414 320C408 404 340 446 258 446C176 446 108 404 102 320C96 236 146 160 258 160Z'
FRONT=P_(ROUND,G)+O_(112,262,60,C)+O_(404,262,60,C)+f'<circle cx="88" cy="264" r="27" fill="{INK}"/><circle cx="428" cy="264" r="27" fill="{INK}"/><circle cx="80" cy="254" r="8" fill="{C}"/><circle cx="420" cy="254" r="8" fill="{C}"/>'+L_('M258 262V330M212 366C228 336 288 336 304 366C288 384 228 384 212 366Z',14)
BACK=body(pose=DOWN)+tr(O_(92,292,46,C)+O_(424,292,46,C)+f'<circle cx="70" cy="292" r="20" fill="{INK}"/><circle cx="446" cy="292" r="20" fill="{INK}"/>'+P_('M258 166C360 166 404 236 400 316C396 398 336 446 258 446C180 446 120 398 116 316C112 236 156 166 258 166Z',G)+P_('M258 392C240 340 214 300 172 268C206 250 238 254 258 274C278 254 310 250 344 268C302 300 276 340 258 392Z',G)+crown(),'translate(22 0)')
LEG=O_(82,330,24,C)+O_(130,330,24,C)+P_('M104 0C30 0 2 60 14 116C24 166 66 184 82 216L88 312H124L130 216C146 184 188 166 196 116C206 60 178 0 104 0Z',B)+f'<circle cx="70" cy="90" r="7" fill="{INK}"/><circle cx="120" cy="60" r="7" fill="{INK}"/><circle cx="134" cy="120" r="7" fill="{INK}"/>'
c=crown()
# name: (drawing, how you type it, what it is)
K={
'kevin':(hd()+c,'🍗🐟👑','Kevin'),
'kevin-straight-on':(FRONT+c,'👀🐟👑','Kevin, from the front. He can’t see you'),
'kevin-whole':(kev(),'🍗🍗🐟👑','all of him (two legs)'),
'kevin-two':(hd()+c+TWO,'🍗🐟👑✌','counting'),
'kevin-love':(hd(GLAD)+c+HEART,'🍗🐟👑💗','love'),
'kevin-delighted':(hd(GLAD,WIDE)+c+SPARK,'🍗🐟👑✨','delighted'),
'kevin-asleep':(hd(SHUT)+c+ZZ,'🍗🐟👑💤','asleep'),
'kevin-mush-day':(hd(HALF)+c+THERM+BLANKET,'🍗🐟👑🤒','mush day'),
'kevin-hat-down':(hd()+tr(c,'translate(30 118) rotate(9 260 190)'),'🍗🐟👑🎩','not here'),
'kevin-maybe':(hd()+c+ASK,'🍗🐟👑❓','maybe'),
'kevin-listens':(hd()+cans+note+c,'🍗🐟👑🎧','listening'),
'kevin-reads':(hd()+c+BOOK,'🍗🐟👑📖','reading'),
'kevin-paints':(hd()+c+BRUSH,'🍗🐟👑🎨','painting'),
'kevin-leaf':(hd()+LEAF+c,'🍗🐟👑🍃','gone out'),
'kevin-leaving':(BACK,'🍗🐟👑🚪','leaving'),
# the bits. A font needs something for each letter it knows, so each has a drawing of its own.
'crown':(c,'👑','his crown'),
'fish':(hd(),'🐟','before the crown'),
'leg':(LEG,'🍗','a portrait of his leg'),
'eyes':(O_(100,292,62,C)+O_(260,292,62,C)+f'<circle cx="78" cy="292" r="28" fill="{INK}"/><circle cx="282" cy="292" r="28" fill="{INK}"/>','👀','one each side'),
'eye':(O_(326,262,50,C)+f'<circle cx="338" cy="264" r="23" fill="{INK}"/><circle cx="330" cy="255" r="7" fill="{C}"/>','👁','one of his eyes'),
'i-two':(TWO,'✌','two'),'i-heart':(HEART,'💗','heart'),'i-spark':(SPARK.split('</g>')[0]+'</g>','✨','sparkle'),'i-zz':(ZZ,'💤','zz'),
'i-therm':(THERM,'🤒','thermometer'),'i-down':(crown('#1fa36f'),'🎩','his other hat'),'i-ask':(ASK,'❓','question'),
'i-cans':(L_('M40 150C40 -20 240 -20 240 150',30)+L_('M40 150C40 -20 240 -20 240 150',8,C)+f'<rect x="0" y="120" width="78" height="112" rx="34" fill="{P}" {st()}/><rect x="202" y="120" width="78" height="112" rx="34" fill="{P}" {st()}/>','🎧','headphones'),'i-book':(BOOK,'📖','book'),'i-brush':(BRUSH,'🎨','brush'),'i-leaf':(LEAF,'🍃','leaf'),
'i-door':(f'<rect x="0" y="0" width="190" height="300" rx="8" fill="{G}" {st()}/>'+O_(150,160,14,P,11),'🚪','door'),
}

# other spellings. These start with characters that browsers like to treat as plain text, so they join only where the page asks for emoji.
ALSO={'👁🐟👁👑':'kevin-straight-on','🍗🐟👑❤':'kevin-love','🍗🐟👑💚':'kevin-love'}
SAME={'❤':'i-heart','💚':'i-heart'}

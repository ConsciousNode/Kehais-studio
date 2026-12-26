const W=1080,H=4980,S=2;const pl={};for(const n of'pgk'){const c=document.createElement('canvas');c.width=W*S;c.height=H*S;c.id=n;pl[n]=c.getContext('2d');pl[n].scale(S,S)}
const all=f=>{for(const n of'pgk')f(pl[n],n)};
let seed=5;const R=()=>(seed=(seed*48271)%2147483647)/2147483647;
const at=(x,y,s,r,f,fx)=>{all(c=>{c.save();c.translate(x,y);c.rotate(r||0);c.scale((fx?-1:1)*s,s)});f();all(c=>c.restore())};
const clip=(d,f)=>{const P=new Path2D(d);all(c=>{c.save();c.clip(P)});f();all(c=>c.restore())};
const svg=document.createElementNS('http://www.w3.org/2000/svg','path');
const fill=(d,o={})=>{const P=new Path2D(d);all((c,n)=>{if(!o.over){c.globalCompositeOperation='destination-out';c.fillStyle='#000';c.fill(P);c.globalCompositeOperation='source-over'}if(o[n]){c.fillStyle=`rgba(0,0,0,${o[n]})`;c.fill(P)}})};
// a brush line: samples the path, wanders a little, swells and thins
const ink=(d,w=3.4,o={})=>{const c=pl.k;c.fillStyle=`rgba(0,0,0,${o.a||1})`;for(const part of d.match(/M[^M]+/g)||[]){svg.setAttribute('d',part);const L=svg.getTotalLength(),n=Math.max(4,L/1.6|0),a=R()*9,b=R()*9;let px,py;c.beginPath();
 for(let i=0;i<=n;i++){const t=i/n,p=svg.getPointAtLength(L*t),ta=o.flat?1:Math.min(1,.35+Math.min(t,1-t)*6),ww=w*ta*(.86+.24*Math.sin(t*L/37+a)),x=p.x+Math.sin(t*L/23+b)*.7,y=p.y+Math.cos(t*L/29+a)*.7;c.moveTo(x+ww/2,y);c.arc(x,y,ww/2,0,7)}c.fill()}};
const sh=(d,o={},w=3.4)=>{fill(d,o);if(w)ink(d,w,{flat:/Z\s*$/i.test(d)})};
const el=(x,y,a,b=a)=>`M${x-a} ${y}A${a} ${b} 0 1 1 ${x+a} ${y}A${a} ${b} 0 1 1 ${x-a} ${y}Z`;
const rr=(x,y,w,h)=>`M${x} ${y}H${x+w}V${y+h}H${x}Z`;
const text=(s,x,y,z=30,o={})=>{const c=pl[o.n||'k'];c.save();c.font=`${z}px PH`;c.textAlign=o.al||'center';c.fillStyle='#000';if(o.r){c.translate(x,y);c.rotate(o.r);x=y=0}s.split('\n').forEach((l,i)=>c.fillText(l,x,y+i*z*1.02));c.restore()};
const say=(s,x,y,tx,ty,o={})=>{const z=o.z||34,ls=s.split('\n');pl.k.font=`${z}px PH`;const w=Math.max(...ls.map(l=>pl.k.measureText(l).width))/2+30,h=ls.length*z*.52+22;const a=Math.atan2(ty-y,tx-x),ex=x+Math.cos(a)*w*.8,ey=y+Math.sin(a)*h*.8,nx=-Math.sin(a)*13,ny=Math.cos(a)*13;
 if(o.think){fill(el(x,y,w,h));ink(el(x,y,w,h),2.6,{flat:1});for(const[t,r]of[[.3,9],[.62,6],[.88,3.6]]){const q=el(ex+(tx-ex)*t,ey+(ty-ey)*t,r);fill(q);ink(q,2.2,{flat:1})}}
 else{const T=`M${ex+nx} ${ey+ny}L${tx} ${ty}L${ex-nx} ${ey-ny}`;ink(el(x,y,w,h),7,{flat:1});ink(T,3.4);fill(el(x,y,w,h));fill(T+'Z');ink(T,3.2);fill(el(x,y,w-1.5,h-1.5))}
 text(s,x,y-(ls.length-1)*z*.51+z*.32,z)};
// ── things ──
const crown=(x,y,s,c,r=0)=>at(x,y,s,r,()=>{sh('M-34 0L-38 -30L-22 -14L-12 -36L0 -15L13 -36L22 -14L38 -30L34 0C12 6-12 6-34 0Z',c,3)});
const eye=(x,y,lx,ly,r=9.5,lid=0)=>{sh(el(x,y,r,r*1.15),{},2.6);fill(el(x+lx*r*.5,y+ly*r*.5,r*.48),{k:1});if(lid)ink(`M${x-r-2} ${y-r*.5}L${x+r+2} ${y-r*.5}`,3.6)};
const glass=(x,y,s=1,wine=1,r=0)=>at(x,y,s,r,()=>{sh('M-13 -46C-15 -22-8 -16 0 -16C8 -16 15 -22 13 -46Z',{},2.6);if(wine)fill('M-12 -36C-12 -22-7 -18 0 -18C7 -18 12 -22 12 -36Z',{p:.95});ink('M0 -16V0M-10 1H10',2.8)});
const skins=[{p:.2},{p:.34,k:.1},{p:.42,k:.32},{p:.16}];
function face(o){const[lx,ly]=o.look||[0,0];const e=o.er||9.5;
 if(o.shut){ink('M-26 -2Q-17 6 -8 -2M8 -2Q17 6 26 -2',3)}else{eye(-17,-2,lx,ly,e,o.lid);eye(17,-2,lx,ly,e,o.lid)}
 const b=o.brow||0;ink(`M-28 ${-20-b*3}Q-18 ${-26-b*5} -7 ${-20+b*2}M7 ${-20+b*2}Q18 ${-26-b*5} 28 ${-20-b*3}`,3.4);
 ink('M-2 4Q6 14 -3 16',2.6);
 const m={flat:'M-10 27H11',smile:'M-15 23Q0 37 15 23',small:'M-6 27Q0 31 7 26',wobble:'M-13 27Q-8 22 -3 27T7 27T15 25',grin:0,o:0}[o.m||'flat'];if(m)ink(m,3);if(o.m==='o')sh(el(0,28,6,8),{k:1},0);if(o.m==='grin')sh('M-16 20Q0 26 16 20Q12 38 0 38Q-12 38 -16 20Z',{p:.6},2.8);
 if(o.gl){ink(el(-17,-1,15,14)+el(17,-1,15,14).replace('M','M'),2.4,{flat:1});ink('M-3 -2Q0 -5 3 -2',2.4)}
 if(o.sweat)sh('M44 -34C52 -22 50 -14 44 -14C37 -14 37 -23 44 -34Z',{g:.18},2.2)}
function who(n,o={}){
 const P={
 jean:{sk:0,body:{g:.9},pat:()=>{for(let i=0;i<7;i++)sh(el(-30+i*10,-84+Math.sin((i/6)*3.14)*13,4.4),{},1.8)},back:()=>sh('M-62 -120C-86 -170-62 -232 0 -232C62 -232 86 -170 62 -120C58 -98-58 -98-62 -120Z',{p:.95},3.4),front:()=>{sh('M-44 -160C-46 -206 44 -210 46 -160C30 -182 6 -186-8 -176C-20 -168-34 -168-44 -160Z',{p:.95},3);for(const s of[-1,1])sh(el(s*45,-126,5.5,8),{g:.9},2)},face:{}},
 bea:{s:.76,sk:1,body:{p:.9},pat:()=>text('9',0,-32,52),back:()=>{for(const s of[-1,1])sh(el(s*62,-150,17,28),{k:.85},3)},front:()=>{sh('M-46 -152C-48 -206 48 -206 46 -152C22 -176-22 -176-46 -152Z',{k:.85},3)},face:{er:11}},
 sid:{s:.7,sk:1,body:{g:.35},pat:()=>{for(let i=0;i<5;i++)fill(rr(-80,-92+i*22,160,10),{g:.95})},front:()=>sh('M-46 -146C-60 -180-44 -196-50 -212C-30 -200-26 -216-10 -218C-6 -210 12 -222 24 -212C30 -204 52 -200 47 -146C36 -166 26 -172 10 -164C0 -174-22 -170-46 -146Z',{k:.85},3),face:{er:11}},
 meg:{sk:1,body:{g:.6},pat:()=>{for(let i=0;i<4;i++)ink(`M-60 ${-70+i*20}Q0 ${-60+i*20} 60 ${-70+i*20}`,2,{a:.7})},back:()=>sh('M-50 -150C-60 -80-56 -56-44 -48C-20 -60 20 -60 44 -48C56 -56 60 -80 50 -150Z',{k:.85},3),front:()=>sh('M-46 -128C-54 -208 54 -208 46 -128C40 -160 20 -178-6 -180C-26 -172-40 -156-46 -128Z',{k:.85},3),face:{}},
 tom:{sk:2,sx:1,body:{k:.8},pat:()=>{sh('M-20 -96L0 -74L20 -96L12 -100H-12Z',{},2.4);sh('M-6 -80H6L9 -30L0 -18L-9 -30Z',{p:.95},2.4)},front:()=>sh('M-43 -152C-46 -204 46 -204 43 -152C36 -172 20 -180 0 -178C-20 -180-36 -172-43 -152Z',{k:1},2),face:{}},
 gran:{s:.86,sk:3,body:{p:.35},pat:()=>{for(let i=0;i<26;i++)fill(el(-66+(i%7)*22+(i/7|0)%2*11,-82+(i/7|0)*24,3.4),{p:1});ink('M0 -92V8',2.4)},back:()=>sh(el(0,-214,21,18),{g:.1},3),front:()=>{sh('M-45 -144C-54 -204 54 -204 45 -144C34 -172 14 -184 0 -184C-14 -184-34 -172-45 -144Z',{g:.1},3)},face:{gl:1,m:'smile'}}}[n];
 at(o.x||0,o.y||0,(o.s||1)*(P.s||1),0,()=>{if(P.back)P.back();
  const b='M-74 14C-78 -56-56 -92 0 -96C56 -92 78 -56 74 14Z';fill(b,P.body);clip(b,()=>P.pat&&P.pat());ink(b,3.6,{flat:1});
  sh('M-15 -116L-17 -90Q0 -80 17 -90L15 -116Z',skins[P.sk],3);for(const s of[-1,1])sh(el(s*43,-140,8,11),skins[P.sk],2.8);
  sh('M-43 -150C-43 -188 43 -188 43 -150C43 -118 24 -94 0 -94C-24 -94-43 -118-43 -150Z',skins[P.sk],3.4);
  if(P.front)P.front();at(0,-138,1,0,()=>face({...P.face,...o}));
  if(o.hat)crown(0,n==='gran'?-190:-188,1.05,o.hat,(o.hr||0));
  if(o.arm){const[ax,ay]=o.arm;const c=P.body,d=`M${Math.sign(ax)*62} -20Q${ax*1.05} ${ay*.35+10} ${ax} ${ay+22}`;pl.p.lineWidth=pl.g.lineWidth=0;for(const[ww,k]of[[30,1],[23,0]]){all((q,m)=>{q.lineCap='round';q.lineWidth=ww;q.globalCompositeOperation=k&&m!=='k'?'destination-out':k?'source-over':'destination-out';q.strokeStyle='#000';q.stroke(new Path2D(d));if(!k&&c[m]){q.globalCompositeOperation='source-over';q.strokeStyle=`rgba(0,0,0,${c[m]})`;q.stroke(new Path2D(d))}q.globalCompositeOperation='source-over'})}if(o.hold==='glass')glass(ax,ay+8,1.15);sh(el(ax,ay+10,13,12),skins[P.sk],3)}
 })}
function kevin(o={}){at(o.x||0,o.y||0,o.s||1,o.r||0,()=>{
 if(o.legs)for(const s of[-1,1]){sh(`M${s*8} 6C${s*2} 46 ${s*14} 66 ${s*24} 84L${s*21} 104H${s*36}L${s*35} 82C${s*58} 56 ${s*64} 26 ${s*52} -4Z`,{p:.42},3.6);sh(el(s*21,108,9,7)+el(s*35,108,9,7),{},3)}
 const b='M-34 -138C-52 -116-84 -84-82 -34C-80 14-40 30 0 30C40 30 80 14 82 -34C84 -84 52 -116 34 -138Z';sh(b,{p:.42},4);clip(b,()=>{fill('M20 -150C100 -90 90 20 10 40H120V-150Z',{p:.3,over:1});for(let i=0;i<46;i++){const x=(R()-.5)*160,y=-120+R()*150;ink(`M${x} ${y}q3 -3 6 0`,1.8,{a:.75})}});ink('M0 -60Q5 -20 -2 20',2.6);
 for(const s of[-1,1]){const up=o.wing&&(s===1||o.wing===2);if(up)sh(`M${s*62} -92C${s*92} -112 ${s*108} -132 ${s*112} -168C${s*120} -182 ${s*136} -172 ${s*132} -154C${s*130} -112 ${s*108} -72 ${s*76} -56Z`,{p:.5},3.6);else sh(`M${s*60} -96C${s*98} -84 ${s*106} -52 ${s*92} -26C${s*82} -14 ${s*62} -20 ${s*56} -32C${s*70} -44 ${s*70} -56 ${s*62} -62Z`,{p:.5},3.6)}
 // the other end
 const h='M-40 -132C-70 -176-56 -238 0 -252C54 -264 104 -236 122 -208L98 -200L118 -186C100 -158 66 -134 36 -130C10 -120-22 -120-40 -132Z';
 sh('M-46 -210C-74 -240-70 -268-54 -280C-50 -262-28 -254-10 -250Z',{g:.75},3.4);sh(h,{g:.55},4);clip(h,()=>{fill('M-70 -262H130V-216C60 -240 0 -220-70 -180Z',{g:.5,over:1});for(let r=0;r<6;r++)for(let i=0;i<5;i++)ink(`M${-62+i*17+(r%2)*8} ${-226+r*18}q8 12 16 0`,2)});
 ink('M22 -240C2 -210 4 -166 26 -138',4);ink('M98 -200C84 -196 74 -196 66 -190',3.4);
 sh(el(62,-214,19),{},3.6);fill(el(62+(o.lk||0),-214,10.5),{k:1});fill(el(66+(o.lk||0),-219,3.4),{});
 if(o.hat)crown(8,-248,1.25,o.hat,-.1)})}
const candle=(x,y,h=70,lit=1)=>{sh(rr(x-7,y-h,14,h),{p:.12},2.8);if(lit){fill(el(x,y-h-20,26,30),{});sh(`M${x} ${y-h-40}C${x+14} ${y-h-20} ${x+9} ${y-h-5} ${x} ${y-h-4}C${x-9} ${y-h-5} ${x-14} ${y-h-20} ${x} ${y-h-40}Z`,{p:.35},2.4)}sh(`M${x-22} ${y}H${x+22}L${x+15} ${y+9}H${x-15}Z`,{g:.9},2.6)};
const card=(n,x,y,s=1,r=0)=>at(x,y,s,r,()=>{fill('M-44 4L48 4L54 10L-38 12Z',{k:.25});sh('M-42 0L-38 -34H42L44 0Z',{},2.8);text(n,2,-9,n.length>4?23:26)});
const plate=(x,y,s=1,food=1)=>at(x,y,s,0,()=>{sh(el(0,0,50,15),{},3);ink(el(0,-1,36,9.5),1.8,{flat:1});if(food){sh('M-26 -2C-24 -16-6 -18 0 -8C8 -18 24 -14 26 -2Z',{p:.3},2.4);for(const q of[-12,2,14])sh(el(q,-3,6),{g:.85},2)}});
const turkey=(x,y,s=1)=>at(x,y,s,0,()=>{sh(el(0,4,112,24),{},3.4);for(let i=0;i<9;i++)sh(el(-84+i*21,8+Math.sin(i/8*3.14)*8,8),{g:.85},2);const b='M-70 0C-84 -52-34 -84 6 -80C52 -78 84 -44 72 0Z';sh(b,{p:.62,k:.16},3.6);sh('M40 -18C64 -54 92 -48 98 -34C106 -18 88 -4 60 0Z',{p:.62,k:.22},3.4);sh('M96 -38L116 -52M0 0Z',{},0);ink('M96 -40L116 -56M100 -30L120 -42',5);ink('M-46 -34Q-20 -62 14 -60',3,{a:.7})});
const cracker=(x,y,r,c)=>at(x,y,1,r,()=>{sh('M-24 -9H24V9H-24Z',c,2.6);for(const s of[-1,1])sh(`M${s*24} -5L${s*46} -13L${s*42} 0L${s*46} 13L${s*24} 5Z`,c,2.6)});
function chair(x,y,s=1,big){at(x,y,s,0,()=>{const h=big?-300:-120;sh(`M-74 20L-70 ${h}Q0 ${h-(big?70:26)} 70 ${h}L74 20Z`,{k:big?.42:.3,p:.25},3.6);const i=h+26;sh(`M-54 20L-51 ${i}Q0 ${i-(big?48:14)} 51 ${i}L54 20Z`,{p:big?.75:.4},3);if(big)for(const[a,b]of[[-24,-230],[24,-230],[0,-180],[-24,-130],[24,-130]])fill(el(a,b,4),{k:1})})}
function room(x,y,w,h,o={}){fill(rr(x,y,w,h),{g:o.dark?.6:.2,k:o.dark?.5:0});if(!o.dark)for(let i=x+20;i<x+w;i+=46)fill(rr(i,y,15,h),{g:.3})}
function chain(x,y,w,sag=46,n=20){for(let i=0;i<n;i++){const t=(i+.5)/n,yy=y+Math.sin(t*3.1416*2>3.1416?(t-.5)*6.283:t*6.283)*sag;ink(el(x+t*w,yy,w/n*.62,9),6,{flat:1});const P=new Path2D(el(x+t*w,yy,w/n*.62,9));all((c,m)=>{c.lineWidth=5;c.globalCompositeOperation='destination-out';c.strokeStyle='#000';c.stroke(P);c.globalCompositeOperation='source-over';const q=i%2?'p':'g';if(m===q){c.strokeStyle='rgba(0,0,0,.95)';c.stroke(P)}})}}
function cloth(x,y,w,h){sh(`M${x-9} ${y}H${x+w+9}V${y+h+9}H${x-9}Z`,{},3.6);for(let i=x+18;i<x+w;i+=54){ink(`M${i-27} ${y+58}Q${i} ${y+84} ${i+27} ${y+58}`,2.6);fill(el(i,y+62,5),{p:.95});fill(`M${i-5} ${y+57}q-14 -12 -20 2q12 8 20 -2Z`,{g:.9});fill(`M${i+5} ${y+57}q14 -12 20 2q-12 8 -20 -2Z`,{g:.9})}}
function panel(x,y,w,h,f){const d=rr(x,y,w,h);clip(d,()=>at(x,y,1,0,()=>f(w,h)));ink(`M${x} ${y}H${x+w}M${x+w} ${y}V${y+h}M${x+w} ${y+h}H${x}M${x} ${y+h}V${y}`,6,{flat:1})}
const cap=(s,x,y,z=30)=>{pl.k.font=`${z}px PH`;const w=pl.k.measureText(s).width+36;sh(rr(x,y,w,z+20),{},3);text(s,x+18,y+z+3,z,{al:'left'})};
const X=[92,228,360,500,640,775,912],N=['JEAN','BEA','SID','KEVIN','MEG','TOM','GRAN'];
const PK={p:.95},GN={g:.95};
function table(w,ty,h,o={}){cloth(0,ty,w,h-ty);candle(292,ty+16,72);candle(708,ty+16,72);turkey(500,ty+34,.82);X.forEach((x,i)=>{if(i===3)return;plate(x,ty+34,.9,o.food);if(!o.noglass)glass(x+48,ty+34,.8,o.food);});cracker(168,ty+44,.2,PK);cracker(846,ty+44,-.2,GN)}
const cards=(ty,s=.86)=>N.forEach((n,i)=>card(n,X[i],ty+(i===3?112:98),i===3?s*1.05:s,(i%2?.02:-.02)));
document.fonts.load('30px PH').then(()=>{
 all((c,n)=>{c.fillStyle='#000'});
 // title
 at(540,150,1,0,()=>{text('ONE MORE PLACE',0,30,128);text('a Kevin comic',0,92,42,{n:'p'})});
 at(904,238,.4,.1,()=>card('KEVIN',0,0,2.4));
 const PX=40,PW=1000;
 panel(PX,290,PW,540,(w,h)=>{room(0,0,w,h);chain(0,50,w);X.forEach((x,i)=>chair(x,372,i===3?1:.92,i===3));table(w,360,h);cards(360);cap('Christmas dinner. Six people coming.',22,20)});
 panel(PX,856,PW,600,(w,h)=>{room(0,0,w,h);chain(0,50,w);const y=424;chair(X[3],y+10,1.08,1);
  who('jean',{x:X[0],y,look:[1,.1],hat:PK});who('bea',{x:X[1],y:y+6,look:[1,0],hat:GN,m:'small'});who('sid',{x:X[2],y:y+6,look:[1,-.2],hat:PK,m:'flat'});
  kevin({x:X[3]-30,y:y-26,s:.88,hat:PK});who('meg',{x:X[4],y,look:[-1,-.1],hat:GN,s:.96});who('tom',{x:X[5],y,look:[-1,-.1],hat:PK,brow:1.4,m:'wobble',s:.98});who('gran',{x:X[6],y:y+4,hat:GN,shut:1});
  table(w,420,h,{food:1});cards(420)});
 const T=1482,tw=316;[['jean','I expect that\'s one of\nthe children\'s things.',{look:[1,.1],hat:PK,lid:1}],['bea','he\'s from Auntie\nJean\'s side.',{look:[-1,.1],hat:GN}],['tom','it\'s a tradition.\ndon\'t get it wrong.\ndon\'t get it wrong.',{look:[-1,0],hat:PK,brow:2,m:'wobble',sweat:1}]].forEach(([n,s,o],i)=>panel(PX+i*342,T,tw,480,(w,h)=>{fill(rr(0,0,w,h),i%2?{g:.32}:{p:.16});who(n,{x:w/2,y:h+6,s:n==='bea'?1.62:1.32,...o});say(s,w/2,88,w/2+(i===1?-20:26),i===1?196:186,{think:1,z:30})}));
 // the toast
 panel(PX,1988,590,520,(w,h)=>{room(0,0,w,h);who('meg',{x:470,y:h-70,look:[-1,0],hat:GN,s:1.25,brow:1,m:'o'});who('tom',{x:235,y:h-70,s:1.4,look:[-.9,-.3],hat:PK,brow:1.6,m:'small',arm:[-104,-150],hold:'glass'});cloth(0,h-78,w,90);say('Kevin.',420,92,300,212,{z:48})});
 panel(PX+616,1988,384,520,(w,h)=>{fill(rr(0,0,w,h),{p:.95});for(let i=0;i<26;i++){const a=i/26*6.283;fill(`M190 270L${190+Math.cos(a)*600} ${270+Math.sin(a)*600}L${190+Math.cos(a+.1)*600} ${270+Math.sin(a+.1)*600}Z`,{p:.35})}kevin({x:164,y:560,s:1.62,hat:GN})});
 // the pudding
 panel(PX,2534,PW,560,(w,h)=>{room(0,0,w,h);chain(0,46,w);const y=400;chair(X[3],y+6,1.08,1);
  who('jean',{x:X[0],y,look:[1,.1],hat:PK,m:'o',brow:1.4});who('bea',{x:X[1],y:y+6,look:[1,.1],hat:GN,m:'o'});who('sid',{x:X[2],y:y+6,look:[1,.1],hat:PK,m:'o'});kevin({x:X[3]-30,y:y-26,s:.88,hat:PK});
  who('meg',{x:X[4]+4,y,look:[1,.1],hat:GN,s:.96,brow:1.6,m:'o'});who('tom',{x:X[5]+4,y,look:[1,.2],hat:PK,brow:2,m:'wobble',sweat:1,s:.98});who('gran',{x:X[6],y:y+4,look:[-.3,0],hat:GN,m:'smile'});
  cloth(0,396,w,h);candle(292,412,40);candle(708,412,40);X.forEach((x,i)=>i!==3&&glass(x+48,430,.8,0));
  at(500,470,1,0,()=>{sh(el(0,6,96,20),{},3.2);sh('M-66 0C-70 -66 70 -66 66 0C40 12-40 12-66 0Z',{p:.4,k:.62},3.4);sh('M-52 -34C-40 -62 40 -62 52 -34C40 -18 34 -38 22 -26C10 -12 0 -34-14 -24C-28 -14-36 -36-52 -34Z',{},2.8);sh('M0 -52q-26 -20 -32 0q16 10 32 0q26 -20 32 0q-16 10 -32 0Z',{g:.95},2.4);fill(el(0,-54,6),{p:1})});
  say('So… who\'s…',640,60,X[4]+4,172,{z:36});say('Who\'s what,\ndear?',868,88,X[6]-6,206,{z:36})});
 // next year
 panel(PX,3120,PW,580,(w,h)=>{room(0,0,w,h);chain(0,50,w);const y=406;chair(X[3],y+10,1.08,1);
  const L=[['jean',PK],['bea',GN],['sid',PK],0,['meg',GN],['tom',PK],['gran',GN]];L.forEach((q,i)=>q&&who(q[0],{x:X[i],y:y+(i===1||i===2?6:0),hat:q[1],s:i>3&&i<6?.97:1,...(i===6?{shut:1}:{m:i%2?'smile':'grin',shut:i!==2,look:[-.6,.1]})}));
  table(w,402,h,{food:1});cap('Next year. The chair was empty.',22,20);say('phew.',300,150,X[1]+34,226,{z:32});say('phew!',838,136,X[5]+20,222,{z:32})});
 panel(PX,3726,486,520,(w,h)=>{fill(rr(0,0,w,h),{p:.16});who('sid',{x:216,y:h+16,s:2.15,look:[1,.35],hat:PK,arm:[92,-92],m:'o',brow:1.4});sh('M345 402C343 372 342 346 353 343C365 345 364 372 362 402Z',skins[1],3.4);ink('M384 334q14 -8 22 -22M388 358q18 2 30 -2M364 320q4 -16 2 -28',3);say('Four, five, six…',250,66,232,150,{z:38})});
 panel(PX+514,3726,486,520,(w,h)=>{fill(rr(0,0,w,h),{});for(let i=-2;i<8;i++){ink(`M${i*80-20} 96Q${i*80+20} 130 ${i*80+60} 96`,2.4);fill(el(i*80+20,104,6),{p:.95});}
  sh(el(243,470,150,46),{},4);ink(el(243,468,110,31),2.4,{flat:1});glass(420,440,1.7,1);cracker(80,400,-.4,GN);card('KEVIN',236,362,3.1,-.03)});
 // the cupboard
 panel(PX,4272,PW,540,(w,h)=>{fill(rr(0,0,w,h),{g:.9,k:.62});const d=rr(250,40,500,560);sh(d,{g:.8,k:.42},5);sh(rr(276,66,222,520),{g:.7,k:.4},4);ink('M300 96H474V560M300 96V560',2.6);
  fill('M506 66H650V586H506Z',{k:1});clip('M506 66H650V586H506Z',()=>{for(let i=0;i<3;i++)fill(rr(506,190+i*150,150,6),{g:.9,k:.3});});
  sh('M650 60L742 22V640L650 590Z',{g:.75,k:.36},5);ink('M668 88L724 64V600',2.6);fill(el(664,330,7),{p:.5});
  clip('M506 66H650V586H506Z',()=>{fill(el(574,286,31),{});fill(el(574,286,17),{k:1});fill(el(581,278,5.5),{});ink(el(574,286,36),3,{flat:1});at(560,190,.95,-.1,()=>crown(0,40,1.5,PK));const c=pl.g;c.strokeStyle='rgba(0,0,0,.9)';c.lineWidth=5;});
  fill(rr(0,0,250,h),{g:.9,k:.62});for(const[a,b,r]of[[70,150,30],[150,230,22]])0});
 text('That\'s everybody.',540,4890,62);text('by Kehai  ·  ConsciousNode SoftWorks  ·  Boxing Day 2026',540,4940,25);
 document.title='done'});

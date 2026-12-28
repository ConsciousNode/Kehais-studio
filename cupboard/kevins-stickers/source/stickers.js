// a hundred to the inch
const PK_={p:.95},GN_={g:.9};
const M=document.createElement('canvas');M.width=W*S;M.height=H*S;const mc=M.getContext('2d');const solid=d=>{mc.setTransform(pl.k.getTransform());mc.fill(new Path2D(d))};pl.m={canvas:M};
const arc=(s,cx,cy,r,a0,step,z,bottom)=>{const c=pl.k;c.save();c.font=`${z}px PH`;c.textAlign='center';c.fillStyle='#000';const w=[...s].map(q=>c.measureText(q).width+step),L=w.reduce((a,b)=>a+b);let a=a0-(bottom?-1:1)*L/2/r;[...s].forEach((q,i)=>{const d=w[i]/r;a+=(bottom?-1:1)*d/2;c.save();c.translate(cx+Math.sin(a)*r,cy-Math.cos(a)*r);c.rotate(bottom?a+Math.PI:a);c.fillText(q,0,bottom?z*.62:0);c.restore();a+=(bottom?-1:1)*d/2});c.restore()};
document.fonts.load('30px PH').then(()=>{
 // hello
 kevin({x:142,y:312,s:.92,legs:1,wing:1,hat:PK_});
 // he's a dinosaur's friend
 at(438,312,.92,0,()=>{sh('M-40 -120C-120 -60 -150 40 -128 92C-96 78 -74 96 -48 84C-20 100 20 100 48 84C74 96 100 78 132 92C150 40 120 -60 40 -120Z',{g:.9},4);ink('M-96 -30Q-112 30 -104 78M98 -30Q114 30 106 78',2.6);kevin({legs:1,hat:PK_});
  sh('M-34 -104H34L42 -78L0 -32L-42 -78Z',{},4);text('2',0,-52,54,{n:'p'});text('2',0,-52,54);
  sh('M-82 2Q0 26 82 2L79 22Q0 46 -79 22Z',{g:.9},3.4);sh(el(0,25,15,13),{p:.95},3)});
 // the badge
 const bx=702,by=166,br=128;sh(el(bx,by,br),{},4);ink(el(bx,by,br-7),2.4,{flat:1});arc('I BELIEVE IN',bx,by,97,0,3,28);arc('TWO',bx,by,97,Math.PI,8,34,1);
 {const d=el(bx,by,84);fill(d,{p:.95});clip(d,()=>{for(let i=0;i<20;i++){const a=i/20*6.283;fill(`M${bx} ${by}L${bx+Math.cos(a)*200} ${by+Math.sin(a)*200}L${bx+Math.cos(a+.14)*200} ${by+Math.sin(a+.14)*200}Z`,{p:.32})}kevin({x:bx-14,y:by+86,s:.52,hat:GN_})});ink(d,3.6,{flat:1})}
 // nothing (don't)
 at(702,520,.86,0,()=>{kevin({x:-10,y:-36,s:.68,wing:2,hat:PK_});
  sh('M-116 -56H116L108 92H-108Z',{p:.3},4);for(const q of[-1,1])sh(`M${q*116} -56L${q*148} -92L${q*22} -84L0 -44L${q*4} -56Z`,{p:.14},3.6);ink('M0 -44V-16',3);
  text('NOTHING',-34,30,40);text('(don’t)',-34,66,30);sh(el(76,20,24,27),{k:.95},3);fill(el(76,20,14),{});fill(el(80,20,7.5),{k:1})});
 // not soup
 at(140,690,1,0,()=>{sh('M66 -66C124 -78 132 18 62 22',{},0);const h='M70 -50C116 -58 116 6 66 4';{all((c,n)=>{c.save();c.lineCap='round';for(const[w,k]of[[30,1],[22,0]]){c.globalCompositeOperation='destination-out';c.lineWidth=w;c.stroke(new Path2D(h));if(k&&n==='k'){c.globalCompositeOperation='source-over';c.stroke(new Path2D(h))}if(!k&&n==='g'){c.globalCompositeOperation='source-over';c.strokeStyle='rgba(0,0,0,.9)';c.stroke(new Path2D(h))}}c.restore()})}
  sh(el(-6,-84,80,17),{g:.75,k:.3},4);kevin({x:-14,y:-46,s:.62,hat:PK_});
  sh('M-86 -84C-80 -62 68 -62 74 -84L68 52C64 78 -76 78 -80 52Z',{g:.9},4);sh('M-66 -44Q-6 -34 54 -44L50 38Q-6 52 -62 38Z',{},3);text('NOT\nSOUP',-6,-8,42)});
 // but second
 at(436,668,.93,0,()=>{solid('M-122 -104H20V-170H120V112H-122Z');kevin({x:66,y:-93,s:.42,hat:GN_,wing:1,legs:1});text('BUT',-66,-44,82);text('SECOND,',0,34,82);text('KEVIN.',0,112,82,{n:'p'})});
 // two
 at(702,742,1,0,()=>{for(const s of[-1,1])at(s*56,0,.4,0,()=>kevin({legs:1,hat:s<0?PK_:GN_,wing:0}),s<0);sh('M-96 50H96V88H-96Z',{},3.4);text('NOBODY FELL OFF',0,77,27)});
 // hats, so they stay
 const C=[PK_,GN_];const row=(y,z,n,x0,x1,o=0)=>{for(let i=0;i<n;i++)crown(x0+(x1-x0)*i/(n-1),y,z,C[(i+o)%2],[-.12,.08,-.05,.12][i%4])};
 row(908,1.1,7,82,768);row(966,.72,10,64,786,1);
 for(const[x,r]of[[92,-.03],[222,.03]])card('KEVIN',x,1036,1.15,r);
 for(let i=0;i<4;i++){const x=332+i*54+(i>1)*24;sh(el(x,1016,22),{},3.8);fill(el(x+(i%2?5:-5),1016,12),{k:1});fill(el(x+(i%2?9:-1),1011,4),{})}
 at(638,1040,1,-.04,()=>{sh('M-46 0L-40 -40H44L48 0Z',{p:.3},3.2);text('hello',1,-11,30)});at(762,1038,1,.04,()=>{sh('M-50 0L-46 -40H48L46 0Z',{g:.3},3.2);text('MAYBE',0,-10,28)});
 document.title='done'});

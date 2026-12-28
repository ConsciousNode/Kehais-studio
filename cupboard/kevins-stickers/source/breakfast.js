// a hundred to the inch
const PK_={p:.95},GN_={g:.9};
const M=document.createElement('canvas');M.width=W*S;M.height=H*S;const mc=M.getContext('2d');const solid=d=>{mc.setTransform(pl.k.getTransform());mc.fill(new Path2D(d))};pl.m={canvas:M};
const arc=(s,cx,cy,r,a0,step,z,bottom)=>{const c=pl.k;c.save();c.font=`${z}px PH`;c.textAlign='center';c.fillStyle='#000';const w=[...s].map(q=>c.measureText(q).width+step),L=w.reduce((a,b)=>a+b);let a=a0-(bottom?-1:1)*L/2/r;[...s].forEach((q,i)=>{const d=w[i]/r;a+=(bottom?-1:1)*d/2;c.save();c.translate(cx+Math.sin(a)*r,cy-Math.cos(a)*r);c.rotate(bottom?a+Math.PI:a);c.fillText(q,0,bottom?z*.62:0);c.restore();a+=(bottom?-1:1)*d/2});c.restore()};
document.fonts.load('30px PH').then(()=>{
 // first and second breakfast. Pixie's joke, and her idea to have both
 const breakfast=(y,first)=>at(425,y,1,0,()=>{at(0,0,1,0,()=>{
  // a fork, held up very straight
  at(131,-178,1,.2,()=>{sh('M-6 40L-5 -30C-16 -36 -17 -48 -16 -74H-9V-48H-4V-74H4V-48H9V-74H16C17 -48 16 -36 5 -30L6 40Z',{k:.12},3)});
  kevin({x:0,y:0,s:1,wing:1,hat:PK_});
  // the napkin
  sh('M-46 -112Q0 -96 46 -112L40 -66Q22 -48 0 -40Q-22 -48 -40 -66Z',{},3.6);for(const[x,y]of[[-22,-90],[2,-84],[24,-90],[-10,-64],[14,-62]])fill(el(x,y,4),{p:.95});
  },first);
  // the table
  solid('M-196 6H196V128H-196Z');sh('M-196 6H196V60H-196Z',{},4);clip('M-196 6H196V60H-196Z',()=>{for(let i=-10;i<11;i++)fill(rr(i*20-5,0,10,70),{g:.32});for(let i=0;i<4;i++)fill(rr(-200,8+i*20,400,8),{g:.32,over:1})});ink('M-196 6H196V60H-196Z',4,{flat:1});
  // the first one
  if(first){sh(el(-104,12,78,21),{},3.6);ink(el(-104,10,60,14),2.2,{flat:1});
   sh('M-86 6L-82 -44Q-66 -56 -50 -44L-48 6Z',{p:.2,k:.12},3.4);ink('M-76 -36Q-65 -46 -56 -37',2);sh('M-116 8L-114 -36Q-98 -46 -84 -34L-84 10Z',{p:.2,k:.12},3.4);ink('M-109 -28Q-98 -36 -90 -27',2);
   sh(el(-138,-8,21,18),{p:.95},3.4);sh('M-138 -24q-13 -6 -15 1q10 3 15 -1q5 4 15 1q-2 -7 -15 -1Z',{g:.9},2.2);ink('M-138 -25V-33',3);
   for(const[x,y]of[[-126,15],[-110,19],[-94,16],[-78,20],[-64,14],[-102,23],[-146,14]])sh(el(x,y,6.5),{g:.9},2)}
  // or it's gone
  else{sh(el(-108,12,68,19),{},3.6);ink(el(-108,10,48,11.5),2.2,{flat:1});for(const[x,y]of[[-126,8],[-112,14],[-96,7],[-88,13],[-104,5]])fill(el(x,y,2.4),{k:.8})}
  // the second one
  sh(el(98,12,78,21),{},3.6);ink(el(98,10,60,14),2.2,{flat:1});
  sh('M44 6L52 -44Q68 -56 84 -44L82 6Z',{p:.2,k:.12},3.4);ink('M54 -36Q68 -46 80 -36L78 -2',2);
  sh('M74 8L86 -34Q102 -44 116 -32L108 10Z',{p:.2,k:.12},3.4);ink('M88 -26Q100 -34 111 -25',2);
  sh('M112 -4C108 -34 158 -34 154 -4Z',{p:.95},3.4);sh('M126 -4H140V12H126Z',{},3);for(const q of[122,136,146])fill(el(q,-15,3.4),{});
  for(const[x,y]of[[62,13],[78,17],[94,14],[110,19],[126,15],[70,20],[102,22],[142,14]])sh(el(x,y,6.5),{g:.9},2);
  for(const[x,t]of[[-108,'1'],[98,'2']]){sh(el(x,47,17,16),{},3.2);text(t,x,56,27)}
  // what it's called
  sh('M-196 68H196V128H-196Z',{p:.95},4);text(first?'FIRST BREAKFAST':'SECOND BREAKFAST',0,113,first?53:49)});
 breakfast(375,1);breakfast(889,0);
 document.title='done'});

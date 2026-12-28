// runs inside Kevin Goes Out, and photographs all of it flat, so a Game Boy Advance can hold it up
(async()=>{
await document.fonts.load('40px "Patrick Hand"');
const W=1024,c=document.createElement('canvas');c.width=c.height=W;const g=c.getContext('webgl',{antialias:false,alpha:true,premultipliedAlpha:false,preserveDrawingBuffer:true});
const sh=(k,s)=>{const h=g.createShader(k);g.shaderSource(h,s);g.compileShader(h);if(!g.getShaderParameter(h,g.COMPILE_STATUS))throw g.getShaderInfoLog(h);return h};
const P=g.createProgram();g.attachShader(P,sh(g.VERTEX_SHADER,`attribute vec3 p;attribute vec2 u;attribute vec3 c;attribute vec4 t;uniform vec3 o,X,Y,Z;uniform vec4 s;varying vec2 U;varying vec3 C;varying vec4 T;void main(){vec3 q=p-o;gl_Position=vec4(dot(q,X)*s.x-1.,dot(q,Y)*s.y-1.,(dot(q,Z)-s.z)*s.w,1.);U=u;C=c;T=t;}`));
g.attachShader(P,sh(g.FRAGMENT_SHADER,`precision highp float;uniform sampler2D m;varying vec2 U;varying vec3 C;varying vec4 T;void main(){vec2 k=fract(U);gl_FragColor=vec4(texture2D(m,T.xy+clamp(k,.008,.992)*T.zw).rgb*C,1.);}`));
['p','u','c','t'].forEach((n,i)=>g.bindAttribLocation(P,i,n));g.linkProgram(P);g.useProgram(P);const L=n=>g.getUniformLocation(P,n);
g.bindTexture(g.TEXTURE_2D,g.createTexture());for(const[a,b]of[[g.TEXTURE_MIN_FILTER,g.NEAREST],[g.TEXTURE_MAG_FILTER,g.NEAREST],[g.TEXTURE_WRAP_S,g.CLAMP_TO_EDGE],[g.TEXTURE_WRAP_T,g.CLAMP_TO_EDGE]])g.texParameteri(g.TEXTURE_2D,a,b);g.texImage2D(g.TEXTURE_2D,0,g.RGB,g.RGB,g.UNSIGNED_BYTE,at);g.enable(g.DEPTH_TEST);for(let i=0;i<4;i++)g.enableVertexAttribArray(i);
const b64=a=>{let s='';for(let i=0;i<a.length;i+=8192)s+=String.fromCharCode(...a.subarray(i,i+8192));return btoa(s)};
// look at v flat: o is the bottom left corner, X and Y the way along and up, Z points away from the eye, between z0 and z1
function shot(v,o,X,Y,Z,w,h,z0,z1,tw,th,ss=3){const pw=tw*ss,ph=th*ss;if(pw>W||ph>W)throw'big '+tw+' '+th;g.viewport(0,0,pw,ph);g.clearColor(0,0,0,0);g.clear(g.COLOR_BUFFER_BIT|g.DEPTH_BUFFER_BIT);g.enable(g.SCISSOR_TEST);g.scissor(0,0,pw,ph);
 g.uniform3f(L('o'),...o);g.uniform3f(L('X'),...X);g.uniform3f(L('Y'),...Y);g.uniform3f(L('Z'),...Z);g.uniform4f(L('s'),2/w,2/h,(z0+z1)/2,2/(z1-z0));
 g.bindBuffer(g.ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ARRAY_BUFFER,new Float32Array(v),g.STATIC_DRAW);[[0,3,0],[1,2,12],[2,3,20],[3,4,32]].forEach(([i,n,f])=>g.vertexAttribPointer(i,n,g.FLOAT,false,48,f));g.drawArrays(g.TRIANGLES,0,v.length/12);
 const a=new Uint8Array(pw*ph*4);g.readPixels(0,0,pw,ph,g.RGBA,g.UNSIGNED_BYTE,a);const out=new Uint8Array(tw*th*4);
 for(let y=0;y<th;y++)for(let x=0;x<tw;x++){let r=0,q=0,b=0,n=0;for(let j=0;j<ss;j++)for(let i=0;i<ss;i++){const k=((ph-1-(y*ss+j))*pw+x*ss+i)*4;if(a[k+3]){r+=a[k];q+=a[k+1];b+=a[k+2];n++}}const k=(y*tw+x)*4;if(n*2>=ss*ss){out[k]=r/n;out[k+1]=q/n;out[k+2]=b/n;out[k+3]=255}}
 return b64(out)}
const inside=(v,b)=>{const o=[];for(let i=0;i<v.length;i+=36){const m=[0,1,2].map(k=>(v[i+k]+v[i+12+k]+v[i+24+k])/3);if(m[0]>b[0]&&m[0]<b[3]&&m[1]>b[1]&&m[1]<b[4]&&m[2]>b[2]&&m[2]<b[5])for(let k=0;k<36;k++)o.push(v[i+k])}return o};
const out={rooms:{}};const mean=v=>{};
const SPEC={
kitchen:{boxes:[[6,-35.5,28,-24,42],[-44,-35.5,-20,-23.8,22],[-20,-35.5,6,-23.4,21.4],[30,16,43,30,9]],posts:[[21,21],[33,21],[21,30],[33,30]].map(([x,z])=>[x-1.2,z-1.2,x+1.2,z+1.2,8.4]),slabs:[[20,20,34,31,8.4,10]],
 sprites:{mara:{m:'mara',n:8,r:14,y:[-1,8.4],s:3},franklynd:{m:'franklynd',n:1,r:9,y:[-1,12.6],s:4},onion:{b:[-34,0,0,-28,7,6],at:[-31,3],n:1,r:3,y:[0,6.6],s:6},cloud:{b:[-43,0,15,-25,16,33],at:[-34,24],n:8,r:8.4,y:[0,14.8],s:3},can:{b:[33+.1,-1,-100,1,1,1],n:1,r:2.8,y:[0,5],s:6}}},
living:{boxes:[[-26,-37,20,-19,9],[-26,-37,20,-31,21],[-31,-37,-26,-18,14],[20,-37,25,-18,14],[-45,-37,-34,-28,44],[-45.5,2,-32.8,26,30.8],[35,-23,45,-3,16.2]],posts:[[-8,2],[18,2],[-8,13],[18,13]].map(([x,z])=>[x-1,z-1,x+1,z+1,11]),slabs:[[-10,0,20,15,11,12.6]],
 sprites:{mug:{b:[-28,-1,2.4,-18.5,7,9.6],at:[-22,6],n:16,r:5.6,y:[0,6.6],s:5},snowman:{b:[25,-1,-36,34.9,16,-20],b2:[34.9,-1,-36,41,16,-23.1],at:[33,-28],n:8,r:7.2,y:[0,15.6],s:3},sky:{b:[-43,42,-36,-36,51,-28],at:[-39.5,-32],n:1,r:3.2,y:[42.8,50],s:4,p:.8},dragons:{m:'dragons',n:8,r:6,y:[-3,14],s:3},frog:{m:'frog',n:1,r:2,y:[-2.8,1.8],s:7},...Object.fromEntries([0,1,2,3,4,5].map(i=>['crew'+i,{m:'crew',b:[-2,-1,-9+i*3,2,6,-6+i*3],at:[0,-7.5+i*3],n:1,r:1,y:[0,4.6],s:8,p:Math.PI/2}]))}},
moon:{wrap:52,wo:[38,-90],far:150,boxes:[],posts:[],slabs:[],sprites:{rock:{b:[9,-9,0,27,9,17],at:[18,8],n:16,r:6.3,y:[0,6.7],s:5},earth:{m:'earth',n:16,r:15.2,y:[-15.2,15.2],s:2},balloon:{m:'balloon',n:1,r:3.4,y:[-3.4,13],s:4},glove:{b:[-15.5,-1,-1,-10,3,5.5],at:[-13,2.4],n:16,r:3.2,y:[0,2.4],s:9}}},
barry:{wrap:32,wo:[-16,-32],far:120,boxes:[],posts:[],slabs:[],planes:[[-38,10,38,10,0,70,'',2],[-9.5,10,9.5,10,5.6,8.6,'hold',2]],sprites:{pink:{m:'pink',n:16,r:10,y:[0,21.5],s:3},green:{m:'green',n:16,r:10,y:[0,21.5],s:3},me:{m:'me',n:8,r:5,y:[-3.4,6.2],s:5}}},
page:{wrap:60,wo:[-20,-42],far:135,boxes:[[26,20,42,36,14]],posts:[],slabs:[],low:[[-46.7,-44.7,46.7,-43.3],[-46.7,43.3,46.7,44.7],[-46.7,-43.3,-45.3,43.3],[45.3,-43.3,46.7,43.3]],planes:[[-44,12,-21,12,0,22.4,'',4]],sprites:{}}};
for(const n in SPEC){const S=SPEC[n],r=ROOMS[n],v=r.make(),mv=r.moving?r.moving(Mesh):{},R={segs:[],sprites:{},floor:[],fog:r.fog,start:r.start,tune:r.tune,pad:r.pad,w:r.w||0,d:r.d||0,round:r.round||0,slow:r.slow||1,wrap:S.wrap||0,
  slabs:S.slabs,low:S.low||[],things:r.things.map(o=>({...o,b:o.b||null,to:[].concat(o.to||[])}))};out.rooms[n]=R;
 const all=n==='barry'?v:v;
 // a wall from p to q, as seen with p on the left
 const wall=(x0,z0,x1,z1,y0,y1,tag,mask,src=v,tu=2,tv=2.6,front=1.4)=>{const l=Math.hypot(x1-x0,z1-z0),X=[(x1-x0)/l,0,(z1-z0)/l],Z=[X[2],0,-X[0]],tw=Math.max(2,Math.min(256,Math.round(l*tu))),th=Math.max(2,Math.min(255,Math.round((y1-y0)*tv)));R.segs.push({x0,z0,x1,z1,y0,y1,tag,mask:mask?1:0,tw,th,px:shot(src,[x0,y0,z0],X,[0,1,0],Z,l,y1-y0,-front,.7,tw,th,Math.min(3,1024/Math.max(tw,th)|0))})};
 const four=([x0,z0,x1,z1],y0,y1,tag,tu,tv,src,f)=>{wall(x1,z0,x0,z0,y0,y1,tag,0,src,tu,tv,f);wall(x0,z1,x1,z1,y0,y1,tag,0,src,tu,tv,f);wall(x0,z0,x0,z1,y0,y1,tag,0,src,tu,tv,f);wall(x1,z1,x1,z0,y0,y1,tag,0,src,tu,tv,f)};
 if(r.w){const w=r.w,d=r.d,h=n==='living'?54:50;wall(-w,-d,w,-d,0,h,'');wall(w,d,-w,d,0,h,'');wall(-w,d,-w,-d,0,h,'');wall(w,-d,w,d,0,h,'')}
 for(const b of S.boxes)four(b,0,b[4],'',b[4]>12?2.4:3,b[4]>12?3:5);for(const b of S.posts)four(b,0,b[4],'post',3,3,v,.1);
 for(const b of S.slabs)four(b,b[4],b[5],'slab',3,5,v,.1);for(const b of S.low||[])four(b,0,1.1,'low',.4,3,v,.1);
 if(n==='page'){four([5,13,7,15],0,22,'cursor',3,3,mv.cursor.map((x,i)=>i%12===0?x+6:i%12===2?x+14:x),.1)}
 for(const p of S.planes||[]){const s=p[6]==='hold'?mv.hold.map((x,i)=>i%12===1?x+7:i%12===2?x+10:x):v;wall(p[0],p[1],p[2],p[3],p[4],p[5],p[6],1,s,p[7],p[7],3);wall(p[2],p[3],p[0],p[1],p[4],p[5],p[6],1,s,p[7],p[7],3)}
 // the floor, from the ceiling
 const fw=S.wrap||2*r.w,fd=S.wrap||2*r.d,[fx,fz]=S.wrap?S.wo:[-r.w,-r.d];R.floor={fx,fz,fw,fd,px:shot(v,[fx,0,fz],[1,0,0],[0,0,1],[0,-1,0],fw,fd,-1.7,1,256,256,3)};
 for(const k in S.sprites){const s=S.sprites[k];let src=s.m?mv[s.m]:v,at=s.at||[0,0];if(k==='can'){const q=rng(4);const x=33+q()*7;src=inside(v,[x-2.7,-.1,-10.7,x+2.7,5.1,-5.3]);at=[x,-8]}else if(s.b){const q=src;src=inside(q,s.b);if(s.b2)src=src.concat(inside(q,s.b2))}
  const w=2*s.r,h=s.y[1]-s.y[0],tw=Math.round(w*s.s),th=Math.round(h*s.s),px=[];for(let i=0;i<s.n;i++){let ph=i/s.n*TAU+(s.p||0);if(s.n===1&&s.p===undefined&&s.at)ph=Math.atan2(-at[0],-at[1]);const f=[-Math.sin(ph),0,-Math.cos(ph)],X=[-f[2],0,f[0]];px.push(shot(src,[at[0]-X[0]*s.r,s.y[0],at[1]-X[2]*s.r],X,[0,1,0],f,w,h,-40,40,tw,th,4))}
  R.sprites[k]={n:s.n,r:s.r,y0:s.y[0],y1:s.y[1],tw,th,px}}
 if(n==='kitchen'){const q=rng(4);R.cans=[...Array(9)].map((_,i)=>[33+q()*7,i%3*4.4,-8+i*2.6])}
 // the undersides, just a colour
}
// his stars, all the way round
// ---------------------------------------------------------------- pictures, small
const cvs=(w,h)=>{const a=document.createElement('canvas');a.width=w;a.height=h;const x=a.getContext('2d',{willReadFrequently:true});x.lineCap=x.lineJoin='round';return[a,x]};
// crayon: draw big with grain, shrink, hand back rgba at w by h
function cray(w,h,k,dark,fn,seed=5){const[a,x]=cvs(w*k,h*k);CR.L=dark?'#fffdf5':'#2b2730';CR.K=dark?'#6a6680':'#2b2730';const d=crayon(seed);fn(d);for(const o of d.ops)o(x);x.globalCompositeOperation='destination-out';x.fillStyle=x.createPattern(grain,'repeat');x.fillRect(0,0,w*k,h*k);const[b,y]=cvs(w,h);y.imageSmoothingQuality='high';y.drawImage(a,0,0,w,h);return b64(new Uint8Array(y.getImageData(0,0,w,h).data.buffer))}
out.ids=Object.keys(DO);out.says=SAYS;out.ends=ENDS;out.word=WORD;out.pic={};
for(const dk of[0,1]){const D=out.pic[dk]={thing:{},word:{},small:{},ends:[],me:[]};
 for(const id of out.ids){D.thing[id]=cray(92,66,2.35,dk,d=>DO[id](d,108,150));D.word[id]=cray(200,28,2,dk,d=>d.txt(200,42,WORD[id],'K',50));D.small[id]=cray(104,16,2,dk,d=>d.txt(104,24,WORD[id],'B',28))}
 D.nothing=cray(200,28,2,dk,d=>d.txt(200,42,'NOTHING','K',50));for(const e of[...ENDS,'it was lovely'])D.ends.push(cray(200,20,2,dk,d=>d.txt(200,29,e,'K',36)));
 D.me=[1,-.6].map(u=>cray(64,74,2,dk,d=>d.me(64,85,1,u)));D.line=cray(220,6,2,dk,d=>d.line([[8,7],[220,5],[432,7]],'G',9));D.big=cray(100,100,1.35,dk,d=>d.me(67,74,1.12,1))}
CR.L=CR.K='#2b2730';
// thumbs for the fridge
out.thumb=out.ids.map(id=>[0,1].map(dk=>{const[a,x]=cvs(108,135);CR.L=dk?'#fffdf5':'#2b2730';CR.K=dk?'#6a6680':'#2b2730';x.fillStyle=dk?'#17161f':'#fffdf6';x.fillRect(0,0,108,135);x.scale(.5,.5);const d=crayon(3);d.line([[40,34],[176,34]],'K',14);DO[id](d,108,176);d.line([[14,226],[200,226]],'G',12);for(const o of d.ops)o(x);const[b,y]=cvs(24,30);y.imageSmoothingQuality='high';y.drawImage(a,0,0,24,30);return b64(new Uint8Array(y.getImageData(0,0,24,30).data.buffer))}));
CR.L=CR.K='#2b2730';
const raw=(x,w,h)=>b64(new Uint8Array(x.getImageData(0,0,w,h).data.buffer));
// the front of the box
{const k=3,[a,x]=cvs(240*k,160*k);x.fillStyle='#0f6b45';x.fillRect(0,0,720,480);x.lineWidth=5;x.strokeStyle='#0b5436';for(let j=-1;j<20;j++)for(let i=-1;i<16;i++){x.beginPath();x.arc(i*48+(j%2?24:0),j*30,26,.25,Math.PI-.25);x.stroke()}
 const[q,y]=cvs(720,480);const d=crayon(5);d.shape(d.oval(170,280,104,92),'G');d.shape(d.oval(170,482,110,112),'P');d.hat(170,206,140);d.eye(66,268,33);d.eye(274,268,33);d.line([[118,312],[170,334],[222,308]],'K',8);for(const o of d.ops)o(y);y.globalCompositeOperation='destination-out';y.fillStyle=y.createPattern(grain,'repeat');y.fillRect(0,0,720,480);x.save();x.shadowColor='#07301f';x.shadowBlur=0;x.fillStyle='#fffaf0';x.translate(8,0);x.beginPath();x.moveTo(20,60);x.lineTo(700,38);x.lineTo(694,432);x.lineTo(26,420);x.fill();x.restore();x.drawImage(q,18,-30,720*.93,480*.93);
 x.textAlign='center';for(const[t,X,Y,s,c]of[['KEVIN',492,170,150,'#e8468a'],['GOES',470,262,96,'#1c9a63'],['OUT',560,352,120,'#2f6fd0']]){const[u,z]=cvs(720,480);z.font=s+'px "Patrick Hand"';z.textAlign='center';z.fillStyle=z.strokeStyle=c;z.lineWidth=9;z.fillText(t,X,Y);z.strokeText(t,X,Y);z.globalCompositeOperation='destination-out';z.fillStyle=z.createPattern(grain,'repeat');z.fillRect(0,0,720,480);x.drawImage(u,0,0)}
 const[b,z]=cvs(240,160);z.imageSmoothingQuality='high';z.drawImage(a,0,0,240,160);out.title=raw(z,240,160)}
// his own head, from the inside. Holes at (60,62) and (180,62), 53 by 56
{const k=4,[a,x]=cvs(240*k,160*k);x.scale(k,k);x.fillStyle='#0f6b45';x.fillRect(0,0,240,160);x.lineWidth=1;x.strokeStyle='#0b5436';for(let j=-1;j<20;j++)for(let i=-1;i<18;i++){x.beginPath();x.arc(i*15+(j%2?7.5:0),j*9.3,8.2,.25,Math.PI-.25);x.stroke()}
 const gr=x.createLinearGradient(0,60,0,160);gr.addColorStop(0,'#0b4a3000');gr.addColorStop(1,'#07301f');x.fillStyle=gr;x.fillRect(0,0,240,160);
 for(const m of[60,180]){x.fillStyle='#fffaf0';x.beginPath();x.ellipse(m,62,57,59,0,0,7);x.fill();x.fillStyle='#d9a92f';x.beginPath();x.ellipse(m,62,55.6,57.6,0,0,7);x.fill()}
 const by=108,bw=21,Q=120;x.fillStyle='#1a9460';x.beginPath();x.moveTo(Q-bw,by+14);x.bezierCurveTo(Q-bw*.8,by-6,Q-bw*.45,by-22,Q,by-22);x.bezierCurveTo(Q+bw*.45,by-22,Q+bw*.8,by-6,Q+bw,by+14);x.fill();x.fillStyle='#0b5436';for(const s of[-1,1]){x.beginPath();x.ellipse(Q+s*5,by-6,1.6,2.4,s*.4,0,7);x.fill()}x.fillStyle='#7a1f3a';x.beginPath();x.moveTo(Q-bw,by+14);x.quadraticCurveTo(Q,by+3,Q+bw,by+14);x.quadraticCurveTo(Q,by+20,Q-bw,by+14);x.fill();
 x.fillStyle='#ff3f86';x.beginPath();x.moveTo(0,0);x.lineTo(240,0);x.lineTo(240,2);x.quadraticCurveTo(120,6,0,2);x.fill();
 const[b,z]=cvs(240,160);z.imageSmoothingQuality='high';z.drawImage(a,0,0,240,160);out.face=raw(z,240,160)}
// his handwriting
{const G={},s=15;for(let i=32;i<127;i++){const ch=String.fromCharCode(i);const[a,x]=cvs(24,20);x.font=s+'px "Patrick Hand"';x.fillStyle='#fff';const w=Math.round(x.measureText(ch).width+.3);x.fillText(ch,2,15);G[i]={w,px:raw(x,24,20)}}out.font=G}
{const[a,x]=cvs(32,32);x.lineWidth=2.6;x.strokeStyle='#fff';x.beginPath();x.arc(16,16,13,0,7);x.stroke();out.ring=raw(x,32,32)}
return out})()

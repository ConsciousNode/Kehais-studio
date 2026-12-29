// KEVIN GOES OUT, on a Game Boy Advance. Kham's idea, and Kehai's making
#include "kevin.h"
#include <math.h>
#include <string.h>
#include <stdlib.h>
#define PI2 6.2831853f
extern int eyeQ,groupY[4];extern u8 groupOff[4];void rows(const Room*);void setup(void);void eye(u16*,int,const Room*,int,int,int);void round_(const Spr*,int,int,int,int,int,int);void wall(const Seg*);
#define PG(n) ((u16*)(0x06000000+((n)?0xA000:0)))
#define SAVE ((volatile u8*)0x0E000000)
enum{A=1,B_=2,SEL=4,STA=8,RI=16,LE=32,UP=64,DN=128,RR=256,LL=512};
// ------------------------------------------------------------ sound, one ear each
#define N 304
typedef struct{const s8*p;u32 pos,step,end,loop;s16 l,r;}Voice;
static Voice V[8];static s8 snd[2][2][N] __attribute__((aligned(4)));static s16 mix[N*2];static volatile int cur;volatile u32 ticks;static volatile int flip=-1;static u8 mute;
IW static void voice(Voice*v){const s8*p=v->p;u32 o=v->pos,s=v->step,e=v->end;int l=v->l,r=v->r;s16*m=mix;for(int i=0;i<N;i++){int q=p[o>>12];*m+++=q*l>>6;*m+++=q*r>>6;o+=s;if(o>=e){if(v->loop)o-=e;else{v->p=0;break;}}}v->pos=o;}
IW void irq(void){u16 f=R16(0x202);R16(0x202)=f;*(vu16*)0x03007FF8|=f;if(!(f&1))return;
 ticks++;cur^=1;R16(0xC6)=0;R16(0xD2)=0;R32(0xBC)=(u32)snd[cur][0];R32(0xC0)=0x040000A0;R16(0xC6)=0xB640;R32(0xC8)=(u32)snd[cur][1];R32(0xCC)=0x040000A4;R16(0xD2)=0xB640;
 if(flip>=0){R16(0)=(R16(0)&~16)|(flip?16:0);flip=-1;}
 R16(0x208)=0;R16(0x208)=1;
 for(int i=0;i<N;i+=2){((u32*)mix)[i]=0;((u32*)mix)[i+1]=0;}for(int i=0;i<8;i++)if(V[i].p)voice(&V[i]);
 s8*a=snd[cur^1][0],*b=snd[cur^1][1];s16*m=mix;for(int i=0;i<N;i++){int r=m[1],l=m[0];m+=2;*a++=r>127?127:r<-128?-128:r;*b++=l>127?127:l<-128?-128:l;}}
static void play(u32 at,int n,int step,int l,int r){static u8 k;Voice*v=&V[2+(k++%6)];v->p=0;v->pos=0;v->step=step;v->end=(u32)n<<12;v->loop=0;v->l=mute?0:l;v->r=mute?0:r;v->p=(const s8*)D+at;}
static void ding(int note,int vol){play(DING,DING_N,PITCH[note],vol,vol);}
static void loop(int i,u32 at,int n,int l,int r){Voice*v=&V[i];if(v->p!=(const s8*)D+at){v->p=0;v->pos=0;v->step=4096;v->end=(u32)n<<12;v->loop=1;}v->l=mute?0:l;v->r=mute?0:r;v->p=(const s8*)D+at;}
// ------------------------------------------------------------ bits
static u32 seed=0x4b657669;static u32 rnd(void){seed^=seed<<13;seed^=seed>>17;seed^=seed<<5;return seed;}static float rf(void){return(rnd()&0xffff)/65536.f;}
static u16 now,hit_;static void pad(void){u16 k=~R16(0x130)&0x3ff;hit_=k&~now;now=k;}
static void wait(void){u32 t=ticks;while(ticks==t)asm volatile("swi 0x02":::"r0","r1","r2","r3");}
static void rest(int n){while(n--){wait();pad();}}
static float clampf(float v,float a,float b){return v<a?a:v>b?b:v;}
static u16 PAL[256];static const u16*P0;
static void colours(const u16*room){P0=room;memcpy(PAL,room,448);memcpy(PAL+224,UIPAL,64);}
static void tint(u16 to,int k,int all){for(int i=0;i<(all?256:224);i++){int c=PAL[i],o=0;for(int s=0;s<15;s+=5){int a=c>>s&31,b=to>>s&31;o|=(a+(((b-a)*k)>>4))<<s;}((vu16*)0x05000000)[i]=o;}}
static void fade(u16 to,int from,int upto,int all){for(int k=from;k!=upto;k+=from<upto?1:-1){wait();tint(to,k,all);wait();}wait();tint(to,upto,all);}
static void put8(u16*p,int x,int y,int c){u16*d=p+(y*240+x)/2;if(x&1)*d=(*d&255)|c<<8;else*d=(*d&0xff00)|c;}
static void blit(u16*p,int x,int y,int w,int h,const u8*s,int a,int b){if(b>w)b=w;for(int j=0;j<h;j++)if(y+j>=0&&y+j<160)for(int i=a;i<b;i++){int c=s[j*w+i];if(c&&x+i>=0&&x+i<240)put8(p,x+i,y+j,c);}}
static void box(u16*p,int x,int y,int w,int h,int c){for(int j=y;j<y+h;j++)for(int i=x;i<x+w;i++)put8(p,i,j,c);}
static int width(const char*s,int n){int w=0;while(*s&&n--)w+=FW[*s++-32];return w;}
static void words(u16*p,int x,int y,const char*s,int n){while(*s&&n--){const u8*g=D+FONT+(*s-32)*480;for(int j=0;j<20;j++)for(int i=0;i<24;i++){int c=g[j*24+i];if(c)put8(p,x-2+i,y+j,247+c);}x+=FW[*s++-32];}}
static void middle(u16*p,int y,const char*s){words(p,120-width(s,99)/2,y,s,99);}
static void face(u16*p,int from){memcpy(p+from*120,D+FACE+from*240,(160-from)*240);}
// ------------------------------------------------------------ what he's saying
static const char*said;static int dirty;static u32 saidTill;static u8 mem[256];
static void say(const char*s,int f){said=s;saidTill=f?ticks+f:0;dirty=2;}
static void talk(u16*p){face(p,121);if(!said)return;int w=width(said,99);if(w<230){words(p,120-w/2,131,said,99);return;}
 int best=0,i=0;for(const char*c=said;*c;c++,i++)if(*c==' '){int a=width(said,i);if(a<=236&&(!best||abs(a-w/2)<abs(width(said,best)-w/2)))best=i;}
 words(p,120-width(said,best)/2,123,said,best);words(p,120-width(said+best+1,99)/2,139,said+best+1,99);}
static const char*wordsFor(int id){const char*a=SAYS[id][0],*b=SAYS[id][1];if(!b)return a;return(mem[id]++&1)?b:a;}
// ------------------------------------------------------------ him
static struct{float x,z,h,step,t,sig,out,bonk,wall;int room,was;u8 first,busy;int saw[2],foot,bars;}K;
static const Room*R_;
typedef struct{u8 a,b,c,r;}Pic;static Pic pics[60];static int days,npic;
static void keep(void){SAVE[0]='K';SAVE[1]='E';SAVE[2]='V';SAVE[3]='3';SAVE[4]=days&255;SAVE[5]=days>>8;SAVE[6]=npic;for(int i=0;i<(int)sizeof pics;i++)SAVE[8+i]=((u8*)pics)[i];}
static void remember(void){if(SAVE[0]!='K'||SAVE[1]!='E'||SAVE[2]!='V'||(SAVE[3]!='2'&&SAVE[3]!='3')||SAVE[6]>60)return;days=SAVE[4]|SAVE[5]<<8;npic=SAVE[6];for(int i=0;i<(int)sizeof pics;i++)((u8*)pics)[i]=SAVE[8+i];
 if(SAVE[3]=='2')for(int i=0;i<npic;i++)pics[i].r=(pics[i].r&7)|(pics[i].r&8)<<4; // the ones from the first cartridge
 for(int i=0;i<npic;i++)if((pics[i].a>=N_PIC&&pics[i].a!=255)||(pics[i].b>=N_PIC&&pics[i].b!=255)||(pics[i].r&127)>=NR){npic=days=0;return;}}
static void sees(int id){int p=PIC[id];if(p<0)return;if(K.saw[0]==p)return;K.saw[1]=K.saw[0];K.saw[0]=p;} // he can only remember two
static int dark(int r){r&=127;return r==2||r==8||r==11;}
static struct{float x,z,a,n,sn;int go;float k;}Y={32,8,2.6f,7,0,0,1};
static void enter(int n){K.room=n;R_=&ROOM[n];K.x=R_->start[0];K.z=R_->start[1];K.h=R_->start[2];loop(0,R_->pad,PAD_N,16,16);if(n!=1)V[1].p=0;}
#define S(x) ((int)((x)*16))
static int sn(float a){return SIN[(int)(a*162.97466f)&1023];}
#define F(a) (sn(a)/4096.f)
static struct{s16 x,y,z;u8 k,v;s16 sy,sc;}B[56];static int nb;
static void put(int k,float x,float y,float z,float yaw,float sy,float sc){const Spr*s=&R_->spr[k];int v=0;if(s->n>1){float a=atan2f(K.x-x,K.z-z)-yaw;v=(int)floorf(a/PI2*s->n+.5f)&(s->n-1);}B[nb].x=S(x);B[nb].y=S(y);B[nb].z=S(z);B[nb].k=k;B[nb].v=v;B[nb].sy=sy*256;B[nb++].sc=sc*256;}
static Seg mag[2];static int nmag;
static void place(void){float t=K.t;nb=0;nmag=0;groupY[1]=0;groupOff[2]=0;
 if(K.room==0){put(SP_MARA,-3,0,8,0,1+F(t*1.3f)*.06f,1);put(SP_FRANKLYND,27,10,25.5f,0,1,1);put(SP_ONION,-31,0,3,0,1,1);put(SP_CLOUD,-34,0,24,0,1,1);for(int i=0;i<9;i++){B[nb].x=CANS[i][0];B[nb].y=CANS[i][1];B[nb].z=CANS[i][2];B[nb].k=SP_CAN;B[nb].v=0;B[nb].sy=B[nb].sc=256;nb++;}
  for(int i=0;i<2&&i<npic;i++){Pic*p=&pics[npic-1-i];if(p->a==255)continue;float x=i?26.8f:14.6f,y=i?8.4f:7;Seg*m=&mag[nmag++];*m=(Seg){S(x-7.2f),S(-23.6f),S(x),S(-23.6f),S(y),S(y+9),24,31,(int)(30/9.f*475),0,0,THUMB[p->a][dark(p->r)]};}}
 else if(K.room==1){put(SP_MUG,-22,0,6,0,1,1);put(SP_SNOWMAN,33,0,-28,0,1,1);put(SP_SKY,-39.5f,0,-32,0,1,1);put(SP_DRAGONS,6,28,-2,F(t*.35f)*.7f,1,1);
  put(SP_FROG,34.6f,8+F(t*.5f)*2.4f,-9+F(t*.23f)*4,0,1,1);put(SP_FROG,34.6f,6.5f+F(t*.37f+2)*1.6f,-16.5f+F(t*.31f+1)*3,0,1,1);for(int i=0;i<6;i++)put(SP_CREW0+i,-28,0,7+i*3,0,1,1);}
 else if(K.room==2){static const float C[5][3]={{18,8,5},{-22,14,7},{-8,-34,4},{30,-22,6},{6,34,3.4f}};for(int i=0;i<5;i++)put(SP_ROCK,C[i][0],0,C[i][1],0,1,C[i][2]/5);put(SP_EARTH,60,52,88,t*.05f,1,1);put(SP_BALLOON,12+F(t*.3f),4+F(t*.7f)*.6f,-6+F(t*.25f+1.5f),0,1,1);put(SP_GLOVE,-13,0,2.4f,0,1,1);}
 else if(K.room==3){put(SP_PINK,-17,fabsf(F(t*1.4f))*1.1f,10,F(t*.5f)*.25f,1,1);put(SP_GREEN,17,fabsf(F(t*1.4f+1.5f))*1.1f,10,-F(t*.45f)*.25f,1,1);put(SP_ME,0,26.5f+F(t*.8f)*.6f,K.z<10?9.8f:10.2f,F(t*.6f)*.3f,1,1);groupY[1]=F(t*2.8f)*8;}
 else if(K.room==4)groupOff[2]=F(t*4.2f)<=-.2f;
 if(K.room==1)put(SP_YANA,Y.x,0,Y.z,Y.a,1,1);
 for(int i=0;i<R_->nex&&nb<55;i++){const Ex*e=&R_->ex[i];float x=e->x/16.f,y=e->y/16.f,z=e->z/16.f;int k=e->k;float yaw=e->yaw;
  if(e->an==1)y+=fabsf(F(t*1.3f+i))*.4f;else if(e->an==2){x+=F(t*.6f)*6;z+=F(t*.47f+1.57f)*5;y+=F(t*1.7f);yaw=t*.6f;}
  else if(e->an==3){z=-54+fmodf(t*2.6f,108);x=22*F(z/16+PI2*2)+8*F(z/9+1+PI2*2);yaw=atan2f(22*F((z+.5f)/16+PI2*2)+8*F((z+.5f)/9+1+PI2*2)-x,.5f);y=.1f;}
  else if(e->an>=4)k+=((int)(t/2.6f)+e->an)%3;
  put(k,x,y,z,yaw,1,e->sc/256.f);}}
void scene(void){for(int i=0;i<nb;i++)round_(&R_->spr[B[i].k],B[i].x,B[i].y,B[i].z,B[i].v,B[i].sy,B[i].sc);for(int i=0;i<nmag;i++)wall(&mag[i]);}
// ------------------------------------------------------------ the bars, and the ring
static vu16*OAM=(vu16*)0x07000000;static u32 ringTill;
static void bars(u16*p){for(int i=0;i<4;i++)box(p,222+i*4,17-i*3-3,3,i*3+4,i<K.bars?250:253);}
static void ring(int x,int y){OAM[0]=(y-16)&255;OAM[1]=((x-16)&511)|2<<14;OAM[2]=512;ringTill=ticks+54;}
static void noring(void){OAM[0]=2<<8;ringTill=0;}
static int back;
static void render(void){float by=K.busy?0:F(K.step*PI2)*.07f;eyeQ=(int)((2.3f+by)*256);rows(R_);place();u16*p=PG(back);int h=(int)(K.h*162.97466f)&1023,x=K.x*256,z=K.z*256;eye(p,0,R_,x,z,h);eye(p,1,R_,x,z,h);
 static int b4=9,bd;if(K.bars!=b4){b4=K.bars;bd=2;}if(dirty){talk(p);dirty--;bd=bd?bd:1;}if(bd){bars(p);bd--;}flip=back;back^=1;}
static void show(void){while(flip>=0)asm volatile("swi 0x02":::"r0","r1","r2","r3");}
static void fresh(void){show();face(PG(0),0);face(PG(1),0);bars(PG(0));bars(PG(1));dirty=2;}
// ------------------------------------------------------------ looking
typedef struct{int s;float sx,sy,k,d;}Aim;
static int aim(const Thing*o,Aim*best){float dx=(o->id==T_YANA?Y.x:o->x)-K.x,dz=(o->id==T_YANA?Y.z:o->z)-K.z,d=sqrtf(dx*dx+dz*dz),a=atan2f(dx,dz);int got=0;for(int s=1;s>-2;s-=2){float da=a-(K.h+s*1.0123f),c=cosf(da),cz=d*c;if(cz<.3f)continue;float sx=-tanf(da)*1.278f,sy=(o->y-2.3f)/cz*1.232f,rad=(o->see?o->see:3)/cz*1.278f;if(fabsf(sx)>1+rad*.6f||fabsf(sy)>1+rad*.6f)continue;float k=sx*sx+sy*sy;if(!got||k<best->k)*best=(Aim){s,sx,sy,k,d},got=1;}return got;}
static void gallery(void);static int wantFridge;
static void look(void){const Thing*b=0;Aim ba={0},a;float bk=1e9;for(int i=0;i<R_->nthing;i++){const Thing*o=&R_->thing[i];if(!o->see||o->hush||!aim(o,&a))continue;float k=a.k+a.d*.006f;if(k<bk)bk=k,b=o,ba=a;}
 if(!b){say("There's nothing there. It's lovely.",250);return;}
 ring((ba.s>0?60:180)+(int)(clampf(ba.sx,-.8f,.8f)*53),62-(int)(clampf(ba.sy,-.8f,.8f)*55));sees(b->id);say(wordsFor(b->id),270);ding(R_->tune[2],22);if(b->open)wantFridge=55;}
// ------------------------------------------------------------ the pictures
static u16*pp;static int swift;
static int scrib(int x,int y,int w,int h,u32 s){if(swift){blit(pp,x,y,w,h,D+s,0,w);return 0;}for(int a=0;a<w;a+=5){blit(pp,x,y,w,h,D+s,a,a+5);wait();pad();if(hit_&(A|STA)){swift=1;blit(pp,x,y,w,h,D+s,a,w);return 1;}}rest(5);return 0;}
static void paper(Pic*p){int r=p->r&127,dk=dark(r);const Bank*b=&BANK[dk];static const u8 bg[12]={3,3,1,2,1,1,1,2,1,2,1,1};
 int c=bg[r];for(int i=0;i<145*120;i++)pp[i]=c|c<<8;if(r<2)for(int y=14;y<145;y+=12)box(pp,0,y,240,1,5);if(bg[r]==2){for(int y=9;y<145;y+=11)box(pp,0,y,240,1,4);for(int x=6;x<240;x+=11)box(pp,x,0,1,145,4);}
 int two=p->a!=255&&p->b!=255;scrib(20,1,200,28,p->a!=255?b->word[p->a]:b->nothing);
 if(two){scrib(8,34,92,66,b->thing[p->a]);scrib(134,24,104,16,b->small[p->b]);scrib(140,38,92,66,b->thing[p->b]);scrib(88,50,64,74,b->me[p->r>>7]);}
 else if(p->a!=255){scrib(24,48,92,66,b->thing[p->a]);scrib(140,49,64,74,b->me[p->r>>7]);}else scrib(70,24,100,100,b->big);
 scrib(10,120,220,6,b->line);
 scrib(20,124,200,20,b->end[p->a!=255?p->c%N_END:N_END]);}
static void foot(const char*s){box(pp,0,145,240,15,252);middle(pp,142,s);}
static void colour2(int dk){colours(dk?CPAL1:CPAL0);}
static void wake(const char*why){K.busy=1;say(why,0);if(why)for(int i=0;i<150;i++){pad();if(i<4){render();show();}else wait();}noring();fade(0,0,16,1);K.out=0;
 days++;if(npic==60){memmove(pics,pics+1,sizeof(Pic)*59);npic--;}Pic*p=&pics[npic++];p->a=K.saw[0]<0?255:K.saw[0];p->b=K.saw[1]<0?255:K.saw[1];p->c=rnd()%252;p->r=K.room|(rnd()&128);keep();
 V[1].p=0;pp=PG(0);show();R16(0)&=~16;for(int i=0;i<160*120;i++)pp[i]=0xfcfc;middle(pp,68,days&1?"Day 1":"Day 2");colour2(dark(K.room));fade(0,16,0,1);ding(76,30);rest(18);ding(81,30);rest(50);
 swift=0;fade(0,0,16,1);box(pp,0,145,240,15,252);for(int i=0;i<145*120;i++)pp[i]=0xfcfc;tint(0,0,1);paper(p);foot("A: put it on the fridge");do rest(1);while(!(hit_&(A|STA)));fade(0,0,16,1);}
static void gallery(void){int i=npic-1;noring();fade(0,0,16,1);swift=1;V[1].p=0;for(;;){pp=PG(0);show();R16(0)&=~16;if(npic){colour2(dark(pics[i].r));paper(&pics[i]);foot(npic>1?"Left, right: more       B: shut the fridge":"B: shut the fridge");}else{colour2(0);for(int k=0;k<160*120;k++)pp[k]=0xfcfc;middle(pp,60,"Nothing yet. He's got to have a nap first.");foot("B: shut the fridge");}
  fade(0,16,0,1);int j=i;while(j==i){rest(1);if(hit_&(B_|STA|A)){fade(0,0,16,1);goto out;}if(npic&&(hit_&LE))j=i?i-1:npic-1;if(npic&&(hit_&RI))j=i<npic-1?i+1:0;if(npic<2)j=i;}ding(76,12);fade(0,0,16,1);i=j;}
 out:colours(R_->pal);fresh();back=1;render();show();fade(0,16,0,1);}
// ------------------------------------------------------------ going about
static void morning(void){K.sig=100;K.saw[0]=K.saw[1]=-1;K.first=1;K.out=0;K.busy=0;K.bars=4;said=0;enter(0);K.x+=days%3*3-3;colours(R_->pal);fresh();back=1;render();show();fade(0,16,0,1);if(!npic)say("Two of everything. Good.",230);}
static void go(const Thing*o){K.busy=1;play(BONK,BONK_N,4096,40,40);int to=o->to[1]!=255&&(rnd()&1)?o->to[1]:o->to[0];if(K.first){to=1;K.first=0;}else if(to==K.was&&rnd()%10<7){do to=rnd()%NR;while(to==K.room||to==K.was);}K.was=K.room; // Kham's door
 const Room*n=&ROOM[to];u16 c=n->pal[1];ding(n->tune[0],30);noring();fade(c,0,16,0);ding(n->tune[3],30);say(0,0);enter(to);colours(n->pal);render();show();render();show();fade(c,16,0,0);K.busy=0;}
static int hits(const Thing*o,float x,float z){if(o->box)return x>o->b[0]-1&&x<o->b[2]+1&&z>o->b[1]-1&&z<o->b[3]+1;if(!o->r)return 0;float a=x-o->x,b=z-o->z;return a*a+b*b<(o->r+1)*(o->r+1);}
static void walk(float dt){float f=now&UP?1:now&DN?-.6f:0,r=now&(RI|RR)?1:now&(LE|LL)?-1:0,tired=K.sig<=0?.25f:1;static float turn;turn+=(r-turn)*clampf(dt*9,0,1);if(!r&&fabsf(turn)<.05f)turn=0;K.h-=turn*1.9f*dt*tired;if(K.h<0)K.h+=PI2;if(K.h>PI2)K.h-=PI2;
 static float vx,vz;float v=f*10*dt*tired*R_->slow,dx=F(K.h)*v,dz=F(K.h+1.5707963f)*v;if(K.room==10){float g=clampf(dt*(f?.9f:.32f),0,1);vx+=(F(K.h)*f*21-vx)*g;vz+=(F(K.h+1.5707963f)*f*21-vz)*g;dx=vx*dt;dz=vz*dt;if(!v&&vx*vx+vz*vz<.06f)return;}else{vx=vz=0;if(!v)return;}float nx=K.x+dx,nz=K.z+dz;K.step+=fabsf(v)/4.2f;if(K.step>64)K.step-=64;int ft=(int)(K.step*2);if(ft!=K.foot){K.foot=ft;play(STEP,STEP_N,ft&1?4700:3600,K.room==1?16:22,K.room==1?16:22);}
 for(int i=0;i<R_->nthing;i++){const Thing*o=&R_->thing[i];if(hits(o,nx,nz)&&!hits(o,K.x,K.z)){if(o->to[0]!=255){sees(o->id);go(o);return;}vx=-vx*.5f;vz=-vz*.5f;if(K.t-K.bonk>.35f)play(BONK,BONK_N,4096,40,40);if(K.t-K.bonk>1.5f){say("Bonk.",80);K.bonk=K.t;}return;}}
 if(R_->round){float d=sqrtf(nx*nx+nz*nz);if(d>R_->round){float k=R_->round/d*.999f;nx*=k;nz*=k;K.h+=sinf(atan2f(-K.x,-K.z)-K.h)*dt*2.4f;}}
 else{float X=clampf(nx,2-R_->w,R_->w-2),Z=clampf(nz,2-R_->d,R_->d-2);if((X!=nx||Z!=nz)&&K.t-K.wall>9){K.wall=K.t;if(K.room==10){vx=-vx*.5f;vz=-vz*.5f;}say(SAYS[T_WALL][0],160);}nx=X;nz=Z;}
 K.x=nx;K.z=nz;}
// Yana comes over to see if he's still him
static int to(float x,float z,float v){float dx=x-Y.x,dz=z-Y.z,d=sqrtf(dx*dx+dz*dz);if(d<.5f)return 1;Y.a=atan2f(dx,dz);if(v>d)v=d;Y.x+=dx/d*v;Y.z+=dz/d*v;return 0;}
static void yana(float dt){Y.n-=dt;if(Y.go==0){if(to(32,8,8*dt))Y.a=2.6f;if(Y.n<0){Y.go=1;Y.n=14;Y.k=rnd()&1?1:-1;}}
 else if(Y.go==1){float a=K.h+Y.k*1.0123f;if(to(clampf(K.x+sinf(a)*11,-40,40),clampf(K.z+cosf(a)*11,-15,30),13*dt)||Y.n<0){Y.go=2;Y.n=4.2f;Y.sn=0;if(PIC[T_YANA]>=0)sees(T_YANA);say(wordsFor(T_CAME),220);}}
 else{Y.a=atan2f(K.x-Y.x,K.z-Y.z);if((Y.sn-=dt)<0){Y.sn=.34f+rf()*.3f;play(STEP,STEP_N,9000,26,26);}if(Y.n<0){Y.go=0;Y.n=24+rf()*22;}}}
#ifdef TEST
volatile int dbg[5],frames;
#endif
int main(void){
 R16(0x204)=0x4317;R16(0)=0x80;setup();*(vu32*)0x03007FFC=(u32)irq;
 for(int i=0;i<128;i++)OAM[i*4]=2<<8;for(int i=0;i<256;i++)((vu16*)0x06014000)[i]=((const u16*)RING)[i];((vu16*)0x05000200)[1]=UIPAL[27];
 R16(0x84)=0x80;R16(0x82)=0xA90C;R16(0x88)=0x200;R16(0x100)=65536-924;R16(0x102)=0x80;R16(4)=8;R16(0x200)=1;R16(0x208)=1;
 remember();colours(TPAL);tint(0,16,1);pp=PG(0);memcpy(pp,D+TITLE,38400);R16(0)=4|0x40|0x400|0x1000;loop(0,ROOM[1].pad,PAD_N,12,12);fade(0,16,0,1);
 for(int i=0;;i++){rest(1);if(!(i%60)){for(int y=143;y<160;y++)memcpy(pp+y*120,D+TITLE+y*240,240);if(i%120==0)middle(pp,141,"Press START");}seed+=i*977;if(hit_&(STA|A))break;}
 ding(76,30);fade(0,0,16,1);face(pp,121);for(int i=0;i<160*120;i++)pp[i]=0xfcfc;middle(pp,24,"D-pad: walk, and turn round");middle(pp,48,"A: look at something");middle(pp,72,"START: have a nap");middle(pp,96,"SELECT: sound on or off");middle(pp,130,"He can't see what's in front of him.");fade(0,16,0,1);do rest(1);while(!(hit_&(A|STA)));fade(0,0,16,1);
 morning();u32 last=ticks;float note=1,bub=0;u16 keys=0;
 for(;;){u16 k=~R16(0x130)&0x3ff;keys=k&~now;now=k;u32 tk=ticks;float dt=(tk-last)/60.f;last=tk;if(dt>.1f)dt=.1f;K.t+=dt;
  if(keys&A)look();if(keys&STA){wake(0);morning();last=ticks;continue;}if(keys&SEL){mute^=1;V[0].l=V[0].r=mute?0:16;say(mute?"Sound off.":"Sound on.",70);}
  if(wantFridge&&(wantFridge-=1+(int)(dt*60))<=0){wantFridge=0;gallery();last=ticks;continue;}
  walk(dt);if(K.room==1)yana(dt);
#ifdef TEST
  frames++;if(dbg[0]){dbg[0]--;enter(dbg[0]);colours(R_->pal);tint(0,0,1);K.x=dbg[1];K.z=dbg[2];K.h=dbg[3]/100.f;K.first=0;if(dbg[4])K.sig=dbg[4];dbg[0]=0;}
#endif
  // the bars. Nobody says what they're for.
  float dx=K.x-34,dz=K.z+13,near=K.room==1?clampf(1-(sqrtf(dx*dx+dz*dz)-6)/20,0,1):0;K.sig=clampf(K.sig+dt*(near>.15f?14*near:-100/260.f*(K.room==1?.6f:1)),0,100);
  if(K.sig<=0&&!K.out){K.out=K.t;say("...",0);}if(K.out&&near>.2f){K.out=0;say("Oh. There we are.",150);}if(K.out&&K.t-K.out>5){wake("I'm just going to stand here for a bit.");morning();last=ticks;continue;}
  K.bars=K.sig>70?4:K.sig>45?3:K.sig>20?2:K.sig>0?1:0;
  if(K.t>note){ding(R_->tune[rnd()%5],11);note=K.t+1.6f+rf()*3.4f;}
  if(K.room==1){float d2=((K.x-40)*(K.x-40)+(K.z+13)*(K.z+13))/169,lv=40/(1+d2),p=-sinf(atan2f(40-K.x,-13-K.z)-K.h);int l=lv*(1-p)*.7f,r=lv*(1+p)*.7f;loop(1,TANK,TANK_N,l,r);if(lv>3&&K.t>bub){play(DING,2600,PITCH[80+rnd()%14],l/2,r/2);bub=K.t+.15f+rf()*.8f;}}
  if(saidTill&&ticks>saidTill){said=0;saidTill=0;dirty=2;}if(ringTill&&ticks>ringTill)noring();
  render();show();}
}

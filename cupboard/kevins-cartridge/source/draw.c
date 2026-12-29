// what he can see. One eye at a time, one thin strip at a time
#include "kevin.h"
#define COLS 54
#define F16 552            // how wide he sees: 34.5 strips, in sixteenths
#define NEAR 128           // half a unit
typedef struct{const u8*t;u32 v;s32 dv;s16 y0,y1;u16 iz,next;u8 solid;}Hit;
#define MAXHIT 440
static Hit hit[MAXHIT];static u16 head[COLS];static int nhit;
EW u32 rec[4097];
int eyeQ;                  // how high his eyes are, sixteenths... of sixteenths
int groupY[4];u8 groupOff[4];
static int rx,rz,fx,fz,cx,cz;
static u16*page;static int left;

static inline u32 recip(u32 iz){return iz<4096?rec[iz]:rec[iz>>4]>>4;}
static inline int top6(int h,int iz){return 56*64-((((h*16-eyeQ)*69>>6)*iz)>>11);} // h in sixteenths -> screen row, in 64ths

IW static void add(int c,int y0,int y1,const u8*t,int yt6,s32 dv,int iz,int solid){
 int a=YS[c],b=112-a;if(y0<a)y0=a;if(y1>b)y1=b;if(y0>=y1||nhit>=MAXHIT)return;
 Hit*h=&hit[nhit];h->t=t;h->dv=dv;s64 v=(s64)(y0*64+32-yt6)*dv;h->v=v<0?0:(u32)(v>>6);h->y0=y0;h->y1=y1;h->iz=iz;h->solid=solid;
 u16*p=&head[c];while(*p!=0xffff&&hit[*p].iz>=iz)p=&hit[*p].next;h->next=*p;*p=nhit++;}

IW void wall(const Seg*s){
 if(groupOff[s->group])return;
 int ax=s->x0*16-cx,az=s->z0*16-cz,bx=s->x1*16-cx,bz=s->z1*16-cz;
 int z0=(ax*fx+az*fz)>>12,z1=(bx*fx+bz*fz)>>12;if(z0<NEAR&&z1<NEAR)return;
 int x0=(ax*rx+az*rz)>>12,x1=(bx*rx+bz*rz)>>12;
 if((x0>>4)*(z1>>4)>=(x1>>4)*(z0>>4))return;                 // it's facing the other way
 int u0=0,u1=s->tw*16;
 if(z0<NEAR){int t=((NEAR-z0)<<12)/(z1-z0);x0+=((s64)(x1-x0)*t)>>12;u0=(u1*t)>>12;z0=NEAR;}
 else if(z1<NEAR){int t=((NEAR-z1)<<12)/(z0-z1);x1+=((s64)(x0-x1)*t)>>12;u1-=(u1*t)>>12;z1=NEAR;}
 int s0=COLS*8+x0*F16/z0,s1=COLS*8+x1*F16/z1;if(s1<=0||s0>=COLS*16||s1<=s0)return;
 int c0=(s0+7)>>4,c1=(s1+7)>>4;if(c0<0)c0=0;if(c1>COLS)c1=COLS;if(c0>=c1)return;
 int i0=8388608/z0,i1=8388608/z1;if(i0>65535)i0=65535;if(i1>65535)i1=65535;
 int d=s1-s0,di=((i1-i0)<<12)/d,U0=u0*i0,dU=(u1*i1-U0)/d,off=c0*16+8-s0;
 int iq=(i0<<12)+di*off,U=U0+dU*off;di<<=4;dU<<=4;
 int gy=groupY[s->group],y0=s->y0+gy,y1=s->y1+gy,k1=(y1*16-eyeQ)*69>>6,k0=(y0*16-eyeQ)*69>>6,th=s->th,tv=s->tv,mw=s->tw-1;const u8*px=D+s->px;
 for(int c=c0;c<c1;c++,iq+=di,U+=dU){int iz=iq>>12;if(iz<1)iz=1;u32 r=recip(iz);int u=(int)(((u64)(u32)(U<0?0:U)*r)>>28);if(u>mw)u=mw;
  int yt=56*64-((k1*iz)>>11),yb=56*64-((k0*iz)>>11);add(c,(yt+31)>>6,(yb+31)>>6,px+u*th,yt,(r*tv)>>8,iz,s->solid);}
}
// the underneath of a table, or the top of something flat
static u16 nr[COLS],fr[COLS];
IW void flat(const Flat*f){
 int X[4]={f->x0,f->x1,f->x1,f->x0},Z[4]={f->z0,f->z0,f->z1,f->z1},x[4],z[4];int any=0;
 for(int i=0;i<4;i++){int a=X[i]*16-cx,b=Z[i]*16-cz;z[i]=(a*fx+b*fz)>>12;x[i]=(a*rx+b*rz)>>12;any|=z[i]>=NEAR;}if(!any)return;
 int lo=COLS,hi=0;for(int c=0;c<COLS;c++){nr[c]=65535;fr[c]=0;}
 for(int i=0;i<4;i++){int j=(i+1)&3,x0=x[i],z0=z[i],x1=x[j],z1=z[j];if(z0<NEAR&&z1<NEAR)continue;
  if(z0<NEAR){int t=((NEAR-z0)<<12)/(z1-z0);x0+=((s64)(x1-x0)*t)>>12;z0=NEAR;}else if(z1<NEAR){int t=((NEAR-z1)<<12)/(z0-z1);x1+=((s64)(x0-x1)*t)>>12;z1=NEAR;}
  int s0=COLS*8+x0*F16/z0,s1=COLS*8+x1*F16/z1,back=0;if(s0>s1){int t=s0;s0=s1;s1=t;t=z0;z0=z1;z1=t;back=1;}
  int c0=(s0+7)>>4,c1=(s1+7)>>4;if(c0<0)c0=0;if(c1>COLS)c1=COLS;if(c0>=c1)continue;if(c0<lo)lo=c0;if(c1>hi)hi=c1;
  int i0=8388608/z0,i1=8388608/z1,di=((i1-i0)<<12)/(s1-s0),iq=(i0<<12)+di*(c0*16+8-s0);di<<=4;
  for(int c=c0;c<c1;c++,iq+=di){int iz=iq>>12;if(iz>65535)iz=65535;if(iz<1)iz=1;if(back)nr[c]=iz;else fr[c]=iz;}}
 for(int c=lo;c<hi;c++){if(!fr[c]||nr[c]<=fr[c])if(!fr[c])continue;int a=(top6(f->y,nr[c])+31)>>6,b=(top6(f->y,fr[c])+31)>>6;if(nr[c]==65535)a=f->y*16>eyeQ?0:112;
  if(a<b)add(c,a,b,D+f->px,0,0,fr[c],0);else add(c,b,a,D+f->px,0,0,fr[c],0);}
}
// something round. x, z, y in sixteenths; yaw 1024 to a turn; sy is 256 for as tall as it is
IW void round_(const Spr*s,int px,int py,int pz,int view,int sy,int scale){
 int a=px*16-cx,b=pz*16-cz,z=(a*fx+b*fz)>>12;if(z<NEAR+64)return;int x=(a*rx+b*rz)>>12,r=(s->r*scale)>>4;
 int s0=COLS*8+(x-r)*F16/z,s1=COLS*8+(x+r)*F16/z;if(s1<=0||s0>=COLS*16||s1<=s0)return;int c0=(s0+7)>>4,c1=(s1+7)>>4;if(c0<0)c0=0;if(c1>COLS)c1=COLS;if(c0>=c1)return;
 int iz=8388608/z;if(iz<1)iz=1;u32 rc=recip(iz);int y1=py+((s->y1*sy>>8)*scale>>8),y0=py+((s->y0*sy>>8)*scale>>8);int yt=top6(y1,iz),yb=top6(y0,iz);
 int dv=((rc*s->tv)>>8)*256/sy*256/scale,du=(s->tw<<16)/(s1-s0),u=du*(c0*16+8-s0);du<<=4;const u8*t=D+s->px+(view%s->n)*s->step;
 for(int c=c0;c<c1;c++,u+=du)add(c,(yt+31)>>6,(yb+31)>>6,t+(u>>16)*s->th,yt,dv,iz,0);
}
IW static void strip(u16*d,const u8*t,u32 v,s32 dv,int n){do{int c=t[v>>16];*d=c|c<<8;d+=120;v+=dv;}while(--n);}
IW static void holes(u16*d,const u8*t,u32 v,s32 dv,int n){do{int c=t[v>>16];if(c)*d=c|c<<8;d+=120;v+=dv;}while(--n);}
IW static void resolve(void){
 static u16 st[40];static u8 sb[40];
 for(int c=0;c<COLS;c++){int ct=112,n=0;u16*col=page+left+c;
  for(int i=head[c];i!=0xffff;i=hit[i].next){Hit*h=&hit[i];int b=h->y1<ct?h->y1:ct;if(h->y0>=b)continue;
   if(h->solid){strip(col+h->y0*120,h->t,h->v,h->dv,b-h->y0);ct=h->y0;}else if(n<40){st[n]=i;sb[n++]=b;}}
  while(n--){Hit*h=&hit[st[n]];holes(col+h->y0*120,h->t,h->v,h->dv,sb[n]-h->y0);}}
}
static struct{int z;const u8*t;}row[56];
IW static void ground(const Room*r){
 for(int y=0;y<56;y++){int a=XS[y],n=COLS-2*a;u16*d=page+left+y*120+a;do *d++=0x0101;while(--n);}
 for(int y=0;y<56;y++){int a=XS[y+56],n=COLS-2*a,z=row[y].z;const u8*t=row[y].t;u16*d=page+left+(y+56)*120+a;
  int ox=cx+((fx*z)>>12)-r->fx*16,oz=cz+((fz*z)>>12)-r->fz*16,k=(z*475)>>6;                    // a strip's worth, sideways
  int sx=(rx*k)>>14,sz=(rz*k)>>14;
  int m=(a*2-53);u32 u=(u32)(((s64)ox*r->su)>>8),v=(u32)(((s64)oz*r->sv)>>8);s32 du=((s64)sx*r->su)>>14,dv=((s64)sz*r->sv)>>14;u+=(du*m)>>1;v+=(dv*m)>>1;
  do{int c=t[((v>>8)&0xff00)|((u>>16)&0xff)];*d++=c|c<<8;u+=du;v+=dv;}while(--n);}
}
void rows(const Room*r){for(int y=0;y<56;y++){int z=(eyeQ*69*2)/(2*y+1);row[y].z=z;int l=0;if(r->out&&r->out<3)l=z<30*256?0:z<52*256?1:z<84*256?2:3;row[y].t=D+r->floor[l];}}
void setup(void){for(int i=1;i<4097;i++)rec[i]=0x1000000/i;}
extern void scene(void);
IW void eye(u16*pg,int side,const Room*r,int x,int z,int h){   // x, z in 256ths, h 1024 to a turn
 int a=(h+(side?-165:165))&1023;fx=SIN[a];fz=SIN[a+256];rx=-fz;rz=fx;cx=x;cz=z;page=pg+6*120;left=side?63:3;nhit=0;for(int c=0;c<COLS;c++)head[c]=0xffff;
 ground(r);
 if(r->out>1||r==&ROOM[2])for(int i=0;i<90;i++){int d=(STAR[i][0]-a)&1023;if(d>512)d-=1024;if(d>-110&&d<110){int cs=SIN[(d&1023)+256],sx=27-(SIN[d&1023]*35)/cs,y=55-STAR[i][1];if(sx>=0&&sx<COLS&&y>=YS[sx])page[left+sx+y*120]=0x0202;}}
 for(int i=0;i<r->nseg;i++)wall(&r->seg[i]);for(int i=0;i<r->nflat;i++)flat(&r->flat[i]);
 scene();resolve();
}
int hits_used(void){return nhit;}

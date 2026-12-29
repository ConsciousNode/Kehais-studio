#pragma once
typedef unsigned char u8;typedef signed char s8;typedef unsigned short u16;typedef short s16;typedef unsigned u32;typedef int s32;typedef long long s64;typedef unsigned long long u64;typedef volatile u16 vu16;typedef volatile u32 vu32;
typedef struct{s16 x0,z0,x1,z1,y0,y1;u16 tw,th,tv;u8 solid,group;u32 px;}Seg;            // a wall. 16 to a unit
typedef struct{u8 n;s16 r,y0,y1;u16 tw,th,tv,step;u32 px;}Spr;                              // something round, from n sides
typedef struct{s16 x0,z0,x1,z1,y;u32 px;}Flat;                                              // the underneath (or the top) of something
typedef struct{u8 id;float x,z,r,y,see;u8 box;float b[4];u8 hush,open,to[2];}Thing;
typedef struct{u8 k,an;s16 x,y,z;float yaw;s16 sc;}Ex;                                   // something in one of the newer places
#include "data.h"
typedef struct{const u16*pal;u8 out;u32 floor[4];s32 fx,fz,su,sv;const Seg*seg;u16 nseg;const Spr*spr;const Flat*flat;u16 nflat;const Thing*thing;u16 nthing;float start[3];u8 tune[5];float w,d,round,slow;u32 pad;const Ex*ex;u16 nex;}Room;
typedef struct{u32 thing[N_PIC],word[N_PIC],small[N_PIC],nothing,end[N_END+1],me[2],big,line;}Bank;
#ifndef DATA
extern const u8 D[];
extern const u32 FACE,FONT,DING,TANK,STEP,BONK,TITLE,THUMB[][2];extern const u16 UIPAL[],CPAL0[],CPAL1[],TPAL[],PITCH[];extern const u8 FW[],RING[],XS[],YS[];extern const s16 CANS[9][3],STAR[90][2],SIN[];extern const char*const SAYS[][2];extern const s16 PIC[];extern const Room ROOM[NR];extern const Bank BANK[2];
#endif
#define IW __attribute__((section(".iwram"),long_call,target("arm"),optimize("O3")))
#define EW __attribute__((section(".ewram")))
#define R16(a) (*(vu16*)(0x04000000+(a)))
#define R32(a) (*(vu32*)(0x04000000+(a)))

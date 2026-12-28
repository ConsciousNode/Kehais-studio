@ the front of the cartridge
.section .start,"ax"
.arm
.global _start
_start: b go
.space 156
.ascii "KEVINGOESOUT"      @ twelve letters exactly
.ascii "BKVE"
.ascii "CN"
.byte 0x96,0,0,0,0,0,0,0,0,0,0,0,0,0
.word 0
.align 2
go: mov r0,#0x12
 msr cpsr_c,r0
 ldr sp,=0x03007fa0
 mov r0,#0x1f
 msr cpsr_c,r0
 ldr sp,=0x03007e00
 ldr r0,=__iw_load
 ldr r1,=__iw_start
 ldr r2,=__iw_end
1: cmp r1,r2
 ldrlo r3,[r0],#4
 strlo r3,[r1],#4
 blo 1b
 ldr r1,=__bss_start
 ldr r2,=__bss_end
 mov r3,#0
2: cmp r1,r2
 strlo r3,[r1],#4
 blo 2b
 ldr r1,=0x02000000
 ldr r2,=__ew_end
3: cmp r1,r2
 strlo r3,[r1],#4
 blo 3b
 ldr r0,=main
 mov lr,pc
 bx r0
4: b 4b
.pool
.section .rodata
.align 2
.global D
D: .incbin "data.bin"
.align 2
.ascii "SRAM_V113\0\0\0"

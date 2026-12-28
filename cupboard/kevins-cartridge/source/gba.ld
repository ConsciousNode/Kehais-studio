ENTRY(_start)
MEMORY
{
 rom (rx) : ORIGIN = 0x08000000, LENGTH = 32M
 iw (rwx) : ORIGIN = 0x03000000, LENGTH = 30K
 ew (rwx) : ORIGIN = 0x02000000, LENGTH = 256K
}
SECTIONS
{
 .text : { KEEP(*(.start)) *(.text .text.* .glue_7 .glue_7t .vfp11_veneer .v4_bx) *(.rodata .rodata.*) . = ALIGN(4); } > rom
 .ARM.exidx : { *(.ARM.exidx*) } > rom
 .data : { __iw_start = .; *(.iwram .iwram.*) *(.data .data.*) . = ALIGN(4); __iw_end = .; } > iw AT > rom
 __iw_load = LOADADDR(.data);
 .bss (NOLOAD) : { . = ALIGN(4); __bss_start = .; *(.bss .bss.* COMMON) . = ALIGN(4); __bss_end = .; } > iw
 .ewram (NOLOAD) : { *(.ewram .ewram.*) . = ALIGN(4); __ew_end = .; } > ew
 /DISCARD/ : { *(.comment) }
}

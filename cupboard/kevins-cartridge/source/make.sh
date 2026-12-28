set -e
G="arm-none-eabi-gcc -mcpu=arm7tdmi -mthumb -mthumb-interwork -O2 -ffast-math -fno-math-errno -ffunction-sections -Wall -Wno-unused-function -Wno-misleading-indentation $1"
sed -i 's/#include "kevin.h"/#define DATA\n#include "kevin.h"/' data.c; sed -i '/^#define DATA$/{N;/#define DATA\n#define DATA/s/#define DATA\n//}' data.c
$G -c data.c -o /tmp/data.o; $G -c main.c -o /tmp/main.o; $G -c draw.c -o /tmp/draw.o; $G -c start.s -o /tmp/start.o
$G -nostartfiles -T gba.ld -Wl,--gc-sections /tmp/start.o /tmp/main.o /tmp/draw.o /tmp/data.o -lm -lc -lgcc -lnosys -o /tmp/k.elf 2>&1 | grep -i "error\|undefined\|overflow" || true
arm-none-eabi-objcopy -O binary /tmp/k.elf kevin-goes-out.gba
arm-none-eabi-size -A /tmp/k.elf | grep -E "text|data|bss|ewram"

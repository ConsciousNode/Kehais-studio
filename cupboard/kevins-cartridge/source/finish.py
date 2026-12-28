# the front of the cartridge: the bit every Game Boy Advance checks before it will start, put on by agb-gbafix
import subprocess
subprocess.run('agb-gbafix --title KEVINGOESOUT --gamecode BKVE --makercode CN /tmp/k.elf -o /tmp/f.gba',shell=True,check=True)
h=open('/tmp/f.gba','rb').read()[4:0xA0];r=bytearray(open('kevin-goes-out.gba','rb').read());r[4:0xA0]=h
r[0xBD]=(-0x19-sum(r[0xA0:0xBD]))&255
while len(r)%1024:r.append(255)
open('kevin-goes-out.gba','wb').write(r);print(len(r),bytes(r[0xA0:0xB2]),hex(r[0xBD]))

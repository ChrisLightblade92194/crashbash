# M8-A2 strada 3: 0x80097fac (voce 991), bnez v0,0x80098260 dopo andi v0,v0,0xc0.
# Ci arriva solo il ramo normale (Battle, Battle col cristallo, Adventure senza 0x40/0x80, dove 0xc0 vale 0).
# Senza il salto la Battle col cristallo entra nella fase 2 (cerimonia col vaso) come la Battle normale.
# Il delay slot (0x80097fb0, lui v0,0x800b) si esegue comunque, come prima.
.set noreorder
.set noat
nop

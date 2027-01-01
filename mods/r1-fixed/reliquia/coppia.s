# M8, reliquie in Battle: seguito di sfida_livello. Con t2 = bit ammessi (0x08 oro, 0x04 platino, mai insieme) e t6 = squadre
# (0x8005a680, 0 o 1) calcola t6 = 0x20 con l'oro, 0x28 con il platino, 0 senza reliquia o a squadre. sfida_or (sfida/sfida.s) lo accende
# nel modo. Così la reliquia vale solo per il giocatore 1 da solo contro tre CPU: con altri giocatori sfida_livello ha già tolto 0x0c.
# Il doppio di -t2 ha i bit 5 e 3 accesi con 0x04, il solo bit 5 con 0x08, nessuno dei due con 0, 0x40 e 0x80.
# Sede: EXE, blocco GetRCnt (0x8002e918-0x8002e948, 48 byte, usati 24) della riserva generale, provato pieno di break nello studio
# D3 di M8-A7 (prova-sedi-a7); equivalente PAL in pal-break-sedi (0x80031fd0). Fino al 2026-12-31, con la sola reliquia d'oro,
# stava in 16 byte a 0x80010344, ora di nuovo liberi.
.set noreorder
.set noat
.global reliquia_coppia
reliquia_coppia:
    subu  $t7, $zero, $t2
    sll   $t7, $t7, 1
    addiu $t6, $t6, -1                 # tutti i bit senza squadre, 0 a squadre
    and   $t6, $t6, $t7
    j     sfida_or
    andi  $t6, $t6, 0x0028

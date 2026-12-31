# M8, prova della reliquia d'oro: seguito di sfida_livello. Con t2 = bit ammessi e t4 = 0x01010100 senza squadre o 0x01010000 a squadre,
# calcola t6 = 0x20 se la reliquia (0x08) è ammessa e non ci sono squadre, altrimenti 0. sfida_or (sfida/sfida.s) lo accende nel modo.
# Così la reliquia vale solo per il giocatore 1 da solo contro tre CPU: con altri giocatori sfida_livello ha già tolto 0x08.
# Sede: EXE, coda di FUN_800102f8 dopo regola/regolaTab.s (0x80010344-0x80010354, 16 byte, pieno); blocco provato pieno di
# break in prova-sedi-regole.
.set noreorder
.set noat
.global reliquia_coppia
reliquia_coppia:
    sll   $t6, $t2, 5                  # 0x08 al bit 8; 0x40 e 0x80 vanno ai bit 11 e 12, spenti in t4
    and   $t6, $t6, $t4
    j     sfida_or
    srl   $t6, $t6, 3                  # 0x20 o 0

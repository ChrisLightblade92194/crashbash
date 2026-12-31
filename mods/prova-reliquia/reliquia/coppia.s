# M8, prova della reliquia d'oro: seguito di sfida_livello. Con la Battle a squadre (parola 0x8005a680 in t6, 0 o 1) toglie la
# reliquia (0x20) dai bit ammessi: vale solo per il giocatore 1 da solo contro tre CPU. Gli altri bit passano intatti.
# Sede: EXE, coda di FUN_800102f8 dopo regola/regolaTab.s (0x80010344-0x80010354, 16 byte, pieno); blocco provato pieno di
# break in prova-sedi-regole. Con questi 16 byte la sede è piena.
.set noreorder
.set noat
.global reliquia_coppia
reliquia_coppia:
    sll   $t6, $t6, 5
    nor   $t6, $t6, $zero
    j     sfida_or
    and   $t2, $t2, $t6

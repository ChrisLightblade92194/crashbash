# M8, prova della reliquia d'oro: seguito di spareggio/scelta.s, la parte di r1-fixed/spareggio/scelta.s sullo spareggio.
# Scrive spareggio_bit a ogni conferma: 1 con START (0x0008) senza SELECT (0x0001) su Jungle Bash (livello 0), altrimenti 0.
# Arriva con t0 = %hi(sfida_bit) << 16 (spareggio_bit è due byte dopo), t1 non zero se c'è già una scelta, t2 = arena
# evidenziata e t3 = tasti tenuti del giocatore 1. Prosegue in regola_scelta come r1-fixed.
# Sede: EXE, blocco SsSepClose (0x8003918c-0x800391b0, 36 byte, usati 28) della riserva generale, provato pieno di break nello
# studio D3 di M8-A7 (prova-sedi-a7).
.set noreorder
.set noat

.global sfida_spareggio_start
sfida_spareggio_start:
    andi  $t3, $t3, 0x0009             # START e SELECT
    xori  $t3, $t3, 0x0008             # 0 solo con START senza SELECT
    or    $t3, $t3, $t2                # e solo a Jungle Bash (livello 0)
    sltiu $t3, $t3, 1                  # spareggio_bit: 1 o 0
    sb    $t3, %lo(spareggio_bit)($t0)
    j     regola_scelta                # varianti di regolamento, poi sfida_suono2
    or    $t1, $t1, $t3

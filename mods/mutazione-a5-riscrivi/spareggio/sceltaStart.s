# MUTAZIONE di controllo: M8-A5 fase 2, spareggio/sceltaStart.s scrive spareggio_bit solo quando vale 1 (una conferma senza START non lo spegne). Due istruzioni in più, 36 byte su 36. Voce a5f2-ritorno-freddo (V5c), atteso 1.
# M8, reliquie in Battle: seguito di spareggio/scelta.s. Scrive sfida_bit con la reliquia scelta, poi fa lo spareggio di M8-A5 con START
# tenuto a Jungle Bash (fase 2 della scheda docs/superpowers/plans/2026-12-11-m8-a5-scheda.md, D6; fino al 2026-12-31 stava tutto in scelta.s).
# Scrive spareggio_bit a ogni conferma: 1 con START (0x0008) senza SELECT (0x0001) su Jungle Bash (livello 0), altrimenti 0.
# Arriva con t0 = %hi(sfida_bit) << 16 (spareggio_bit è due byte dopo), t1 = mezza parola di sfida_bit e alta_bit (non zero se c'è
# già una scelta), t2 = arena evidenziata e t3 = tasti tenuti del giocatore 1. Prosegue in regola_scelta.
# Sede: EXE, blocco SsSepClose (0x8003918c-0x800391b0, 36 byte, usati 32) della riserva generale, provato pieno di break nello
# studio D3 di M8-A7 (prova-sedi-a7).
.set noreorder
.set noat

.global sfida_spareggio_start
sfida_spareggio_start:
    sb    $t1, %lo(sfida_bit)($t0)     # il byte basso di t1 era già sfida_bit, più 0x08 o 0x04
    andi  $t3, $t3, 0x0009             # START e SELECT
    xori  $t3, $t3, 0x0008             # 0 solo con START senza SELECT
    or    $t3, $t3, $t2                # e solo a Jungle Bash (livello 0)
    sltiu $t3, $t3, 1                  # spareggio_bit: 1 o 0
    beq   $t3, $zero, regola_scelta    # MUTAZIONE: con 0 spareggio_bit resta com'era
    or    $t1, $t1, $t3                # delay slot
    j     regola_scelta                # varianti di regolamento, poi sfida_suono2
    sb    $t3, %lo(spareggio_bit)($t0)

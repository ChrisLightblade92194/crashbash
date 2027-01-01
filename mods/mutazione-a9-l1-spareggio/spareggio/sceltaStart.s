# MUTAZIONE di controllo: M8-A9, mappa vecchia dello spareggio: spareggio/sceltaStart.s con L1 senza SELECT. Voce a9-l1-jungle-freddo (ISO della mutazione), atteso 1.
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
    andi  $t3, $t3, 0x0401             # MUTAZIONE: L1 e SELECT
    xori  $t3, $t3, 0x0400             # MUTAZIONE: L1
    or    $t3, $t3, $t2                # e solo a Jungle Bash (livello 0)
    sltiu $t3, $t3, 1                  # spareggio_bit: 1 o 0
    sb    $t3, %lo(spareggio_bit)($t0)
    j     regola_scelta                # varianti di regolamento, poi sfida_suono2
    or    $t1, $t1, $t3

# MUTAZIONE di controllo: M8-A5 fase 2 (mappa di A9), spareggio/sceltaStart.s con START sempre tenuto e SELECT mai (tasti letti = 0x0008). Voci a5f2-jungle-freddo (V5a) e a5f2-ritorno-freddo (V5c), atteso 1.
# M8, reliquia d'oro in Battle: seguito di spareggio/scelta.s, spareggio di M8-A5 con START tenuto a Jungle Bash (fase 2 della scheda
# docs/superpowers/plans/2026-12-11-m8-a5-scheda.md, D6; fino al 2026-12-31 stava tutto in scelta.s).
# Scrive spareggio_bit a ogni conferma: 1 con START (0x0008) senza SELECT (0x0001) su Jungle Bash (livello 0), altrimenti 0.
# Arriva con t0 = %hi(sfida_bit) << 16 (spareggio_bit è due byte dopo), t1 non zero se c'è già una scelta, t2 = arena
# evidenziata e t3 = tasti tenuti del giocatore 1. Prosegue in regola_scelta.
# Sede: EXE, blocco SsSepClose (0x8003918c-0x800391b0, 36 byte, usati 28) della riserva generale, provato pieno di break nello
# studio D3 di M8-A7 (prova-sedi-a7).
.set noreorder
.set noat

.global sfida_spareggio_start
sfida_spareggio_start:
    addiu $t3, $zero, 0x0008           # MUTAZIONE: START sempre tenuto, SELECT mai
    xori  $t3, $t3, 0x0008             # 0 solo con START senza SELECT
    or    $t3, $t3, $t2                # e solo a Jungle Bash (livello 0)
    sltiu $t3, $t3, 1                  # spareggio_bit: 1 o 0
    sb    $t3, %lo(spareggio_bit)($t0)
    j     regola_scelta                # varianti di regolamento, poi sfida_suono2
    or    $t1, $t1, $t3

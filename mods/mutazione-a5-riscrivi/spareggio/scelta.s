# MUTAZIONE di controllo: M8-A5 fase 2, spareggio/scelta.s scrive spareggio_bit solo quando vale 1 (una conferma senza L1 non lo spegne). Stesso numero di istruzioni. Voce a5f2-ritorno-freddo (V5c), atteso 1.
# M8-A5, fase 2: scelta dello spareggio con L1 tenuto alla conferma di Jungle Bash in CHOOSE LEVEL (D6 della scheda
# docs/superpowers/plans/2026-12-11-m8-a5-scheda.md, §1.1 e addendum «Fase 2 dopo A6 e A7»).
# Arriva da sfida_suono (sfida/sfidaSuono.s) con t1 = 1 se alta_bit o sfida_bit è acceso e t2 = arena evidenziata.
# Scrive spareggio_bit (sfida/sfida.s) a ogni conferma: 1 con L1 (0x0400) senza R1 (0x0800) su Jungle Bash (livello 0),
# altrimenti 0. Con R1 e L1 insieme vince R1 (Jungle alta di A6). Con spareggio_bit acceso suona 0x396 come A4 e A6
# (sfida/sfidaSuono2.s).
# Sede: EXE, blocco SpuIsInAllocateArea (0x80041f6c-0x80041f98, 44 byte, pieno) della riserva generale, provato pieno di
# break nello studio D3 di M8-A7 (prova-sedi-a7, suite base 16/16); equivalente PAL in pal-break-sedi.
# Usa solo t0-t4.
.set noreorder
.set noat

.global sfida_spareggio
sfida_spareggio:
    lui   $t0, 0x8005
    lw    $t3, 0x137c($t0)             # tasti tenuti, giocatore 1
    sltiu $t4, $t2, 1                  # 1 a Jungle Bash (livello 0)
    andi  $t3, $t3, 0x0c00             # L1 e R1
    xori  $t3, $t3, 0x0400
    sltiu $t3, $t3, 1                  # 1 solo con L1 senza R1
    and   $t3, $t3, $t4                # spareggio_bit: 1 o 0
    beq   $t3, $zero, sfida_suono2     # MUTAZIONE: con 0 spareggio_bit resta com'era
    lui   $t0, %hi(spareggio_bit)
    j     sfida_suono2
    sb    $t3, %lo(spareggio_bit)($t0)

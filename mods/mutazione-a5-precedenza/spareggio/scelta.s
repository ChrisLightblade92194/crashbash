# MUTAZIONE di controllo: M8-A5 fase 2, spareggio/scelta.s: L1 vince su R1 (maschera 0x0400). Voce a5f2-r1-l1-freddo, atteso 1.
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
    andi  $t3, $t3, 0x0400             # MUTAZIONE: solo L1, R1 ignorato
    xori  $t3, $t3, 0x0400
    sltiu $t3, $t3, 1                  # 1 solo con L1 senza R1
    and   $t3, $t3, $t4                # spareggio_bit: 1 o 0
    lui   $t0, %hi(spareggio_bit)
    sb    $t3, %lo(spareggio_bit)($t0)
    j     sfida_suono2
    or    $t1, $t1, $t3

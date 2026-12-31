# MUTAZIONE di controllo: M8-A9, mappa vecchia dello spareggio: spareggio/scelta.s con L1 senza SELECT. Voce a9-l1-jungle-freddo (ISO della mutazione), atteso 1.
# M8-A5, fase 2: scelta dello spareggio con START tenuto (dal 2026-12-31; prima L2 e L1) alla conferma di Jungle Bash in CHOOSE LEVEL
# (D6 della scheda docs/superpowers/plans/2026-12-11-m8-a5-scheda.md, §1.1 e addendum «Fase 2 dopo A6 e A7»).
# Arriva da sfida_suono_fine (sfida/sfida.s) con t1 non zero se alta_bit o sfida_bit è acceso e t2 = arena evidenziata.
# Scrive spareggio_bit (sfida/sfida.s) a ogni conferma: 1 con START (0x0008) senza SELECT (0x0001) su Jungle Bash (livello 0),
# altrimenti 0. Con SELECT e START insieme vince SELECT (Jungle alta di A6). Mappa dei tasti decisa il
# 2026-12-31 (docs/notes/m8-tasti-assegnazioni.md); L2 e R2 non hanno effetto. Con spareggio_bit acceso suona 0x396 come A4 e A6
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
    andi  $t3, $t3, 0x0401             # MUTAZIONE: L1 e SELECT
    xori  $t3, $t3, 0x0400             # MUTAZIONE: L1
    sltiu $t3, $t3, 1                  # 1 solo con START senza SELECT
    and   $t3, $t3, $t4                # spareggio_bit: 1 o 0
    lui   $t0, %hi(spareggio_bit)
    sb    $t3, %lo(spareggio_bit)($t0)
    j     regola_scelta                # varianti di regolamento (regola/regolaScelta.s), poi sfida_suono2
    or    $t1, $t1, $t3

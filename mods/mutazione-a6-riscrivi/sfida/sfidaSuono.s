# MUTAZIONE di controllo: M8-A6, sfida/sfidaSuono.s: la conferma senza R1 non spegne alta_bit (salta la scrittura se t1 = 0; con t1 = 1 scrive t4 = 1). Stesso numero di istruzioni, stesso %hi di sfida_bit. Voci a6-ripensamento e a7-ripensamento, atteso 1.
# M8-A4: suono della scelta col quadrato, seguito della conferma (sfida/conferma.s), poi la schermata seguente.
# M8-A6: scrive anche alta_bit (Jungle Bash alta, alta/alta.s). Con t1 = tasti tenuti del giocatore 1 e t2 = arena:
#   sfida_bit = 0x80 con quadrato (0x8000) e Beach Ball (15), altrimenti 0;
#   alta_bit  = 1    con R1 (0x800) e Jungle Bash (0) o, da M8-A7, Drain Bash (3) o, da M8-A8, Snow Bash (2), altrimenti 0.
#   Guardia di M8-A8 (D2): livello < 4 e livello != 1, cioè {0, 2, 3}, nelle stesse 4 istruzioni (0 byte in più).
# M8-A5: continua in sfida_spareggio (spareggio/scelta.s), che scrive spareggio_bit (L1 su Jungle Bash) e passa a
# sfida_suono2.
# Ogni conferma riscrive i due byte. Se uno dei due è acceso suona 0x396, lo stesso dello sblocco col cerchio
# (sblocco/sblocco.s), con gli stessi argomenti; il proprietario l'ha scelto il 2026-12-10. Gli argomenti 5 e 6 vanno
# nell'area delle uscite della cornice di FUN_800b6e0c, che la funzione scrive per i suoi suoni (0x800b7090: sw zero, 20(sp)).
# Uscita: ra = 0x800b70a0 (ritorno originale dopo la chiamata a 0x800b7098), poi la funzione originale 0x800b5410.
# Sede (M8-A7): due blocchi della riserva generale provati pieni di break nello studio D3 (suite base 16/16):
# questa prima parte in _spu_FsetPCR (0x8004018c-0x800401d8, 76 byte, pieno), il resto in sfida/sfidaSuono2.s
# (SsSeqStop, 0x80038f8c-0x80038fb4, 40 byte, pieno). Prima stava in SsUtKeyOnV, ora tutto di alta/alta.s.
# Usa solo t0-t4, a0, a2 (a1 e a3 da sfida/conferma.s).
.set noreorder
.set noat

.global sfida_suono
sfida_suono:
    andi  $t3, $t1, 0x8000             # quadrato
    xori  $t4, $t2, 15
    sltiu $t4, $t4, 1                  # 1 solo a Beach Ball
    sltu  $t3, $zero, $t3
    and   $t3, $t3, $t4
    sll   $t3, $t3, 7                  # sfida_bit: 0x80 o 0
    andi  $t1, $t1, 0x0800             # R1
    sltu  $t1, $zero, $t1
    sltiu $t4, $t2, 4                  # 1 ai livelli 0-3 di Crate Crush
    xori  $t0, $t2, 1
    sltu  $t0, $zero, $t0              # 1 se non è Space Bash (livello 1)
    and   $t4, $t4, $t0                # M8-A8: Jungle (0), Snow (2) e Drain (3)
    and   $t1, $t1, $t4                # alta_bit: 1 o 0
    lui   $t0, %hi(sfida_bit)
    sb    $t3, %lo(sfida_bit)($t0)
    beq   $t1, $zero, sfida_spareggio  # MUTAZIONE: senza R1 alta_bit resta com'era
    or    $t1, $t1, $t3                # suono come la mod
    j     sfida_spareggio
    sb    $t4, %lo(alta_bit)($t0)      # t4 = 1 qui (alta_bit 1); stesso %hi di sfida_bit

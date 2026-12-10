# M8-A4: suono della scelta col quadrato, seguito della conferma (sfida/conferma.s), poi la schermata seguente.
# Scrive sfida_bit (0x80 con t1 != 0, quadrato tenuto, e t2 == 0, Beach Ball; altrimenti 0) e in quel caso suona 0x396, lo stesso dello sblocco col cerchio (sblocco/sblocco.s),
# con gli stessi argomenti; il proprietario l'ha scelto il 2026-12-10. Gli argomenti 5 e 6 vanno nell'area delle uscite
# della cornice di FUN_800b6e0c, che la funzione scrive per i suoi suoni (0x800b7090: sw zero, 20(sp)).
# Uscita: ra = 0x800b70a0 (ritorno originale dopo la chiamata a 0x800b7098), poi la funzione originale 0x800b5410.
# Sede: EXE, coda del blocco CdReadBreak dopo skin/skin.s (0x800346bc-0x800346f8, 60 byte; usati 56 nella versione del ciclo 1 di review), blocco provato in L5.
.set noreorder
.set noat

.global sfida_suono
sfida_suono:
    beq   $t2, $zero, sfida_suono_bit  # Beach Ball: t1 resta (0x80 col quadrato)
    lui   $t0, %hi(sfida_bit)
    addu  $t1, $zero, $zero            # altre arene: nessuna sfida
sfida_suono_bit:
    sb    $t1, %lo(sfida_bit)($t0)     # M8-A4 ciclo 1: sfida_bit solo con quadrato e Beach Ball
    beq   $t1, $zero, sfida_suono_fine
    addiu $a0, $zero, 0x396            # delay slot: 0x800b5410 non ha argomenti
    addu  $a2, $zero, $zero
    addiu $t0, $zero, 0x1e00
    sw    $t0, 16($sp)
    jal   0x80022660                   # suono (a1 = 0 e a3 = 0x1000 da sfida/conferma.s)
    sw    $zero, 20($sp)
sfida_suono_fine:
    lui   $ra, 0x800b
    j     0x800b5410                   # schermata seguente, come l'originale
    ori   $ra, $ra, 0x70a0             # ritorno in FUN_800b6e0c dopo il delay slot di 0x800b7098

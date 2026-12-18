# M8-A7: seconda parte di sfida_suono (sfida/sfidaSuono.s): suono 0x396 se alta_bit o sfida_bit è acceso (t1; da M8-A5,
# arrivando da spareggio/scelta.s, anche spareggio_bit), poi
# la schermata seguente. Sede: EXE, blocco SsSeqStop (0x80038f8c-0x80038fb4, 40 byte, pieno; studio D3).
.set noreorder
.set noat

.global sfida_suono2
sfida_suono2:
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

# MUTAZIONE di controllo: M8-A6, sfida/sfidaSuono.s: la conferma senza R1 non spegne alta_bit (or col valore di prima). Un'istruzione in più: alta/alta.s a 0x80036ee4, fine a 0x80036fd0. Voci a6-ripensamento e a6-ritorno, atteso 1.
# M8-A4: suono della scelta col quadrato, seguito della conferma (sfida/conferma.s), poi la schermata seguente.
# M8-A6: scrive anche alta_bit (Jungle Bash alta, alta/alta.s). Con t1 = tasti tenuti del giocatore 1 e t2 = arena:
#   sfida_bit = 0x80 con quadrato (0x8000) e Beach Ball (15), altrimenti 0;
#   alta_bit  = 1    con R1 (0x800) e Jungle Bash (0), altrimenti 0.
# Ogni conferma riscrive i due byte. Se uno dei due è acceso suona 0x396, lo stesso dello sblocco col cerchio
# (sblocco/sblocco.s), con gli stessi argomenti; il proprietario l'ha scelto il 2026-12-10. Gli argomenti 5 e 6 vanno
# nell'area delle uscite della cornice di FUN_800b6e0c, che la funzione scrive per i suoi suoni (0x800b7090: sw zero, 20(sp)).
# Uscita: ra = 0x800b70a0 (ritorno originale dopo la chiamata a 0x800b7098), poi la funzione originale 0x800b5410.
# Sede: EXE, blocco SsUtKeyOnV (0x80036e7c-0x80036fd0, 340 byte, provato in L5, riservato a B-002 non riprodotto),
# seguito da alta/alta.s. Usa solo t0-t4, a0, a2 (a1 e a3 da sfida/conferma.s).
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
    sltiu $t4, $t2, 1                  # 1 solo a Jungle Bash
    and   $t1, $t1, $t4                # alta_bit: 1 o 0
    lui   $t0, %hi(sfida_bit)
    sb    $t3, %lo(sfida_bit)($t0)
    lbu   $t4, %lo(alta_bit)($t0)      # MUTAZIONE: valore di prima (stesso %hi di sfida_bit)
    or    $t3, $t1, $t3                # suono come la mod
    or    $t1, $t1, $t4                # MUTAZIONE: non spegne mai
    sb    $t1, %lo(alta_bit)($t0)
    beq   $t3, $zero, sfida_suono_fine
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

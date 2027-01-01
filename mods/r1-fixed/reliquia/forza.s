# M8, reliquia d'oro in Battle: forza delle CPU (FUN_80086918, voce 991), sul posto, 0x80086958-0x80086994 (15 parole).
# L'originale sceglie la riga della Battle appena il bit 0 di _minigameMode (v1) è acceso. Qui la sceglie solo con
# (modo & 0x21) = 1: con 0x21 il codice prosegue fino al ramo della reliquia d'oro (0x800869e8) e prende i valori
# dell'Adventure. Con ogni altro modo il risultato è quello di prima (0x41 e 0x81 restano Battle).
# Con 0x29 (platino) lo stesso ramo arriva al controllo originale del bit 0x08 (0x80086a3c) e prende la riga del platino.
# Il posto per la xori viene dal nop dopo la lbu del ramo 0x100, ora occupato dalla lw che stava sotto.
.set noreorder
.set noat
    beqz  $v0, . + 0x34                # 0x8008698c
    andi  $v0, $v1, 0x21
    lh    $v0, 52($t1)                 # ramo 0x100, come l'originale
    nop
    addu  $v0, $v0, $t1
    lbu   $a1, 171($v0)
    lw    $v1, -9988($t3)
    sb    $a1, 155($t0)
    sll   $v0, $a1, 1
    addu  $v0, $v0, $v1
    lhu   $v0, 0($v0)
    j     0x800869dc
    sh    $t6, 4($a2)
    xori  $v0, $v0, 1                  # 0x8008698c: 0 solo in Battle senza reliquia
    bnez  $v0, . + 0x28                # 0x800869b8

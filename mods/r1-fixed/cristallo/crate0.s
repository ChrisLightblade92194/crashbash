# M8-A10: Jungle Bash (livello 0), bersaglio della palla di fuoco. L'originale mira al giocatore 1, o a uno dei primi due a squadre.
# Regola del cristallo in Battle, decisione del proprietario del 2026-12-27: uguale per tutti gli umani. Nota
# docs/notes/m8-a10-cristallo-in-battle.md §F1.4. In Adventure il comportamento e le chiamate al generatore casuale
# (0x80015590) restano quelli originali.
# In Battle: sorteggio fra gli umani (i primi posti, quanti ne dice 0x8005a63a) finché ne esce uno vivo; dopo 64 tentativi
# va al controllo originale, che spegne la palla. In Adventure (bit 2 del modo): sorteggio fra squadre + 1 (da soli 1, che non
# consuma numeri casuali), poi il compagno, come l'originale.
# Sede: modulo 728, sul posto, 0x800b9280-0x800b92e4 (25 parole). Entra con v0 = 0x80060000; esce con a2 = bersaglio, a 0x800b9324
# se è vivo, altrimenti a 0x800b92e4.
.set noreorder
.set noat
    addiu $t0, $v0, -0x59ec            # 0x8005a614
    lhu   $t1, 0x32($t0)               # _minigameMode
    lw    $t2, 0x6c($t0)               # squadre
    andi  $t1, $t1, 4                  # Adventure
    bnez  $t1, 1f
    addiu $t3, $t2, 1                  # delay slot: Adventure
    lbu   $t3, 0x26($t0)               # umani
    li    $t4, 64
1:  jal   0x80015590                   # usa solo a0-a3, v0 e v1
    move  $a0, $t3
    move  $a2, $v0
    li    $a0, 0x6c
    multu $v0, $a0
    mflo  $v1
    lui   $a1, 0x800a
    addu  $v1, $v1, $a1
    lhu   $v1, -0x2aa2($v1)            # flag del giocatore (0x8009d55e + 0x6c * a2)
    addiu $t4, $t4, -1
    andi  $v1, $v1, 0xfa00             # eliminato
    beqz  $v1, . + 0x58                # vivo: 0x800b9324
    nop
    bnez  $t1, 2f                      # Adventure: un solo tentativo, poi il compagno
    xor   $a2, $a2, $t2
    bgtz  $t4, 1b
    nop
2:

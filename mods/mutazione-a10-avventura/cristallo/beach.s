# MUTAZIONE di controllo: M8-A10, cristallo/beach.s e cristallo/dash.s usano la regola di Battle anche in Adventure. Voci a10-beach-avventura e a10-dash-avventura, atteso 1.
# M8-A10: Beach Ball (livello 15), scudi. L'originale segue una tabella di 18 turni che dà lo scudo solo agli avversari: mai al giocatore 1,
# e a squadre solo agli ultimi due. Da soli o in coppia contro le CPU resta così, è la sfida del cristallo. In Battle con due o più umani,
# ognuno per sé, lo scudo va a uno dei quattro posti a caso, altrimenti il giocatore 1 sarebbe l'unico umano a non riceverlo.
# Decisioni del proprietario del 2026-12-27 e del 2026-12-29. Nota docs/notes/m8-a10-cristallo-in-battle.md §F1.4 e §F1.14.
# Si sorteggia se (modo & 5) + squadre < umani: Battle 1, coppia 2, Adventure almeno 4. In Adventure il comportamento e le chiamate al
# generatore casuale (0x80015590) restano quelli originali.
# Sede: modulo 724, sul posto, 0x800bc3c4-0x800bc41c (22 parole). Entra con a1 = 0x8005a614; esce con a0 = posto.
.set noreorder
.set noat
    lui   $v1, 0x800c
    lw    $v0, 0x1c74($v1)             # turno, 0-17
    lw    $a3, 0x6c($a1)               # squadre
    addiu $v0, $v0, 1
    sltiu $at, $v0, 18
    subu  $at, $zero, $at
    and   $v0, $v0, $at
    sll   $a0, $v0, 1
    addu  $a0, $a0, $v1
    lhu   $a2, 0x32($a1)               # _minigameMode
    beqz  $a3, 1f
    lbu   $at, 0x26($a1)               # delay slot: umani
    addiu $a0, $a0, 0x24               # tabella a squadre (0x800c1a20)
1:  andi  $a2, $a2, 1                  # MUTAZIONE: era 5
    addu  $a2, $a2, $a3
    lhu   $a0, 0x19fc($a0)             # tabella ognuno per sé (0x800c19fc)
    sltu  $at, $a2, $at
    beqz  $at, 2f                      # posto della tabella
    sw    $v0, 0x1c74($v1)             # delay slot
    jal   0x80015590
    li    $a0, 4
    move  $a0, $v0
2:

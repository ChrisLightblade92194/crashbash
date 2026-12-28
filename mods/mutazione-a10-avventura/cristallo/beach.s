# MUTAZIONE di controllo: M8-A10, cristallo/beach.s e cristallo/dash.s usano la regola di Battle anche in Adventure. Voci a10-beach-avventura e a10-dash-avventura, atteso 1.
# M8-A10: Beach Ball (livello 15), scudi. L'originale segue una tabella di 18 turni che non dà mai lo scudo al giocatore 1 (a squadre
# solo agli ultimi due). Qui in Battle, anche a squadre, lo scudo va a uno dei quattro posti a caso.
# Regola del cristallo in Battle, decisione del proprietario del 2026-12-27: uguale per tutti gli umani. Nota
# docs/notes/m8-a10-cristallo-in-battle.md §F1.4. In Adventure il comportamento e le chiamate al generatore casuale
# (0x80015590) restano quelli originali.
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
    sw    $v0, 0x1c74($v1)
    sll   $v0, $v0, 1
    addu  $v1, $v1, $v0
    lhu   $a2, 0x32($a1)               # _minigameMode
    beqz  $a3, 1f
    addiu $v1, $v1, 0x19fc             # tabella ognuno per sé (0x800c19fc)
    addiu $v1, $v1, 0x24               # tabella a squadre (0x800c1a20)
1:  lhu   $a0, 0($v1)
    andi  $a2, $a2, 4                  # Adventure: posto della tabella
    nop                                # MUTAZIONE
    nop
    nop
    jal   0x80015590
    li    $a0, 4
    move  $a0, $v0
2:

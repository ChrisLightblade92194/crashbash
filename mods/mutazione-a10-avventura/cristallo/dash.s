# MUTAZIONE di controllo: M8-A10, cristallo/beach.s e cristallo/dash.s usano la regola di Battle anche in Adventure. Voci a10-beach-avventura e a10-dash-avventura, atteso 1.
# M8-A10: Crash Dash, livello 26, bersaglio della creatura. L'originale estrae da 0 a 3 e, se esce una CPU, passa al posto seguente:
# con due umani ne sceglieva uno 3 volte su 4. Qui in Battle estrae fra gli umani (i primi posti, quanti ne dice 0x8005a63a).
# Regola del cristallo in Battle, decisione del proprietario del 2026-12-27: uguale per tutti gli umani. Nota
# docs/notes/m8-a10-cristallo-in-battle.md §F1.4. In Adventure il comportamento e le chiamate al generatore casuale
# (0x80015590) restano quelli originali.
# In Adventure estrae da 0 a 3 e una CPU diventa il giocatore 1: con gli umani ai primi posti è il risultato del giro originale.
# Sede: modulo 723, sul posto, 0x800c40e0-0x800c4124 (17 parole). Entra con s1 = stato della creatura; s0 è libero.
.set noreorder
.set noat
    lui   $s0, 0x8006
    lhu   $v1, -0x59ba($s0)            # _minigameMode
    li    $a0, 4
    andi  $v1, $v1, 4                  # Adventure
    nop                                # MUTAZIONE
    li    $v0, 1                       # delay slot
    lbu   $a0, -0x59c6($s0)            # umani
1:  jal   0x80015590
    sw    $v0, 0xc($s1)
    addu  $v1, $s0, $v0
    lbu   $v1, -0x5990($v1)            # flag CPU
    nop
    beqz  $v1, 2f
    nop
    move  $v0, $zero
2:  sw    $v0, 0x24($s1)               # bersaglio
    nop

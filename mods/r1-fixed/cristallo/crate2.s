# M8-A10: Snow Bash (livello 2), scarpe scivolose. L'originale le dà al giocatore 1 (a squadre ai primi due), qui a ogni umano.
# Regola del cristallo in Battle, decisione del proprietario del 2026-12-27: uguale per tutti gli umani. Nota
# docs/notes/m8-a10-cristallo-in-battle.md §F1.4. In Adventure il comportamento e le chiamate al generatore casuale
# (0x80015590) restano quelli originali.
# Sede: modulo 728, sul posto, 0x800bb314-0x800bb334 (8 parole). Entra con a0 = giocatore, t0 = 0x8005a614.
.set noreorder
.set noat
    addu  $v0, $t0, $a0
    lbu   $v0, 0x5c($v0)               # flag CPU
    nop
    bnez  $v0, . + 0x24                # CPU: 0x800bb344
    nop
    nop
    nop
    nop

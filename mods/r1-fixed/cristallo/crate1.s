# M8-A10: Crate Crush, livello 1, miccia corta della TNT. L'originale la dà al giocatore 1 (a squadre ai primi due), qui a ogni umano.
# Regola del cristallo in Battle, decisione del proprietario del 2026-12-27: uguale per tutti gli umani. Nota
# docs/notes/m8-a10-cristallo-in-battle.md §F1.4. In Adventure il comportamento e le chiamate al generatore casuale
# (0x80015590) restano quelli originali.
# Sede: modulo 728, sul posto, 0x800bdde0-0x800bde04 (9 parole). Entra con v1 = chi ha la cassa (-1 nessuno), a0 = 0x8005a614.
.set noreorder
.set noat
    nop
    bltz  $v1, . + 0x34                # nessuno: 0x800bde18
    addu  $v0, $a0, $v1
    lbu   $v0, 0x5c($v0)               # flag CPU
    nop
    bnez  $v0, . + 0x24                # CPU: 0x800bde18
    nop
    nop
    nop

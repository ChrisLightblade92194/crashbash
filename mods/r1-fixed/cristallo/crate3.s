# M8-A10: Drain Bash (livello 3), cassa speciale letale. L'originale vale per il giocatore 1 (a squadre i primi due), qui per ogni umano.
# Regola del cristallo in Battle, decisione del proprietario del 2026-12-27: uguale per tutti gli umani. Nota
# docs/notes/m8-a10-cristallo-in-battle.md §F1.4. In Adventure il comportamento e le chiamate al generatore casuale
# (0x80015590) restano quelli originali.
# Sede: modulo 728, sul posto, 0x800bcdf0-0x800bce14 (9 parole). Entra con a3 = chi colpisce (-1 nessuno), v1 = 0x8005a614.
.set noreorder
.set noat
    nop
    bltz  $a3, . + 0x64                # nessuno: 0x800bce58
    move  $a1, $s2
    addu  $v0, $v1, $a3
    lbu   $v0, 0x5c($v0)               # flag CPU
    nop
    bnez  $v0, . + 0x50                # CPU: 0x800bce58
    li    $v0, 1
    nop

# MUTAZIONE di controllo: M8 varianti di regolamento, regola/regolaTab.s e regolaApplica.s con le due varianti tolte il 2026-12-27 (Il colpo migliore, livello 11; Niente appigli, livelli 18-21). Voci regole-colpo-mutazione e regole-appigli-mutazione, atteso 1.
# M8, varianti di regolamento, lotti 3 e 4: tabella dei livelli e fiamma di Keg Kaboom.
# Nota docs/notes/m8-varianti-regolamento.md §9 e §10.
# Sede: EXE, FUN_800102f8 (0x800102f8-0x80010354, 92 byte, usati 76), riserva generale; prova dei break in prova-sedi-regole.
.set noreorder
.set noat

# Per livello, 0-41: posto dell'elenco in regola_voci (regola/regolaApplica.s, che controlla questi numeri), in parole;
# 0 = nessuna variante. La leggono regola_applica (con limite) e regola_scelta (arene 0-32).
.global regola_tab
regola_tab:
    .byte 0                            # 0 Jungle Bash
    .byte 5                            # 1 Space Bash: TNT letale
    .byte 10                           # 2 Snow Bash: Solo calci
    .fill 8, 1, 0                      # 3-10
    .byte 33                           # MUTAZIONE: 11
    .fill 2, 1, 0                      # 12-13
    .fill 4, 1, 24                     # 14-17 Ballistix: Raffica
    .fill 4, 1, 30                     # MUTAZIONE: 18-21 Niente appigli
    .byte 0                            # 22
    .fill 4, 1, 15                     # 23-26 Crash Dash: Sprint
    .byte 0                            # 27 Ring Ding
    .byte 21                           # 28 Dragon Drop: La gemma pesa
    .byte 18                           # 29 Mallet Mash: Terremoto
    .byte 27                           # 30 Keg Kaboom: Fiamme che bruciano
    .fill 11, 1, 0                     # 31-41
    .balign 4

# Modulo 716: al posto dell'istruzione 0x800b834c (sw v1,0(v0)), a ogni passo di ogni fiamma, con s2 = oggetto della fiamma.
# Rifa' l'istruzione tolta, poi colpisce chi è entro RAGGIO, tranne il proprietario della miccia (scelta del proprietario del
# progetto, 2026-12-30): 0x800bb010(x, z, escluso, raggio), con s1+44 = proprietario. Conserva s0-s6; da 0x800b8350 la funzione ricarica ra.
.set RAGGIO, 128
.global regola_fiamma
regola_fiamma:
    sw    $v1, 0($v0)
    lw    $a0, 16($s2)
    lw    $a1, 24($s2)
    lw    $a2, 44($s1)
    jal   0x800bb010
    addiu $a3, $zero, RAGGIO
    j     0x800b8350
    nop

# MUTAZIONE di controllo: M8-A6, nessun controllo dell'arena: sfida/sfidaSuono.s accende alta_bit su ogni livello e alta/alta.s applica il primo descrittore (Jungle) a ogni record. Voce a6-altra-arena, atteso 1.
# M8-A6: Jungle Bash alta in Battle, scelta con R1 alla conferma in CHOOSE LEVEL (scheda
# docs/superpowers/plans/2026-12-13-m8-a6-scheda.md, strada C). Geometria di M8-A3 (docs/notes/m8-a3-variante-jungle.md).
# M8-A7: anche Drain Bash alta (scheda docs/superpowers/plans/2026-12-15-m8-a7-scheda.md). La regola diventa parametrica:
# un descrittore per arena in alta_arene (qui sotto) dà record del ModelType, righe delle mesh e quattro parametri.
# Arriva da alta/hookRegistra.s a 0x8001e018 (callback di fine lettura 0x8001dff8), con a0 = .mdl appena letto dal
# disco e v1 = record del ModelType. Solo se alta_bit è acceso, v1 è il record di un descrittore e il modo è Battle
# (_minigameMode & 7 == 1), alza sul posto le mesh delle righe del descriptor:
#   - vertici (x, yf, zf), yf = -y e zf = -z nel file: se yf < 0, zf >= -zcam e (zf > -zfar o |x| > xlat o
#     yf <= -yalto), yf diventa -floor((8y + 2) / 5), uguale a round(1,6 y) di A3 (8y/5 non finisce mai in ,5);
#   - limiti y (+2, +8), centro y (+14) e raggio (+18) della mesh: valori della riga.
# La voce è appena letta dal disco, quindi non serve una guardia contro la doppia applicazione.
# Poi riesegue l'istruzione sostituita (lw s1, 0(s0)) e torna nella funzione originale.
# Registri: t0-t9 e, per i parametri, a1-a3 e v0. Al ritorno a 0x8001e020 la funzione riscrive a0 e usa solo s0, s1,
# sp e ra (disassemblato di 0x8001dff8-0x8001e050, evidenze m8/a7): a1-a3 e v0 sono morti; a0 e v1 restano intatti.
# Sede: EXE, blocco SsUtKeyOnV (0x80036e7c-0x80036fd0, 340 byte, provato in L5), da solo dopo lo spostamento di
# sfida/sfidaSuono.s (M8-A7); le righe stanno in alta/tabella.s (Jungle) e alta/tabellaDrain.s (Drain).
.set noreorder
.set noat

.global alta_prepara
alta_prepara:
    lui   $t0, %hi(alta_bit)
    lbu   $t0, %lo(alta_bit)($t0)
    lui   $t7, %hi(alta_arene)
    beq   $t0, $zero, alta_fine
    addiu $t7, $t7, %lo(alta_arene)
alta_cerca:
    lw    $t0, 0($t7)                  # record del ModelType dell'arena, 0 a fine elenco
    lui   $t2, 0x8006
    beq   $zero, $zero, alta_trovata   # MUTAZIONE: qualunque modello
    lhu   $t2, -0x59ba($t2)            # _minigameMode (0x8005a646)
    bne   $t0, $zero, alta_cerca
    addiu $t7, $t7, 20                 # descrittore seguente
    j     0x8001e020                   # nessuna arena alta per questo record
    lw    $s1, 0($s0)                  # seconda istruzione originale
alta_trovata:
    addiu $t3, $zero, 1
    andi  $t2, $t2, 0x7
    bne   $t2, $t3, alta_fine          # solo Battle
    lw    $t9, 4($t7)                  # righe delle mesh
    lhu   $t8, 8($t7)                  # numero delle righe
    lh    $a1, 10($t7)                 # -zcam
    lh    $a2, 12($t7)                 # -zfar
    lh    $a3, 14($t7)                 # xlat
    lh    $v0, 16($t7)                 # -yalto
    addiu $t7, $zero, 5
alta_mesh:
    lhu   $t0, 0($t9)                  # posizione dei limiti nel .mdl
    lhu   $t1, 2($t9)                  # numero dei vertici
    addu  $t0, $a0, $t0
    lh    $t2, 4($t9)
    lh    $t3, 6($t9)
    sh    $t2, 2($t0)                  # yf massimo
    sh    $t3, 8($t0)                  # yf minimo
    lh    $t2, 8($t9)
    lh    $t3, 10($t9)
    sh    $t2, 14($t0)                 # centro y della sfera
    sh    $t3, 18($t0)                 # raggio
    addiu $t0, $t0, 20                 # primo vertice (x, yf, zf, attributo: 8 byte)
alta_vertice:
    lh    $t2, 2($t0)                  # yf
    lh    $t4, 4($t0)                  # zf
    bgez  $t2, alta_dopo               # y <= 0: pavimento o sotto
    lh    $t3, 0($t0)                  # x
    slt   $t5, $t4, $a1
    bne   $t5, $zero, alta_dopo        # z > zcam: lato della camera
    slt   $t5, $a2, $t4
    bne   $t5, $zero, alta_alza        # z < zfar: oltre il fondo del pavimento
    nop
    bgez  $t3, alta_x
    nop
    subu  $t3, $zero, $t3
alta_x:
    slt   $t5, $a3, $t3
    bne   $t5, $zero, alta_alza        # |x| > xlat: fuori dal pavimento
    slt   $t5, $v0, $t2
    bne   $t5, $zero, alta_dopo        # y < yalto sopra il pavimento: resta
    nop
alta_alza:
    sll   $t5, $t2, 3
    subu  $t5, $zero, $t5
    addiu $t5, $t5, 2                  # 8y + 2 (positivo)
    div   $zero, $t5, $t7          # istruzione nuda: divisore 5, niente controllo
    mflo  $t5
    subu  $t5, $zero, $t5
    sh    $t5, 2($t0)
alta_dopo:
    addiu $t1, $t1, -1
    bne   $t1, $zero, alta_vertice
    addiu $t0, $t0, 8
    addiu $t8, $t8, -1
    bne   $t8, $zero, alta_mesh
    addiu $t9, $t9, 12
alta_fine:
    j     0x8001e020                   # dopo le due istruzioni sostituite
    lw    $s1, 0($s0)                  # seconda istruzione originale

# Descrittori (20 byte): record del ModelType, righe, numero delle righe, -zcam, -zfar, xlat, -yalto, riempimento.
# Regola nelle coordinate del mondo: y > 0 e z <= zcam e (z < zfar o |x| > xlat o y >= yalto). Le sentinelle s16
# 32767 spengono una condizione. Valori misurati nella scheda A7 (§1) e controllati da tools/tests/test_a7_trasforma.py.
.balign 4
.global alta_arene
alta_arene:
    .word 0x80053234, alta_tabella                 # Jungle Bash, ModelType 36 (voce 715)
    .half 4, -3203, 1142, 2164, -900, 0
    .word 0x80053314, alta_tabella_drain           # Drain Bash, ModelType 40 (voce 703)
    .half 6, -2000, 32767, 32767, -1, 0
    .word 0                                        # fine elenco

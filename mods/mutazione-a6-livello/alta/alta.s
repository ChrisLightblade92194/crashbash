# MUTAZIONE di controllo: M8-A6, nessun controllo dell'arena: sfida/sfidaSuono.s senza il livello 0 e alta/alta.s senza il ModelType 36. Voce a6-altra-arena, atteso 1 (ciascun controllo da solo basta a fermare la trasformazione su un'altra arena).
# M8-A6: Jungle Bash alta in Battle, scelta con R1 alla conferma in CHOOSE LEVEL (scheda
# docs/superpowers/plans/2026-12-13-m8-a6-scheda.md, strada C). Geometria di M8-A3 (docs/notes/m8-a3-variante-jungle.md).
# Arriva da alta/hookRegistra.s a 0x8001e018 (callback di fine lettura 0x8001dff8), con a0 = .mdl appena letto dal
# disco e v1 = record del ModelType. Solo se alta_bit è acceso, il ModelType è il 36 (0x80053234, solo livello 0, colonna
# normale) e il modo è Battle (_minigameMode & 7 == 1), alza sul posto le mesh 0, 2, 6 e 10:
#   - vertici (x, yf, zf), yf = -y e zf = -z nel file: se yf < 0, zf >= -3203 e (zf > 1142 o |x| > 2164 o
#     yf <= -900), yf diventa -floor((8y + 2) / 5), uguale a round(1,6 y) di A3 (8y/5 non finisce mai in ,5);
#   - limiti y (+2, +8), centro y (+14) e raggio (+18) della mesh: valori di A3 dalla tabella.
# La voce è appena letta dal disco, quindi non serve una guardia contro la doppia applicazione.
# Poi riesegue l'istruzione sostituita (lw s1, 0(s0)) e torna nella funzione originale.
# Sede: EXE, blocco SsUtKeyOnV dopo sfida/sfidaSuono.s, fino a 0x80036fcc (4 byte liberi fino a 0x80036fd0); la
# tabella sta in alta/tabella.s. Usa solo t0-t9; a0, a1 e v1 restano intatti.
.set noreorder
.set noat

.global alta_prepara
alta_prepara:
    lui   $t0, %hi(alta_bit)
    lbu   $t0, %lo(alta_bit)($t0)
    lui   $t1, 0x8005
    beq   $t0, $zero, alta_fine
    addiu $t1, $t1, 0x3234             # record del ModelType 36 (0x80053234)
    nop                                # MUTAZIONE: qualunque modello
    lui   $t2, 0x8006
    lhu   $t2, -0x59ba($t2)            # _minigameMode (0x8005a646)
    addiu $t3, $zero, 1
    andi  $t2, $t2, 0x7
    bne   $t2, $t3, alta_fine          # solo Battle
    lui   $t9, %hi(alta_tabella)
    addiu $t9, $t9, %lo(alta_tabella)
    addiu $t8, $zero, 4                # quattro mesh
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
    slti  $t5, $t4, -3203
    bne   $t5, $zero, alta_dopo        # z > 3203: lato della camera
    slti  $t5, $t4, 1143
    beq   $t5, $zero, alta_alza        # z < -1142: oltre il fondo del pavimento
    nop
    bgez  $t3, alta_x
    nop
    subu  $t3, $zero, $t3
alta_x:
    slti  $t5, $t3, 2165
    beq   $t5, $zero, alta_alza        # |x| > 2164: fuori dal pavimento
    slti  $t5, $t2, -899
    beq   $t5, $zero, alta_dopo        # y < 900 sopra il pavimento: resta
    nop
alta_alza:
    sll   $t5, $t2, 3
    addiu $t6, $zero, 2
    subu  $t5, $t6, $t5                # 8y + 2 (positivo)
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

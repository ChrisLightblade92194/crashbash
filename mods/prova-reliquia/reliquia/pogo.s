# M8, prova della reliquia d'oro: Pogo Painter (voce 725), sul posto, 0x800b41a4-0x800b41b8 (5 parole).
# In Battle e nel Tournament FUN_800b40f0 dà agli umani il secondo valore della Battle (16). Con la reliquia in Battle (0x21) deve
# restare quello dell'oro, già scritto dal motore: il ciclo si salta. Arriva con v1 = _minigameMode.
.set noreorder
.set noat
    andi  $v0, $v1, 0x23
    addiu $v0, $v0, -1
    sltiu $v0, $v0, 3                  # 1 in Battle o Tournament senza reliquia
    beqz  $v0, . + 0x68                # 0x800b4218
    nop

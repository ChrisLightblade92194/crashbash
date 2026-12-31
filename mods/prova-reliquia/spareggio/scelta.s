# M8, prova della reliquia d'oro: al posto di r1-fixed/spareggio/scelta.s (stessa sede, 44 byte).
# L2 tenuto da solo (senza R2, L1 e R1) alla conferma di Jungle Bash in CHOOSE LEVEL accende 0x20 in sfida_bit: sfida_livello lo porta
# in _minigameMode, che in Battle diventa 0x21 (reliquia d'oro). In questa prova lo spareggio a croce non si sceglie: spareggio_bit
# resta 0. Con R2 e L2 insieme vince R2, con L1 o R1 vincono la gemma e il cristallo, come in r1-fixed.
# Arriva da sfida_suono_fine (sfida/sfida.s) con t1 = mezza parola di sfida_bit e alta_bit appena scritta e t2 = arena evidenziata.
.set noreorder
.set noat

.global sfida_spareggio
sfida_spareggio:
    lui   $t0, 0x8005
    lw    $t3, 0x137c($t0)             # tasti tenuti, giocatore 1
    lui   $t4, %hi(sfida_bit)
    andi  $t3, $t3, 0x0f00             # L2, R2, L1 e R1
    xori  $t3, $t3, 0x0100             # 0 solo con L2
    or    $t3, $t3, $t2                # e solo a Jungle Bash (livello 0)
    sltiu $t3, $t3, 1
    sll   $t3, $t3, 5                  # 0x20 reliquia d'oro
    or    $t1, $t1, $t3
    j     regola_scelta                # varianti di regolamento (nessuna a Jungle Bash), poi sfida_suono2
    sb    $t1, %lo(sfida_bit)($t4)     # il byte basso di t1 era già sfida_bit

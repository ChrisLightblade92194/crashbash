# M8, prova della reliquia d'oro: al posto di r1-fixed/spareggio/scelta.s (stessa sede, 44 byte, pieno).
# L2 tenuto da solo (senza R2, L1 e R1) alla conferma in CHOOSE LEVEL, con il posto 2 alla CPU, accende 0x08 in sfida_bit.
# A ogni frame sfida_livello (sfida/livello.s) lo porta nel modo come 0x20 (reliquia d'oro in Battle, 0x21) solo se la tabella
# ammette l'arena e il giocatore 1 è da solo contro tre CPU. In questa prova lo spareggio a croce non si sceglie: spareggio_bit
# resta 0. Con R2 e L2 insieme vince R2, con L1 o R1 vincono la gemma e il cristallo, come in r1-fixed.
# Arriva da sfida_suono_fine (sfida/sfida.s) con t0 = %hi(sfida_bit) << 16 e t1 = mezza parola di sfida_bit e alta_bit appena scritta.
.set noreorder
.set noat

.global sfida_spareggio
sfida_spareggio:
    lui   $t4, 0x8005
    lui   $t5, 0x8006
    lw    $t3, 0x137c($t4)             # tasti tenuti, giocatore 1
    lbu   $t5, -0x598f($t5)            # flag CPU del posto 2 (0x8005a671)
    andi  $t3, $t3, 0x0f00             # L2, R2, L1 e R1
    xori  $t3, $t3, 0x0100             # 0 solo con L2
    sltu  $t3, $t3, $t5                # 1 solo con L2 da solo e il posto 2 alla CPU
    sll   $t3, $t3, 3                  # 0x08 reliquia d'oro
    or    $t1, $t1, $t3
    j     regola_scelta                # varianti di regolamento, poi sfida_suono2
    sb    $t1, %lo(sfida_bit)($t0)     # il byte basso di t1 era già sfida_bit

# MUTAZIONE di controllo: M8 reliquia d'oro, spareggio/scelta.s con L2 senza effetto. Voce reliquia-l2-jungle-freddo, atteso 0.
# M8: scelta della reliquia d'oro (L2) e, nel seguito, dello spareggio (START) alla conferma di CHOOSE LEVEL. Tasti del 2026-12-31
# (docs/notes/m8-tasti-assegnazioni.md); progetto in docs/notes/m8-reliquie-fattibilita.md. Prima qui stava tutto lo spareggio di M8-A5.
# L2 tenuto senza R2, L1 e R1 alla conferma in CHOOSE LEVEL, con il posto 2 alla CPU, accende 0x08 in sfida_bit.
# A ogni frame sfida_livello (sfida/livello.s) lo porta nel modo come 0x20 (reliquia d'oro in Battle, 0x21) solo se la tabella
# ammette l'arena e il giocatore 1 è da solo contro tre CPU. Con L1 o R1 vincono la gemma e il cristallo. Con R2 (riservato al
# platino, senza effetto) insieme a L2 la reliquia non parte. SELECT e START si sommano alla reliquia, come alla gemma.
# Lo spareggio con START si calcola nel seguito, spareggio/sceltaStart.s, perché qui non c'è più spazio.
# Arriva da sfida_suono_fine (sfida/sfida.s) con t0 = %hi(sfida_bit) << 16 e t1 = mezza parola di sfida_bit e alta_bit appena scritta.
# Sede: EXE, blocco SpuIsInAllocateArea (0x80041f6c-0x80041f98, 44 byte, pieno) della riserva generale, provato pieno di
# break nello studio D3 di M8-A7 (prova-sedi-a7, suite base 16/16); equivalente PAL in pal-break-sedi.
# Usa t3-t5 e aggiorna t1; t0 e t2 passano al seguito.
.set noreorder
.set noat

.global sfida_spareggio
sfida_spareggio:
    lui   $t4, 0x8005
    lui   $t5, 0x8006
    lw    $t3, 0x137c($t4)             # tasti tenuti, giocatore 1
    lbu   $t5, -0x598f($t5)            # flag CPU del posto 2 (0x8005a671)
    andi  $t4, $t3, 0x0f00             # L2, R2, L1 e R1
    xori  $t4, $t4, 0x0100             # 0 solo con L2
    sltu  $t4, $t4, $t5                # 1 solo con L2 e il posto 2 alla CPU
    addu  $t4, $zero, $zero            # MUTAZIONE: L2 non sceglie niente
    or    $t1, $t1, $t4
    j     sfida_spareggio_start        # spareggio/sceltaStart.s
    sb    $t1, %lo(sfida_bit)($t0)     # il byte basso di t1 era già sfida_bit

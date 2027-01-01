# MUTAZIONE di controllo: M8 reliquia di platino, spareggio/scelta.s con R2 senza effetto e L2 invariato. Voce platino-r2-jungle-freddo, atteso 0.
# M8: scelta della reliquia d'oro (L2) o di platino (R2) e, nel seguito, dello spareggio (START) alla conferma di CHOOSE LEVEL.
# Tasti in docs/notes/m8-tasti-assegnazioni.md; progetto in docs/notes/m8-reliquie-fattibilita.md. Prima qui stava tutto lo spareggio di M8-A5.
# Alla conferma in CHOOSE LEVEL, con il posto 2 alla CPU e senza L1 e R1: L2 senza R2 accende 0x08 in sfida_bit (oro), R2 senza L2
# accende 0x04 (platino). L2 e R2 insieme non danno nessuna reliquia. A ogni frame sfida_livello (sfida/livello.s) e reliquia_coppia
# (reliquia/coppia.s) li portano nel modo come 0x20 (0x21) e 0x28 (0x29) solo se la tabella ammette l'arena e il giocatore 1 è da
# solo contro tre CPU. Con L1 o R1 vincono la gemma e il cristallo. SELECT e START si sommano alla reliquia, come alla gemma.
# I quattro tasti (bit 8-11) diventano un numero da 0 a 15 che sposta a destra 16 (0 se il posto 2 è umano): con 1 (L2) resta 0x08,
# con 2 (R2) resta 0x04, con ogni altro numero i bit 0x0c restano spenti.
# Lo spareggio con START e la scrittura di sfida_bit stanno nel seguito, spareggio/sceltaStart.s, perché qui non c'è più spazio.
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
    srl   $t4, $t4, 8                  # 1 solo L2, 2 solo R2
    sll   $t5, $t5, 4                  # 16 con il posto 2 alla CPU
    srlv  $t4, $t5, $t4
    andi  $t4, $t4, 0x0008             # MUTAZIONE: R2 non sceglie niente, resta solo l'oro (L2)
    j     sfida_spareggio_start        # spareggio/sceltaStart.s
    or    $t1, $t1, $t4

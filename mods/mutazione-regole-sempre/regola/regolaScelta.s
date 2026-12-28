# MUTAZIONE di controllo: M8 varianti di regolamento, regola/regolaScelta.s accende la variante anche senza quadrato. Voce regole-senza-quadrato-freddo, atteso 1.
# M8, varianti di regolamento, lotto 1: scelta col quadrato tenuto alla conferma di CHOOSE LEVEL in Battle.
# Nota docs/notes/m8-varianti-regolamento.md §2.2; decisioni del proprietario del 2026-12-26.
# Arriva da sfida_spareggio (spareggio/scelta.s) con t1 non zero se c'è già una scelta e t2 = arena evidenziata (0-32).
# Con il quadrato (0x8000) senza L1 e senza R1 (M8-A10: con la gemma o il cristallo la variante resta spenta, anche se la sfida
# non è ammessa), su un'arena che ha una variante in regola_tab (regola/regolaApplica.s), accende il bit 0 di sfida_bit
# (0x8003d9c8). sfida_suono_fine (sfida/sfida.s) riscrive quel byte a ogni conferma, prima di qui: senza quadrato il bit
# resta spento. sfida_livello scarta il bit 0; ripeti.s lo salva e lo rimette con la mezza parola, quindi SELECT ripete la
# variante; la partita casuale azzera la parola.
# Sede: EXE, blocco SetDrawOffset (0x8002fb74-0x8002fbb4, 64 byte, pieno) della riserva generale, provato pieno di break
# nello studio D3 di M8-A7. Usa solo t0-t4.
.set noreorder
.set noat

.global regola_scelta
regola_scelta:
    lui   $t0, 0x8005
    lw    $t3, 0x137c($t0)             # tasti tenuti, giocatore 1
    lui   $t0, %hi(regola_tab)
    addu  $t0, $t0, $t2
    lbu   $t4, %lo(regola_tab)($t0)    # 0 = arena senza variante
    andi  $t3, $t3, 0x8c00             # quadrato, L1 e R1
    xori  $t3, $t3, 0x8000             # 0 solo col quadrato e senza L1 e R1 (M8-A10)
    nop                                # MUTAZIONE: niente controllo del tasto
    sltu  $t4, $zero, $t4              # 1 se l'arena ha una variante
    lui   $t0, %hi(sfida_bit)
    lbu   $t3, %lo(sfida_bit)($t0)
    or    $t1, $t1, $t4                # suono 0x396 in sfida_suono2
    or    $t3, $t3, $t4
    sb    $t3, %lo(sfida_bit)($t0)
regola_scelta_fine:
    j     sfida_suono2                 # sfida/sfidaSuono2.s
    nop

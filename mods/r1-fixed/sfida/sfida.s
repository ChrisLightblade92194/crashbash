# M8, reliquie in Battle (0x21 oro, 0x29 platino, docs/notes/m8-reliquie-fattibilita.md): sfida_or accende anche la reliquia (t6 da reliquia/coppia.s) nelle
# due parole che erano nop; sfida_bit vale 0x08 con l'oro scelto e 0x04 con il platino. Gli indirizzi dei dati non cambiano.
# M8-A2: regola Crystal (bit 0x80 di _minigameMode, 0x8005a646) in Battle, solo a Beach Ball (livello 15).
# M8-A4: portata in r1-fixed; sfida_bit parte da 0 e lo scrive sfida/conferma.s alla conferma di CHOOSE LEVEL; la partita
# casuale lo azzera.
# M8-A9: anche la regola Gem (bit 0x40) sui 23 livelli simmetrici (maschera 0x77BC3DEF, D1 della scheda
# docs/superpowers/plans/2026-12-24-m8-a9-scheda.md); il cristallo passa a R1 e la gemma va su L1 (sfida/sfidaSuono.s).
# Sede: EXE, primi 84 byte di MatrixNormal (0x8003d98c-0x8003d9e0), liberati togliendo l'opzione R10 e riservati a M8-A1;
# da 0x8003d9e0 c'è boss/avvio.s. sfida_bit (0x8003d9c8), alta_bit (0x8003d9c9) e spareggio_bit (0x8003d9ca) restano a
# indirizzi fissi, scritti anche dagli scenari di tools/equiv_scenari: il codice prima dei dati occupa sempre 60 byte.
# Aggancio: ingresso di FrontEnd_CheckLeave (0x8008efd4, voce 991), sfida/hookCheckLeave.s; finisce in spareggio_riga
# (spareggio/riga.s) e poi in ripeti_hook (ripeti/ripeti.s), che riesegue la seconda istruzione sostituita.
# Fuori da Battle riscrive il valore letto. In Battle spegne 0x80, 0x40, 0x20 e 0x08 e accende i bit di sfida_bit validi per il
# livello scelto (0x8009e5dc) e per i giocatori (M8-A10, tabella in sfida/ammissione.s). Il controllo sta in
# sfida_livello (sfida/livello.s), perché qui non c'è più spazio.
# Usa t0-t3 e, in sfida_livello e reliquia/coppia.s, t4-t7, che spareggio_riga e ripeti_hook riscrivono prima di leggerli.
.set noreorder
.set noat
.global sfida_accendi
sfida_accendi:
    lui   $t0, 0x8006
    lhu   $t1, -0x59ba($t0)            # _minigameMode (0x8005a646)
    lui   $t3, 0x800a
    andi  $t2, $t1, 0x7
    addiu $t2, $t2, -1
    bne   $t2, $zero, sfida_fine       # solo Battle
    lhu   $t3, -0x1a24($t3)            # livello scelto (0x8009e5dc)
    lui   $t2, %hi(sfida_bit)
    j     sfida_livello                # M8-A9: bit validi per il livello (sfida/livello.s), poi sfida_or
    lbu   $t2, %lo(sfida_bit)($t2)     # 0x80 cristallo, 0x40 gemma, 0 nessuna sfida
.global sfida_or
sfida_or:
    or    $t1, $t1, $t6                # reliquia: 0x20 oro, 0x28 platino o 0
    andi  $t2, $t2, 0xc0               # i bit 0x08 e 0x04 di sfida_bit non arrivano al modo
    or    $t1, $t1, $t2                # t1 senza 0x80, 0x40, 0x20 e 0x08, t2 col solo bit valido
.global sfida_fine
sfida_fine:
    j     spareggio_riga               # M8-A5: riga 0 della _levelTable (spareggio/riga.s), poi ripeti_hook
    sh    $t1, -0x59ba($t0)            # fuori da Battle riscrive il valore letto
.balign 4                              # ripeti/ripeti.s legge sfida_bit e alta_bit come mezza parola (D5 di A7) e, da
                                       # M8-A5, riscrive la parola intera; la partita casuale la azzera
.global sfida_bit
sfida_bit:
    .byte 0x00                         # M8-A4: 0 all'accensione; 0x80 cristallo con R1, 0x40 gemma con L1 (sfida/sfidaSuono.s), 0x08 oro con L2 e 0x04 platino con R2 (spareggio/scelta.s)
.global alta_bit
alta_bit:
    .byte 0x00                         # M8-A6/A7/A8: 1 con SELECT (prima R2 e R1) alla conferma di Jungle, Snow o Drain Bash
                                       # (sfida/sfidaSuono.s), letto da alta/alta.s; indirizzo 0x8003d9c9 scritto anche da
                                       # tools/equiv_scenari/a7-suite-drain.json, a7-collisioni-drain.json, a8-suite-snow.json
                                       # e a8-collisioni-snow.json; nella stessa mezza parola di sfida_bit, che la partita
                                       # casuale azzera insieme
.global spareggio_bit
spareggio_bit:
    .byte 0x00                         # M8-A5: 1 con START senza SELECT (prima L2 e L1) alla conferma di Jungle Bash
                                       # (spareggio/sceltaStart.s), letto da spareggio/riga.s; 0x8003d9ca, nella parola di
                                       # sfida_bit: SELECT (ripeti) e la partita casuale lo azzerano (D1b di A5)
    .balign 4
# M8-A9: coda di sfida_suono (sfida/sfidaSuono.s), nei 20 byte fra i dati e boss/avvio.s (0x8003d9cc-0x8003d9e0).
# Arriva con t3 = bit di alta_bit al bit 8 (ancora da isolare) e t4 = sfida_bit. Scrive sfida_bit e alta_bit con una
# sola mezza parola e passa t1 = la stessa mezza parola (non zero se c'è una scelta) a sfida_spareggio.
.global sfida_suono_fine
sfida_suono_fine:
    andi  $t3, $t3, 0x0100             # alta_bit al byte alto della mezza parola
    or    $t1, $t4, $t3
    lui   $t0, %hi(sfida_bit)
    j     sfida_spareggio              # M8-A5: spareggio/scelta.s, poi sfida/sfidaSuono2.s
    sh    $t1, %lo(sfida_bit)($t0)     # sfida_bit (0x8003d9c8) e alta_bit (0x8003d9c9)

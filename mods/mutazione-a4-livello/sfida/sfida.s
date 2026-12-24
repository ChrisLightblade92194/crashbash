# MUTAZIONE di controllo: M8-A4, sfida/sfida.s senza il controllo del livello 15. Voce a4-boss-mutazione, atteso 1.
# M8-A2: regola Crystal (bit 0x80 di _minigameMode, 0x8005a646) in Battle, solo a Beach Ball (livello 15).
# M8-A4: portata in r1-fixed; sfida_bit parte da 0 e lo scrive sfida/conferma.s alla conferma di CHOOSE LEVEL
# (0x80 col quadrato tenuto, scheda docs/superpowers/plans/2026-12-10-m8-a4-scheda.md); la partita casuale lo azzera.
# Listato di M8-A1 (docs/notes/m8-a1-stima-crystal.md §3) con il controllo del livello «uguale a 15»
# al posto di «livelli 0-3» (scheda docs/superpowers/plans/2026-12-08-m8-a2-scheda.md).
# Sede: EXE, primi 84 byte di MatrixNormal (0x8003d98c-0x8003d9e0), liberati togliendo l'opzione R10;
# il blocco occupa 64 byte, fino a 0x8003d9cc.
# Aggancio: ingresso di FrontEnd_CheckLeave (0x8008efd4, voce 991), sfida/hookCheckLeave.s; finisce in
# ripeti_hook (ripeti/ripeti.s di r1-fixed), che riesegue la seconda istruzione sostituita.
# Usa solo t0-t3, come ripeti_hook. Fuori da Battle riscrive il valore letto; in Battle spegne 0x80 e 0x40
# e accende sfida_bit solo se il livello scelto (0x8009e5dc) è 15.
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
    lbu   $t2, %lo(sfida_bit)($t2)     # 0x80 cristallo (A2), 0x40 gemma, 0 nessuna sfida
    xori  $t3, $t3, 15                 # solo Beach Ball
    nop                                # MUTAZIONE: senza il controllo del livello
    andi  $t1, $t1, 0xff3f             # delay slot: spegne cristallo e gemma su entrambi i rami
    or    $t1, $t1, $t2
sfida_fine:
    j     spareggio_riga               # M8-A5: riga 0 della _levelTable (spareggio/riga.s), poi ripeti_hook
    sh    $t1, -0x59ba($t0)            # fuori da Battle riscrive il valore letto

.balign 4                              # ripeti/ripeti.s legge sfida_bit e alta_bit come mezza parola (D5 di A7) e, da
                                       # M8-A5, riscrive la parola intera; la partita casuale la azzera
.global sfida_bit
sfida_bit:
    .byte 0x00                         # M8-A4: 0 all'accensione, nessuna sfida finché il quadrato non la sceglie

.global alta_bit
alta_bit:
    .byte 0x00                         # M8-A6/A7/A8: 1 con R1 alla conferma di Jungle, Snow o Drain Bash (sfida/sfidaSuono.s), letto da alta/alta.s;
                                       # indirizzo 0x8003d9c9 scritto anche da tools/equiv_scenari/a7-suite-drain.json, a7-collisioni-drain.json,
                                       # a8-suite-snow.json e a8-collisioni-snow.json
                                       # nella stessa mezza parola di sfida_bit, che la partita casuale azzera insieme

.global spareggio_bit
spareggio_bit:
    .byte 0x00                         # M8-A5: 1 con L1 senza R1 alla conferma di Jungle Bash (spareggio/scelta.s), letto da
                                       # spareggio/riga.s; 0x8003d9ca, nella parola di sfida_bit: SELECT (ripeti) e la
                                       # partita casuale lo azzerano (D1b: SELECT ripete Jungle Bash normale)
    .balign 4

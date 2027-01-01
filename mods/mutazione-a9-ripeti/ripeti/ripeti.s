# MUTAZIONE di controllo: M8-A9, ripeti/ripeti.s ripete la partita senza gemma: dopo ripeti_ripr azzera la parola di sfida_bit al posto di riscriverla dalla configurazione, quindi sfida_accendi spegne 0x40. Controllo della sonda uscitaC-gemma (nessuna voce: nell'originale SELECT non ripete): partita ripetuta con _minigameMode 0x0001, con r1-fixed 0x0041.
# M8, reliquie in Battle (0x21 oro, 0x29 platino, docs/notes/m8-reliquie-fattibilita.md): maschera 0x17, che spegne anche le reliquie (0x20 e 0x28).
# M3-L9 (R9) SELECT su SELECT GAME TYPE ripete l'ultima partita Battle.
# Sede: EXE, blocco LoadImage2 + StoreImage2 (0x80031484-0x8003165c, mai chiamate).
# Hook: ingresso di FrontEnd_CheckLeave (0x8008efd4, voce 991), chiamata a ogni frame della schermata di gioco.
#   - nel front-end (_levelID 0x28, da M8-A8 anche 0x29), se il modo chiede l'uscita (bit 0x8000) con 0x8008 e tipo Battle, copia il
#     blocco di configurazione 0x8005a644-0x8005a684 e il prossimo livello (0x8009e5dc) in ripeti_dati;
#   - nel front-end, se il modo non chiede l'uscita, su SELECT GAME TYPE e senza cambio di schermata in corso
#     (_engineScreens.next e _frontEndScreens.next nulli), SELECT riscrive il blocco (che porta il modo a 0x8008)
#     e il prossimo livello se la configurazione è valida.
# M3-L15: la configurazione comprende anche le skin scelte (skin_scelta di skin/skin.s, una parola).
# RC3: e gli umani evidenziati (0x8005a63a, un byte). Il triangolo verso SELECT NUMBER OF PLAYERS lo rimette a 1, e la
#   pausa (FUN_8007f314) si apre solo per i pad con indice minore: senza ripristino il giocatore 2 non metteva in pausa.
#   Per fare spazio il ripristino, chiamato solo da qui, sta dentro l'aggancio (prima era la foglia ripeti_ripristina).
# M8-A8 (caso 5 della prova a mano): la cattura vale anche nel rientro a CHOOSE LEVEL (_levelID 0x29), da cui parte ogni
#   partita dopo la prima; prima SELECT ripeteva l'ultima partita avviata da SELECT GAME TYPE (0x28). La copia porta
#   sempre _levelID 0x28, come le partite catturate prima. A byte invariati: due nop di ritardo e un lui ripetuto in meno.
.set noreorder
.set noat

.global ripeti_hook
ripeti_hook:
    lui   $t0, 0x8006
    addiu $t0, $t0, -0x59bc            # 0x8005a644 = _gameMode (poi _minigameMode, _levelID, ...)
    lhu   $t1, 4($t0)                  # _levelID
    lhu   $t2, 0($t0)                  # _gameMode
    srl   $t1, $t1, 1                  # M8-A8: 0x28 e 0x29 danno 0x14
    xori  $t1, $t1, 0x14               # solo nel front-end di Battle: SELECT GAME TYPE e rientro a CHOOSE LEVEL
    bne   $t1, $zero, ripeti_fine
    andi  $t3, $t2, 0x8000
    bne   $t3, $zero, ripeti_cattura
    lui   $t3, 0x8005
    lw    $t3, 0x1380($t3)             # tasti appena premuti, giocatore 1
    lui   $t7, 0x800a                  # M8-A8: t7 resta 0x800a0000 per _engineScreens.next
    lw    $t6, -0x758($t7)             # _frontEndScreens.next (0x8009f8a8)
    lw    $t4, -0x75c($t7)             # _frontEndScreens.current (0x8009f8a4)
    lui   $t5, 0x800b
    ori   $t5, $t5, 0x8e28             # SELECT GAME TYPE
    xor   $t4, $t4, $t5
    bne   $t4, $zero, ripeti_fine
    andi  $t3, $t3, 1                  # SELECT
    beq   $t3, $zero, ripeti_fine
    lw    $t3, -0x9a4($t7)             # _engineScreens.next (0x8009f65c); M8-A8: nel delay slot, innocua se salta
    lui   $t4, %hi(ripeti_dati)        # M8-A8: nel load delay slot, al posto del nop
    or    $t3, $t3, $t6                # nessun cambio di schermata in corso, né del motore né del menu
    bne   $t3, $zero, ripeti_fine
# Riscrive la configurazione memorizzata, se c'è. Qui t0 vale ancora 0x8005a644.
    addiu $t4, $t4, %lo(ripeti_dati)
    lw    $t5, 0($t4)
    addiu $t4, $t4, 4                  # M8-A8: nel load delay slot, al posto del nop
    beq   $t5, $zero, ripeti_fine
    addiu $t5, $t0, 64
ripeti_ripr:
    lw    $t6, 0($t4)
    addiu $t0, $t0, 4
    addiu $t4, $t4, 4
    bne   $t0, $t5, ripeti_ripr
    sw    $t6, -4($t0)                 # M8-A7: scrittura nel delay slot, 4 byte per D5
    lhu   $t6, 10($t4)                 # M8-A7 (D5): sfida_bit e alta_bit della partita da ripetere (ripeti_dati+78)
    lui   $t7, %hi(sfida_bit)
    sw    $zero, %lo(sfida_bit)($t7) # MUTAZIONE     # sfida_accendi (sfida/sfida.s) e alta_prepara (alta/alta.s) li riapplicano;
                                       # M8-A5 (D1b): la parola azzera spareggio_bit, SELECT ripete Jungle Bash normale
    lw    $t6, 0($t4)
    lui   $t7, 0x800a
    sh    $t6, -0x1a24($t7)
    lw    $t6, 4($t4)                  # M3-L15: skin della configurazione
    lui   $t7, %hi(skin_scelta)
    sw    $t6, %lo(skin_scelta)($t7)
    lbu   $t6, 8($t4)                  # RC3: umani evidenziati della configurazione
    j     ripeti_fine
    sb    $t6, -0x4a($t0)              # 0x8005a63a (t0 = 0x8005a684)
ripeti_fine:
    j     0x8008efdc                   # resto di FrontEnd_CheckLeave
    lui   $v0, 0x8006                  # istruzione sostituita dal j

ripeti_cattura:
    lhu   $t3, 2($t0)                  # _minigameMode
    andi  $t1, $t2, 0x8008
    xori  $t1, $t1, 0x8008
    bne   $t1, $zero, ripeti_fine
    andi  $t3, $t3, 0x17               # M8-A4: ignora cristallo (0x80), gemma (0x40) e reliquie (0x20 e 0x28)
    addiu $t3, $t3, -1                 # solo Battle (1)
    bne   $t3, $zero, ripeti_fine
    lui   $t4, %hi(ripeti_dati)
    addiu $t4, $t4, %lo(ripeti_dati)
    addiu $t5, $t0, 64
    addiu $t6, $t4, 4
ripeti_copia:
    lw    $t7, 0($t0)
    addiu $t0, $t0, 4
    addiu $t6, $t6, 4
    bne   $t0, $t5, ripeti_copia
    sw    $t7, -4($t6)                 # M8-A7: scrittura nel delay slot, 4 byte per D5
    lui   $t5, 0x800a
    lhu   $t7, -0x1a24($t5)            # _nextLevel (0x8009e5dc)
    lui   $t1, %hi(skin_scelta)
    sw    $t7, 0($t6)
    lw    $t1, %lo(skin_scelta)($t1)   # M3-L15: skin scelte alla Character Select
    lbu   $t3, -0x4a($t0)              # RC3: umani evidenziati, 0x8005a63a (t0 = 0x8005a684)
    sw    $t1, 4($t6)
    sb    $t3, 8($t6)
    lui   $t1, %hi(sfida_bit)          # M8-A7 (D5): la mezza parola sfida_bit/alta_bit della conferma, a ripeti_dati+78
    lhu   $t1, %lo(sfida_bit)($t1)
    addiu $t8, $zero, 0x28             # M8-A8: la copia porta _levelID 0x28 anche se la partita parte dal rientro
    sh    $t8, 8($t4)                  # (0x29), così SELECT riparte da SELECT GAME TYPE come prima
    addiu $t8, $zero, 1
    sh    $t1, 10($t6)
    j     ripeti_fine
    sw    $t8, 0($t4)                  # configurazione valida

.balign 4
.global ripeti_dati
ripeti_dati:
    .space 80                          # valida, 16 parole di 0x8005a644, prossimo livello, skin (M3-L15), umani (RC3),
                                       # sfida_bit e alta_bit (M8-A7, +78)

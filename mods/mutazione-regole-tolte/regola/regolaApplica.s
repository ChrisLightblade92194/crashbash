# MUTAZIONE di controllo: M8 varianti di regolamento, regola/regolaTab.s e regolaApplica.s con le due varianti tolte il 2026-12-27 (Il colpo migliore, livello 11; Niente appigli, livelli 18-21). Voci regole-colpo-mutazione e regole-appigli-mutazione, atteso 1.
# M8, reliquie in Battle (0x21 e 0x29, docs/notes/m8-reliquie-fattibilita.md): maschera 0xe7, niente variante di regolamento con la reliquia.
# M8, varianti di regolamento, lotti 1-4: applica la variante scelta col quadrato (regola/regolaScelta.s).
# Nota docs/notes/m8-varianti-regolamento.md §2.3, §3, §9 e §10.
# Gira a ogni frame della schermata di gioco: arriva da spareggio_riga (spareggio/riga.s) con t1 = _minigameMode e prosegue
# in ripeti_hook (ripeti/ripeti.s), che riscrive t4-t7 prima di leggerli. Non aggiunge nulla al caricamento.
# Una variante è un elenco di coppie (indirizzo, parola) chiuso da uno zero. Vale solo in Battle senza gemma né cristallo,
# col bit 0 di sfida_bit acceso, sui livelli 0-41 che hanno un indice in regola_tab (regola/regolaTab.s). In ogni altro caso si applica l'elenco 0,
# che rimette le parole originali del motore: il modulo del minigioco si ricarica dal disco, il motore no.
# Scrive una parola solo se è diversa, per non riscrivere istruzioni a ogni frame.
# Sede: EXE, FUN_80012bc8 (0x80012bc8-0x80012cd4, 268 byte, usati 268: routine 124, elenchi 144), riserva generale; prova dei break in prova-sedi-regole.
.set noreorder
.set noat

.global regola_applica
regola_applica:
    lui   $t5, %hi(sfida_bit)
    lbu   $t5, %lo(sfida_bit)($t5)
    andi  $t6, $t1, 0xe7               # modo coi bit di cristallo (0x80), gemma (0x40) e reliquia (0x20)
    xori  $t6, $t6, 1
    bne   $t6, $zero, regola_elenco    # solo Battle normale
    addu  $t7, $zero, $zero            # elenco 0: ripristino
    andi  $t5, $t5, 1
    beq   $t5, $zero, regola_elenco    # variante non scelta
    lui   $t6, 0x8006
    lhu   $t6, -0x59b8($t6)            # _levelID (0x8005a648), 0-41
    lui   $t5, %hi(regola_tab)
    sltiu $t4, $t6, 42
    beq   $t4, $zero, regola_elenco    # livello fuori tabella: elenco 0
    addu  $t5, $t5, $t6
    lbu   $t7, %lo(regola_tab)($t5)
    nop
    sll   $t7, $t7, 2
regola_elenco:
    lui   $t5, %hi(regola_voci)
    addu  $t5, $t5, $t7
regola_coppia:
    lw    $t6, %lo(regola_voci)($t5)
    lw    $t7, %lo(regola_voci+4)($t5)
    beq   $t6, $zero, regola_fine
    addiu $t5, $t5, 8
    lw    $t4, 0($t6)
    nop
    beq   $t4, $t7, regola_coppia
    nop
    b     regola_coppia
    sw    $t7, 0($t6)
regola_fine:
    j     ripeti_hook
    nop

# regola/regolaTab.s indica un elenco col suo posto in parole da regola_voci: .org lo fissa e dà errore se l'elenco prima sborda.
.global regola_voci
regola_voci:                           # elenco 0: parole originali del motore
    .word 0x8008e340, 0x24070208
    .word 0x8009d3f0, 0x07000700
    .word 0
    .org  regola_voci + 5 * 4
regola_tnt:                            # la TNT usa la riga 7 dei danni, che in Battle toglie 20 punti (salute massima)
    .word 0x8008e340, 0x24070207
    .word 0x8009d3f0, 0x07001400
    .word 0
    .org  regola_voci + 10 * 4
regola_calci:                          # la richiesta di raccogliere risponde no; la CPU calcia invece di raccogliere
    .word 0x8009d738, 0x8008671c       # puntatore scritto dal setup della voce 728, rimesso da 0x80083550
    .word 0x800b5bdc, 0x34428000       # modulo 728
    .word 0
    .org  regola_voci + 15 * 4
regola_sprint:                         # 5 giri invece di 10
    .word 0x800c0488, 0x24030005
    .word 0
    .org  regola_voci + 18 * 4
regola_terremoto:                      # ogni martellata stordisce i vicini
    .word 0x800b79d0, 0x10000013
    .word 0
    .org  regola_voci + 21 * 4
regola_gemma:                          # Dragon Drop: chi porta la gemma va a 64 invece di 106 (a mani vuote 84)
    .word 0x800bdc18, 0x00000040
    .word 0
    .org  regola_voci + 24 * 4
regola_raffica:                        # Ballistix: ogni tiro aggiunge 5 di ricarica invece di 30
    .word 0x800b74a8, 0x24420005
    .word 0
    .org  regola_voci + 27 * 4
regola_fiamme:                         # Keg Kaboom: la fiamma passa da regola_fiamma (regola/regolaTab.s)
    .word 0x800b834c
    j     regola_fiamma                # parola scritta nel modulo 716, non eseguita qui
    .word 0
    .org  regola_voci + 30 * 4
regola_appigli:                        # MUTAZIONE
    .word 0x800d02c0, 0x28427fff
    .word 0
    .org  regola_voci + 33 * 4
regola_colpo:                          # MUTAZIONE
    .word 0x800b79e4, 0x24020001
    .word 0

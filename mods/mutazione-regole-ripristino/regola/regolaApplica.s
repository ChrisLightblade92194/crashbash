# MUTAZIONE di controllo: M8 varianti di regolamento, regola/regolaApplica.s con l'elenco 0 vuoto: le parole del motore non tornano. Voce regole-ripristino-freddo, atteso 1.
# M8, varianti di regolamento, lotti 1 e 2: applica la variante scelta col quadrato (regola/regolaScelta.s).
# Nota docs/notes/m8-varianti-regolamento.md §2.3 e §3.
# Gira a ogni frame della schermata di gioco: arriva da spareggio_riga (spareggio/riga.s) con t1 = _minigameMode e prosegue
# in ripeti_hook (ripeti/ripeti.s), che riscrive t4-t7 prima di leggerli. Non aggiunge nulla al caricamento.
# Una variante è un elenco di coppie (indirizzo, parola) chiuso da uno zero. Vale solo in Battle senza gemma né cristallo,
# col bit 0 di sfida_bit acceso, sui livelli che hanno un indice in regola_tab. In ogni altro caso si applica l'elenco 0,
# che rimette le parole originali del motore: il modulo del minigioco si ricarica dal disco, il motore no.
# Scrive una parola solo se è diversa, per non riscrivere istruzioni a ogni frame.
# Sede: EXE, FUN_80012bc8 (0x80012bc8-0x80012cd4, 268 byte), riserva generale; prova dei break in prova-sedi-regole.
.set noreorder
.set noat

.global regola_applica
regola_applica:
    lui   $t5, %hi(sfida_bit)
    lbu   $t5, %lo(sfida_bit)($t5)
    andi  $t6, $t1, 0xc7               # modo coi bit di cristallo (0x80) e gemma (0x40)
    xori  $t6, $t6, 1
    bne   $t6, $zero, regola_elenco    # solo Battle normale
    addu  $t7, $zero, $zero            # elenco 0: ripristino
    andi  $t5, $t5, 1
    beq   $t5, $zero, regola_elenco    # variante non scelta
    lui   $t6, 0x8006
    lhu   $t6, -0x59b8($t6)            # _levelID (0x8005a648), 0-41
    lui   $t7, %hi(regola_tab)
    addu  $t7, $t7, $t6
    lbu   $t7, %lo(regola_tab)($t7)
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

# Per livello, 0-41: posto dell'elenco in regola_voci, in parole; 0 = nessuna variante.
.global regola_tab
regola_tab:
    .byte 0                                    # 0 Jungle Bash
    .byte (regola_tnt - regola_voci) / 4       # 1 Space Bash: TNT letale
    .byte (regola_calci - regola_voci) / 4     # 2 Snow Bash: Solo calci
    .fill 8, 1, 0                              # 3-10
    .byte (regola_colpo - regola_voci) / 4     # 11 Pogo-a-Gogo: Il colpo migliore
    .fill 6, 1, 0                              # 12-17
    .rept 4
    .byte (regola_appigli - regola_voci) / 4     # 18-21 Polar Push: Niente appigli
    .endr
    .byte 0                                    # 22
    .rept 4
    .byte (regola_sprint - regola_voci) / 4     # 23-26 Crash Dash: Sprint
    .endr
    .fill 2, 1, 0                              # 27-28
    .byte (regola_terremoto - regola_voci) / 4 # 29 Mallet Mash: Terremoto
    .fill 12, 1, 0                             # 30-41
    .balign 4

.global regola_voci
regola_voci:                           # elenco 0: parole originali del motore
    .word 0, 0x24070208                # MUTAZIONE: elenco vuoto
    .word 0x8009d3f0, 0x07000700
    .word 0
regola_tnt:                            # la TNT usa la riga 7 dei danni, che in Battle toglie 20 punti (salute massima)
    .word 0x8008e340, 0x24070207
    .word 0x8009d3f0, 0x07001400
    .word 0
regola_calci:                          # la richiesta di raccogliere risponde no; la CPU calcia invece di raccogliere
    .word 0x8009d738, 0x8008671c       # puntatore scritto dal setup della voce 728, rimesso da 0x80083550
    .word 0x800b5bdc, 0x34428000       # modulo 728
    .word 0
regola_sprint:                         # 5 giri invece di 10
    .word 0x800c0488, 0x24030005
    .word 0
regola_appigli:                        # chi scivola oltre il bordo non si riaggrappa
    .word 0x800d02c0, 0x28427fff
    .word 0
regola_terremoto:                      # ogni martellata stordisce i vicini
    .word 0x800b79d0, 0x10000013
    .word 0
regola_colpo:                          # vale solo l'incasso più grande
    .word 0x800b79e4, 0x24020001
    .word 0

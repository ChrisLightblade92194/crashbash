# MUTAZIONE di controllo: M8-A5 fase 2, spareggio/riga.s senza la condizione Battle verso il livello 0 (riga 0 = spareggio_bit x 8 a ogni frame). Sonda V5d2 (boss da gesto col byte acceso), atteso riga 0 della _levelTable = 8 ai caricamenti del boss.
# M8, reliquie in Battle (0x21 oro, 0x29 platino, docs/notes/m8-reliquie-fattibilita.md): maschera 0x17, così START si somma anche alle reliquie (0x20 e 0x28).
# M8-A5, fase 2: variante 8 (arena dello spareggio, voce 699) sotto Jungle Bash in Battle se spareggio_bit è acceso
# (scheda docs/superpowers/plans/2026-12-11-m8-a5-scheda.md, §1.1 e addendum «Fase 2 dopo A6 e A7»).
# La scelta passa dai dati: a ogni frame della schermata di gioco la riga 0 della _levelTable (0x8004ddd0, Jungle Bash),
# colonna della partita normale (0x8004ddd2), vale 8 in Battle (modo 1 senza i bit di sfida) col prossimo livello
# (0x8009e5dc) uguale a 0 e spareggio_bit acceso, altrimenti 0 (valore originale). Level_SetMetrics la legge da sé:
# nessuna istruzione in più nel caricamento dei livelli (aggancio di prima in Level_SetMetrics, 0x8002376c, tolto il
# 2026-12-17: cambiava i cicli di ogni caricamento, anche all'avvio, nota docs/notes/m8-a5-fase2.md).
# Ricavata a ogni frame come il cristallo di sfida_accendi (M8-A4), non a eventi: la conferma, SELECT (ripeti) e la
# partita casuale cambiano solo spareggio_bit, e la riga lo segue al frame dopo, anche nel menu dopo la partita
# (livello 41), dove l'uscita dal front-end non passa.
# Arriva da sfida_accendi (sfida/sfida.s) con t1 = _minigameMode (al più coi bit 0x80 e 0x40 cambiati) e prosegue
# in regola_applica (regola/regolaApplica.s), che riscrive t5 e t6 prima di leggerli, e poi in ripeti_hook (ripeti/ripeti.s).
# Sede: EXE, coda del blocco CD_initintr dopo alta/tabellaDrain.s (0x8003f25c-0x8003f29c, 64 byte, usati 52), provato
# pieno di break nello studio D3 di M8-A7; equivalente PAL in pal-break-sedi. Usa solo t5 e t6.
.set noreorder
.set noat

.global spareggio_riga
spareggio_riga:
    lui   $t5, 0x800a
    lhu   $t5, -0x1a24($t5)            # prossimo livello (0x8009e5dc)
    andi  $t6, $t1, 0x17               # ignora cristallo (0x80), gemma (0x40) e reliquie (0x20 e 0x28)
    addiu $t6, $t6, -1                 # 0 solo in Battle
    or    $t5, $t5, $t6
    lui   $t6, %hi(spareggio_bit)
    lbu   $t6, %lo(spareggio_bit)($t6)
    sltiu $t5, $t5, 1                  # 1 solo in Battle verso il livello 0
    or    $t6, $zero, $t6              # MUTAZIONE: solo spareggio_bit
    sll   $t6, $t6, 3                  # 8 oppure 0
    lui   $t5, 0x8005
    j     regola_applica               # varianti di regolamento (regola/regolaApplica.s), poi ripeti_hook
    sh    $t6, -0x222e($t5)            # delay slot, a ogni frame: _levelTable riga 0, partita normale (0x8004ddd2)

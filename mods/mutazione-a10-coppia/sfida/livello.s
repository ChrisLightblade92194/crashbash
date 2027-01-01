# MUTAZIONE di controllo: M8-A10, sfida/livello.s confronta gli umani sempre col giocatore 1 da solo: la coppia 1 e 2 non è riconosciuta. Voci a10-coppia e a10-coppia-ripeti, atteso 0.
# M8, reliquie in Battle (0x21 oro, 0x29 platino, docs/notes/m8-reliquie-fattibilita.md): maschera 0xff17 (spegne anche 0x20 e 0x08) e passaggio
# da reliquia_coppia. L'oro è il bit 0x08 di sfida_bit e della tabella, il platino il bit 0x04. Nel ramo «altri giocatori» la tabella si sposta
# di due posti: 0x08 e 0x04 si confrontano coi suoi bit 0x02 e 0x01, sempre 0.
# M8-A9, M8-A10: bit di sfida validi per il livello e per i giocatori, seguito di sfida_accendi (sfida/sfida.s), a ogni frame
# in Battle. Arriva con t0 = 0x80060000, t1 = _minigameMode, t2 = sfida_bit, t3 = livello scelto (0x8009e5dc, 0-41).
# Tiene di sfida_bit solo ciò che la tabella ammissione (sfida/ammissione.s) ammette per il livello e per i giocatori:
#   giocatore 1 da solo e ognuno per sé, o umani 1 e 2 a squadre (squadra A contro due CPU): bit 0x80 e 0x40 della tabella;
#   altri giocatori, ognuno per sé: bit 0x20 e 0x10; altri giocatori a squadre: nessuna sfida.
# Flag CPU 0x8005a670-0x8005a673 letti come parola (0 umano, 1 CPU), squadre 0x8005a680 (0 o 1). Il tipo di Battle si sceglie
# dopo la conferma dell'arena: per questo il controllo delle squadre sta qui e non in sfida/sfidaSuono.s.
# Spegne sempre 0x80, 0x40, 0x20 e 0x08 del modo; se resta una sfida ammessa passa da sfida_or, che la accende, altrimenti va a sfida_fine.
# Un sfida_bit rimasto da una conferma di prima (per esempio col gesto dei boss, boss/avvio.s) non vale su un'arena o con
# giocatori non ammessi.
# Sede: EXE, testa del blocco SpuRGetAllKeysStatus (0x8003797c-0x800379b8, 60 byte, pieno) prima di alta/tabellaSnow.s;
# blocco provato pieno di break in M3-L5 e nello studio D3 di M8-A8; equivalente PAL in pal-break-sedi (0x80038f54).
# Usa t2-t7.
.set noreorder
.set noat
.global sfida_livello
sfida_livello:
    lui   $t5, %hi(ammissione)
    addu  $t5, $t5, $t3
    lbu   $t5, %lo(ammissione)($t5)
    lw    $t6, -0x5980($t0)            # squadre (0x8005a680)
    lw    $t3, -0x5990($t0)            # flag CPU dei quattro posti (0x8005a670)
    addiu $t4, $zero, 1                # MUTAZIONE
    sll   $t4, $t4, 8
    lui   $t7, 0x0101
    or    $t4, $t4, $t7                # 0x01010100 il giocatore 1 da solo, 0x01010000 la coppia 1 e 2 a squadre
    beq   $t4, $t3, sfida_livello_or
    andi  $t1, $t1, 0xff17             # delay slot: spegne cristallo, gemma e reliquie
    bne   $t6, $zero, sfida_fine       # altre squadre: nessuna sfida
    sll   $t5, $t5, 2                  # delay slot: 0x20 e 0x10 al posto di 0x80 e 0x40
sfida_livello_or:
    j     reliquia_coppia              # reliquia/coppia.s (usa t6 = squadre), poi sfida_or
    and   $t2, $t2, $t5                # solo i bit ammessi

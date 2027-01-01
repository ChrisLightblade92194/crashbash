# MUTAZIONE di controllo: M8-A10, sfida/ammissione.s con cinque valori sbagliati: 5 cristallo non libero, 10 senza cristallo, 14 e 15 senza gemma, 27 gemma libera. Voci a10-solo, a10-gemma-ballistix e a10-liberi (atteso 0), a10-gemma-ringding-due (atteso 1), a9-gemma-beach-mutazione (atteso 0).
# M8, reliquie in Battle (docs/notes/m8-reliquie-fattibilita.md): bit 0x08 = reliquia d'oro ammessa, bit 0x04 = reliquia di platino ammessa, solo
# col giocatore 1 da solo contro tre CPU (sfida/livello.s e reliquia/coppia.s). Sono gli stessi bit di sfida_bit, non quelli del modo (0x20
# reliquia, 0x08 platino). Il bit 0x20 vuol dire solo «cristallo ammesso con qualsiasi numero di umani».
# M8-A10: livelli e giocatori ammessi alla sfida (cristallo e gemma) in Battle, un byte per livello (0-44).
# Decisioni del proprietario del 2026-12-27: docs/superpowers/plans/2026-12-26-m8-a10-scheda.md §0 e docs/tasti-nascosti.md.
#   0x80 cristallo, 0x40 gemma: ammessi col giocatore 1 da solo contro le CPU o con la coppia 1 e 2 in squadra contro due CPU.
#   0x20 cristallo, 0x10 gemma: ammessi con qualsiasi numero di umani, ognuno per sé.
# Lettori: sfida/livello.s (a ogni frame, decide) e sfida/sfidaSuono.s (alla conferma, quando le squadre non sono ancora scelte).
# I boss (4, 9, 22, 31, 32) e i livelli non giocabili valgono 0. Il 44 è l'ultimo livello del gioco.
# Sede: EXE, blocco _spu_FgetRXXa della riserva generale (0x80040150-0x80040184, 52 byte, usati 45), provato pieno di break
# (prova-sedi-a10, suite di base).
.global ammissione
ammissione:
    .byte 0xfc, 0xfc, 0xfc, 0xfc, 0x00      # 0-3 Crate Crush, 4 boss
    .byte 0xdc, 0xfc, 0xfc, 0xfc, 0x00      # MUTAZIONE 5-8 Tank Wars, 9 boss
    .byte 0x5c, 0xfc, 0xdc, 0xdc            # MUTAZIONE 10-13 Pogo Painter: cristallo libero solo all'11
    .byte 0x8c, 0xac, 0xcc, 0xcc            # MUTAZIONE 14-17 Ballistix: cristallo libero al 15, gemma mai libera
    .byte 0xfc, 0xdc, 0xfc, 0xfc, 0x00      # 18-21 Polar Push: cristallo non libero al 19; 22 boss
    .byte 0xdc, 0xfc, 0xfc, 0xfc            # 23-26 Crash Dash: cristallo non libero al 23
    .byte 0xdc                              # MUTAZIONE 27 Ring Ding
    .byte 0xfc                              # 28 Dragon Drop
    .byte 0xdc                              # 29 Mallet Mash
    .byte 0xdc                              # 30 Keg Kaboom
    .byte 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0   # 31-44

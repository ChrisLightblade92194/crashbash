# MUTAZIONE di controllo: M8-A9, maschera della gemma 0x7fbffdef (tutti i 28 livelli non boss, con Beach Ball 15 e Ring Ding 27) in sfida/sfidaSuono.s e sfida/livello.s. Voce a9-gemma-beach-mutazione (equiv.py run), atteso 1; per Ring Ding la sonda destre6-l1-sbl.
# M8-A9: bit di sfida validi per il livello, seguito di sfida_accendi (sfida/sfida.s), a ogni frame in Battle.
# Arriva con t0 = 0x80060000, t1 = _minigameMode, t2 = sfida_bit, t3 = livello scelto (0x8009e5dc).
# Tiene di sfida_bit solo 0x80 a Beach Ball (livello 15) e solo 0x40 sui 23 livelli simmetrici della gemma (maschera
# 0x77BC3DEF, D1 della scheda docs/superpowers/plans/2026-12-24-m8-a9-scheda.md); nessun bit dal livello 32 in su
# (srlv usa solo 5 bit: 32 e 40 cadrebbero sui bit 0 e 8, accesi). Così un sfida_bit rimasto da una conferma di prima
# non vale su un'altra arena: per esempio il gesto dei boss (boss/avvio.s) cambia il livello senza azzerarlo, ma i
# livelli 4, 9, 22 e 31 non sono nella maschera.
# Spegne 0x80 e 0x40 del modo e torna in sfida_or, che accende il bit rimasto.
# Sede: EXE, testa del blocco SpuRGetAllKeysStatus (0x8003797c-0x800379b8, 60 byte, pieno) prima di alta/tabellaSnow.s;
# blocco provato pieno di break in M3-L5 e nello studio D3 di M8-A8; equivalente PAL in pal-break-sedi (0x80038f54).
# Usa t2, t3, t5 e t6.
.set noreorder
.set noat
.global sfida_livello
sfida_livello:
    xori  $t5, $t3, 15
    sltiu $t5, $t5, 1
    sll   $t5, $t5, 7                  # 0x80 a Beach Ball
    lui   $t6, 0x7fbf                  # MUTAZIONE
    ori   $t6, $t6, 0xfdef             # MUTAZIONE: 28 livelli
    srlv  $t6, $t6, $t3
    andi  $t6, $t6, 1
    sll   $t6, $t6, 6                  # 0x40 sui 23 livelli
    or    $t5, $t5, $t6
    sltiu $t3, $t3, 32
    subu  $t3, $zero, $t3              # -1 sotto 32, altrimenti 0
    and   $t5, $t5, $t3
    and   $t2, $t2, $t5                # solo il bit valido per il livello
    j     sfida_or
    andi  $t1, $t1, 0xff3f             # delay slot: spegne cristallo e gemma

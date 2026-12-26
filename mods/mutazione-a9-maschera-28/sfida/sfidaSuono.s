# MUTAZIONE di controllo: M8-A9, maschera della gemma 0x7fbffdef (tutti i 28 livelli non boss, con Beach Ball 15 e Ring Ding 27) in sfida/sfidaSuono.s e sfida/livello.s. Voce a9-gemma-beach-mutazione (equiv.py run), atteso 1; per Ring Ding la sonda destre6-l1-sbl.
# M8-A4: suono della scelta di una regola o variante, seguito della conferma (sfida/conferma.s), poi la schermata seguente.
# Con t1 = tasti tenuti del giocatore 1 e t2 = arena evidenziata, a ogni conferma riscrive sfida_bit e alta_bit
# (sfida/sfida.s). Mappa dei tasti di M8-A9 (decisione del proprietario del 2026-12-24, scheda
# docs/superpowers/plans/2026-12-24-m8-a9-scheda.md):
#   sfida_bit = 0x80 con R1 (0x0800) a Beach Ball (15), cristallo di A2/A4 (prima col quadrato);
#             = 0x40 con L1 (0x0400) sui 23 livelli simmetrici (maschera 0x77BC3DEF), gemma di A9;
#             altrimenti 0. La maschera non ha il livello 15, quindi i due bit non si accendono insieme.
#   alta_bit  = 1 con R2 (0x0200) a Jungle (0), Snow (2) o Drain Bash (3) di A6-A8 (prima R1), altrimenti 0.
#   Nessuna scelta con un'arena dal 32 in su (srlv usa solo 5 bit).
# Il quadrato sceglie le varianti di regolamento in regola/regolaScelta.s (bit 0 di sfida_bit).
# Scrive i due byte con una sola mezza parola in sfida_suono_fine (sfida/sfida.s), poi sfida_spareggio
# (spareggio/scelta.s, spareggio_bit con L2 su Jungle Bash) e sfida_suono2 (sfida/sfidaSuono2.s), che suona 0x396 se
# almeno uno dei tre byte è acceso, con gli stessi argomenti dello sblocco col cerchio (sblocco/sblocco.s).
# Uscita: ra = 0x800b70a0 (ritorno originale dopo la chiamata a 0x800b7098), poi la funzione originale 0x800b5410.
# Sede (M8-A7): blocco della riserva generale _spu_FsetPCR (0x8004018c-0x800401d8, 76 byte, pieno), provato pieno di
# break nello studio D3 di M8-A7. Usa solo t0-t4 (a1 e a3 da sfida/conferma.s).
.set noreorder
.set noat
.global sfida_suono
sfida_suono:
    sltiu $t0, $t2, 32
    subu  $t0, $zero, $t0              # -1 sotto 32, altrimenti 0
    and   $t1, $t1, $t0                # tasti validi solo con arene < 32
    srl   $t0, $t1, 4                  # L1 a 0x40, R1 a 0x80
    xori  $t4, $t2, 15
    sltiu $t4, $t4, 1
    sll   $t4, $t4, 7                  # 0x80 a Beach Ball
    lui   $t3, 0x7fbf                  # MUTAZIONE
    ori   $t3, $t3, 0xfdef             # MUTAZIONE: 28 livelli
    srlv  $t3, $t3, $t2
    andi  $t3, $t3, 1
    sll   $t3, $t3, 6                  # 0x40 sui 23 livelli
    or    $t4, $t4, $t3
    and   $t4, $t4, $t0                # sfida_bit: 0x80, 0x40 o 0
    ori   $t3, $zero, 0x0d00           # alta: Jungle (0), Snow (2) e Drain (3), già al bit 8
    srlv  $t3, $t3, $t2
    srl   $t0, $t1, 1                  # R2 (0x0200) al bit 8
    j     sfida_suono_fine             # sfida/sfida.s: scrive sfida_bit e alta_bit
    and   $t3, $t3, $t0

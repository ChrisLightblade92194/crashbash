# MUTAZIONE di controllo: M8-A6 (codice di A9): la conferma senza SELECT non spegne alta_bit. sfida/sfidaSuono.s salta a una coda mutata in putchar (0x80048924, blocco libero di A7) che unisce alta_bit vecchio e nuovo. Voci a6-ripensamento, a7-ripensamento e a8-ripensamento, atteso 1.
# M8-A4: suono della scelta di una regola o variante, seguito della conferma (sfida/conferma.s), poi la schermata seguente.
# Con t1 = tasti tenuti del giocatore 1 (0 con un'arena dal 32 in su) e t2 = arena evidenziata, a ogni conferma riscrive sfida_bit
# e alta_bit (sfida/sfida.s). Mappa dei tasti di M8-A9 e M8-A10 (docs/tasti-nascosti.md):
#   sfida_bit = 0x80 con R1 (0x0800), cristallo; 0x40 con L1 (0x0400), gemma; con L1 e R1 insieme il cristallo (D4 di A10).
#             Vale solo se la tabella ammissione (sfida/ammissione.s) lo ammette. Col posto 3 umano (tre o quattro umani) la
#             coppia 1 e 2 contro due CPU è impossibile: valgono solo i bit «ognuno per sé» (0x20 e 0x10).
#             Le squadre si scelgono dopo CHOOSE LEVEL: il controllo completo è in sfida/livello.s, a ogni frame. Per questo il
#             suono può partire per una sfida che poi non vale (due umani ognuno per sé dove è ammessa solo la coppia, oppure
#             uno, tre o quattro umani che poi scelgono le squadre).
#   alta_bit  = 1 con SELECT (0x0001; R2 fino al 2026-12-31) a Jungle (0), Snow (2) o Drain Bash (3) di A6-A8, altrimenti 0.
#             Qui L2 e R2 non hanno effetto: L2 (reliquia d'oro) lo legge spareggio/scelta.s, R2 è libero.
# Il quadrato sceglie le varianti di regolamento in regola/regolaScelta.s (bit 0 di sfida_bit).
# Scrive i due byte con una sola mezza parola in sfida_suono_fine (sfida/sfida.s), poi sfida_spareggio
# (spareggio/scelta.s, spareggio_bit con START su Jungle Bash) e sfida_suono2 (sfida/sfidaSuono2.s), che suona 0x396 se
# almeno uno dei tre byte è acceso, con gli stessi argomenti dello sblocco col cerchio (sblocco/sblocco.s).
# Uscita: ra = 0x800b70a0 (ritorno originale dopo la chiamata a 0x800b7098), poi la funzione originale 0x800b5410.
# Sede (M8-A7): blocco della riserva generale _spu_FsetPCR (0x8004018c-0x800401d8, 76 byte, pieno), provato pieno di
# break nello studio D3 di M8-A7. Usa solo t0-t4 (a1 e a3 da sfida/conferma.s).
.set noreorder
.set noat
.global sfida_suono
sfida_suono:
    srl   $t0, $t1, 4                  # L1 a 0x40, R1 a 0x80
    srl   $t4, $t0, 1
    and   $t4, $t4, $t0
    andi  $t4, $t4, 0x0040             # bit 0x40 acceso solo con L1 e R1 insieme (senza andi, anche R1 col triangolo)
    xor   $t0, $t0, $t4                # che spengono L1: vale il cristallo
    lui   $t4, %hi(ammissione)
    addu  $t4, $t4, $t2
    lui   $t3, 0x8006
    lbu   $t3, -0x598e($t3)            # flag CPU del posto 3 (0x8005a672)
    lbu   $t4, %lo(ammissione)($t4)    # riempie il ritardo di t3
    bne   $t3, $zero, sfida_suono_bit  # uno o due umani: 0x80 e 0x40 della tabella
    ori   $t3, $zero, 0x0d00           # delay slot, alta: Jungle (0), Snow (2) e Drain (3), già al bit 8
    sll   $t4, $t4, 2                  # tre o quattro umani: 0x20 e 0x10 al posto di 0x80 e 0x40
sfida_suono_bit:
    and   $t4, $t4, $t0
    andi  $t4, $t4, 0x00c0             # sfida_bit: 0x80, 0x40 o 0
    srlv  $t3, $t3, $t2
    sll   $t0, $t1, 8                  # SELECT (0x0001) al bit 8
    j     sfida_suono_fine_mut         # MUTAZIONE: coda in sfida/fineMut.s
    and   $t3, $t3, $t0

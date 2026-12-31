# MUTAZIONE di controllo: M8-A6 (codice di A9): la conferma senza SELECT non spegne alta_bit. sfida/sfidaSuono.s salta a una coda mutata in putchar (0x80048924, blocco libero di A7) che unisce alta_bit vecchio e nuovo. Voci a6-ripensamento, a7-ripensamento e a8-ripensamento, atteso 1.
.set noreorder
.set noat
.global sfida_suono_fine_mut
sfida_suono_fine_mut:
    lui   $t0, %hi(sfida_bit)
    andi  $t3, $t3, 0x0100             # alta_bit nuovo al byte alto
    or    $t4, $t4, $t3                # mezza parola nuova
    lhu   $t3, %lo(sfida_bit)($t0)     # mezza parola vecchia
    nop
    andi  $t3, $t3, 0x0100             # alta_bit vecchio
    or    $t1, $t4, $t3                # MUTAZIONE: alta_bit resta acceso
    j     sfida_spareggio
    sh    $t1, %lo(sfida_bit)($t0)

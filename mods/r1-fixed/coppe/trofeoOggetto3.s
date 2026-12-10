# M8-A2 strada 3: lettura del modo per l'oggetto 3 della schermata dei trofei (0x800980ec, voce 991).
# Originale: andi a1,v1,0xf0; con 0x40/0x80 mostra e anima il cristallo o la gemma. Con 0xf1 la Battle col
# cristallo (0x81) segue il ramo normale come la Battle senza sfida; l'Adventure (valori pari) non cambia.
.set noreorder
.set noat
andi  $a1, $v1, 0xf1

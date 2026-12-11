.set noreorder
# M8-A5, fase 1: _levelTable a 0x8004ddd0 ha righe da 6 byte (u16 modulo, u16 variante, u16 giocatori).
# La riga 0 (Jungle Bash) è (0x104, 0, 4); la variante diventa 8, quella dello spareggio (livello 32, (0x104, 8, 8)).
# Questo file si carica a 0x8004ddd0, allineato a 4: l'assemblatore allinea l'inizio della sezione, e un file
# caricato a 0x8004ddd2 scriverebbe 2 byte di riempimento prima della variante. Si scrivono quindi 8 byte:
# la riga 0 intera e il modulo della riga 1 (0x104, invariato).
.half 0x104, 8, 4
.half 0x104

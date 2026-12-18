.set noreorder
# M8-A5, fase 2: dimensione della voce 699 (arena dello spareggio) nell'indice del DAT (EXE NTSC-U, coppie u32
# settore/dimensione da 0x8004E110; la parola della dimensione della voce 699 è a 0x8004E110 + 699 * 8 + 4 = 0x8004F6EC).
# 23688 byte originali + 604 di pareti dei gradoni + 2 localizzatori (72 byte) = 24364, sempre nei suoi 12 settori
# (tetto 24552). Il settore (27299, a 0x8004F6E8) non cambia. tools/build.py (scrivi_spareggio) controlla che il valore
# sia la lunghezza di output/mdl699.bin.
.word 24364

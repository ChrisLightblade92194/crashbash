.set noreorder
# M8-S2-4, coda: dimensione della voce 956 (.mdl di polar2, posto 2: Fake Crash sull'orso) nell'indice del DAT (EXE NTSC-U, coppie u32
# settore/dimensione da 0x8004E110; la parola sta a 0x8004E110 + 956 * 8 + 4 = 0x8004FEF4). Da 112800 a 113728 byte, sempre nei
# suoi 56 settori (tetto 114664). Il settore non cambia. tools/build.py controlla che il valore sia la lunghezza del file.
.word 113728

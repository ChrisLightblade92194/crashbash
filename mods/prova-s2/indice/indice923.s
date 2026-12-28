.set noreorder
# M8-S2-4, coda: dimensione della voce 923 (.tex di polar, posto 2: Fake Crash sull'orso) nell'indice del DAT (EXE NTSC-U, coppie u32
# settore/dimensione da 0x8004E110; la parola sta a 0x8004E110 + 923 * 8 + 4 = 0x8004FDEC). Da 4840 a 5112 byte, sempre nei
# suoi 3 settori (tetto 6120). Il settore non cambia. tools/build.py controlla che il valore sia la lunghezza del file.
.word 5112

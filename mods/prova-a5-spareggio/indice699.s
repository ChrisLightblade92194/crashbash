.set noreorder
# M8-A5, fase 0: dimensione della voce 699 nell'indice del DAT (EXE NTSC-U, coppie u32 settore/dimensione da
# 0x8004E110; la parola della dimensione della voce 699 è a 0x8004E110 + 699 * 8 + 4 = 0x8004F6EC).
# 23688 byte originali + 604 di pareti dei gradoni (fase 2) + 2 localizzatori (2 * 16 di record + 2 * 20 di
# sottoblocchi) = 24364, sempre in 12 settori.
# Il settore (27299, a 0x8004F6E8) non cambia. build.py controlla che il valore sia la lunghezza di spareggio/mdl699.bin.
.word 24364

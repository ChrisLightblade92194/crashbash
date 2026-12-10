# M8-A2 strada 3: impostazione della schermata dei trofei (0x800978f8, voce 991).
# Originale: andi v1,a0,0xf0 su _minigameMode; con 0x80 (cristallo) o 0x40 (gemma) sceglie il modello della sfida
# e salta l'impostazione della tabella delle coppe e del vaso. Con 0xf1 la Battle (byte basso dispari: 0x81)
# non vale piu' 0x40/0x80 e segue il percorso normale; l'Adventure (valori pari) non cambia.
.set noreorder
.set noat
andi  $v1, $a0, 0xf1

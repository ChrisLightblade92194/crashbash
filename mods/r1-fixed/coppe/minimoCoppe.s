# M8-A2: minimo del selettore delle coppe in GAME OPTIONS (0x800b4520, modulo 722).
# Originale: sltiu v0,v0,3 sul valore dell'opzione (+58 da 0x8005a614): SINISTRA scende solo se il valore e' >= 3,
# quindi il minimo e' 2. Con sltiu v0,v0,2 il minimo e' 1. Stessa funzione per Battle e Tournament.
.set noreorder
.set noat
sltiu $v0, $v0, 2

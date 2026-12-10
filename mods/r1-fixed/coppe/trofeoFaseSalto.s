# M8-A2 strada 3: 0x80097f84 (voce 991), fine del ramo della sfida (0x40/0x80 con la maschera 0xf1, solo Adventure).
# Originale: j 0x80097fa0, dove il controllo andi 0xc0 / bnez saltava a 0x80098260 (niente fase 2).
# Ora il ramo salta direttamente a 0x80098260: per l'Adventure l'esito non cambia. Il delay slot (lui v0) resta.
.set noreorder
.set noat
j     0x80098260

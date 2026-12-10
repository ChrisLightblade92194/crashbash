# M8-A4: modulo 722, 0x800b7098, originale jal 0x800b5410 (schermata seguente) nel ramo della croce di CHOOSE LEVEL,
# eseguito solo se l'arena è disponibile; diventa jal sfida_conferma. Il delay slot originale (nop) resta.
.set noreorder
jal   sfida_conferma

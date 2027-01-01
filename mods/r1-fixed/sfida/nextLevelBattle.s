# M8, reliquie in Battle (0x21 oro, 0x29 platino, docs/notes/m8-reliquie-fattibilita.md): maschera 0x17, che spegne anche le reliquie (0x20 e 0x28).
# M8-A2: GameScreen_NextLevel, ramo dei minigiochi (0x8008ef00-0x8008ef14, voce 991).
# L'originale legge il byte basso di _minigameMode (+50 da 0x8005a614) e lo confronta con 1 (Battle,
# livello 41 CHOOSE LEVEL) e 2 (Tournament); ogni altro valore va alla warp room dell'Adventure.
# Con la regola Crystal in Battle il byte vale 0x81: senza maschera la fine della partita porta
# all'Adventure. Qui il byte si maschera con 0x17 (spegne cristallo 0x80, gemma 0x40, reliquia 0x20 e platino 0x08) prima dei
# confronti. Stesse 6 parole dell'originale: andi prende il posto del nop finale; il delay slot di bne
# diventa la parola successiva (0x8008ef18, lhu v0,48(s0)), innocua sul ramo preso (jal 0x8008ef70
# riscrive v0). Senza 0x80/0x40/0x20/0x08 il comportamento non cambia.
.set noreorder
.set noat
lbu   $v1, 50($s0)
li    $v0, 1
andi  $v1, $v1, 0x17
beq   $v1, $v0, . + 0x30            # 0x8008ef3c (Battle, livello 41)
li    $v0, 2
bne   $v1, $v0, . + 0x30            # 0x8008ef44 (Adventure, warp room)

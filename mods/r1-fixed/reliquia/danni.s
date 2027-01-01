# M8, reliquia d'oro in Battle: danni ridotti delle CPU (FUN_80084e04, voce 991), sul posto, 0x80084f58-0x80084f80 (10 parole).
# L'originale riduce i danni delle CPU con forza da 24 a 32 solo se modo & 3 = 0. Qui il controllo salta solo la Battle e il
# Tournament senza reliquia ((modo & 0x23) da 1 a 3): con 0x21 e 0x29 le CPU resistono come nell'Adventure.
# Arriva con v1 = 0x8005a614, v0 = _minigameMode in caricamento (lhu a 0x80084f54), t1 = giocatore, t2 = forza, a3 = colpo.
.set noreorder
.set noat
    addu  $v1, $t1, $v1
    andi  $v0, $v0, 0x23
    addiu $v0, $v0, -1
    sltiu $v0, $v0, 3
    bnez  $v0, . + 0x44                # 0x80084fac
    andi  $v0, $a3, 0x1000
    lbu   $v0, 92($v1)                 # 1 = CPU
    addiu $t2, $t2, -24
    beqz  $v0, . + 0x30                # 0x80084fa8
    sltiu $v0, $t2, 9                  # il beqz a 0x80084f80 resta quello originale

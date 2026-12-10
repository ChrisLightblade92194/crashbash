# MUTAZIONE di controllo di M8-A4: sfida/conferma.s scrive 0x80 senza guardare il quadrato. Voci a4-senza-quadrato-mutazione e a4-ripensamento-mutazione, atteso 1.
# M8-A4: conferma dell'arena in CHOOSE LEVEL col quadrato tenuto (scheda docs/superpowers/plans/2026-12-10-m8-a4-scheda.md).
# Aggancio: modulo 722, 0x800b7098 (sfida/hookConferma.s), la chiamata jal 0x800b5410 (schermata seguente) del ramo della
# croce di FUN_800b6e0c, eseguita solo quando l'arena evidenziata è disponibile; il delay slot originale (nop) resta.
# Calcola t1 = 0x80 se il quadrato del giocatore 1 è tenuto (0x8005137c, bit 0x8000), altrimenti 0, e t2 = 0 se l'arena
# evidenziata (0x8009e5dc, scritta a ogni frame da FUN_800b7458) è Beach Ball (15); sfida_suono (sfida/sfidaSuono.s)
# scrive sfida_bit (0x80 solo con quadrato e Beach Ball) e suona. Prepara a1 e a3 del suono: 0x800b5410 non ha argomenti.
# Limite noto: con direzione e croce nello stesso frame la conferma usa la riga nuova, ma 0x8009e5dc vale ancora quella
# del frame prima (FUN_800b7458 lo aggiorna dopo FUN_800b6e0c).
# Sede: EXE, coda del blocco SsSepSetDecrescendo dopo skin/skinArrivo.s (0x80038abc-0x80038ae4, 40 byte, blocco della
# riserva di V1 provato coi break). Usa solo t0-t2, a1 e a3.
.set noreorder
.set noat

.global sfida_conferma
sfida_conferma:
    lui   $t0, 0x8005
    lw    $t1, 0x137c($t0)             # tasti tenuti, giocatore 1
    lui   $t0, 0x800a
    lhu   $t2, -0x1a24($t0)            # arena evidenziata (0x8009e5dc)
    ori   $t1, $zero, 0x8000             # quadrato
    addu  $a1, $zero, $zero            # argomenti del suono
    addiu $a3, $zero, 0x1000
    xori  $t2, $t2, 15                 # 0 solo a Beach Ball
    j     sfida_suono
    srl   $t1, $t1, 8                  # 0x80 col quadrato, altrimenti 0

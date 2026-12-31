# MUTAZIONE di controllo: M8-A4 (mappa di A9): sfida/conferma.s con R1, il tasto del cristallo, sempre tenuto. Voci a4-senza-quadrato-mutazione e a4-ripensamento-mutazione, atteso 1.
# M8-A4: conferma dell'arena in CHOOSE LEVEL col quadrato tenuto (da M8-A9 R1 per il cristallo, L1 per la gemma, SELECT per
# la variante alta, START per lo spareggio: sfida/sfidaSuono.s) (scheda docs/superpowers/plans/2026-12-10-m8-a4-scheda.md).
# M8-A6: anche R1 tenuto a Jungle Bash (scheda docs/superpowers/plans/2026-12-13-m8-a6-scheda.md); i controlli dei tasti
# e dell'arena passano a sfida_suono (sfida/sfidaSuono.s), che riceve la parola intera.
# Aggancio: modulo 722, 0x800b7098 (sfida/hookConferma.s), la chiamata jal 0x800b5410 (schermata seguente) del ramo della
# croce di FUN_800b6e0c, eseguita solo quando l'arena evidenziata è disponibile; il delay slot originale (nop) resta.
# Passa t1 = tasti tenuti del giocatore 1 (0x8005137c) e t2 = arena evidenziata (0x8009e5dc, scritta a ogni frame da
# FUN_800b7458). Prepara a1 e a3 del suono: 0x800b5410 non ha argomenti.
# Limite noto: con direzione e croce nello stesso frame la conferma usa la riga nuova, ma 0x8009e5dc vale ancora quella
# del frame prima (FUN_800b7458 lo aggiorna dopo FUN_800b6e0c).
# Sede: EXE, coda del blocco SsSepSetDecrescendo dopo skin/skinArrivo.s (0x80038abc-0x80038ae4, 40 byte, blocco della
# riserva di V1 provato coi break), pieno. Usa solo t0-t2, a1 e a3.
# M8-A10: il controllo «arena minore di 32» passa qui da sfida/sfidaSuono.s: con un'arena dal 32 in su nessun tasto vale.
.set noreorder
.set noat

.global sfida_conferma
sfida_conferma:
    lui   $t0, 0x8005
    lw    $t1, 0x137c($t0)             # tasti tenuti, giocatore 1
    lui   $t0, 0x800a
    ori   $t1, $t1, 0x0800             # MUTAZIONE: R1 sempre tenuto
    lhu   $t2, -0x1a24($t0)            # arena evidenziata (0x8009e5dc)
    addu  $a1, $zero, $zero            # argomenti del suono
    addiu $a3, $zero, 0x1000
    sltiu $t0, $t2, 32
    subu  $t0, $zero, $t0              # -1 sotto 32, altrimenti 0
    j     sfida_suono
    and   $t1, $t1, $t0                # tasti validi solo con arene < 32

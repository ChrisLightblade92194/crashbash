# MUTAZIONE di controllo: M8-A10 (D8), coppe/nullo.s non azzera le coppe nemmeno in Adventure. Voce a10-coppe-avventura, atteso 1.
# M8, reliquia d'oro in Battle (0x21, docs/notes/m8-reliquie-fattibilita.md): con la reliquia un round perso azzera le coppe, come nell'Adventure.
# M8-A10 (D8): un round nullo con la gemma o il cristallo in Battle non cancella più le coppe già vinte.
# Il gioco, a fine round senza vincitore (_gameMode 0x8000... col bit 0x40, 0x20 o 0x80 di _minigameMode acceso), azzera i quattro
# byte 0x8005a6e0-0x8005a6e3 con un ciclo: è la regola dell'Adventure, dove gemma e cristallo si giocano a coppe singole.
# Qui il ciclo diventa una sola parola (l'indirizzo è allineato) e lo spazio liberato controlla il bit 0 del modo: in
# Battle le coppe restano e la scritta resta FAIL; in Adventure (bit 0 spento) si azzerano come prima.
# Sede: motore (voce 991), sul posto, 0x80082b38-0x80082b58 (8 parole). a0 = 0x8005a614, v0 = _minigameMode, come nell'originale.
.set noreorder
.set noat
    andi  $v1, $v0, 0x1e0              # nessuna sfida: ramo originale
    beqz  $v1, . + 0xe8                # 0x80082c24
    andi  $v0, $v0, 0x21
    xori  $v0, $v0, 1
    beqz  $v0, . + 0x10                # Battle senza reliquia: coppe salve, 0x80082b58
    nop
    nop                                # MUTAZIONE: niente azzeramento, nemmeno in Adventure
    nop

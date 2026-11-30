# prova-p4

Mod di prova di M8-P4-2. Mette Komodo Joe, Pinstripe, Papu Papu e Ripper Roo al posto di Coco, N. Brio, Koala Kong e Rilla Roo. La sostituzione è a soli dati e non cambia nessuna riga di codice del gioco. La mod non si pubblica.

In Crate Crush cambiano le quattro coppie `crate`. Alla Character Select cambiano il modello del podio (voci 130 e 131) e le miniature. Cambiano i ritratti 64×32 della voce 731 (podio finale e Load Game) e delle sue 21 copie identiche (voci 312, 328, 338, 348, 360, 366, 374, 394, 410, 424, 434, 442, 500, 514, 524, 532, 546, 560, 576, 590, 602), da cui l'HUD in partita legge i ritratti dell'arena.

## Come si prepara

1. Le coppie stanno fuori dal repository, nelle cartelle di lavoro delle prove:

   - `2026-11-28-m8-komodo\uscita\` — `987-komodo.tex`, `988-komodo.mdl`
   - `2026-11-28-m8-pinstripe\uscita\` — `983-pinstripe.tex`, `984-pinstripe.mdl`
   - `2026-11-28-m8-papu\uscita\` — `975-papu-senza-bastone.tex`, `976-papu-senza-bastone.mdl`
   - `2026-11-28-m8-ripper-texture\uscita\` — `977-ripper-texture.tex`, `978-ripper-texture.mdl`

   I PNG delle miniature e dei ritratti stanno in `C:\dev\crashbash-online-tools\lavoro\2026-11-29-m8-p4-2-miniature\uscita\`.

2. Dalla radice del repository lancia `python -I game/mods/prova-p4/genera_p4.py`. Senza argomenti usa `C:\dev\crashbash-online-tools\lavoro` e la cartella dei PNG qui sopra. Lo script controlla gli SHA-256, chiama `podio_selezione.sostituisci_quattro` e poi `ritratti_p4.scrivi_2d`, e scrive gli undici binari in `p4/`. I `.mdl` delle coppie e le voci 130, 131 e 731 ricevono zeri in coda fino alla dimensione della voce, quando il contenuto è più corto. La cartella `p4/` è ignorata da Git.

3. Dalla radice del repository costruisci con `python -I tools/build.py --mod prova-p4`.

`game/disc.json` non ha una sezione per la voce 731. La `buildList.txt` usa la sezione `tex130` (offset `0x00c52800`) con delta `0x2abe800`: la somma è `0x03711000`, l'inizio della voce 731. Le 21 copie usano lo stesso `p4/tex731.bin` con il delta dato dall'offset della copia meno `0x00c52800`. Le coppie senza sezione propria usano lo stesso espediente delle prove da cui sono copiate.

Tetti dei settori, che lo script non supera: voce 130 al più 62, voce 131 al più 136, voce 731 al più 23. Un settore è 2048 byte.

## Escluso

Il Load Game non si raggiunge con le sequenze di tasti del banco. I ritratti di quella schermata, che stanno nella stessa voce 731, restano esclusi dalla prova in gioco.

## Mutazione

`game/mods/mutazione-p4/` scrive solo le quattro coppie `crate` e lascia 130, 131 e 731 originali. Si genera con `python -I game/mods/prova-p4/genera_p4.py --mutazione`. La voce della Character Select deve dare l'esito opposto rispetto a questa mod.

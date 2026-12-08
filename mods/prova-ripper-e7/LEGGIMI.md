# prova-ripper-e7

Variante di `prova-p4` per la sola prova di Ripper Roo e7 (2026-12-08): stessa mod, con la coppia `2026-12-08-m8-ripper-e7\uscita\` (`977-ripper-texture.tex`, `978-ripper-texture.mdl`) al posto della e6 e il salto dell'intro nel `buildList.txt`. `prova-p4` non si tocca finché il proprietario non approva. Il resto di questo file descrive `prova-p4`. Dettagli: `docs/notes/m8-ripper-e7.md`.

# prova-p4

Mod di prova di M8-P4-2 e M8-P4-3. Mette Komodo Joe, Pinstripe, Papu Papu e Ripper Roo al posto di Coco, N. Brio, Koala Kong e Rilla Roo. La sostituzione è a soli dati e non cambia nessuna riga di codice del gioco. La mod non si pubblica.

In Crate Crush cambiano le quattro coppie `crate`. Alla Character Select cambiano il modello del podio (voci 130 e 131) e le miniature. Cambiano i ritratti 64×32 della voce 731 (podio finale e Load Game) e delle sue 21 copie identiche (voci 312, 328, 338, 348, 360, 366, 374, 394, 410, 424, 434, 442, 500, 514, 524, 532, 546, 560, 576, 590, 602), da cui l'HUD in partita legge i ritratti dell'arena.

Da M8-P4-3 cambiano anche le 16 coppie dei quattro personaggi nuovi in `crate2` (Polar Push), `tank` (Tank Wars), `ball` (Ballistix e Oxide Ride) e nel podio di fine torneo (famiglia `warp`, voci 743-756).

Da M8-P4-4 cambiano le 20 coppie con mezzo: `race` (Crash Dash, voci 815-822), `splash` (Splash Dash, voci 799-806), `dino` (Dragon Drop, voci 831-838), `polar` (Melt Panic, voci 911-916 e 923-924) e `polar2` (Tilt Panic e Manic Panic, voci 943-948 e 955-956). Il mezzo originale dello slot resta; si sostituisce solo il pilota. `polar` e `polar2` di Coco, Brio e Kong hanno lo stesso `.mdl` originale per taglia, ma sono voci diverse del DAT: un file per voce.

Da M8-P4-5 cambiano le 12 coppie con attrezzo: `pogo` (Pogo Pandemonium, livelli 10-13, voci 959-960, 963-964, 967-968 e 971-972), `kegs` (Keg Kaboom, livello 30, voci 863-866, 869-870 e 875-876) e `mallet` (Mallet Mash, livello 29, voci 847-848, 851-852, 855-856 e 859-860). L'attrezzo originale dello slot resta; si sostituisce solo il personaggio.

## Come si prepara

1. Le coppie stanno fuori dal repository, nelle cartelle di lavoro delle prove:

   - `2026-11-28-m8-komodo\uscita\` — `987-komodo.tex`, `988-komodo.mdl`
   - `2026-12-04-m8-pinstripe-faccia\uscita\` — `983-pinstripe.tex`, `984-pinstripe.mdl` (faccia ripassata con le pupille, 2026-12-04)
   - `2026-11-28-m8-papu\uscita\` — `975-papu-senza-bastone.tex`, `976-papu-senza-bastone.mdl`
   - `2026-12-06-m8-ripper-e6\uscita\` — `977-ripper-texture.tex`, `978-ripper-texture.mdl` (e6 del 2026-12-06: la cottura ibrida della e5, con la lingua separata dal petto, la camicia ricolorata per zone in rosa-grigio e i 4 vertici del rilievo del petto bloccati, sempre a 117 vertici)

   I PNG delle miniature e dei ritratti stanno in `C:\dev\crashbash-online-tools\lavoro\2026-12-01-m8-p4-miniature-lisce\uscita\`.

2. Dalla radice del repository lancia `python -I game/mods/prova-p4/genera_p4.py`. Senza argomenti usa `CRASHBASH_LAVORO`, se è impostata, altrimenti `C:\dev\crashbash-online-tools\lavoro`, e i PNG nella sottocartella `2026-12-01-m8-p4-miniature-lisce\uscita`. Lo script controlla gli SHA-256, chiama `podio_selezione.sostituisci_quattro`, `ritratti_p4.scrivi_2d`, `adatta_corpo_p4.adatta_coppia_corpo` (`crate2` e `warp`), `adatta_busto_p4.adatta_coppia_busto` (`tank` e `ball`) e `monta_pilota_p4.monta_coppia` (le 20 coppie di P4-4 e le 12 di P4-5, con i byte `crate` già letti e controllati), e scrive i binari in `p4/`. I file più corti della voce ricevono zeri in coda: le famiglie di P4-4 e di P4-5 fino alla taglia intera della voce (`completa`), il podio 43 solo fino all'ultimo settore letto. Se un adattatore fallisce o una coppia supera i settori originali, non scrive niente. La cartella `p4/` è ignorata da Git. Per cambiare il personaggio di un posto si modifica la riga di quel posto in `PERSONAGGI`, dentro `genera_p4.py`.

3. Dalla radice del repository costruisci con `python -I tools/build.py --mod prova-p4`.

`game/disc.json` non ha una sezione per la voce 731. La `buildList.txt` usa la sezione `tex130` (offset `0x00c52800`) con delta `0x2abe800`: la somma è `0x03711000`, l'inizio della voce 731. Le 21 copie usano lo stesso `p4/tex731.bin` con il delta dato dall'offset della copia meno `0x00c52800`. Le coppie senza sezione propria usano lo stesso espediente delle prove da cui sono copiate.

Tetti dei settori, che lo script non supera: voce 130 al più 62, voce 131 al più 136, voce 731 al più 23. Un settore è 2048 byte.

## Escluso

Il Load Game non si raggiunge con le sequenze di tasti del banco. I ritratti di quella schermata, che stanno nella stessa voce 731, restano esclusi dalla prova in gioco.

## Mutazione

`game/mods/mutazione-p4/` scrive solo le quattro coppie `crate` e lascia 130, 131 e 731 originali. Si genera con `python -I game/mods/prova-p4/genera_p4.py --mutazione`. La voce della Character Select deve dare l'esito opposto rispetto a questa mod.

`game/mods/mutazione-p4-3/` scrive tutto `prova-p4` tranne le 8 voci di una famiglia (`crate2`, `tank`, `ball` o `warp`), che restano originali. Si genera con `python -I game/mods/prova-p4/genera_p4.py --mutazione-p4-3 <famiglia>`. Lo script scrive anche il `buildList.txt` di quella mod, ignorato da Git insieme a `p4/`. La voce di banco della famiglia esclusa deve dare l'esito opposto rispetto a `prova-p4`.

`game/mods/mutazione-p4-4/` scrive tutto `prova-p4` tranne le 8 voci di una famiglia di P4-4 (`race`, `splash`, `dino`, `polar` o `polar2`), che restano originali. Si genera con `python -I game/mods/prova-p4/genera_p4.py --mutazione-p4-4 <famiglia>`. Lo script scrive anche il `buildList.txt` di quella mod, ignorato da Git insieme a `p4/`. Ogni lancio sovrascrive la famiglia precedente. La voce di banco della famiglia esclusa deve dare l'esito opposto rispetto a `prova-p4`.

`game/mods/mutazione-p4-5/` scrive tutto `prova-p4` tranne le 8 voci di una famiglia di P4-5 (`pogo`, `kegs` o `mallet`), che restano originali. Si genera con `python -I game/mods/prova-p4/genera_p4.py --mutazione-p4-5 <famiglia>`. Lo script scrive anche il `buildList.txt` di quella mod, ignorato da Git insieme a `p4/`. Ogni lancio sovrascrive la famiglia precedente. La voce di banco della famiglia esclusa deve dare l'esito opposto rispetto a `prova-p4`.

`--mutazione-insieme` è l'opposto di `--mutazione-p4-3`, `--mutazione-p4-4` e `--mutazione-p4-5`: scrive solo le 8 voci di ciascuna famiglia scelta, e tutto il resto resta originale. Le famiglie devono stare tutte in P4-3 (destinazione `mutazione-p4-3`), tutte in P4-4 (destinazione `mutazione-p4-4`) oppure tutte in P4-5 (destinazione `mutazione-p4-5`). Si usa per le voci di banco che caricano più famiglie: due insiemi complementari coprono le famiglie cambiate, e ogni famiglia sta in uno solo. Sulle cinque famiglie di P4-4 l'esempio resta `race dino polar2` e `splash polar`. Sulle tre di P4-5:

```
python -I game/mods/prova-p4/genera_p4.py --mutazione-insieme kegs mallet
python -I game/mods/prova-p4/genera_p4.py --mutazione-insieme pogo
```

È esclusiva con `--mutazione`, `--mutazione-p4-3`, `--mutazione-p4-4` e `--mutazione-p4-5`. Ogni lancio sovrascrive la mod di destinazione.

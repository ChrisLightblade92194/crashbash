# prova-penta-pinne

Mod di prova di M8-P8 con le pinne rigide. Mette Penta Penguin al posto di Rilla Roo (personaggio 8) in Crate Crush, come `prova-penta` con le piume nere, ma con le pinne cambiate:

- ogni pinna ha una lunghezza fissa di 320, uguale in tutte le pose (rapporto massimo/minimo 1,004);
- nelle clip di presa (PICKUP, HOLD, HOLD_SLOW, HOLD_THROW) la pinna ruota dalla radice verso la mano di Rilla, girando attorno alla cassa quando una punta arriva a meno di 150 dal suo centro (la lama può ancora entrare in parte nella cassa, come in `prova-penta`);
- nelle altre clip la pinna segue la direzione delle pose approvate di `prova-penta`.

La sostituzione è a soli dati: voce 977 (`.tex`) e voce 978 (`.mdl`) del DAT, con i record per fotogramma e i punti d'aggancio di Rilla. Le ultime due righe di `buildList.txt` saltano l'intro della R1, solo per la prova. La mod non si pubblica.

## Come si prepara

1. La coppia nasce fuori dal repository con `pinne_rigide.py coppia --lunghezza 320 320 --riferimento nere --uscita N320`, nell'area di lavoro `C:\dev\crashbash-online-tools\lavoro\2026-12-07-m8-penta-pinne\`. Servono `penta.tex` e `penta.mdl`.
2. Dalla cartella di questa mod lancia `python -I genera_penta_pinne.py <cartella della coppia>`. Lo script controlla gli SHA-256 e scrive `penta/tex977.bin` e `penta/mdl978.bin`, con gli zeri in coda fino ai 227 114 byte della voce 978. La cartella `penta/` è ignorata da Git.
3. Dalla radice del repository costruisci con `python -I tools/build.py --mod prova-penta-pinne`.

Esito: `docs/notes/m8-p8-penta.md`, sezione «Pinne rigide».

# prova-p3-cameo

Mod di prova di M8-P3. Mette il Ripper Roo del cameo di El Pogo Loco al posto di Rilla Roo (personaggio 8). La coppia sostituita è quella della famiglia crate: voce 977 (`.tex`) e voce 978 (`.mdl`) del DAT. La sostituzione è a soli dati e non cambia nessuna riga di codice del gioco. La mod non si pubblica.

## Come si prepara

1. Genera la coppia del cameo fuori dal repository con `converti_cameo.py`. La procedura è nella nota `docs/notes/m8-p2-modello-ripper-roo.md`, sezione «Variante». Servono `977-cameo.tex` e `978-cameo.mdl`.
2. Dalla cartella di questa mod lancia `python -I genera_cameo.py <cartella della coppia>`. Lo script controlla gli SHA-256 della coppia e scrive `cameo/tex977.bin` e `cameo/mdl978.bin`. Il `.mdl` riceve zeri in coda fino ai 227 114 byte della voce 978. La cartella `cameo/` è ignorata da Git, perché contiene dati derivati dal gioco.
3. Dalla radice del repository costruisci con `python -I tools/build.py --mod prova-p3-cameo --out <cartella>`. Il file `modifiche.json` deve elencare solo le voci 977 e 978.

Le sezioni `tex977` e `mdl978` stanno in `game/disc.json`, con indirizzo `0x80000000` e, nel campo `offset`, l'inizio della voce nel file.

## Mutazione di controllo

La mod gemella `../mutazione-p3-cameo/` scrive solo la voce 977 e lascia il `.mdl` di Rilla. I suoi binari si generano con `python -I genera_cameo.py <cartella della coppia> --mutazione`. Nella suite `tools/regressione_m8_p3.json` la voce dà 1 con questa mod e 0 con la mutazione.

Scheda del lotto: `docs/superpowers/plans/2026-11-27-m8-p3-scheda.md`. Esito: `docs/notes/m8-p3-prova-in-gioco.md`.

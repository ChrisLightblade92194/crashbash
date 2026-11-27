# prova-p7-aku

Mod di prova di M8-P7. Mette Crash con la maschera di Aku Aku semplificata al posto di Coco (personaggio 2). La maschera è una tavola con il disegno nella texture, agganciata alla testa. La coppia sostituita è quella della famiglia crate: voce 987 (`.tex`) e voce 988 (`.mdl`) del DAT. La sostituzione è a soli dati e non cambia nessuna riga di codice del gioco. La mod non si pubblica.

## Come si prepara

1. Genera la coppia fuori dal repository con `costruisci.py`. La procedura è nella nota `docs/notes/m8-p7-aku-aku.md`. Servono `987-aku.tex` e `988-aku.mdl`.
2. Dalla cartella di questa mod lancia `python -I genera_aku.py <cartella della coppia>`. Lo script controlla gli SHA-256 della coppia e scrive `aku/tex987.bin` e `aku/mdl988.bin`. Il `.mdl` riceve zeri in coda fino ai 215 678 byte della voce 988. La cartella `aku/` è ignorata da Git, perché contiene dati derivati dal gioco.
3. Dalla radice del repository costruisci con `python -I tools/build.py --mod prova-p7-aku --out <cartella>`. Il file `modifiche.json` deve elencare solo le voci 987 e 988.

Le sezioni `tex987` e `mdl988` stanno in `game/disc.json`, con indirizzo `0x80000000` e, nel campo `offset`, l'inizio della voce nel file.

## Mutazione di controllo

La mod gemella `../mutazione-p7-aku/` scrive solo la voce 987 e lascia il `.mdl` di Coco. I suoi binari si generano con `python -I genera_aku.py <cartella della coppia> --mutazione`. Nella suite `tools/regressione_m8_p7.json` la voce dà 1 con questa mod e 0 con la mutazione.

Scheda del lotto: `docs/superpowers/plans/2026-11-27-m8-p7-scheda.md`. Esito: `docs/notes/m8-p7-aku-aku.md`.

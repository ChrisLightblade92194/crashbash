# prova-p3-crash1

Mod di prova di M8-P3. Mette il Ripper Roo di Crash Bandicoot 1 (decimato a circa 120 vertici, con le pose di Rilla Roo trasferite per regioni e con colori sfumati per vertice da un'illuminazione fissa) al posto di Rilla Roo (personaggio 8). La coppia sostituita è quella della famiglia crate: voce 977 (`.tex`) e voce 978 (`.mdl`) del DAT. La sostituzione è a soli dati e non cambia nessuna riga di codice del gioco. La mod non si pubblica. La mod del cameo (`../prova-p3-cameo/`) resta intatta, per confrontare le due ISO.

## Come si prepara

1. Genera la coppia fuori dal repository con `conversione/converti_regioni.py` dell'area di lavoro `C:\dev\crashbash-online-tools\lavoro\2026-11-26-m8-p2\`. Servono `977-ripper.tex` e `978-ripper.mdl` in `uscita/`. Lo scrittore è `tools/mdl_scrivi.py`, con il riempimento delle clip vicine al tetto d'heap (nessuna clip di questa coppia ci arriva: la geometria, le pose e le UV sono identiche a quelle di P2; cambiano solo i colori per vertice).
2. Dalla cartella di questa mod lancia `python -I genera_crash1.py <cartella della coppia>`. Lo script controlla gli SHA-256 della coppia e scrive `crash1/tex977.bin` e `crash1/mdl978.bin`. Il `.mdl` riceve zeri in coda fino ai 227 114 byte della voce 978. La cartella `crash1/` è ignorata da Git, perché contiene dati derivati dal gioco.
3. Dalla radice del repository costruisci con `python -I tools/build.py --mod prova-p3-crash1`. Il file `modifiche.json` deve elencare solo le voci 977 e 978.

Le sezioni `tex977` e `mdl978` stanno in `game/disc.json`, con indirizzo `0x80000000` e, nel campo `offset`, l'inizio della voce nel file.

Limite noto: le braccia mancano. Nelle pose di presa il corpo compare senza le mani.

Scheda del lotto: `docs/superpowers/plans/2026-11-27-m8-p3-scheda.md`. Esito: `docs/notes/m8-p3-prova-in-gioco.md`, sezione «Coppia di Crash 1».

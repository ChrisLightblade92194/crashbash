# prova-fake-crash

Mod di prova di M8. Mette Fake Crash al posto di Coco (personaggio 2) in Crate Crush. Fake Crash è la mesh di Crash di Crash Bash (voce 990) con il viso di Fake Crash accettato dal proprietario il 2026-12-06: dentoni quadrati, monociglio marrone a punte e occhi socchiusi. Le pose vengono da Coco per regioni. La coppia sostituita è quella della famiglia crate: voce 987 (`.tex`) e voce 988 (`.mdl`) del DAT. La sostituzione è a soli dati. Il codice del gioco cambia solo per lo skip dell'intro della R1. La mod non si pubblica.

## Come si prepara

1. Genera la coppia fuori dal repository con `costruisci.py`. La procedura è nella nota `docs/notes/m8-fake-crash.md`. Servono `987-fake-crash.tex` e `988-fake-crash.mdl`.
2. Dalla cartella di questa mod lancia `python -I genera_fake_crash.py <cartella della coppia>`. Lo script controlla gli SHA-256 della coppia e scrive `fake-crash/tex987.bin` e `fake-crash/mdl988.bin`. Il `.mdl` riceve zeri in coda fino ai 215 678 byte della voce 988. La cartella `fake-crash/` è ignorata da Git, perché contiene dati derivati dal gioco.
3. Dalla radice del repository costruisci con `python -I tools/build.py --mod prova-fake-crash`. Il file `modifiche.json` deve elencare le voci 987 e 988 e le due patch dello skip dell'intro.

Le sezioni `tex987` e `mdl988` stanno in `game/disc.json`, con indirizzo `0x80000000` e, nel campo `offset`, l'inizio della voce nel file. Tenendo START all'avvio si salta l'intro.

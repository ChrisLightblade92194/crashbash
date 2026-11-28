# prova-papu

Mod di prova di M8. Mette Papu Papu (record 44 del gioco, voci 789 `.tex` e 790 `.mdl`) al posto di Koala Kong (personaggio 6). Il modello, senza il bastone, è decimato a 118 vertici saldati e porta le pose di Koala Kong, trasferite per regioni. Le 14 clip restano nell'ordine di Koala Kong. La coppia sostituita è quella della famiglia crate: voce 975 (`.tex`) e voce 976 (`.mdl`) del DAT. La sostituzione è a soli dati e non cambia nessuna riga di codice del gioco. La mod non si pubblica.

## Come si prepara

1. Genera la coppia fuori dal repository con `conversione/converti_papu.py --senza-bastone --bersaglio 118` dell'area di lavoro `C:\dev\crashbash-online-tools\lavoro\2026-11-28-m8-papu\`. Servono `975-papu-senza-bastone.tex` e `976-papu-senza-bastone.mdl` in `uscita/`. Lo scrittore è `tools/mdl_scrivi.py`, con le animazioni e i record per fotogramma di Koala Kong.
2. Dalla cartella di questa mod lancia `python -I genera_papu.py <cartella della coppia>`. Lo script controlla gli SHA-256 della coppia e scrive `papu/tex975.bin` e `papu/mdl976.bin`. Il `.mdl` riceve zeri in coda fino ai 211 402 byte della voce 976. La cartella `papu/` è ignorata da Git, perché contiene dati derivati dal gioco.
3. Dalla radice del repository costruisci con `python -I tools/build.py --mod prova-papu`. Il file `modifiche.json` deve elencare solo le voci 975 e 976.

`game/disc.json` non ha sezioni per le voci 975 e 976, e il mod-builder rifiuta un indirizzo minore di quello della sezione. La `buildList.txt` usa la sezione `tex130` (indirizzo `0x80000000`, voce 130 a `0x00c52800` del DAT) con un delta positivo: `+0x375d800` porta all'inizio della voce 975 (`0x043b0000`), `+0x375e800` all'inizio della voce 976 (`0x043b1000`).

Limiti noti: le braccia di Papu Papu sono più corte di quelle di Koala Kong e i punti d'aggancio della cassa restano quelli di Koala Kong, quindi nelle pose di presa la cassa sta un po' lontana dalle mani. Il bastone è tolto per scelta del proprietario (2026-11-28): i vertici vanno al corpo.

Esito: `docs/notes/m8-papu-papu.md`.

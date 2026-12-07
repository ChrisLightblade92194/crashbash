# prova-velo

Mod di prova di M8. Mette Velo XXVII (LOD3 di Crash Team Racing Nitro-Fueled, senza `Cloth` e senza bastone) al posto di Koala Kong (personaggio 6). Il modello è decimato a 116 vertici saldati e 212 facce e porta le pose di Koala Kong, trasferite per regioni. Le 14 clip restano nell'ordine di Koala Kong. La coppia sostituita è quella della famiglia crate: voce 975 (`.tex`) e voce 976 (`.mdl`) del DAT. La sostituzione è a soli dati e non cambia nessuna riga di codice del gioco. La mod non si pubblica.

## Come si prepara

1. Genera la coppia fuori dal repository con `conversione/converti_velo.py` dell'area di lavoro `C:\dev\crashbash-online-tools\lavoro\2026-12-07-m8-velo\` (valori predefiniti: altezza 745, avambraccio allungato di 1,2, 15 carte sul corpo). Servono `975-velo.tex` e `976-velo.mdl` in `uscita/`. Lo scrittore è `tools/mdl_scrivi.py`, con le animazioni e i record per fotogramma di Koala Kong.
2. Dalla cartella di questa mod lancia `python -I genera_velo.py <cartella della coppia>`. Lo script controlla gli SHA-256 della coppia e scrive `velo/tex975.bin` e `velo/mdl976.bin`. Il `.mdl` riceve zeri in coda fino ai 211 402 byte della voce 976. La cartella `velo/` è ignorata da Git, perché contiene dati derivati dal gioco.
3. Dalla radice del repository costruisci con `python -I tools/build.py --mod prova-velo`. Il file `modifiche.json` deve elencare solo le voci 975 e 976.

`game/disc.json` non ha sezioni per le voci 975 e 976, e il mod-builder rifiuta un indirizzo minore di quello della sezione. La `buildList.txt` usa la sezione `tex130` (indirizzo `0x80000000`, voce 130 a `0x00c52800` del DAT) con un delta positivo: `+0x375d800` porta all'inizio della voce 975 (`0x043b0000`), `+0x375e800` all'inizio della voce 976 (`0x043b1000`).

Limiti noti: le braccia di Velo sono più corte di quelle di Koala Kong e le spalle più basse. L'avambraccio è allungato di 1,2 e il braccio ruota verso la mano di Koala Kong in ogni posa; i punti d'aggancio della cassa restano quelli di Koala Kong.

Esito: `docs/notes/m8-velo.md`.

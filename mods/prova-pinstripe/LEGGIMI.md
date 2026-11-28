# prova-pinstripe

Mod di prova di M8. Mette Pinstripe di Crash 1 (modello `Pin1G`, dal disco del proprietario) al posto di Brio (personaggio 4). Il modello è decimato a 110 vertici saldati, senza facce con texture, e porta le pose di Rilla Roo, trasferite per regioni, con i fotogrammi e i punti d'aggancio di Brio; braccia, mani e mitra restano rigidi con il tronco. Le 14 clip sono riordinate come quelle di Brio. Cambia solo la voce 984 (`.mdl`) del DAT; la voce 983 (`.tex` di Brio) resta originale. La sostituzione è a soli dati e non cambia nessuna riga di codice del gioco. La mod non si pubblica.

## Come si prepara

1. Genera il `.mdl` fuori dal repository con `conversione/converti_pinstripe.py --bersaglio 110` dell'area di lavoro `C:\dev\crashbash-online-tools\lavoro\2026-11-28-m8-pinstripe\`. Serve `984-pinstripe.mdl` in `uscita/`. Servono anche il disco di Crash 1 del proprietario e l'area di lavoro di M8-P2 (strumenti di lettura di Crash 1).
2. Dalla cartella di questa mod lancia `python -I genera_pinstripe.py <cartella del .mdl>`. Lo script controlla lo SHA-256 e scrive `pinstripe/mdl984.bin`, con zeri in coda fino ai 206 126 byte della voce 984. La cartella `pinstripe/` è ignorata da Git, perché contiene dati derivati dal gioco.
3. Dalla radice del repository costruisci con `python -I tools/build.py --mod prova-pinstripe`. Il file `modifiche.json` deve elencare solo la voce 984.

`game/disc.json` non ha sezioni per le voci 983 e 984, e il mod-builder rifiuta un indirizzo minore di quello della sezione. La `buildList.txt` usa la sezione `tex977` (indirizzo `0x80000000`, voce 977 a `0x043e5000` del DAT) con un delta positivo: `+0xb3800` porta all'inizio della voce 984 (`0x04498800`).

Limiti noti: le braccia non si muovono, quindi la cassa resta sospesa lontana dalle mani. Fotogrammi per clip e punti d'aggancio sono quelli di Brio; le pose sono quelle di Rilla Roo, ricampionate sui fotogrammi di Brio. La mesh statica di Brio (mesh 1) non c'è.

Esito: il primo tentativo, con i record per fotogramma di Rilla, si fermava con un'eccezione della CPU prima della prima presa: il codice dello slot di Brio chiedeva il fotogramma 20 di BREATHE, che Rilla non ha. Ora il `.mdl` porta i fotogrammi e i blocchi d'aggancio di Brio (`converti_pinstripe.py --record brio`, predefinito) e al banco arriva alla prima presa con il personaggio 4. Dettagli in `docs/notes/m8-pinstripe.md`.

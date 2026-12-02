# prova-komodo

Mod di prova di M8. Mette Komodo Joe al posto di Coco (personaggio 2). Komodo Joe è la mesh 1 del record 58 del gioco (voci 779 `.tex` e 780 `.mdl`); la mesh 0 dello stesso record è il fratello Moe e non si usa. Il modello è decimato a 120 vertici saldati e porta le pose di Coco, trasferite per regioni. La coda è una regione propria, figlia del bacino. Le 13 clip restano nell'ordine di Coco. La mesh statica del tornado (la rotazione di Coco) resta quella di Coco, con i colori portati verso il verde di Joe. La coppia sostituita è voce 987 (`.tex`) e voce 988 (`.mdl`) del DAT. La sostituzione è a soli dati e non cambia nessuna riga di codice del gioco. La mod non si pubblica.

## Come si prepara

1. Genera la coppia fuori dal repository con `conversione/converti_komodo.py --bersaglio 120` dell'area di lavoro `C:\dev\crashbash-online-tools\lavoro\2026-11-28-m8-komodo\`. Servono `987-komodo.tex` e `988-komodo.mdl` in `uscita/`. Lo scrittore è `tools/mdl_scrivi.py`, con le animazioni, i record per fotogramma e la mesh statica di Coco.
2. Dalla cartella di questa mod lancia `python -I genera_komodo.py <cartella della coppia>`. Lo script controlla gli SHA-256 della coppia e scrive `komodo/tex987.bin` e `komodo/mdl988.bin`. Il `.mdl` riceve zeri in coda fino ai 215 678 byte della voce 988. La cartella `komodo/` è ignorata da Git, perché contiene dati derivati dal gioco.
3. Dalla radice del repository costruisci con `python -I tools/build.py --mod prova-komodo`. Il file `modifiche.json` deve elencare solo le voci 987 e 988.

`game/disc.json` ha già le sezioni `tex987` e `mdl988` (le usa anche `prova-p7-aku`): la `buildList.txt` le usa con delta 0.

Limiti noti: i punti d'aggancio della cassa restano quelli di Coco. Le braccia di Joe sono un pezzo rigido unico, come quelle di Coco. Nelle pose distese della clip DIE la coda ruota verso l'orizzontale e in tre pose resta in parte schiacciata sotto il corpo.

Esito: `docs/notes/m8-komodo-joe.md`.

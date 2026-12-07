# prova-penta

Mod di prova di M8-P8 (Build 2). Mette Penta Penguin al posto di Rilla Roo (personaggio 8) in Crate Crush. Penta viene da CTR Nitro-Fueled, decimato a 121 vertici saldati, con la testa in texture e il corpo a colori per vertice. Porta le 152 pose di Rilla, trasferite per regioni con `tools/penta_pose.py`: le 14 clip restano nell'ordine di Rilla, con gli stessi record per fotogramma e gli stessi punti d'aggancio. La coppia sostituita è voce 977 (`.tex`) e voce 978 (`.mdl`) del DAT. La sostituzione è a soli dati e non cambia nessuna riga di codice del gioco. La mod non si pubblica.

## Come si prepara

1. Genera la coppia fuori dal repository con `python -I tools/penta_pose.py --uscita <cartella> --sorgente C:\dev\crashbash-online-tools\lavoro\2026-12-02-m8-penta\sorgente` dalla radice del repository. Servono `penta.tex` e `penta.mdl`.
2. Dalla cartella di questa mod lancia `python -I genera_penta.py <cartella della coppia>`. Lo script controlla gli SHA-256 della coppia e scrive `penta/tex977.bin` e `penta/mdl978.bin`. Il `.mdl` riceve zeri in coda fino ai 227 114 byte della voce 978. La cartella `penta/` è ignorata da Git, perché contiene dati derivati dal gioco.
3. Dalla radice del repository costruisci con `python -I tools/build.py --mod prova-penta`. Il file `modifiche.json` deve elencare solo le voci 977 e 978.

`game/disc.json` ha già le sezioni `tex977` e `mdl978` (le usano anche `prova-p3-cameo` e `prova-p3-crash1`): la `buildList.txt` le usa con delta 0.

Limiti noti: le pinne di Penta sono corte, quindi la presa della cassa va giudicata in gioco. A 121 vertici gli occhi si leggono soprattutto come contorno scuro.

Esito: `docs/notes/m8-p8-penta.md`.

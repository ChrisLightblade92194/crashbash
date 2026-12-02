# prova-p3-crash1

Mod di prova di M8-P3. Mette il Ripper Roo di Crash Bandicoot 1 (decimato a 120 vertici, con le pose di Rilla Roo trasferite per regioni, tutto in texture e con l'ombreggiatura per vertice da un'illuminazione fissa) al posto di Rilla Roo (personaggio 8). La coppia sostituita è quella della famiglia crate: voce 977 (`.tex`) e voce 978 (`.mdl`) del DAT. La sostituzione è a soli dati e non cambia nessuna riga di codice del gioco. La mod non si pubblica. La mod del cameo (`../prova-p3-cameo/`) resta intatta, per confrontare le due ISO.

## Come si prepara

1. Genera la coppia fuori dal repository con `conversione/converti_texture.py` dell'area di lavoro `C:\dev\crashbash-online-tools\lavoro\2026-11-28-m8-ripper-texture\`. Servono `977-ripper-texture.tex` e `978-ripper-texture.mdl` in `uscita/`. Lo script riusa i moduli di conversione di M8-P2 e la cottura di `tools/cottura_texture.py`: i denti, gli artigli, le cinghie, le fibbie, le punte dei capelli, la lingua e la bocca sono nella texture, non più in poligoni colorati. Gli occhi restano l'immagine 3 (32×32). Lo scrittore è `tools/mdl_scrivi.py`.
2. Dalla cartella di questa mod lancia `python -I genera_crash1.py <cartella della coppia>`. Lo script controlla gli SHA-256 della coppia e scrive `crash1/tex977.bin` e `crash1/mdl978.bin`. Il `.mdl` riceve zeri in coda fino ai 227 114 byte della voce 978. La cartella `crash1/` è ignorata da Git, perché contiene dati derivati dal gioco.
3. Dalla radice del repository costruisci con `python -I tools/build.py --mod prova-p3-crash1`. Il file `modifiche.json` deve elencare solo le voci 977 e 978.

## Coppie precedenti

La coppia di M8-P2 (colori piatti per i dettagli, occhi in texture) ha `977-ripper.tex` SHA-256 `aa407b496b148ddf1533c7220d488100159558eef0abca95bf15458989f14ba9` e `978-ripper.mdl` SHA-256 `81a0e4ed1baf0f030a099cc710f4f685eb077f47bc214c204ed06c2e14c142c9`. Sta in `uscita/` dell'area `C:\dev\crashbash-online-tools\lavoro\2026-11-26-m8-p2\` e si rigenera con `conversione/converti_regioni.py` della stessa area. Per tornarci, riprendi `genera_crash1.py` dal commit `f7626ad` del sottomodulo `game`, lancialo sulla cartella `uscita/` di P2 e ricostruisci.

La prima coppia, senza sfumature per vertice, ha la stessa `.tex` e `978-ripper.mdl` SHA-256 `037309a337429a6d683c4517c1af589c7e8aed565aae0c2d047ec86b00eedfc7`. Sta in `uscita/prima-tetto/` della stessa area di P2; il suo `genera_crash1.py` è quello del commit `967873d` del sottomodulo.

Le sezioni `tex977` e `mdl978` stanno in `game/disc.json`, con indirizzo `0x80000000` e, nel campo `offset`, l'inizio della voce nel file.

Limite noto: le braccia mancano. Nelle pose di presa il corpo compare senza le mani.

Scheda del lotto: `docs/superpowers/plans/2026-11-27-m8-p3-scheda.md`. Esito: `docs/notes/m8-p3-prova-in-gioco.md`, sezione «Coppia di Crash 1»; coppia in texture: `docs/notes/m8-ripper-texture.md`.

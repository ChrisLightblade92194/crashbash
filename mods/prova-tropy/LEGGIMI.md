# prova-tropy

Mod di prova di M8, lotto B3-3. N. Tropy (Crash 3) con il diapason al posto di N. Brio (posto 4 della selezione) in Crate Crush: movimenti e sparo di Brio, colpo che parte dalla punta del diapason. Sostituisce le voci 983 (`.tex`) e 984 (`.mdl`) del DAT, a soli dati. Con lo skip dell'intro. Non si pubblica. Nome, icone, voce e ritratto restano di Brio.

## Come si prepara

1. Genera la coppia fuori dal repository con `bash v.sh converti_tropy.py` dell'area `C:\dev\crashbash-online-tools\lavoro\2026-12-29-m8-b3-3-tropy\`: scrive `uscita/983-tropy.tex` e `uscita/984-tropy.mdl`.
2. Dalla cartella di questa mod: `python -I genera_tropy.py <cartella uscita>` (controlla gli SHA-256 e scrive `tropy/tex983.bin` e `tropy/mdl984.bin`, ignorati da Git).
3. Dalla radice: `python -I tools/build.py --mod prova-tropy` (in un worktree serve `--gioco <giunzione>`).

Esito: `docs/notes/m8-n-tropy.md`.

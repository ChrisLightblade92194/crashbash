# prova-uka-b3

Mod di prova di M8, lotto B3-2. Uka Uka (Cortex con la maschera) al posto di Koala Kong (posto 6) in Crate Crush, disarmato: movimenti e calcio di Kong, cassa portata all'altezza delle sue mani. Sostituisce le voci 975 (`.tex`) e 976 (`.mdl`) del DAT, a soli dati. Con lo skip dell'intro. Non si pubblica. Nome, icone, voce e ritratto restano di Kong.

## Come si prepara

1. Genera la coppia fuori dal repository con `script/vai.sh uka 0` dell'area `C:\dev\crashbash-online-tools\lavoro\2026-12-29-m8-b3-2-uka\` e copia `uscita/975-uka.tex` e `uscita/976-uka.mdl` in `uscita/coppia/`.
2. Dalla cartella di questa mod: `python -I genera_uka.py <cartella della coppia>` (controlla gli SHA-256 e scrive `uka/tex975.bin` e `uka/mdl976.bin`, ignorati da Git).
3. Dalla radice: `python -I tools/build.py --mod prova-uka-b3` (in un worktree serve `--gioco <giunzione>`).

Esito: `docs/notes/m8-uka-uka-b3-2.md`.

# prova-komodo-e2

Mod di prova di M8. Komodo Joe al posto di Coco (personaggio 2), come `prova-komodo`, ma con le braccia mirate alla cassa: nelle clip di presa (4-7) le mani di Joe stanno sulla cassa come quelle di Coco. Sostituisce le voci 987 (`.tex`) e 988 (`.mdl`) del DAT, a soli dati. Con lo skip dell'intro. Non si pubblica.

## Come si prepara

1. Genera la coppia fuori dal repository con `conversione/converti_komodo_e2.py --bersaglio 120 --suffisso _d0.1 --direz 0.1` dell'area `C:\dev\crashbash-online-tools\lavoro\2026-12-08-m8-komodo-e2\`; copia `987-komodo_d0.1.tex` e `988-komodo_d0.1.mdl` in `uscita/` come `987-komodo-e2.tex` e `988-komodo-e2.mdl`.
2. Dalla cartella di questa mod: `python -I genera_komodo_e2.py <cartella della coppia>` (controlla gli SHA-256 e scrive `komodo-e2/tex987.bin` e `komodo-e2/mdl988.bin`, ignorati da Git).
3. Dalla radice: `python -I tools/build.py --mod prova-komodo-e2`.

Esito: `docs/notes/m8-komodo-e2.md`.

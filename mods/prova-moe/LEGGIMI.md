# prova-moe

Mod di prova di M8, lotto B3-1. Komodo Moe al posto di Rilla Roo (personaggio 8) in Crate Crush, con le braccia che si piegano al gomito. Sostituisce le voci 977 (`.tex`) e 978 (`.mdl`) del DAT, a soli dati. Con lo skip dell'intro. Non si pubblica. Nome, icone, voce e ritratto restano di Rilla.

## Come si prepara

1. Genera la coppia fuori dal repository con `conversione/converti_moe.py --bersaglio 113` dell'area `C:\dev\crashbash-online-tools\lavoro\2026-12-29-m8-b3-1-moe\`: scrive `uscita/977-moe.tex` e `uscita/978-moe.mdl`.
2. Dalla cartella di questa mod: `python -I genera_moe.py <cartella della coppia>` (controlla gli SHA-256 e scrive `moe/tex977.bin` e `moe/mdl978.bin`, ignorati da Git).
3. Dalla radice: `python -I tools/build.py --mod prova-moe` (in un worktree serve `--gioco <giunzione>`).

Esito: `docs/notes/m8-komodo-moe.md`.

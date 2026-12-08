# prova-pinstripe-e2

Mod di prova di M8: Pinstripe al posto di Brio (personaggio 4, voci 983 e 984) come `prova-pinstripe`, ma con i piedi chiusi e pieni: ogni scarpa è un guscio convesso saldato all'anello della gamba, con le facce rivolte all'esterno. La texture è identica a quella approvata. Include lo skip dell'intro (START all'avvio). Cause e misure in `docs/notes/m8-pinstripe-e2.md`. La mod non si pubblica.

1. Coppia: `C:\dev\crashbash-online-tools\lavoro\2026-12-08-m8-pinstripe-e2\uscita\finale\` (`983-pinstripe-e2.tex`, `984-pinstripe-e2.mdl`).
2. Dalla cartella della mod: `python -I genera_pinstripe_e2.py <cartella della coppia>` (controlla gli SHA-256; `pinstripe/` è ignorata da Git).
3. Build dalla radice con una junction dedicata nella toolchain (`docs/notes/mod-builder-cli.md`).

# prova-velo-4

Quarta prova di M8 per Velo XXVII al posto di Koala Kong (personaggio 6, voci 975 `.tex` e 976 `.mdl`). Geometria, pose e presa sono quelle di `prova-velo-3`; cambiano solo i colori:

- piastrelle della veste con le sfumature: luce per quota sul tronco (ombra sotto il colletto e verso la cintura, pancia piena), finestra del davanti più chiara al centro, pantaloni e piedi sfumati, polsini cilindrici, medaglione e bordi d'oro con riflessi, grana leggera sulla stoffa;
- luce dei vertici più contrastata sul corpo (0,4 + 0,85 invece di 0,65 + 0,45) più una luce di riempimento da dietro e dall'alto (0,55), così anche il retro ha una sfumatura; la testa resta com'era.

In fondo alla `buildList.txt` c'è lo skip dell'intro della R1 (tenere START all'avvio).

## Come si prepara

1. Genera la coppia fuori dal repository con `conversione/converti_velo3.py --nome velo4 --sfumature --luce 0.4,0.85,0.55` dell'area `C:\dev\crashbash-online-tools\lavoro\2026-12-07-m8-velo-3\`.
2. Dalla cartella di questa mod lancia `python -I genera_velo.py <cartella della coppia>`: controlla gli SHA-256 e scrive `velo/` (ignorata da Git).
3. Dalla radice del repository costruisci con `python -I tools/build.py --mod prova-velo-4`.

Sezione `tex130` con delta positivo come in `prova-velo`. Esito: `docs/notes/m8-velo.md`, «Quarta prova».

# prova-velo-2

Seconda prova di M8 per Velo XXVII al posto di Koala Kong (personaggio 6, voci 975 `.tex` e 976 `.mdl`). Parte da `prova-velo` e cambia solo la coppia:

- i quattro vertici del tappo delle gambe (quota oltre 200) seguono il tronco: in camminata il tappo non esce più dalla schiena della veste, ed era la causa del bianco visto da dietro;
- la veste è ridipinta: pieghe verticali, orlo oro e rosso ai piedi, colletto, medaglione e polsini d'oro, avambracci verdi. Il viso e la corporatura restano quelli della prima prova.

In fondo alla `buildList.txt` c'è lo skip dell'intro della R1 (tenere START all'avvio).

## Come si prepara

1. Genera la coppia fuori dal repository con `conversione/converti_velo2.py --nome velo2` dell'area `C:\dev\crashbash-online-tools\lavoro\2026-12-07-m8-velo-2\`.
2. Dalla cartella di questa mod lancia `python -I genera_velo.py <cartella della coppia>`: controlla gli SHA-256 e scrive `velo/` (ignorata da Git).
3. Dalla radice del repository costruisci con `python -I tools/build.py --mod prova-velo-2`.

Sezione `tex130` con delta positivo come in `prova-velo`. Esito: `docs/notes/m8-velo.md`, «Seconda prova».

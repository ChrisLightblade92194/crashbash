# prova-velo-3

Terza prova di M8 per Velo XXVII al posto di Koala Kong (personaggio 6, voci 975 `.tex` e 976 `.mdl`). Parte da `prova-velo-2` e cambia solo la coppia:

- tunica regale senza righe: tunica viola con colletto rosso e oro, medaglione d'oro a V con catena, cintura rossa con fibbia a V, orlo rosso con borchie d'oro, polsini rossi con borchie, pantaloni indaco, stivali rossi con bordo d'oro;
- elmo d'oro ricavato dalla calotta della testa, con una cresta viola; colletto alto viola e rosso; pizzetto viola;
- braccio rigido nelle clip PICKUP, HOLD, HOLD_SLOW e HOLD_THROW: la cassa afferrata sta più nella mano.

Viso, corporatura e pose restano quelli della seconda prova.

In fondo alla `buildList.txt` c'è lo skip dell'intro della R1 (tenere START all'avvio).

## Come si prepara

1. Genera la coppia fuori dal repository con `conversione/converti_velo3.py --nome velo3` dell'area `C:\dev\crashbash-online-tools\lavoro\2026-12-07-m8-velo-3\`.
2. Dalla cartella di questa mod lancia `python -I genera_velo.py <cartella della coppia>`: controlla gli SHA-256 e scrive `velo/` (ignorata da Git).
3. Dalla radice del repository costruisci con `python -I tools/build.py --mod prova-velo-3`.

Sezione `tex130` con delta positivo come in `prova-velo`. Esito: `docs/notes/m8-velo.md`, «Terza prova».

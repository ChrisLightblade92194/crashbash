# prova-velo-5

Quinta prova di M8 per Velo XXVII al posto di Koala Kong (personaggio 6, voci 975 `.tex` e 976 `.mdl`). È `prova-velo-4` (tunica regale sfumata, luce di riempimento sul retro, cassa nella mano) con gli avambracci attaccati ai polsini:

- la radice del braccio verde, che prima partiva sul bordo del polsino, arretra di 50 unità dentro la manica e si allarga di 1,4 attorno all'asse del braccio; la mano non si muove;
- il gomito, che prima stava a circa 40 unità dalla radice, va al centro del polsino: quando il gomito si piega, la radice resta nella manica.

La texture è identica a quella della quarta prova.

In fondo alla `buildList.txt` c'è lo skip dell'intro della R1 (tenere START all'avvio).

## Come si prepara

1. Genera la coppia fuori dal repository con `conversione/converti_velo3.py --nome velo5 --sfumature --luce 0.4,0.85,0.55 --attacco 50,1.4` dell'area `C:\dev\crashbash-online-tools\lavoro\2026-12-07-m8-velo-3\`.
2. Dalla cartella di questa mod lancia `python -I genera_velo.py <cartella della coppia>`: controlla gli SHA-256 e scrive `velo/` (ignorata da Git).
3. Dalla radice del repository costruisci con `python -I tools/build.py --mod prova-velo-5`.

Sezione `tex130` con delta positivo come in `prova-velo`. Esito: `docs/notes/m8-velo.md`, «Quinta prova».

# mutazione-s2-4

Mutazioni di controllo di M8-S2-4 (set `ctr`, mezzi). Ogni mutazione contiene solo le coppie dei mezzi scelti (`race`, `splash`, `dino`, `polar`, `polar2`), limitate ai posti pronti di `CELLE_P44_CTR` e `CELLE_D5_CTR` in `../prova-p4/genera_p4.py`, con le righe di `prova-s2/buildList.txt`; tutto il resto resta originale, coppie `crate`, podio, 2D e P4-3 compresi. Le voci della suite `tools/regressione_m8_s2.json` dei mezzi assenti devono dare 0. La mod non si pubblica.

`p4/` e `buildList.txt` si generano con `python -I ../prova-p4/genera_p4.py --set ctr --mutazione-insieme <famiglie>` e sono ignorati da Git. Ogni lancio sovrascrive il precedente. Insiemi complementari: `race dino` e `splash` (parte (a)), `polar` e `polar2` (parte (b): le voci di Polar Push pescano da `polar` o da `polar2` secondo il numero di giocatori, quindi ciascuna famiglia si prova da sola).

Con `polar` e `polar2` le righe comprendono quelle dell'indice del DAT delle voci cresciute, prese da `../prova-s2/indice/`.

Con una sola famiglia dell'orso la suite del repository esce con 2 invece di dare 0: gli intervalli dichiarati arrivano alla dimensione cresciuta, ma le voci della famiglia assente sono quelle originali, più corte. Per avere il verdetto serve una copia di lavoro della suite con quegli estremi portati alla dimensione originale (923 `0x12e8`, 924 e 956 `0x1b8a0`).

# mutazione-s2-5

Mutazioni di controllo di M8-S2-5 (set `ctr`, attrezzi). Ogni mutazione contiene solo le coppie delle famiglie scelte (`pogo`, `kegs`, `mallet`) ai posti 4, 6 e 8 di `CELLE_P45_CTR` e al posto 2 di `CELLE_D5_P45_CTR` in `../prova-p4/genera_p4.py`, con le righe di `prova-s2/buildList.txt`; tutto il resto resta originale, coppie `crate`, podio, 2D, P4-3 e mezzi compresi. Le voci della suite `tools/regressione_m8_s2.json` degli attrezzi assenti devono dare 0. La mod non si pubblica.

`p4/` e `buildList.txt` si generano con `python -I ../prova-p4/genera_p4.py --set ctr --mutazione-insieme <famiglie>` e sono ignorati da Git. Ogni lancio sovrascrive il precedente. Due insiemi complementari: `kegs mallet` e `pogo`.

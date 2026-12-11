# mutazione-s2-3

Mutazioni di controllo di M8-S2-3 (set `ctr`). Ogni mutazione contiene solo le coppie delle famiglie di P4-3 scelte (`crate2`, `warp`, `tank`, `ball`), con le righe di `prova-s2/buildList.txt`; tutto il resto resta originale, coppie `crate`, podio e 2D compresi. Le voci della suite `tools/regressione_m8_s2.json` delle famiglie assenti devono dare 0. La mod non si pubblica.

`p4/` e `buildList.txt` si generano con `python -I ../prova-p4/genera_p4.py --set ctr --mutazione-insieme <famiglie>` e sono ignorati da Git. Ogni lancio sovrascrive il precedente. Due insiemi complementari: `crate2 ball` e `warp tank`. Le celle in attesa (`CELLE_IN_ATTESA_CTR` in `genera_p4.py`) restano originali anche qui.

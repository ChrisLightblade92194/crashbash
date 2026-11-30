# mutazione-p4-3

Mutazione di controllo di M8-P4-3. Contiene tutto `prova-p4` tranne le 8 voci di una famiglia (`crate2`, `tank`, `ball` o `warp`), che restano originali. La voce di banco di quella famiglia, nella suite `tools/regressione_m8_p4.json`, deve dare l'esito opposto rispetto a `prova-p4`. La mod non si pubblica.

`p4/` e `buildList.txt` si generano con `python -I ../prova-p4/genera_p4.py --mutazione-p4-3 <famiglia>` e sono ignorati da Git. Ogni lancio sovrascrive la famiglia precedente. Procedura completa nel `LEGGIMI.md` di `prova-p4`.

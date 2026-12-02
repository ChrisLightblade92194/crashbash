# mutazione-p4-5

Mutazione di controllo di M8-P4-5. Contiene tutto `prova-p4` tranne le 8 voci di una famiglia (`pogo`, `kegs` o `mallet`), che restano originali. La voce di banco di quella famiglia, nella suite `tools/regressione_m8_p4.json`, deve dare l'esito opposto rispetto a `prova-p4`. La mod non si pubblica.

`p4/` e `buildList.txt` si generano con `python -I ../prova-p4/genera_p4.py --mutazione-p4-5 <famiglia>` e sono ignorati da Git. Ogni lancio sovrascrive la famiglia precedente. Procedura completa nel `LEGGIMI.md` di `prova-p4`.

La stessa cartella riceve una mutazione a insieme, se tutte le famiglie scelte stanno in P4-5. Contiene solo le 8 voci di ciascuna famiglia scelta; il resto resta originale. Serve alle voci di banco che caricano più famiglie. Due insiemi complementari:

```
python -I ../prova-p4/genera_p4.py --mutazione-insieme kegs mallet
python -I ../prova-p4/genera_p4.py --mutazione-insieme pogo
```

Ogni lancio sovrascrive l'insieme precedente. Un insieme di sole famiglie di P4-3 scrive in `mutazione-p4-3`; uno di sole famiglie di P4-4 scrive in `mutazione-p4-4`.

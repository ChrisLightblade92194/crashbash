# mutazione-p7-aku

Mutazione di controllo di M8-P7. Scrive solo il `.tex` della maschera (voce 987) e lascia il `.mdl` di Coco (voce 988). La voce `p7-aku-crate-crush` della suite `tools/regressione_m8_p7.json` dà 1 con `prova-p7-aku` e deve dare 0 con questa mod. Così si prova che la differenza viene dal `.mdl` in RAM e non dal solo `.tex`.

`aku/tex987.bin` si genera con `python -I ../prova-p7-aku/genera_aku.py <cartella della coppia> --mutazione` ed è ignorato da Git. Procedura completa nel `LEGGIMI.md` di `prova-p7-aku`. La mod non si pubblica.

**Per la corsa del banco serve un ritocco a mano.** `build.py` aggiunge il caricatore dei modelli `0x80027790:settori` solo quando la mod scrive una voce `.mdl`. Questa mod scrive solo il `.tex`, quindi il suo `modifiche.json` non lo dichiara. Prima della corsa, copia il `modifiche.json` e aggiungi `"caricatori": ["0x80027790:settori"]`, come in `mutazione-p3-cameo`.

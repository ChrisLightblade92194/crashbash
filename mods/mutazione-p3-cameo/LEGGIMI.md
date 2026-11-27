# mutazione-p3-cameo

Mutazione di controllo di M8-P3. Scrive solo il `.tex` del cameo (voce 977) e lascia il `.mdl` di Rilla Roo (voce 978). La voce `p3-cameo-crate-crush` della suite `tools/regressione_m8_p3.json` dà 1 con `prova-p3-cameo` e deve dare 0 con questa mod. Così si prova che la differenza viene dal `.mdl` in RAM e non dal solo `.tex`.

`cameo/tex977.bin` si genera con `python -I ../prova-p3-cameo/genera_cameo.py <cartella della coppia> --mutazione` ed è ignorato da Git. Procedura completa nel `LEGGIMI.md` di `prova-p3-cameo`. La mod non si pubblica.

**Per la corsa del banco serve un ritocco a mano.** `build.py` aggiunge il caricatore dei modelli `0x80027790:settori` solo quando la mod scrive una voce `.mdl`. Questa mod scrive solo il `.tex`, quindi il suo `modifiche.json` non lo dichiara, e il banco si ferma con «intervallo del DAT non coperto: voce 977» (uscita 2). Prima della corsa, copia il `modifiche.json` e aggiungi `"caricatori": ["0x80027790:settori"]`. Il caricatore installa solo il punto d'arresto passivo che vede la lettura di gruppo delle voci 977 e 978, lo stesso della mod completa. La copia usata il 2026-11-27 è `evidence\m8\p3\mutazione-p3-cameo.modifiche-banco.json` nel repository degli strumenti.

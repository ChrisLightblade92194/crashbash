# prova-b3

Mod di prova di M8-B3-5: i quattro personaggi della Build 3 (Aku Aku, N. Tropy, Uka Uka, Komodo Moe) ai posti 2, 4, 6 e 8, con le coppie delle casse e il podio 3D della selezione (voci 130 e 131). Sul podio N. Tropy è a mani vuote.

Stato: manca il 2D (miniature e ritratti, voce 731), in attesa dei disegni approvati. Le altre dodici famiglie non sono comprese.

```powershell
python -I game/mods/prova-b3/genera_b3.py
```

Legge le coppie approvate da `CRASHBASH_LAVORO` (o da `C:\dev\crashbash-online-tools\lavoro`) e scrive `p4/`, ignorata da Git. Poi `python -I tools/build.py --mod prova-b3`.

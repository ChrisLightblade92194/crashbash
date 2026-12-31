# prova-b3

Mod di prova di M8-B3-5 e M8-B3-6: i quattro personaggi della Build 3 (Aku Aku, N. Tropy, Uka Uka, Komodo Moe) ai posti 2, 4, 6 e 8, con le coppie delle casse, il podio 3D della selezione (voci 130 e 131), le miniature e i ritratti (731 e le 21 copie). Da M8-B3-6 comprende anche le famiglie `crate2`, `warp`, `tank` e `ball` ai quattro posti. Sul podio e nelle famiglie N. Tropy è a mani vuote.

I mezzi (`race`, `splash`, `dino`, `polar`, `polar2`) e gli attrezzi (`pogo`, `kegs`, `mallet`) non sono compresi: lì restano i personaggi del gioco.

```powershell
python -I game/mods/prova-b3/genera_b3.py
```

Legge le coppie approvate da `CRASHBASH_LAVORO` (o da `C:\dev\crashbash-online-tools\lavoro`) e scrive `p4/`, ignorata da Git. Poi `python -I tools/build.py --mod prova-b3`.

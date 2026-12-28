# prova-s2

Prova di M8-S2-1 (strumenti per set). Costruisce solo le quattro coppie `crate` dell'insieme `ctr` (Fake Crash, N. Oxide A7, Velo 5, Penta con le pinne N320) al posto di Coco, N. Brio, Koala Kong e Rilla Roo, passando dai profili di `tools/set_p4.py`. La sostituzione è a soli dati. La mod non si pubblica.

1. Lancia `python -I genera_s2.py [<cartella lavoro>]`: esegue `genera_p4.py --set ctr`, confronta l'SHA-256 degli otto file con `RIFERIMENTI` di `../set-ctr-4/genera_set.py` e scrive `p4/` (ignorata da Git). Se un SHA differisce non scrive nulla.
2. Dalla radice del repository: `python -I tools/build.py --mod prova-s2`.

Esito atteso: le otto voci sono identiche a quelle di `set-ctr-4`.

## M8-S2-3

`genera_s2.py` scrive anche le coppie di `crate2`, `warp` (podio 43), `tank` e `ball` dei quattro posti, con `binari_p43(..., "ctr")` di `genera_p4.py`: N. Oxide, Velo XXVII e Penta dagli adattatori con il profilo `ctr`, Fake Crash dal metodo D5 (`tools/fake_crash_d5.py`, SHA in `SHA_D5_CTR`). In `crate2` Fake Crash ha stiramento 4,61, oltre la soglia 3,50: eccezione approvata dal proprietario il 2026-12-11 (`ECCEZIONI_STIRAMENTO` in `fake_crash_d5.py`). Suite: `tools/regressione_m8_s2.json`; mutazioni in `../mutazione-s2-3`.

## M8-S2-4 parte (a)

`genera_s2.py` scrive anche le coppie dei mezzi pronti, con `binari_p44(..., "ctr")`: `race` al posto 8 (Penta), `splash` e `dino` ai posti 6 e 8 (Velo XXVII, Penta). Le celle stanno in `CELLE_P44_CTR` di `genera_p4.py`; `race` ai posti 2, 4 e 6, `polar`, `polar2`, il posto 2 e N. Oxide al posto 4 di `splash` e `dino` (respinto dal proprietario il 2026-12-15) aspettano le parti (b) e (c). Le 10 righe di `buildList.txt` sono identiche a quelle di `prova-p4`. Mutazioni in `../mutazione-s2-4`.

## M8-S2-4, coda: posto 2 dell'orso

`genera_s2.py` scrive anche Fake Crash al posto 2 di `polar` (voci 923/924) e `polar2` (955/956), celle di `CELLE_D5_CTR`, con `coppia_orso` di `tools/fake_crash_d5.py` (SHA in `SHA_D5_MEZZI_CTR`): è la coppia di Crash sull'orso (925/926 e 957/958) con il viso di Fake Crash e le clip nell'ordine di Coco. Le voci 923, 924 e 956 superano in byte la voce del disco ma non i suoi settori (`CRESCITE_CTR`), perciò `indice/indice923.s`, `indice924.s` e `indice956.s` ne scrivono la dimensione nell'indice del DAT dell'eseguibile (M8-A5): `tools/build.py` rifiuta la build se una riga manca o non coincide con il file. Mutazioni in `../mutazione-s2-4`.

## M8-S2-5

`genera_s2.py` scrive anche le dodici coppie con attrezzo, con `binari_p45(..., "ctr")`: `pogo`, `kegs` e `mallet` ai posti 4 (N. Oxide), 6 (Velo XXVII) e 8 (Penta), celle di `CELLE_P45_CTR` in `genera_p4.py`, e al posto 2 (Fake Crash), celle di `CELLE_D5_P45_CTR`, che vengono da `coppia_attrezzo` di `tools/fake_crash_d5.py` con gli SHA in `SHA_D5_ATTREZZI_CTR`. Presa, camice di Brio tolto dal jetpack e posture di `pogo` sono campi di `tools/set_p4.py`. Le 24 righe di `buildList.txt` sono identiche a quelle di `prova-p4`. Mutazioni in `../mutazione-s2-5`.

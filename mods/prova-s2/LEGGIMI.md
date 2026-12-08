# prova-s2

Prova di M8-S2-1 (strumenti per set). Costruisce solo le quattro coppie `crate` dell'insieme `ctr` (Fake Crash, N. Oxide A7, Velo 5, Penta con le pinne N320) al posto di Coco, N. Brio, Koala Kong e Rilla Roo, passando dai profili di `tools/set_p4.py`. La sostituzione è a soli dati. La mod non si pubblica.

1. Lancia `python -I genera_s2.py [<cartella lavoro>]`: esegue `genera_p4.py --set ctr`, confronta l'SHA-256 degli otto file con `RIFERIMENTI` di `../set-ctr-4/genera_set.py` e scrive `p4/` (ignorata da Git). Se un SHA differisce non scrive nulla.
2. Dalla radice del repository: `python -I tools/build.py --mod prova-s2`.

Esito atteso: le otto voci sono identiche a quelle di `set-ctr-4`.

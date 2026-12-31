# prova-reliquia: reliquia d'oro in Battle

Mod di prova, separata da `r1-fixed`, da non unire. Misure ed esito: `docs/notes/m8-reliquie-fattibilita.md` nel repository principale.

L2 tenuto + croce in CHOOSE LEVEL su una delle 28 arene normali (boss esclusi), giocatore 1 contro tre CPU, avvia la reliquia d'oro (`_minigameMode` = `0x21`). Gli altri tasti sono quelli di `r1-fixed` dal 2026-12-31: SELECT arena alta, START arena dello spareggio; tutti e due si sommano alla reliquia. R2 non ha effetto. Tutto il resto è `r1-fixed`: la `buildList.txt` prende da `../r1-fixed/` ogni file non elencato qui.

| File | Che cosa cambia rispetto a `r1-fixed` | Byte in più |
| --- | --- | --- |
| `spareggio/scelta.s` | L2 (senza R2, L1, R1) accende `0x08` in `sfida_bit` | 0 |
| `spareggio/sceltaStart.s` | lo spareggio con START, che in `scelta.s` non entra più | 28 (`SsSepClose`) |
| `spareggio/riga.s` | lo spareggio vale anche con la reliquia | 0 |
| `sfida/ammissione.s` | bit `0x08` = reliquia ammessa, nelle 28 arene normali | 0 |
| `sfida/sfida.s` | accende `0x20` nel modo solo se la reliquia è ammessa | 0 (sul posto) |
| `regola/regolaApplica.s` | niente variante di regolamento con la reliquia | 0 |
| `reliquia/pogo.s` | Pogo Painter: l'umano tiene il secondo valore dell'oro | 0 (sul posto) |
| `sfida/livello.s` | la pulizia del modo spegne anche `0x20`; passa da `reliquia/coppia.s` | 0 |
| `reliquia/coppia.s` | reliquia solo se ammessa e senza squadre | 16 |
| `sfida/nextLevelBattle.s`, `ripeti/ripeti.s`, `boss/gesti.s` | maschera `0x1f` al posto di `0x3f` | 0 |
| `coppe/nullo.s` | con la reliquia un round perso azzera le coppe | 0 |
| `reliquia/forza.s` | forza e bersagli delle CPU della reliquia dell'Adventure | 0 (sul posto) |
| `reliquia/danni.s` | danni ridotti delle CPU, come nell'Adventure | 0 (sul posto) |

Build, dalla radice del repository principale:

```
python -I game/mods/prova-reliquia/prepara.py
<venv> -I tools/build.py --mod prova-reliquia
```

`prepara.py` copia da `r1-fixed` `skin/` e `spareggio/indice699.s`, che la build cerca nella mod che compila; Git li ignora.

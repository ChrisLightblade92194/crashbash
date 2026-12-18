#!/usr/bin/env python3
"""M8-A5: genera spareggio/mdl699.bin, la voce 699 (.mdl dello spareggio) a croce.

Uso:
    python -I genera_a5.py <ISO originale NTSC-U, il .bin della traccia 1> [--mutazione vertici|localizzatori]

Forma decisa dal proprietario (D4 della scheda docs/superpowers/plans/2026-12-11-m8-a5-scheda.md): pianta a croce,
bordi a gradoni, pedana al centro, i quattro giocatori partono dalle punte della croce. La deformazione e i
localizzatori nuovi sono in tools/spareggio_a5.py; qui si legge la voce, si controllano gli SHA e si scrive.

- Il pavimento (mesh 4, a 0x4698) è una griglia di 8 x 8 celle da circa 512 unità, ognuna una strip di 4 vertici
  propri. La croce è la parte con le celle 2-5 su almeno un asse; i quattro blocchi d'angolo 2 x 2 diventano
  gradoni alti solo visivi: le tre celle a L verso la croce salgono di GRADINO, la cella d'angolo di 2 * GRADINO.
  Le 4 celle centrali salgono di PEDANA (128). Le celle sono quadrati rigidi: x e z non cambiano, solo la quota.
  Fase 2 (D7): pareti verticali chiudono ogni bordo fra celle a quote diverse; il pavimento cresce di 604 byte.
  Le collisioni restano il quadrato del modulo 728 (±2048 meno il raggio) e la quota dei giocatori è fissa (-16):
  gradoni e pedana sono solo visivi (misure statiche della fase 1, nota docs/notes/m8-a5-spareggio.md).
- I localizzatori 0 e 1 restano alle punte dell'asse x; si aggiungono 2 e 3 alle punte dell'asse z (72 byte: 2 record
  da 16 e 2 sottoblocchi da 20). La voce, 24364 byte, resta nei suoi 12 settori: la dimensione nuova va
  nell'indice del DAT nell'EXE (indice699.s).

Con --mutazione vertici scrive in ../mutazione-a5-vertici/spareggio/ la M-vertici della scheda: la voce del lotto
con il pavimento riportato piatto alla quota originale (mutazione di controllo di V1). Con --mutazione localizzatori
scrive in ../mutazione-a5-localizzatori/spareggio/ la voce con la croce ma i soli localizzatori 0 e 1, più corta di 72
byte (mutazione di controllo di V2). Lo script controlla lo SHA-256 dell'ingresso e dell'uscita; nessun file viene
scritto se un controllo fallisce.
"""

import hashlib
import shutil
import sys
import tempfile
from pathlib import Path

CARTELLA = Path(__file__).resolve().parent
sys.path.insert(0, str(CARTELLA.parents[2] / "tools"))

import build  # noqa: E402
import spareggio_a5  # noqa: E402  (geometria dichiarata, localizzatori nuovi e M-vertici)

VOCE = spareggio_a5.VOCE
DIMENSIONE = spareggio_a5.DIMENSIONE
CRESCIUTA = spareggio_a5.CRESCIUTA  # 24364, come indice699.s
ORIGINALE_SHA256 = spareggio_a5.ORIGINALE_SHA256
RISULTATI_SHA256 = {
    None: "16030fef81e402e8eda29c0dfc6361287479b7c6442b1c6beb2b745967c14d06",
    "vertici": "b5bc9375ab3b82a6aa97dcef8062f12b183275bedde89d2dd26aa04e36223350",
    "localizzatori": "bd929ccbc3cb9ab8b43cada1450b5be779b5f2019de655790139cf2f944d0b39",
}


def controlla(dati: bytes, atteso: str | None, nome: str) -> None:
    trovato = hashlib.sha256(dati).hexdigest()
    if atteso is not None and trovato != atteso:
        raise SystemExit(f"{nome}: SHA-256 {trovato}, atteso {atteso}")


def main(argv: list[str]) -> int:
    if len(argv) not in (1, 3) or (len(argv) == 3 and (argv[1] != "--mutazione" or argv[2] not in ("vertici", "localizzatori"))):
        print(__doc__)
        return 2
    mutazione = argv[2] if len(argv) == 3 else None
    dat, voci = build._dat_originale(Path(argv[0]))
    originale = bytes(dat[voci[VOCE].offset : voci[VOCE].offset + voci[VOCE].dimensione])
    controlla(originale, ORIGINALE_SHA256, "voce 699 originale")
    lotto = spareggio_a5.croce(originale)
    if mutazione == "vertici":
        risultato, cartella, attesa = spareggio_a5.m_vertici(lotto, originale), CARTELLA.parent / "mutazione-a5-vertici", CRESCIUTA
    elif mutazione == "localizzatori":
        risultato = spareggio_a5.croce(originale, aggiungi=False)
        cartella, attesa = CARTELLA.parent / "mutazione-a5-localizzatori", DIMENSIONE + spareggio_a5.PARETI
    else:
        risultato, cartella, attesa = lotto, CARTELLA, CRESCIUTA
    controlla(risultato, RISULTATI_SHA256[mutazione], f"voce 699 ({mutazione or 'prova'})")
    if len(risultato) != attesa:
        raise SystemExit(f"lunghezza {len(risultato)}, attesa {attesa}")
    # Cartella temporanea fuori dal repository: un'interruzione non lascia dati del gioco non ignorati.
    with tempfile.TemporaryDirectory() as temporanea:
        t = Path(temporanea)
        (t / "mdl699.bin").write_bytes(risultato)
        destinazione = cartella / "spareggio"
        if destinazione.exists():
            shutil.rmtree(destinazione)
        shutil.copytree(t, destinazione)
    dati = (destinazione / "mdl699.bin").read_bytes()
    print(f"{hashlib.sha256(dati).hexdigest()}  {cartella.name}/spareggio/mdl699.bin ({len(dati)} byte)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

#!/usr/bin/env python3
"""M8: genera i .bin della mod prova-pinstripe dalla coppia di Pinstripe costruita sulle pose di Brio.

Uso:
    python -I genera_pinstripe.py <cartella con 983-pinstripe.tex e 984-pinstripe.mdl>

La coppia nasce fuori dal repository con converti_pinstripe.py --bersaglio 120 --sparo PiG1V:2,5,8,11,12
(nota docs/notes/m8-pinstripe.md, §12 e §13). Lo script
controlla gli SHA-256 della coppia, poi scrive pinstripe/tex983.bin (2080 byte, come la voce 983: la .tex di
Brio con le immagini 0-4 cotte dalla faccia di Pinstripe) e pinstripe/mdl984.bin (il .mdl con zeri in coda
fino ai 206126 byte della voce 984, così nella voce non restano byte di Brio). Nessun file viene scritto se
un controllo fallisce.
"""

import hashlib
import shutil
import sys
import tempfile
from pathlib import Path

CARTELLA = Path(__file__).resolve().parent

TEX_SHA256 = "042804459a96fab92e129b3e66c539aa17f62b6b87f5c5b65ac15c0f71130adc"
MDL_SHA256 = "cd2545ada6fe12fe5a954acaadf0eadf05e7d0a5c14ae853a3fd07561f74651c"
DIMENSIONE_983 = 2080
DIMENSIONE_984 = 206126


def controlla(dati: bytes, atteso: str, nome: str) -> None:
    trovato = hashlib.sha256(dati).hexdigest()
    if trovato != atteso:
        raise SystemExit(f"{nome}: SHA-256 {trovato}, atteso {atteso}")


def main(argv: list[str]) -> int:
    if len(argv) != 1:
        print(__doc__)
        return 2
    tex = (Path(argv[0]) / "983-pinstripe.tex").read_bytes()
    mdl = (Path(argv[0]) / "984-pinstripe.mdl").read_bytes()
    controlla(tex, TEX_SHA256, "983-pinstripe.tex")
    controlla(mdl, MDL_SHA256, "984-pinstripe.mdl")
    if len(tex) != DIMENSIONE_983:
        raise SystemExit(f".tex di {len(tex)} byte invece dei {DIMENSIONE_983} della voce 983")
    if len(mdl) > DIMENSIONE_984:
        raise SystemExit(f".mdl di {len(mdl)} byte oltre la voce 984 ({DIMENSIONE_984})")
    file = {"tex983.bin": tex, "mdl984.bin": mdl + bytes(DIMENSIONE_984 - len(mdl))}
    # Cartella temporanea fuori dal repository: un'interruzione non lascia dati del gioco non ignorati.
    with tempfile.TemporaryDirectory() as temporanea:
        t = Path(temporanea)
        for nome, dati in file.items():
            (t / nome).write_bytes(dati)
        destinazione = CARTELLA / "pinstripe"
        if destinazione.exists():
            shutil.rmtree(destinazione)
        shutil.copytree(t, destinazione)
    for nome in file:
        dati = (destinazione / nome).read_bytes()
        print(f"{hashlib.sha256(dati).hexdigest()}  {CARTELLA.name}/pinstripe/{nome} ({len(dati)} byte)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

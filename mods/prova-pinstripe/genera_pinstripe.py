#!/usr/bin/env python3
"""M8: genera il .bin della mod prova-pinstripe dal .mdl di Pinstripe costruito sulle pose di Rilla Roo.

Uso:
    python -I genera_pinstripe.py <cartella con 984-pinstripe.mdl>

Il .mdl nasce fuori dal repository con converti_pinstripe.py (nota docs/notes/m8-pinstripe.md). Lo script
controlla lo SHA-256 del .mdl, poi scrive pinstripe/mdl984.bin (il .mdl con zeri in coda fino ai 206126 byte
della voce 984, così nella voce non restano byte di Brio). La .tex 983 di Brio resta quella originale: il
modello non ha facce con texture. Nessun file viene scritto se un controllo fallisce.
"""

import hashlib
import shutil
import sys
import tempfile
from pathlib import Path

CARTELLA = Path(__file__).resolve().parent

MDL_SHA256 = "d8b8744d7f971b8ed2cf6df42fdf2bbf9cb233bf64374af02e2ea81a66f15a11"
DIMENSIONE_984 = 206126


def controlla(dati: bytes, atteso: str, nome: str) -> None:
    trovato = hashlib.sha256(dati).hexdigest()
    if trovato != atteso:
        raise SystemExit(f"{nome}: SHA-256 {trovato}, atteso {atteso}")


def main(argv: list[str]) -> int:
    if len(argv) != 1:
        print(__doc__)
        return 2
    mdl = (Path(argv[0]) / "984-pinstripe.mdl").read_bytes()
    controlla(mdl, MDL_SHA256, "984-pinstripe.mdl")
    if len(mdl) > DIMENSIONE_984:
        raise SystemExit(f".mdl di {len(mdl)} byte oltre la voce 984 ({DIMENSIONE_984})")
    file = {"mdl984.bin": mdl + bytes(DIMENSIONE_984 - len(mdl))}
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

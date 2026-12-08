#!/usr/bin/env python3
"""M8: genera i .bin della mod prova-komodo-e2 dalla coppia di Komodo Joe costruita sulle pose di Coco.

Uso:
    python -I genera_komodo_e2.py <cartella con 987-komodo-e2.tex e 988-komodo-e2.mdl>

La coppia nasce fuori dal repository con converti_komodo_e2.py (note docs/notes/m8-komodo-joe.md e m8-komodo-e2.md). Lo script
controlla gli SHA-256 della coppia, poi scrive komodo-e2/tex987.bin (4112 byte, come la voce 987) e
komodo-e2/mdl988.bin (il .mdl con zeri in coda fino ai 215678 byte della voce 988, così nella voce non restano
byte di Coco). Nessun file viene scritto se un controllo fallisce.
"""

import hashlib
import shutil
import sys
import tempfile
from pathlib import Path

CARTELLA = Path(__file__).resolve().parent

TEX_SHA256 = "084575f59dbbbd2ae08fd35da53e043d8a7f760e295a821ca2a8b831dce9162e"
MDL_SHA256 = "3a67ec1c8040f0a981f4bf2f75c0a818f939ecb48af475b4492f87e21735eda6"
DIMENSIONE_987 = 4112
DIMENSIONE_988 = 215678


def controlla(dati: bytes, atteso: str, nome: str) -> None:
    trovato = hashlib.sha256(dati).hexdigest()
    if trovato != atteso:
        raise SystemExit(f"{nome}: SHA-256 {trovato}, atteso {atteso}")


def main(argv: list[str]) -> int:
    if len(argv) != 1:
        print(__doc__)
        return 2
    sorgente = Path(argv[0])
    tex = (sorgente / "987-komodo-e2.tex").read_bytes()
    mdl = (sorgente / "988-komodo-e2.mdl").read_bytes()
    controlla(tex, TEX_SHA256, "987-komodo-e2.tex")
    controlla(mdl, MDL_SHA256, "988-komodo-e2.mdl")
    if len(tex) != DIMENSIONE_987 or len(mdl) > DIMENSIONE_988:
        raise SystemExit(f"dimensioni fuori dalle voci: .tex {len(tex)}, .mdl {len(mdl)}")
    file = {"tex987.bin": tex, "mdl988.bin": mdl + bytes(DIMENSIONE_988 - len(mdl))}
    # Cartella temporanea fuori dal repository: un'interruzione non lascia dati del gioco non ignorati.
    with tempfile.TemporaryDirectory() as temporanea:
        t = Path(temporanea)
        for nome, dati in file.items():
            (t / nome).write_bytes(dati)
        destinazione = CARTELLA / "komodo-e2"
        if destinazione.exists():
            shutil.rmtree(destinazione)
        shutil.copytree(t, destinazione)
    for nome in file:
        dati = (destinazione / nome).read_bytes()
        print(f"{hashlib.sha256(dati).hexdigest()}  {CARTELLA.name}/komodo-e2/{nome} ({len(dati)} byte)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

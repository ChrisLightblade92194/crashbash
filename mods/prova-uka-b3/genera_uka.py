#!/usr/bin/env python3
"""M8: genera i .bin della mod prova-uka-b3 dalla coppia di Uka Uka costruita sulle pose di Koala Kong.

Uso:
    python -I genera_uka.py <cartella con 975-uka.tex e 976-uka.mdl>

La coppia nasce fuori dal repository con converti_b3.py (nota docs/notes/m8-uka-uka-b3-2.md). Lo script
controlla gli SHA-256 della coppia, poi scrive uka/tex975.bin (3432 byte, come la voce 975) e
uka/mdl976.bin (il .mdl con zeri in coda fino ai 211402 byte della voce 976, così nella voce non restano
byte di Kong). Nessun file viene scritto se un controllo fallisce.
"""

import hashlib
import shutil
import sys
import tempfile
from pathlib import Path

CARTELLA = Path(__file__).resolve().parent

TEX_SHA256 = "fede0db0a39a31ac917b279ef818d2a765622c85aca4e316fe1aa4c4f35632b0"
MDL_SHA256 = "1a886dcf3fb707e2092a0c1cf9f8a3dd1c5f666367522a293514733e243f0c06"
DIMENSIONE_975 = 3432
DIMENSIONE_976 = 211402


def controlla(dati: bytes, atteso: str, nome: str) -> None:
    trovato = hashlib.sha256(dati).hexdigest()
    if trovato != atteso:
        raise SystemExit(f"{nome}: SHA-256 {trovato}, atteso {atteso}")


def main(argv: list[str]) -> int:
    if len(argv) != 1:
        print(__doc__)
        return 2
    sorgente = Path(argv[0])
    tex = (sorgente / "975-uka.tex").read_bytes()
    mdl = (sorgente / "976-uka.mdl").read_bytes()
    controlla(tex, TEX_SHA256, "975-uka.tex")
    controlla(mdl, MDL_SHA256, "976-uka.mdl")
    if len(tex) != DIMENSIONE_975 or len(mdl) > DIMENSIONE_976:
        raise SystemExit(f"dimensioni fuori dalle voci: .tex {len(tex)}, .mdl {len(mdl)}")
    file = {"tex975.bin": tex, "mdl976.bin": mdl + bytes(DIMENSIONE_976 - len(mdl))}
    # Cartella temporanea fuori dal repository: un'interruzione non lascia dati del gioco non ignorati.
    with tempfile.TemporaryDirectory() as temporanea:
        t = Path(temporanea)
        for nome, dati in file.items():
            (t / nome).write_bytes(dati)
        destinazione = CARTELLA / "uka"
        if destinazione.exists():
            shutil.rmtree(destinazione)
        shutil.copytree(t, destinazione)
    for nome in file:
        dati = (destinazione / nome).read_bytes()
        print(f"{hashlib.sha256(dati).hexdigest()}  {CARTELLA.name}/uka/{nome} ({len(dati)} byte)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

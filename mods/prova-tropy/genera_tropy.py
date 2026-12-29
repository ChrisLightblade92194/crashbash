#!/usr/bin/env python3
"""M8: genera i .bin della mod prova-tropy dalla coppia di N. Tropy costruita sulle pose di N. Brio.

Uso:
    python -I genera_tropy.py <cartella con 983-tropy.tex e 984-tropy.mdl>

La coppia nasce fuori dal repository con converti_tropy.py (nota docs/notes/m8-n-tropy.md). Lo script
controlla gli SHA-256 della coppia, poi scrive tropy/tex983.bin (2080 byte, come la voce 983) e
tropy/mdl984.bin (il .mdl con zeri in coda fino ai 206126 byte della voce 984, così nella voce non restano
byte di Brio). Nessun file viene scritto se un controllo fallisce.
"""

import hashlib
import shutil
import sys
import tempfile
from pathlib import Path

CARTELLA = Path(__file__).resolve().parent

TEX_SHA256 = "250d4bce6036a9983e8ea60858e0e83cc09950a83f400ab16f732ded67c57edc"
MDL_SHA256 = "eaefcb93f14202004d76939f62ff01f83a700bbf7c68c83f56c5c2604bda0ac9"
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
    sorgente = Path(argv[0])
    tex = (sorgente / "983-tropy.tex").read_bytes()
    mdl = (sorgente / "984-tropy.mdl").read_bytes()
    controlla(tex, TEX_SHA256, "983-tropy.tex")
    controlla(mdl, MDL_SHA256, "984-tropy.mdl")
    if len(tex) != DIMENSIONE_983 or len(mdl) > DIMENSIONE_984:
        raise SystemExit(f"dimensioni fuori dalle voci: .tex {len(tex)}, .mdl {len(mdl)}")
    file = {"tex983.bin": tex, "mdl984.bin": mdl + bytes(DIMENSIONE_984 - len(mdl))}
    # Cartella temporanea fuori dal repository: un'interruzione non lascia dati del gioco non ignorati.
    with tempfile.TemporaryDirectory() as temporanea:
        t = Path(temporanea)
        for nome, dati in file.items():
            (t / nome).write_bytes(dati)
        destinazione = CARTELLA / "tropy"
        if destinazione.exists():
            shutil.rmtree(destinazione)
        shutil.copytree(t, destinazione)
    for nome in file:
        dati = (destinazione / nome).read_bytes()
        print(f"{hashlib.sha256(dati).hexdigest()}  {CARTELLA.name}/tropy/{nome} ({len(dati)} byte)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

#!/usr/bin/env python3
"""M8: genera i .bin della mod prova-aku dalla coppia di Crash con la maschera di Aku Aku.

Uso:
    python -I genera_aku.py <cartella con 987-aku.tex e 988-aku.mdl>

La coppia nasce fuori dal repository con costruisci.py (nota docs/notes/m8-aku-aku.md). Lo script
controlla gli SHA-256 della coppia, poi scrive aku/tex987.bin (4112 byte, come la voce 987) e
aku/mdl988.bin (il .mdl con zeri in coda fino ai 215678 byte della voce 988, così nella voce non
restano byte di Coco). Nessun file viene scritto se un controllo fallisce.
"""

import hashlib
import shutil
import sys
import tempfile
from pathlib import Path

CARTELLA = Path(__file__).resolve().parent

TEX_SHA256 = "eaccb46e5cf31afbb217f10b3cc1508d124a2897ca95d837582faa499aeb2ad0"
MDL_SHA256 = "c0ddb33590a2eee6ec7871c4c067cbbb855a6a12d51e6de3ead170a96a608401"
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
    tex = (sorgente / "987-aku.tex").read_bytes()
    mdl = (sorgente / "988-aku.mdl").read_bytes()
    controlla(tex, TEX_SHA256, "987-aku.tex")
    controlla(mdl, MDL_SHA256, "988-aku.mdl")
    if len(tex) != DIMENSIONE_987 or len(mdl) > DIMENSIONE_988:
        raise SystemExit(f"dimensioni fuori dalle voci: .tex {len(tex)}, .mdl {len(mdl)}")
    file = {"tex987.bin": tex, "mdl988.bin": mdl + bytes(DIMENSIONE_988 - len(mdl))}
    # Cartella temporanea fuori dal repository: un'interruzione non lascia dati del gioco non ignorati.
    with tempfile.TemporaryDirectory() as temporanea:
        t = Path(temporanea)
        for nome, dati in file.items():
            (t / nome).write_bytes(dati)
        destinazione = CARTELLA / "aku"
        if destinazione.exists():
            shutil.rmtree(destinazione)
        shutil.copytree(t, destinazione)
    for nome in file:
        dati = (destinazione / nome).read_bytes()
        print(f"{hashlib.sha256(dati).hexdigest()}  {CARTELLA.name}/aku/{nome} ({len(dati)} byte)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

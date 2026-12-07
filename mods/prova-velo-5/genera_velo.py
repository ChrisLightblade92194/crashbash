#!/usr/bin/env python3
"""M8: genera i .bin della mod prova-velo-5 dalla coppia di Velo XXVII costruita sulle pose di Koala Kong.

Uso:
    python -I genera_velo.py <cartella con 975-velo5.tex e 976-velo5.mdl>

La coppia nasce fuori dal repository con converti_velo3.py --sfumature --luce 0.4,0.85,0.55 --attacco 50,1.4 (nota docs/notes/m8-velo.md, «Quinta prova»). Lo script
controlla gli SHA-256 della coppia, poi scrive velo/tex975.bin (3432 byte, come la voce 975) e
velo/mdl976.bin (il .mdl con zeri in coda fino ai 211402 byte della voce 976, così nella voce non restano
byte di Koala Kong). Nessun file viene scritto se un controllo fallisce.
"""

import hashlib
import shutil
import sys
import tempfile
from pathlib import Path

CARTELLA = Path(__file__).resolve().parent

TEX_SHA256 = "82c0b43c919122d05e463ef723de4592c58a0c17ffa16e3109733eca5234b0c2"
MDL_SHA256 = "31b38c6cd726a47d136b88082f83a7968fc0daf981a0ff33c7bb24a7ae82dc72"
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
    tex = (sorgente / "975-velo5.tex").read_bytes()
    mdl = (sorgente / "976-velo5.mdl").read_bytes()
    controlla(tex, TEX_SHA256, "975-velo5.tex")
    controlla(mdl, MDL_SHA256, "976-velo5.mdl")
    if len(tex) != DIMENSIONE_975 or len(mdl) > DIMENSIONE_976:
        raise SystemExit(f"dimensioni fuori dalle voci: .tex {len(tex)}, .mdl {len(mdl)}")
    file = {"tex975.bin": tex, "mdl976.bin": mdl + bytes(DIMENSIONE_976 - len(mdl))}
    # Cartella temporanea fuori dal repository: un'interruzione non lascia dati del gioco non ignorati.
    with tempfile.TemporaryDirectory() as temporanea:
        t = Path(temporanea)
        for nome, dati in file.items():
            (t / nome).write_bytes(dati)
        destinazione = CARTELLA / "velo"
        if destinazione.exists():
            shutil.rmtree(destinazione)
        shutil.copytree(t, destinazione)
    for nome in file:
        dati = (destinazione / nome).read_bytes()
        print(f"{hashlib.sha256(dati).hexdigest()}  {CARTELLA.name}/velo/{nome} ({len(dati)} byte)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

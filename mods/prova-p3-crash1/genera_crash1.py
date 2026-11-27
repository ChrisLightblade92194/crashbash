#!/usr/bin/env python3
"""M8-P3: genera i .bin della mod prova-p3-crash1 dalla coppia di Ripper Roo di Crash 1 prodotta in M8-P2.

Uso:
    python -I genera_crash1.py <cartella con 977-ripper.tex e 978-ripper.mdl>

La coppia nasce fuori dal repository con converti_regioni.py (nota docs/notes/m8-p2-modello-ripper-roo.md,
sezione «Coppia prodotta»). Lo script controlla gli SHA-256 della coppia, poi scrive crash1/tex977.bin
(2440 byte, come la voce 977) e crash1/mdl978.bin (il .mdl con zeri in coda fino ai 227114 byte della
voce 978, così nella voce non restano byte di Rilla Roo). Nessun file viene scritto se un controllo fallisce.
"""

import hashlib
import shutil
import sys
import tempfile
from pathlib import Path

CARTELLA = Path(__file__).resolve().parent

TEX_SHA256 = "aa407b496b148ddf1533c7220d488100159558eef0abca95bf15458989f14ba9"
MDL_SHA256 = "037309a337429a6d683c4517c1af589c7e8aed565aae0c2d047ec86b00eedfc7"
DIMENSIONE_977 = 2440
DIMENSIONE_978 = 227114


def controlla(dati: bytes, atteso: str, nome: str) -> None:
    trovato = hashlib.sha256(dati).hexdigest()
    if trovato != atteso:
        raise SystemExit(f"{nome}: SHA-256 {trovato}, atteso {atteso}")


def main(argv: list[str]) -> int:
    if len(argv) != 1:
        print(__doc__)
        return 2
    sorgente = Path(argv[0])
    tex = (sorgente / "977-ripper.tex").read_bytes()
    mdl = (sorgente / "978-ripper.mdl").read_bytes()
    controlla(tex, TEX_SHA256, "977-ripper.tex")
    controlla(mdl, MDL_SHA256, "978-ripper.mdl")
    if len(tex) != DIMENSIONE_977 or len(mdl) > DIMENSIONE_978:
        raise SystemExit(f"dimensioni fuori dalle voci: .tex {len(tex)}, .mdl {len(mdl)}")
    file = {"tex977.bin": tex, "mdl978.bin": mdl + bytes(DIMENSIONE_978 - len(mdl))}
    # Cartella temporanea fuori dal repository: un'interruzione non lascia dati del gioco non ignorati.
    with tempfile.TemporaryDirectory() as temporanea:
        t = Path(temporanea)
        for nome, dati in file.items():
            (t / nome).write_bytes(dati)
        destinazione = CARTELLA / "crash1"
        if destinazione.exists():
            shutil.rmtree(destinazione)
        shutil.copytree(t, destinazione)
    for nome in file:
        dati = (destinazione / nome).read_bytes()
        print(f"{hashlib.sha256(dati).hexdigest()}  {CARTELLA.name}/crash1/{nome} ({len(dati)} byte)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

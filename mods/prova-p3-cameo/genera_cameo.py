#!/usr/bin/env python3
"""M8-P3: genera i .bin della mod prova-p3-cameo dalla coppia del cameo prodotta in M8-P2.

Uso:
    python -I genera_cameo.py <cartella con 977-cameo.tex e 978-cameo.mdl> [--mutazione]

La coppia nasce fuori dal repository con converti_cameo.py (nota docs/notes/m8-p2-modello-ripper-roo.md,
sezione «Variante»). Lo script controlla gli SHA-256 della coppia, poi scrive cameo/tex977.bin (2440 byte,
come la voce 977) e cameo/mdl978.bin (il .mdl del cameo con zeri in coda fino ai 227114 byte della voce 978,
così nella voce non restano byte di Rilla Roo). Con --mutazione scrive il solo cameo/tex977.bin nella mod
gemella mutazione-p3-cameo: è la mutazione di controllo della voce del banco (il .tex cambia, il .mdl resta
quello di Rilla). Nessun file viene scritto se un controllo fallisce.
"""

import hashlib
import shutil
import sys
import tempfile
from pathlib import Path

CARTELLA = Path(__file__).resolve().parent

TEX_SHA256 = "f9dc72830a4ed5ec5328d7caae95a4169cfe464212fdb83c75e80fb9e531e1a2"
MDL_SHA256 = "fe07d0f394a957a4acc7a8e8ddc62c79d229a2a5167f39b1efc8aba945f79204"
DIMENSIONE_977 = 2440
DIMENSIONE_978 = 227114


def controlla(dati: bytes, atteso: str, nome: str) -> None:
    trovato = hashlib.sha256(dati).hexdigest()
    if trovato != atteso:
        raise SystemExit(f"{nome}: SHA-256 {trovato}, atteso {atteso}")


def main(argv: list[str]) -> int:
    argomenti = [a for a in argv if a != "--mutazione"]
    if len(argomenti) != 1:
        print(__doc__)
        return 2
    sorgente = Path(argomenti[0])
    tex = (sorgente / "977-cameo.tex").read_bytes()
    mdl = (sorgente / "978-cameo.mdl").read_bytes()
    controlla(tex, TEX_SHA256, "977-cameo.tex")
    controlla(mdl, MDL_SHA256, "978-cameo.mdl")
    if len(tex) != DIMENSIONE_977 or len(mdl) > DIMENSIONE_978:
        raise SystemExit(f"dimensioni fuori dalle voci: .tex {len(tex)}, .mdl {len(mdl)}")
    mutazione = "--mutazione" in argv
    mod = CARTELLA.parent / "mutazione-p3-cameo" if mutazione else CARTELLA
    file = {"tex977.bin": tex}
    if not mutazione:
        file["mdl978.bin"] = mdl + bytes(DIMENSIONE_978 - len(mdl))
    # Cartella temporanea fuori dal repository: un'interruzione non lascia dati del gioco non ignorati.
    with tempfile.TemporaryDirectory() as temporanea:
        t = Path(temporanea)
        for nome, dati in file.items():
            (t / nome).write_bytes(dati)
        destinazione = mod / "cameo"
        if destinazione.exists():
            shutil.rmtree(destinazione)
        shutil.copytree(t, destinazione)
    for nome in file:
        dati = (destinazione / nome).read_bytes()
        print(f"{hashlib.sha256(dati).hexdigest()}  {mod.name}/cameo/{nome} ({len(dati)} byte)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

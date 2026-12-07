#!/usr/bin/env python3
"""M8-P8: genera i .bin della mod prova-penta dalla coppia di Penta Penguin con le pose di Rilla Roo.

Uso:
    python -I genera_penta.py <cartella con penta.tex e penta.mdl>

La coppia nasce fuori dal repository con tools/penta_pose.py (nota docs/notes/m8-p8-penta.md). Lo script
controlla gli SHA-256 della coppia, poi scrive penta/tex977.bin (2440 byte, come la voce 977) e
penta/mdl978.bin (il .mdl con zeri in coda fino ai 227114 byte della voce 978, così nella voce non restano
byte di Rilla). Nessun file viene scritto se un controllo fallisce.
"""

import hashlib
import shutil
import sys
import tempfile
from pathlib import Path

CARTELLA = Path(__file__).resolve().parent

TEX_SHA256 = "02428c21a5b9ca78413c886f52a1c985b65761667d778b6e12c6dbae4f6599a0"
MDL_SHA256 = "30a96ee37b22150e052fbcf3d39620b7b276984a7a01ac1de6e14b18a3298153"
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
    tex = (sorgente / "penta.tex").read_bytes()
    mdl = (sorgente / "penta.mdl").read_bytes()
    controlla(tex, TEX_SHA256, "penta.tex")
    controlla(mdl, MDL_SHA256, "penta.mdl")
    if len(tex) != DIMENSIONE_977 or len(mdl) > DIMENSIONE_978:
        raise SystemExit(f"dimensioni fuori dalle voci: .tex {len(tex)}, .mdl {len(mdl)}")
    file = {"tex977.bin": tex, "mdl978.bin": mdl + bytes(DIMENSIONE_978 - len(mdl))}
    # Cartella temporanea fuori dal repository: un'interruzione non lascia dati del gioco non ignorati.
    with tempfile.TemporaryDirectory() as temporanea:
        t = Path(temporanea)
        for nome, dati in file.items():
            (t / nome).write_bytes(dati)
        destinazione = CARTELLA / "penta"
        if destinazione.exists():
            shutil.rmtree(destinazione)
        shutil.copytree(t, destinazione)
    for nome in file:
        dati = (destinazione / nome).read_bytes()
        print(f"{hashlib.sha256(dati).hexdigest()}  {CARTELLA.name}/penta/{nome} ({len(dati)} byte)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

#!/usr/bin/env python3
"""M8: genera i .bin della mod prova-papu dalla coppia di Papu Papu costruita sulle pose di Koala Kong, senza bastone.

Uso:
    python -I genera_papu.py <cartella con 975-papu-senza-bastone.tex e 976-papu-senza-bastone.mdl>

La coppia nasce fuori dal repository con converti_papu.py (nota docs/notes/m8-papu-papu.md). Lo script
controlla gli SHA-256 della coppia, poi scrive papu/tex975.bin (3432 byte, come la voce 975) e
papu/mdl976.bin (il .mdl con zeri in coda fino ai 211402 byte della voce 976, così nella voce non restano
byte di Koala Kong). Nessun file viene scritto se un controllo fallisce.
"""

import hashlib
import shutil
import sys
import tempfile
from pathlib import Path

CARTELLA = Path(__file__).resolve().parent

TEX_SHA256 = "36d69ebe95db74f9a90a0d1e85fff10e0ba571245870e5a9617135982d1bd249"
MDL_SHA256 = "c09b8e0dd767a9faf38d40947accfae16170f8e410b079fae1b161e0e0946b99"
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
    tex = (sorgente / "975-papu-senza-bastone.tex").read_bytes()
    mdl = (sorgente / "976-papu-senza-bastone.mdl").read_bytes()
    controlla(tex, TEX_SHA256, "975-papu-senza-bastone.tex")
    controlla(mdl, MDL_SHA256, "976-papu-senza-bastone.mdl")
    if len(tex) != DIMENSIONE_975 or len(mdl) > DIMENSIONE_976:
        raise SystemExit(f"dimensioni fuori dalle voci: .tex {len(tex)}, .mdl {len(mdl)}")
    file = {"tex975.bin": tex, "mdl976.bin": mdl + bytes(DIMENSIONE_976 - len(mdl))}
    # Cartella temporanea fuori dal repository: un'interruzione non lascia dati del gioco non ignorati.
    with tempfile.TemporaryDirectory() as temporanea:
        t = Path(temporanea)
        for nome, dati in file.items():
            (t / nome).write_bytes(dati)
        destinazione = CARTELLA / "papu"
        if destinazione.exists():
            shutil.rmtree(destinazione)
        shutil.copytree(t, destinazione)
    for nome in file:
        dati = (destinazione / nome).read_bytes()
        print(f"{hashlib.sha256(dati).hexdigest()}  {CARTELLA.name}/papu/{nome} ({len(dati)} byte)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

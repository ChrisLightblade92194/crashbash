#!/usr/bin/env python3
"""M8: genera i .bin della mod prova-moe dalla coppia di Komodo Moe costruita sulle pose di Rilla Roo.

Uso:
    python -I genera_moe.py <cartella con 977-moe.tex e 978-moe.mdl>

La coppia nasce fuori dal repository con converti_moe.py (nota docs/notes/m8-komodo-moe.md). Lo script
controlla gli SHA-256 della coppia, poi scrive moe/tex977.bin (2440 byte, come la voce 977) e
moe/mdl978.bin (il .mdl con zeri in coda fino ai 227114 byte della voce 978, così nella voce non restano
byte di Rilla). Nessun file viene scritto se un controllo fallisce.
"""

import hashlib
import shutil
import sys
import tempfile
from pathlib import Path

CARTELLA = Path(__file__).resolve().parent

TEX_SHA256 = "d738b5d77d5064034ee15750481ed88abd17242a2dfaad63390e4bf972cc89c0"
MDL_SHA256 = "c46470a71692c4875d55f86945bd0c8749a823e3f2b1ac5efa72ee05668783ee"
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
    tex = (sorgente / "977-moe.tex").read_bytes()
    mdl = (sorgente / "978-moe.mdl").read_bytes()
    controlla(tex, TEX_SHA256, "977-moe.tex")
    controlla(mdl, MDL_SHA256, "978-moe.mdl")
    if len(tex) != DIMENSIONE_977 or len(mdl) > DIMENSIONE_978:
        raise SystemExit(f"dimensioni fuori dalle voci: .tex {len(tex)}, .mdl {len(mdl)}")
    file = {"tex977.bin": tex, "mdl978.bin": mdl + bytes(DIMENSIONE_978 - len(mdl))}
    # Cartella temporanea fuori dal repository: un'interruzione non lascia dati del gioco non ignorati.
    with tempfile.TemporaryDirectory() as temporanea:
        t = Path(temporanea)
        for nome, dati in file.items():
            (t / nome).write_bytes(dati)
        destinazione = CARTELLA / "moe"
        if destinazione.exists():
            shutil.rmtree(destinazione)
        shutil.copytree(t, destinazione)
    for nome in file:
        dati = (destinazione / nome).read_bytes()
        print(f"{hashlib.sha256(dati).hexdigest()}  {CARTELLA.name}/moe/{nome} ({len(dati)} byte)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

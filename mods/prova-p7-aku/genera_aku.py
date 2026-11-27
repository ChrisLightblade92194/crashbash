#!/usr/bin/env python3
"""M8-P7: genera i .bin della mod prova-p7-aku dalla coppia di Crash con la maschera di Aku Aku.

Uso:
    python -I genera_aku.py <cartella con 987-aku.tex e 988-aku.mdl> [--mutazione]

La coppia nasce fuori dal repository con costruisci.py (nota docs/notes/m8-p7-aku-aku.md). Lo script
controlla gli SHA-256 della coppia, poi scrive aku/tex987.bin (4112 byte, come la voce 987) e
aku/mdl988.bin (il .mdl con zeri in coda fino ai 215678 byte della voce 988, così nella voce non
restano byte di Coco). Con --mutazione scrive il solo aku/tex987.bin nella mod gemella
mutazione-p7-aku: è la mutazione di controllo della voce del banco (il .tex cambia, il .mdl resta
quello di Coco). Nessun file viene scritto se un controllo fallisce.
"""

import hashlib
import shutil
import sys
import tempfile
from pathlib import Path

CARTELLA = Path(__file__).resolve().parent

TEX_SHA256 = "85aff94f6dacdc8e7d1619a503a23279bbfe50c1a4ed58c7a94804a0a3c12f06"
MDL_SHA256 = "af7576febd8d848443155b4b54d700923e709fa6a0b078b3a012d2308fc70790"
DIMENSIONE_987 = 4112
DIMENSIONE_988 = 215678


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
    tex = (sorgente / "987-aku.tex").read_bytes()
    mdl = (sorgente / "988-aku.mdl").read_bytes()
    controlla(tex, TEX_SHA256, "987-aku.tex")
    controlla(mdl, MDL_SHA256, "988-aku.mdl")
    if len(tex) != DIMENSIONE_987 or len(mdl) > DIMENSIONE_988:
        raise SystemExit(f"dimensioni fuori dalle voci: .tex {len(tex)}, .mdl {len(mdl)}")
    mutazione = "--mutazione" in argv
    mod = CARTELLA.parent / "mutazione-p7-aku" if mutazione else CARTELLA
    file = {"tex987.bin": tex}
    if not mutazione:
        file["mdl988.bin"] = mdl + bytes(DIMENSIONE_988 - len(mdl))
    # Cartella temporanea fuori dal repository: un'interruzione non lascia dati del gioco non ignorati.
    with tempfile.TemporaryDirectory() as temporanea:
        t = Path(temporanea)
        for nome, dati in file.items():
            (t / nome).write_bytes(dati)
        destinazione = mod / "aku"
        if destinazione.exists():
            shutil.rmtree(destinazione)
        shutil.copytree(t, destinazione)
    for nome in file:
        dati = (destinazione / nome).read_bytes()
        print(f"{hashlib.sha256(dati).hexdigest()}  {mod.name}/aku/{nome} ({len(dati)} byte)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

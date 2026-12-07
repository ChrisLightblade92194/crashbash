#!/usr/bin/env python3
r"""M8-P9 A7: genera i .bin della mod prova-p9-oxide-A7 (N. Oxide di A6 con gli avambracci a cono e la luce verde di Brio).

Uso:
    python -I genera_oxide.py A7 <cartella con 983-oxide.tex e 984-oxide.mdl>
    python -I genera_oxide.py A7-senzaluce <cartella>   (solo i coni, ripiego se la luce dà problemi al banco)

La coppia nasce fuori dal repository con conversione/oxide_a7.py dell'area di lavoro
C:\dev\crashbash-online-tools\lavoro\2026-12-07-m8-p9-oxide\ (--lunghezza 240 --pendenza 35 --pendenza-presa 20
--luce --uscita A7; senza --luce e con --uscita A7-senzaluce per il ripiego): A6 con gli avambracci viola a cono, la
mesh 1 di Brio (luce verde) e il gancio 0x40 sulla pistola anche in PICKUP e HOLD; nota docs/notes/m8-p9-oxide.md,
sezione «A7». Lo script controlla gli SHA-256 della coppia, poi scrive oxide/tex983.bin (2080 byte, come la voce 983)
e oxide/mdl984.bin (il .mdl con zeri in coda fino ai 206126 byte della voce 984). Nessun file viene scritto se un
controllo fallisce.
"""

import hashlib
import shutil
import sys
import tempfile
from pathlib import Path

CARTELLA = Path(__file__).resolve().parent

SHA256 = {
    "A7": ("8cb023f18c6d51e1a6e02f957fe38ab2d68b00610bed1e25f19ffeaf0298340b",
           "5cf627d800869265c198820fe702003451024e50c41e6c301eceb609b06cc5fd"),
    "A7-senzaluce": ("8cb023f18c6d51e1a6e02f957fe38ab2d68b00610bed1e25f19ffeaf0298340b",
                     "657c97c6837de8682cf6ddb5511183f2267a3887673fa9225e928bdd1175bae7"),
}
DIMENSIONE_983 = 2080
DIMENSIONE_984 = 206126


def controlla(dati: bytes, atteso: str, nome: str) -> None:
    trovato = hashlib.sha256(dati).hexdigest()
    if trovato != atteso:
        raise SystemExit(f"{nome}: SHA-256 {trovato}, atteso {atteso}")


def main(argv: list[str]) -> int:
    if len(argv) != 2 or argv[0] not in SHA256:
        print(__doc__)
        return 2
    fonte, cartella = argv[0], Path(argv[1])
    tex = (cartella / "983-oxide.tex").read_bytes()
    mdl = (cartella / "984-oxide.mdl").read_bytes()
    controlla(tex, SHA256[fonte][0], "983-oxide.tex")
    controlla(mdl, SHA256[fonte][1], "984-oxide.mdl")
    if len(tex) != DIMENSIONE_983:
        raise SystemExit(f".tex di {len(tex)} byte invece dei {DIMENSIONE_983} della voce 983")
    if len(mdl) > DIMENSIONE_984:
        raise SystemExit(f".mdl di {len(mdl)} byte oltre la voce 984 ({DIMENSIONE_984})")
    file = {"tex983.bin": tex, "mdl984.bin": mdl + bytes(DIMENSIONE_984 - len(mdl))}
    # Cartella temporanea fuori dal repository: un'interruzione non lascia dati del gioco non ignorati.
    with tempfile.TemporaryDirectory() as temporanea:
        t = Path(temporanea)
        for nome, dati in file.items():
            (t / nome).write_bytes(dati)
        destinazione = CARTELLA / "oxide"
        if destinazione.exists():
            shutil.rmtree(destinazione)
        shutil.copytree(t, destinazione)
    for nome in file:
        dati = (destinazione / nome).read_bytes()
        print(f"{hashlib.sha256(dati).hexdigest()}  {CARTELLA.name}/oxide/{nome} ({len(dati)} byte, fonte {fonte})")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

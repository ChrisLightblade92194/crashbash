#!/usr/bin/env python3
r"""M8-P9 A6: genera i .bin della mod prova-p9-oxide-A6 (N. Oxide di A5 con la pistola in avanti nello sparo, la luce verde e la pupilla sinistra).

Uso:
    python -I genera_oxide.py A6-senzaluce <cartella con 983-oxide.tex e 984-oxide.mdl>   (coppia consegnata)
    python -I genera_oxide.py A6 <cartella>   (con la luce verde, solo prova: cambia il gioco della CPU, vedi la nota)

La coppia nasce fuori dal repository con conversione/oxide_a6.py dell'area di lavoro
C:\dev\crashbash-online-tools\lavoro\2026-12-07-m8-p9-oxide\ (--lunghezza 240 --pendenza 35 --pendenza-presa 20
--luce --uscita A6: A5 con la canna di ATTACK sul profilo di Cortex e il gancio 0x40 sulla bocca, la mesh 1
della luce verde e la pupilla sinistra specchiata; nota docs/notes/m8-p9-oxide.md, sezione «A6»). Lo script controlla
gli SHA-256 della coppia, poi scrive oxide/tex983.bin (2080 byte, come la voce 983) e oxide/mdl984.bin (il .mdl con zeri in
coda fino ai 206126 byte della voce 984). Nessun file viene scritto se un controllo fallisce.
La coppia consegnata è A6-senzaluce (stesso comando senza --luce, --uscita A6-senzaluce): al banco la mesh 1 della
luce dava un bagliore con la cassa in mano e cambiava il gioco della CPU, quindi A6 si consegna senza la luce.
"""

import hashlib
import shutil
import sys
import tempfile
from pathlib import Path

CARTELLA = Path(__file__).resolve().parent

SHA256 = {
    "A6": ("8cb023f18c6d51e1a6e02f957fe38ab2d68b00610bed1e25f19ffeaf0298340b",
           "665e3552a3d9ecf22050e4c5ac5bf566725959093680c6c8b2d8e62551ce7248"),
    # Coppia consegnata: oxide_a6.py senza --luce, --uscita A6-senzaluce.
    "A6-senzaluce": ("8cb023f18c6d51e1a6e02f957fe38ab2d68b00610bed1e25f19ffeaf0298340b",
                     "fe3d83fab5f3c3f77fbf233f80559a93e1e68b8e71b49822293292d0b460f643"),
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

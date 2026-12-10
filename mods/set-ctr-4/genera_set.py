#!/usr/bin/env python3
r"""M8: genera gli otto .bin della mod set-ctr-4 (Fake Crash, N. Oxide A7, Velo 5, Penta vicino-2, con le pinne di N320).

Uso:
    python -I genera_set.py [<cartella lavoro>]

La cartella lavoro predefinita è C:\dev\crashbash-online-tools\lavoro, fuori dal repository. Lo script non
copia nessuna costante: importa i generatori delle quattro mod singole (prova-fake-crash, prova-p9-oxide-A7,
prova-velo-5, prova-penta-pinne, cartelle sorelle in game/mods/), ne usa gli SHA-256 e le dimensioni delle voci,
controlla le coppie e scrive set/ con le stesse costruzioni dei loro main(). Poi controlla l'SHA-256 degli otto
file scritti contro quelli delle mod singole approvate (RIFERIMENTI, presi da `sha256sum` sui .bin delle mod
singole il 2026-12-08). Nessun file viene scritto se un controllo fallisce. set/ è ignorata da Git.
"""

import hashlib
import importlib.util
import shutil
import sys
import tempfile
from pathlib import Path

CARTELLA = Path(__file__).resolve().parent
MODS = CARTELLA.parent
LAVORO_PREDEFINITA = Path(r"C:\dev\crashbash-online-tools\lavoro")

# SHA-256 degli otto file delle mod singole approvate (tex con la dimensione della voce, mdl con zeri in coda).
RIFERIMENTI = {
    "tex987.bin": "beb5ad98a0445a0cbc87344a340ceb6e61cf530c439a842fd885cc238aece23b",
    "mdl988.bin": "18cfb77431b8381272fd826ab9ad3222d6f5782f96091d4d8fcb80c89849a648",
    "tex983.bin": "8cb023f18c6d51e1a6e02f957fe38ab2d68b00610bed1e25f19ffeaf0298340b",
    "mdl984.bin": "294ec0d1a08fa861d29d01c14ae9addb9b2cc1b53bc3db7562038dd5b537dbcf",
    "tex975.bin": "82c0b43c919122d05e463ef723de4592c58a0c17ffa16e3109733eca5234b0c2",
    "mdl976.bin": "db344548769cfdc2ece8cfbeb6e69420d9ad3af613d9784f5092caa39d621592",
    "tex977.bin": "a891753ee2f2700e4079decea993cc70188f9167a17500f61aa4f4e95152bb5b",
    "mdl978.bin": "b814ebd79deb70bd74ea328e7fa6b591f2654bb809502a038bf985bfdceedbee",
}


def carica(mod: str, script: str):
    percorso = MODS / mod / script
    spec = importlib.util.spec_from_file_location(f"gen_{mod.replace('-', '_')}", percorso)
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


def main(argv: list[str]) -> int:
    if len(argv) > 1:
        print(__doc__)
        return 2
    lavoro = Path(argv[0]) if argv else LAVORO_PREDEFINITA
    fake = carica("prova-fake-crash", "genera_fake_crash.py")
    oxide = carica("prova-p9-oxide-A7", "genera_oxide.py")
    velo = carica("prova-velo-5", "genera_velo.py")
    penta = carica("prova-penta-pinne", "genera_penta_pinne.py")

    def leggi(cartella: Path, nome: str) -> bytes:
        return (cartella / nome).read_bytes()

    def verifica_dimensioni(tex: bytes, mdl: bytes, dtex: int, dmdl: int, nome: str, esatto_tex: bool = True) -> None:
        if (esatto_tex and len(tex) != dtex) or len(mdl) > dmdl:
            raise SystemExit(f"{nome}: dimensioni fuori dalle voci: .tex {len(tex)}, .mdl {len(mdl)}")

    file: dict[str, bytes] = {}

    cart = lavoro / "2026-12-07-m8-fake-crash" / "uscita"
    tex, mdl = leggi(cart, "987-fake-crash.tex"), leggi(cart, "988-fake-crash.mdl")
    fake.controlla(tex, fake.TEX_SHA256, "987-fake-crash.tex")
    fake.controlla(mdl, fake.MDL_SHA256, "988-fake-crash.mdl")
    verifica_dimensioni(tex, mdl, fake.DIMENSIONE_987, fake.DIMENSIONE_988, "Fake Crash")
    file["tex987.bin"] = tex
    file["mdl988.bin"] = mdl + bytes(fake.DIMENSIONE_988 - len(mdl))

    cart = lavoro / "2026-12-07-m8-p9-oxide" / "uscita" / "A7"
    tex, mdl = leggi(cart, "983-oxide.tex"), leggi(cart, "984-oxide.mdl")
    oxide.controlla(tex, oxide.SHA256["A7"][0], "983-oxide.tex")
    oxide.controlla(mdl, oxide.SHA256["A7"][1], "984-oxide.mdl")
    verifica_dimensioni(tex, mdl, oxide.DIMENSIONE_983, oxide.DIMENSIONE_984, "Oxide A7")
    file["tex983.bin"] = tex
    file["mdl984.bin"] = mdl + bytes(oxide.DIMENSIONE_984 - len(mdl))

    cart = lavoro / "2026-12-07-m8-velo-3" / "uscita"
    tex, mdl = leggi(cart, "975-velo5.tex"), leggi(cart, "976-velo5.mdl")
    velo.controlla(tex, velo.TEX_SHA256, "975-velo5.tex")
    velo.controlla(mdl, velo.MDL_SHA256, "976-velo5.mdl")
    verifica_dimensioni(tex, mdl, velo.DIMENSIONE_975, velo.DIMENSIONE_976, "Velo 5")
    file["tex975.bin"] = tex
    file["mdl976.bin"] = mdl + bytes(velo.DIMENSIONE_976 - len(mdl))

    cart = lavoro / "2026-12-10-m8-penta-vicino" / "uscita" / "vicino-2"
    tex, mdl = leggi(cart, "penta.tex"), leggi(cart, "penta.mdl")
    penta.controlla(tex, penta.TEX_SHA256, "penta.tex")
    penta.controlla(mdl, penta.MDL_SHA256, "penta.mdl")
    verifica_dimensioni(tex, mdl, penta.DIMENSIONE_977, penta.DIMENSIONE_978, "Penta")
    file["tex977.bin"] = tex
    file["mdl978.bin"] = mdl + bytes(penta.DIMENSIONE_978 - len(mdl))

    for nome, atteso in RIFERIMENTI.items():
        trovato = hashlib.sha256(file[nome]).hexdigest()
        if trovato != atteso:
            raise SystemExit(f"{nome}: SHA-256 {trovato}, atteso dalla mod singola {atteso}")

    # Cartella temporanea fuori dal repository: un'interruzione non lascia dati del gioco non ignorati.
    with tempfile.TemporaryDirectory() as temporanea:
        t = Path(temporanea)
        for nome, dati in file.items():
            (t / nome).write_bytes(dati)
        destinazione = CARTELLA / "set"
        if destinazione.exists():
            shutil.rmtree(destinazione)
        shutil.copytree(t, destinazione)
    for nome in sorted(file):
        dati = (destinazione / nome).read_bytes()
        print(f"{hashlib.sha256(dati).hexdigest()}  {CARTELLA.name}/set/{nome} ({len(dati)} byte)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

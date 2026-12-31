#!/usr/bin/env python3
r"""M8-B3-5, parte 3D: scrive i .bin della mod prova-b3 (coppie crate di build3 e podio 3D, voci 130 e 131).

Uso:
    python -I genera_b3.py [<cartella lavoro>]

È `genera_p4.py --set build3 --uscita <questa cartella> --senza-2d`: controlli, SHA e tetti stanno lì. Quando i
disegni saranno approvati, si toglie --senza-2d e si aggiungono a buildList.txt le righe di tex731.bin.
"""

import importlib.util
import sys
from pathlib import Path

CARTELLA = Path(__file__).resolve().parent


def main(argv: list[str]) -> int:
    if len(argv) > 1:
        print(__doc__)
        return 2
    spec = importlib.util.spec_from_file_location("gen_prova_p4", CARTELLA.parent / "prova-p4" / "genera_p4.py")
    gen = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = gen
    spec.loader.exec_module(gen)
    return gen.main([*argv, "--set", "build3", "--uscita", str(CARTELLA), "--senza-2d"])


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

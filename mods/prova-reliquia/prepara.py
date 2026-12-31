#!/usr/bin/env python3
"""Copia da r1-fixed skin/ e spareggio/indice699.s: tools/build.py li cerca nella mod che compila.
Le copie sono ignorate da Git. Uso, dalla radice del repository: python -I game/mods/prova-reliquia/prepara.py"""
import shutil
from pathlib import Path

QUI = Path(__file__).resolve().parent
shutil.copytree(QUI.parent / "r1-fixed" / "skin", QUI / "skin", dirs_exist_ok=True,
                ignore=shutil.ignore_patterns("*.o", "*.dep", "SKIN.BIN", "*.inc"))
shutil.copyfile(QUI.parent / "r1-fixed" / "spareggio" / "indice699.s", QUI / "spareggio" / "indice699.s")
print("skin/ e spareggio/indice699.s copiati")

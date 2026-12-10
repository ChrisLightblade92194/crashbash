#!/usr/bin/env python3
"""M8-A3: genera jungle/mdl715.bin, la voce 715 (.mdl di Jungle Bash) con la cornice e lo sfondo alzati.

Uso:
    python -I genera_a3.py <ISO originale NTSC-U, il .bin della traccia 1> [--mutazione]

Con --mutazione scrive invece la voce 715 originale, identica, in ../mutazione-a3-jungle/jungle/mdl715.bin
(mutazione di controllo della voce 1 del banco).

La variante è a soli dati: legge la voce 715 dall'ISO originale e moltiplica per FATTORE la quota (y) dei
vertici scelti da `scelto`, nelle mesh MESH_ALZATE. x e z non cambiano, la lunghezza resta 35356 byte e i byte
opachi restano identici, tranne centro y e raggio della sfera di ogni mesh alzata. Lo script controlla lo SHA-256 della voce originale e quello del risultato; nessun file
viene scritto se un controllo fallisce.
"""

import hashlib
import math
import shutil
import struct
import sys
import tempfile
from dataclasses import replace
from pathlib import Path

CARTELLA = Path(__file__).resolve().parent
sys.path.insert(0, str(CARTELLA.parents[2] / "tools"))

import build  # noqa: E402
import mdl_scrivi  # noqa: E402

VOCE = 715
DIMENSIONE = 35356
ORIGINALE_SHA256 = "e361a1e094b45755ecf77b16fed7393409197063513ce0e0dc514dc84c49933a"
RISULTATO_SHA256 = "24f5601799cd53d081c22d9f1a132e502542105ed95ef0ee822833f47a675b80"

FATTORE = 1.6
# Mesh in coordinate di mondo che formano cornice e sfondo: 0 (arena), 2 (pareti esterne), 6 (fogliame), 10 (liane).
# Le mesh centrate sull'origine (oggetti piazzati) non si toccano.
MESH_ALZATE = (0, 2, 6, 10)
# Pavimento dell'arena (mesh 0 e 11, y = 0), misurato sul .mdl originale.
PAVIMENTO_X = 2164
PAVIMENTO_Z_FONDO = -1142
PAVIMENTO_Z_CAMERA = 3203
ALTO = 900


def scelto(x: int, y: int, z: int) -> bool:
    """Vertice da alzare: sopra il pavimento, non dal lato della camera, fuori dal pavimento oppure in alto."""
    if y <= 0 or z > PAVIMENTO_Z_CAMERA:
        return False
    return z < PAVIMENTO_Z_FONDO or abs(x) > PAVIMENTO_X or y >= ALTO


def vertici(struttura, mesh) -> list[tuple[int, int, int]]:
    """Coordinate di base nella convenzione di mdl_scrivi (il file ha x, -y, -z)."""
    campo = next(c for c in struttura.campi if c.offset == mesh.posizione_vertici + 20)
    v = campo.valori
    return [(v[4 * i], -v[4 * i + 1], -v[4 * i + 2]) for i in range(mesh.numero_vertici)]


def alza(originale: bytes) -> bytes:
    struttura = mdl_scrivi.scomponi(originale)
    if struttura.numero_clip:
        raise SystemExit("la voce 715 ha clip: la variante cambierebbe solo le coordinate di base")
    for indice in MESH_ALZATE:
        mesh = struttura.mesh[indice]
        nuovi = tuple((x, round(y * FATTORE) if scelto(x, y, z) else y, z) for x, y, z in vertici(struttura, mesh))
        struttura = mdl_scrivi.con_vertici(struttura, mesh.offset, nuovi)
        struttura = con_limiti_y(struttura, mesh, nuovi)
    risultato = bytearray(mdl_scrivi.componi(struttura))
    for indice in MESH_ALZATE:
        con_sfera_y(risultato, struttura.mesh[indice].posizione_vertici)
    return bytes(risultato)


def con_limiti_y(struttura, mesh, nuovi):
    """Aggiorna la quota nei limiti spaziali della mesh (6 s16 prima dei vertici).

    Nel file le coordinate sono (x, yf, zf) con yf = -y e zf = -z, e i limiti sono
    (min x, max yf, min zf, max x, min yf, max zf); quindi max yf = -min(y) e min yf = -max(y).
    Si riscrivono solo i due campi della quota; x e z restano quelli dell'originale.
    """
    campo = next(c for c in struttura.campi if c.offset == mesh.posizione_vertici)
    x0, _, z0, x1, _, z1 = campo.valori
    limiti = (x0, -min(y for _, y, _ in nuovi), z0, x1, -max(y for _, y, _ in nuovi), z1)
    campi = tuple(replace(c, valori=limiti) if c is campo else c for c in struttura.campi)
    return replace(struttura, campi=campi)


def con_sfera_y(dati: bytearray, posizione: int) -> None:
    """Aggiorna centro y e raggio della sfera (4 s16 dopo i limiti, +12..+19) dai limiti già riscritti.

    Stessa formula del motore di mdl_scrivi._intestazione_posa (centro = metà dei limiti, raggio = distanza
    dall'angolo più lontano del box, per eccesso); centro x e z restano quelli dell'originale, perché x e z
    dei vertici non cambiano.
    """
    x0, yf_max, z0, x1, yf_min, z1, cx, _, cz, _ = struct.unpack_from("<10h", dati, posizione)
    cy = int((yf_min + yf_max) / 2)
    raggio = math.ceil(math.sqrt(sum(max(b - c, c - a) ** 2 for a, b, c in ((x0, x1, cx), (yf_min, yf_max, cy), (z0, z1, cz)))))
    struct.pack_into("<h", dati, posizione + 14, cy)
    struct.pack_into("<h", dati, posizione + 18, raggio)


def controlla(dati: bytes, atteso: str, nome: str) -> None:
    trovato = hashlib.sha256(dati).hexdigest()
    if trovato != atteso:
        raise SystemExit(f"{nome}: SHA-256 {trovato}, atteso {atteso}")


def main(argv: list[str]) -> int:
    if len(argv) not in (1, 2) or argv[1:] not in ([], ["--mutazione"]):
        print(__doc__)
        return 2
    mutazione = argv[1:] == ["--mutazione"]
    dat, voci = build._dat_originale(Path(argv[0]))
    originale = dat[voci[VOCE].offset : voci[VOCE].offset + voci[VOCE].dimensione]
    controlla(originale, ORIGINALE_SHA256, "voce 715 originale")
    if mutazione:
        risultato, cartella = originale, CARTELLA.parent / "mutazione-a3-jungle"
    else:
        risultato, cartella = alza(originale), CARTELLA
        controlla(risultato, RISULTATO_SHA256, "voce 715 alzata")
    if len(risultato) != DIMENSIONE:
        raise SystemExit(f"lunghezza {len(risultato)}, attesa {DIMENSIONE}")
    # Cartella temporanea fuori dal repository: un'interruzione non lascia dati del gioco non ignorati.
    with tempfile.TemporaryDirectory() as temporanea:
        t = Path(temporanea)
        (t / "mdl715.bin").write_bytes(risultato)
        destinazione = cartella / "jungle"
        if destinazione.exists():
            shutil.rmtree(destinazione)
        shutil.copytree(t, destinazione)
    dati = (destinazione / "mdl715.bin").read_bytes()
    print(f"{hashlib.sha256(dati).hexdigest()}  {cartella.name}/jungle/mdl715.bin ({len(dati)} byte)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

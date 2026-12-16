#!/usr/bin/env python3
"""M8-A7, varianti visibili di Drain Bash (dopo la prova del proprietario: 1,6 non si vede).

Uso:
    python -I genera_a7_varianti.py <ISO originale NTSC-U, il .bin della traccia 1>

Scrive drain/mdl703.bin nelle tre mod di prova, ognuna con la voce 703 (.mdl di Drain, ModelType 40) trasformata:
- prova-a7-drain-muro4:   solo la mesh 7 (muro perimetrale), quota x4 (bordo da 254 a 1016);
- prova-a7-drain-lati4:   muro, strutture laterali e fondale (mesh 7, 8, 9, 16), quota x4;
- prova-a7-drain-muro6:   solo la mesh 7, quota x6 (bordo a 1524).
La cornice della ventola (mesh 12 e 13) resta esclusa: alzata, si deforma e copre le pale, che sono un oggetto
a parte (varianti tutto25 e tutto4 scartate, nota m8-a7-drain-alta.md).
Regola dei vertici: quella di A7 (sopra il pavimento, z <= zcam 2000: il lato della camera resta basso).
x e z non cambiano, la lunghezza resta 39556 byte; per ogni mesh alzata si riscrivono limiti y, centro y e raggio.
"""
import hashlib
import math
import struct
import sys
from pathlib import Path

CARTELLA = Path(__file__).resolve().parent
sys.path.insert(0, str(CARTELLA.parents[2] / "tools"))
import arena, build  # noqa: E402

VOCE, DIMENSIONE = 703, 39556
ORIGINALE_SHA256 = "001972a8f31dcdc3de131b7734adc747b6b617819d2014e7213631c4b8771ee3"
ZCAM = 2000
VARIANTI = {
    "prova-a7-drain-muro4": ((7,), 4.0),
    "prova-a7-drain-lati4": ((7, 8, 9, 16), 4.0),
    "prova-a7-drain-muro6": ((7,), 6.0),
}


def blocco(dati, testata):
    lim = testata + 0x10 + struct.unpack_from("<i", dati, testata + 0x10)[0]
    strip = testata + 0x14 + struct.unpack_from("<i", dati, testata + 0x14)[0]
    n = 0
    while True:
        k = dati[strip + 1]
        if k == 255:
            return lim, n
        n += k + 2
        strip += 2


def trasforma(originale, mesh, testate, fattore):
    dati = bytearray(originale)
    tot = 0
    for i in mesh:
        lim, n = blocco(dati, testate[i])
        l0 = struct.unpack_from("<10h", dati, lim)
        ys = []
        for j in range(n):
            p = lim + 20 + 8 * j
            x, yf, zf = struct.unpack_from("<3h", dati, p)
            if yf < 0 and not zf < -ZCAM:  # sopra il pavimento (yf = -y) e non dal lato della camera (zf = -z)
                yf = -round(-yf * fattore)
                struct.pack_into("<h", dati, p + 2, yf)
                tot += 1
            ys.append(yf)
        x0, _, z0, x1, _, z1 = l0[:6]
        ymax, ymin = max(ys), min(ys)
        cy = int((ymin + ymax) / 2)
        r = math.ceil(math.sqrt(sum(max(b - c, c - a) ** 2 for a, b, c in ((x0, x1, l0[6]), (ymin, ymax, cy), (z0, z1, l0[8])))))
        for k, val in ((1, ymax), (4, ymin), (7, cy), (9, r)):
            struct.pack_into("<h", dati, lim + 2 * k, val)
    return bytes(dati), tot


def main(argv):
    if len(argv) != 1:
        print(__doc__)
        return 2
    disco = Path(argv[0])
    dat, voci = build._dat_originale(disco)
    exe = build.leggi_file_iso(disco, build._FILE_EXE)
    originale = bytes(dat[voci[VOCE].offset:voci[VOCE].offset + voci[VOCE].dimensione])
    if hashlib.sha256(originale).hexdigest() != ORIGINALE_SHA256 or len(originale) != DIMENSIONE:
        raise SystemExit("voce 703 originale diversa da quella attesa")
    m = arena.arena_da_voci(exe, arena._contenuto_del_dat(dat, voci), 3, 0).geometria[0]
    testate = [ms.offset for ms in m.mesh]
    for nome, (mesh, fattore) in VARIANTI.items():
        dati, tot = trasforma(originale, mesh, testate, fattore)
        assert len(dati) == DIMENSIONE
        uscita = CARTELLA.parent / nome / "drain" / "mdl703.bin"
        uscita.parent.mkdir(exist_ok=True)
        uscita.write_bytes(dati)
        print(f"{nome}: mesh {mesh} x{fattore}, {tot} vertici alzati, sha256 {hashlib.sha256(dati).hexdigest()}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

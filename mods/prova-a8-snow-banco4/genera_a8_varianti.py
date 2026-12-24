#!/usr/bin/env python3
"""M8-A8, varianti di prova a soli dati di Snow Bash «alta» (Crate Crush, livello 2, voce 707, ModelType 38).

Uso:
    python -I genera_a8_varianti.py <ISO originale NTSC-U, il .bin della traccia 1>

Scrive snow/mdl707.bin in ogni mod di VARIANTI. Regola dei vertici, parametrica come in A7 (alta.s):
    sceglie un vertice se y > 0 and z <= ZCAM and (z < ZFAR or |x| > XLAT or y >= YALTO)
e gli assegna y nuova = floor((N * y + 2) / 5), cioè la formula di alta.s con il numeratore N su 5.
x e z non cambiano, la lunghezza resta 29212 byte; per ogni mesh toccata si riscrivono limiti y, centro y e
raggio della sfera (scheda di A3, rilievo della review). Il pavimento (vertici della mesh 1 a y = 11 dentro il
quadrato di gioco) e il lato della camera (z > ZCAM) restano fermi.
"""
import hashlib
import math
import struct
import sys
from pathlib import Path

CARTELLA = Path(__file__).resolve().parent
sys.path.insert(0, str(CARTELLA.parents[2] / "tools"))
import arena, build  # noqa: E402

VOCE, DIMENSIONE, LIVELLO = 707, 29212, 2
ORIGINALE_SHA256 = "7b8006177941f5bfad8dea1dd5d6fc196113d83ff5fa6392a5557bc23e7807f5"
# Parametri della regola (misure in docs/superpowers/plans/2026-12-22-m8-a8-scheda.md, §1): zcam 2090 lascia il lato
# della camera (mesh 5 da z 2099) e tiene intera la mesh 13 (z fino a 2078); zfar -2100 lascia ferma l'ultima fila del
# pavimento (mesh 1, y = 11 a z -2067), che con la soglia -2048 di A7 sarebbe salita; xlat 2048 = bordo del pavimento
# (x fino a +-2043); yalto 800 sceglie sopra il campo solo baita e ghirlanda (y >= 883), mai il pavimento.
REGOLA = (2090, -2100, 2048, 800)
CONTORNO = (1, 2, 3, 4, 6, 7, 8, 9, 10, 11, 12, 13)  # tutte le mesh di mondo tranne 0 (centro) e 5 (lato della camera)
# nome: (mesh, N, regola); fattore N/5
VARIANTI = {
    "prova-a8-snow-banco4": ((1,), 20, REGOLA),         # solo il bordo di neve attorno al ghiaccio, x4
    "prova-a8-snow-banco2": ((1,), 10, REGOLA),         # come sopra, x2
    "prova-a8-snow-contorno2": (CONTORNO, 10, REGOLA),  # bordo, baita, abeti, ghirlanda, pupazzo, lampioni, x2
    "prova-a8-snow-contorno4": (CONTORNO, 20, REGOLA),  # come sopra, x4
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


def scelto(x, y, z, zcam, zfar, xlat, yalto):
    return y > 0 and z <= zcam and (z < zfar or abs(x) > xlat or y >= yalto)


def trasforma(originale, mesh, testate, n_fattore, regola):
    dati = bytearray(originale)
    tot = 0
    for i in mesh:
        lim, n = blocco(dati, testate[i])
        l0 = struct.unpack_from("<10h", dati, lim)
        ys = []
        for j in range(n):
            p = lim + 20 + 8 * j
            x, yf, zf = struct.unpack_from("<3h", dati, p)
            if scelto(x, -yf, -zf, *regola):
                yf = -((n_fattore * -yf + 2) // 5)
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
        raise SystemExit("voce 707 originale diversa da quella attesa")
    m = arena.arena_da_voci(exe, arena._contenuto_del_dat(dat, voci), LIVELLO, 0).geometria[0]
    testate = [ms.offset for ms in m.mesh]
    for nome, (mesh, n_fattore, regola) in VARIANTI.items():
        dati, tot = trasforma(originale, mesh, testate, n_fattore, regola)
        assert len(dati) == DIMENSIONE
        uscita = CARTELLA.parent / nome / "snow" / "mdl707.bin"
        uscita.parent.mkdir(parents=True, exist_ok=True)
        uscita.write_bytes(dati)
        print(f"{nome}: mesh {mesh} N={n_fattore}/5 regola {regola}, {tot} vertici alzati, sha256 {hashlib.sha256(dati).hexdigest()}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

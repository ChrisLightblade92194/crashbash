# M8-A6: tabella delle mesh di Jungle Bash alta, letta da alta_prepara (alta/alta.s).
# Sede: EXE, coda del blocco CdReadBreak dopo skin/skin.s (0x800346bc-0x800346f8, 60 byte, provato in L5), lasciata
# libera da sfida/sfidaSuono.s, spostato in SsUtKeyOnV; usati 48.
# Per mesh: posizione dei limiti, numero dei vertici, yf massimo, yf minimo, centro y, raggio (valori di A3,
# voce alzata SHA-256 24f56017...; controllo statico tools/tests/test_a6_trasforma.py).
.balign 2
.global alta_tabella
alta_tabella:
    .half 0x16fc, 896, 0, -5507, -2753, 6870      # mesh 0, arena
    .half 0x5d18, 64, 1993, -3674, -840, 7619     # mesh 2, pareti esterne
    .half 0x6878, 78, -1688, -5963, -3825, 6897   # mesh 6, fogliame
    .half 0x7018, 46, -1482, -6957, -4219, 5296   # mesh 10, liane

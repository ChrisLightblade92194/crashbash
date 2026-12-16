# M8-A7: tabella delle mesh di Drain Bash alta, letta da alta_prepara (alta/alta.s) tramite il descrittore di Drain.
# Sede: EXE, blocco CD_initintr (0x8003f250-0x8003f29c, 76 byte), della riserva generale, provato pieno di
# break nello studio D3 (suite base 16/16, evidenze m8/a7).
# Per mesh: posizione dei limiti, numero dei vertici, yf massimo, yf minimo, centro y, raggio. Variante muro4, scelta dal
# proprietario il 2026-12-16: solo il muro perimetrale (mesh 7) x4, lato della camera basso (zcam 2000); 90 vertici
# alzati, voce 703 alzata SHA-256 ba925d1c... (uguale a game/mods/prova-a7-drain-muro4); usati 12 byte su 76.
# Controllo statico tools/tests/test_a7_trasforma.py.
.balign 2
.global alta_tabella_drain
alta_tabella_drain:
    .half 0x2490, 124, 1, -1016, -507, 3159       # mesh 7

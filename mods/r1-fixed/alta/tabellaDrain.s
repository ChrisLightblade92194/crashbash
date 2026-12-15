# M8-A7: tabella delle mesh di Drain Bash alta, letta da alta_prepara (alta/alta.s) tramite il descrittore di Drain.
# Sede: EXE, blocco CD_initintr (0x8003f250-0x8003f29c, 76 byte, usati 72), della riserva generale, provato pieno di
# break nello studio D3 (suite base 16/16, evidenze m8/a7).
# Per mesh: posizione dei limiti, numero dei vertici, yf massimo, yf minimo, centro y, raggio. Regola della scheda A7
# (zcam 2000, nessun pavimento da risparmiare): 261 vertici alzati, voce 703 alzata SHA-256 561ad2c7...;
# controllo statico tools/tests/test_a7_trasforma.py.
.balign 2
.global alta_tabella_drain
alta_tabella_drain:
    .half 0x2490, 124, 1, -406, -202, 3124        # mesh 7
    .half 0x2a80, 56, 392, -371, 10, 1408         # mesh 8
    .half 0x2d58, 46, 385, -371, 7, 1164          # mesh 9
    .half 0x36d0, 64, 914, -2829, -957, 2246      # mesh 12
    .half 0x39e8, 22, 49, -3306, -1628, 1967      # mesh 13
    .half 0x3d5c, 60, 987, -3614, -1313, 5913     # mesh 16

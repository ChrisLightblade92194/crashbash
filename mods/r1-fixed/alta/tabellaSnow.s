# M8-A8: tabella delle mesh di Snow Bash alta, letta da alta_prepara (alta/alta.s) tramite il descrittore di Snow.
# Sede: EXE, coda del blocco SpuRGetAllKeysStatus (0x8003797c-0x80037a48, 204 byte, provato pieno di break in M3-L5 e
# di nuovo nello studio D3 di M8-A8, suite base): da 0x800379b8 a 0x80037a48, 144 byte. Restano 60 byte liberi in testa
# al blocco (0x8003797c-0x800379b8); B-003, se riapre, va su uno dei tre blocchi da 64 byte provati in M8-A7 (regia, 2026-12-22).
# Per mesh: posizione dei limiti, numero dei vertici, yf massimo, yf minimo, centro y, raggio. Variante contorno2, scelta
# dal proprietario il 2026-12-22: tutte le mesh di mondo tranne 0 (centro) e 5 (lato della camera), x2; 1365 vertici
# alzati, voce 707 alzata SHA-256 5c470c5d... (uguale a game/mods/prova-a8-snow-contorno2). Valori dal generatore
# game/mods/prova-a8-snow-banco4/genera_a8_varianti.py; controllo statico tools/tests/test_a7_trasforma.py.
.balign 2
.global alta_tabella_snow
alta_tabella_snow:
    .half 0x1310, 418, 0, -906, -453, 6886         # mesh 1, bordo di neve attorno al ghiaccio
    .half 0x264c, 210, 0, -5352, -2676, 3693       # mesh 2, baita
    .half 0x2f8c, 24, -626, -1884, -1255, 734      # mesh 3
    .half 0x316c, 371, -42, -5028, -2535, 5765     # mesh 4
    .half 0x4570, 73, -2246, -4378, -3312, 2869    # mesh 6
    .half 0x4944, 186, -54, -2258, -1156, 1300     # mesh 7
    .half 0x5188, 23, -1878, -2768, -2323, 530     # mesh 8
    .half 0x52dc, 21, 165, -1228, -531, 3986       # mesh 9
    .half 0x5428, 52, -54, -1436, -745, 1165       # mesh 10
    .half 0x56b8, 78, -1970, -3546, -2758, 2059    # mesh 11
    .half 0x5a50, 84, -2378, -3206, -2792, 1789    # mesh 12
    .half 0x5e30, 98, -64, -3672, -1868, 1929      # mesh 13

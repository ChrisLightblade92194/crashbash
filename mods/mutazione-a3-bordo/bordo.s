.set noreorder
# Mutazione di controllo di M8-A3. 0x800bb1b4 (modulo 728) limita la posizione s32[O+0x10] (x) e s32[O+0x18] (z)
# di un oggetto ai bordi di Crate Crush. Con il flag 0x40 di u32[O+0x90] (acceso per i quattro giocatori, misurato
# nella RAM del banco di Fake Crash) il limite è ±(a0 - s16[O+0x8a]), con a0 caricato qui: 2048 nell'originale.
# addiu a0, zero, 1280    (originale: addiu a0, zero, 2048 = 0x24040800)
.word 0x24040500

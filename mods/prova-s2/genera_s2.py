#!/usr/bin/env python3
r"""M8-S2-1, S2-2, S2-3, S2-4 e S2-5: scrive i .bin della mod prova-s2 (le quattro coppie crate di ctr, il podio 3D, le miniature, i ritratti HUD, le coppie di crate2, warp, tank e ball quelle dei mezzi pronti di race, splash, dino, polar e polar2 e quelle con attrezzo di pogo, kegs e mallet) e confronta le coppie crate con set-ctr-4.

Uso:
    python -I genera_s2.py [<cartella lavoro>]

Usa le stesse funzioni di `genera_p4.py --set ctr` (personaggi_set, carica_grezzi, binari_crate), poi controlla
l'SHA-256 degli otto file contro RIFERIMENTI di `../set-ctr-4/genera_set.py`. Nessun file viene scritto se un
controllo fallisce. Le voci 130, 131 e 731 (podio 3D, miniature e ritratti HUD dai PNG approvati in PNG_CTR) non hanno un
riferimento: i tetti di settore (130 ≤ 62, 131 ≤ 136, 731 ≤ 23) si controllano in `genera_p4`. Le coppie di P4-3
(S2-3) vengono da `binari_p43(..., "ctr")`: tetti di settore e, per Fake Crash, SHA in `SHA_D5_CTR`. Le coppie
dei mezzi (S2-4, celle di `CELLE_P44_CTR` e, per Fake Crash, `CELLE_D5_CTR` con gli SHA in `SHA_D5_MEZZI_CTR`; tre voci
dell'orso crescono dentro i loro settori, `CRESCITE_CTR` e indice/) vengono da `binari_p44(..., "ctr")`,
quelle con attrezzo (S2-5, `CELLE_P45_CTR` e, per Fake Crash, `CELLE_D5_P45_CTR` con gli SHA in
`SHA_D5_ATTREZZI_CTR`) da `binari_p45(..., "ctr")`.
p4/ è ignorata da Git.
"""

import hashlib
import importlib.util
import sys
from pathlib import Path

CARTELLA = Path(__file__).resolve().parent
MODS = CARTELLA.parent


def carica(mod: str, script: str):
    spec = importlib.util.spec_from_file_location(f"gen_{mod.replace('-', '_')}", MODS / mod / script)
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


def main(argv: list[str]) -> int:
    if len(argv) > 1:
        print(__doc__)
        return 2
    gen = carica("prova-p4", "genera_p4.py")
    riferimenti = carica("set-ctr-4", "genera_set.py").RIFERIMENTI
    personaggi = gen.personaggi_set("ctr")
    gen.controlla_tabella(personaggi)
    lavoro = gen.cartella_lavoro(Path(argv[0]) if argv else None)
    file = gen.binari_crate(gen.carica_grezzi(lavoro, personaggi), personaggi)
    if set(file) != set(riferimenti):
        raise SystemExit(f"file prodotti {sorted(file)} diversi dai riferimenti {sorted(riferimenti)}")
    for nome, atteso in riferimenti.items():
        trovato = hashlib.sha256(file[nome]).hexdigest()
        if trovato != atteso:
            raise SystemExit(f"{nome}: SHA-256 {trovato}, atteso da set-ctr-4 {atteso}")
    n_crate = len(file)
    png = lavoro / gen.SOTTOCARTELLA_PNG_CTR
    grezzi = gen.carica_grezzi(lavoro, personaggi)
    file.update(gen.prepara_podio(png, grezzi, "ctr", personaggi, con_2d=True))
    if not gen.DISCO.is_file():
        raise SystemExit(f"disco originale assente: {gen.DISCO}")
    dat, voci = gen.build._dat_originale(gen.DISCO)
    n_prima = len(file)
    file.update(gen.binari_p43(dat, voci, grezzi, "ctr"))
    n_p43 = len(file) - n_prima
    file.update(gen.binari_p44(dat, voci, grezzi, "ctr"))
    n_p44 = len(file) - n_prima - n_p43
    file.update(gen.binari_p45(dat, voci, grezzi, "ctr"))
    n_p45 = len(file) - n_prima - n_p43 - n_p44
    gen.pubblica(CARTELLA / "p4", file)
    gen.stampa(CARTELLA, file)
    print(f"Esito: OK ({n_crate} file identici a set-ctr-4, più 130, 131, 731, {n_p43} file di P4-3, {n_p44} di P4-4 e {n_p45} di P4-5)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

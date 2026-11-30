#!/usr/bin/env python3
"""M8-P4-2: genera i .bin della mod prova-p4 dalle quattro coppie crate e dai PNG 2D.

Uso:
    python -I genera_p4.py [<cartella lavoro>] [--png <cartella png>] [--mutazione]

Senza argomenti la cartella di lavoro è C:\\dev\\crashbash-online-tools\\lavoro e i PNG stanno in
2026-11-29-m8-p4-2-miniature\\uscita. Lo script controlla gli SHA-256 delle quattro coppie e degli
otto PNG, legge le voci 130, 131 e 731 dal disco originale, chiama podio_selezione.sostituisci_quattro
e poi ritratti_p4.scrivi_2d, e scrive gli 11 binari in p4/. Il .mdl di ogni coppia e le voci 130, 131
e 731 ricevono zeri in coda fino alla dimensione della voce, quando il contenuto è più corto.
Con --mutazione scrive solo le quattro coppie crate in mutazione-p4/p4/ e lascia 130, 131 e 731
originali. Nessun file viene scritto se un controllo fallisce.
"""

import argparse
import hashlib
import shutil
import sys
from pathlib import Path

CARTELLA = Path(__file__).resolve().parent
RADICE = CARTELLA.parents[2]
STRUMENTI = RADICE / "tools"
if str(STRUMENTI) not in sys.path:
    sys.path.insert(0, str(STRUMENTI))

import build  # noqa: E402
import podio_selezione  # noqa: E402
import ritratti_p4  # noqa: E402

LAVORO = Path(r"C:\dev\crashbash-online-tools\lavoro")
PNG = LAVORO / "2026-11-29-m8-p4-2-miniature" / "uscita"
DISCO = RADICE / "dump" / "Crash Bash (USA)" / "Crash Bash (USA).bin"
SETTORE = 2048
TETTI = {130: 62, 131: 136, 731: 23}
OFFSET_TEX130 = 0x00C52800
DELTA_731 = 0x2ABE800
OFFSET_731 = 0x03711000

# SHA-256 e dimensioni copiati dai quattro genera_*.py. La clip di riposo è quella della scheda.
COPPIE = (
    {
        "id": 2,
        "nome": "komodo",
        "sottocartella": Path("2026-11-28-m8-komodo") / "uscita",
        "tex": "987-komodo.tex",
        "mdl": "988-komodo.mdl",
        "tex_sha": "084575f59dbbbd2ae08fd35da53e043d8a7f760e295a821ca2a8b831dce9162e",
        "mdl_sha": "3bfa20a0261daedb31e559ddecfb0aa6e78846ef54b7d7ef46abb2b20b3ed011",
        "tex_dim": 4112,
        "mdl_dim": 215678,
        "tex_bin": "tex987.bin",
        "mdl_bin": "mdl988.bin",
        "clip": 0,
    },
    {
        "id": 4,
        "nome": "pinstripe",
        "sottocartella": Path("2026-11-28-m8-pinstripe") / "uscita",
        "tex": "983-pinstripe.tex",
        "mdl": "984-pinstripe.mdl",
        "tex_sha": "042804459a96fab92e129b3e66c539aa17f62b6b87f5c5b65ac15c0f71130adc",
        "mdl_sha": "cd2545ada6fe12fe5a954acaadf0eadf05e7d0a5c14ae853a3fd07561f74651c",
        "tex_dim": 2080,
        "mdl_dim": 206126,
        "tex_bin": "tex983.bin",
        "mdl_bin": "mdl984.bin",
        "clip": 0,
    },
    {
        "id": 6,
        "nome": "papu",
        "sottocartella": Path("2026-11-28-m8-papu") / "uscita",
        "tex": "975-papu-senza-bastone.tex",
        "mdl": "976-papu-senza-bastone.mdl",
        "tex_sha": "36d69ebe95db74f9a90a0d1e85fff10e0ba571245870e5a9617135982d1bd249",
        "mdl_sha": "c09b8e0dd767a9faf38d40947accfae16170f8e410b079fae1b161e0e0946b99",
        "tex_dim": 3432,
        "mdl_dim": 211402,
        "tex_bin": "tex975.bin",
        "mdl_bin": "mdl976.bin",
        "clip": 1,
    },
    {
        "id": 8,
        "nome": "ripper",
        "sottocartella": Path("2026-11-28-m8-ripper-texture") / "uscita",
        "tex": "977-ripper-texture.tex",
        "mdl": "978-ripper-texture.mdl",
        "tex_sha": "15e71a05a08d59f176cd7297fdf0cab6dd383f636cf824df1321a48bf1350812",
        "mdl_sha": "49246db81040f59ffdae0b3892ecc1e936727bc0dad4a73ce06a00609b617e50",
        "tex_dim": 2440,
        "mdl_dim": 227114,
        "tex_bin": "tex977.bin",
        "mdl_bin": "mdl978.bin",
        "clip": 0,
    },
)

PNG_SHA = {
    "komodo-joe.png": "62b55428baec0665d127655fdf84343f5bd4d52596f72e1f846749374546df36",
    "pinstripe.png": "f49ddc73bfe9276dbdf37955623ff1c86ec605c323905865fa531afeb7a69d6b",
    "papu-papu.png": "8006fb57b19e699e8d36920b09e1879a88e35ac6c030303cb83f406ceae0be48",
    "ripper-roo.png": "e06fbfaf246af328a510c54d48be66e5fda559a5cacd62769f59562bcc0b1f8e",
    "komodo-joe-hud.png": "3146fc3a1b3ba3e103b29352551342072e82c4b3ffbb5641c83041167217b316",
    "pinstripe-hud.png": "efc726257692d65cf5559c788b8da2ff5aec2b945863290978a004201b38a692",
    "papu-papu-hud.png": "8fdfd31e220208ffb37dfa4c4c8989be31de52e5c71b4038a886b0d9fd90cffb",
    "ripper-roo-hud.png": "3ac862af242071c4000609e0a3f3a257ecda362f79222d3f545935fecd25b32a",
}


def settori(dimensione: int) -> int:
    return (dimensione + SETTORE - 1) // SETTORE


def controlla(dati: bytes, atteso: str, nome: str) -> None:
    trovato = hashlib.sha256(dati).hexdigest()
    if trovato != atteso:
        raise SystemExit(f"{nome}: SHA-256 {trovato}, atteso {atteso}")


def completa(dati: bytes, dimensione: int, nome: str) -> bytes:
    if len(dati) > dimensione:
        raise SystemExit(f"{nome}: {len(dati)} byte, la voce ne ha {dimensione}")
    return dati + bytes(dimensione - len(dati))


def pubblica(destinazione: Path, file: dict[str, bytes]) -> None:
    # Stadio dentro la cartella ignorata: un'interruzione non lascia dati del gioco fuori da p4/.
    stadio = destinazione.parent / (destinazione.name + ".stadio")
    if stadio.exists():
        shutil.rmtree(stadio)
    stadio.mkdir(parents=True)
    try:
        for nome, dati in file.items():
            (stadio / nome).write_bytes(dati)
        if destinazione.exists():
            shutil.rmtree(destinazione)
        stadio.rename(destinazione)
    except Exception:
        if stadio.exists():
            shutil.rmtree(stadio, ignore_errors=True)
        raise


def binari_crate() -> dict[str, bytes]:
    file = {}
    for riga in COPPIE:
        file[riga["tex_bin"]] = riga["_tex"]
        file[riga["mdl_bin"]] = riga["_mdl"] + bytes(riga["mdl_dim"] - len(riga["_mdl"]))
    return file


def carica_grezzi(lavoro: Path) -> None:
    for riga in COPPIE:
        cartella = lavoro / riga["sottocartella"]
        tex = (cartella / riga["tex"]).read_bytes()
        mdl = (cartella / riga["mdl"]).read_bytes()
        controlla(tex, riga["tex_sha"], riga["tex"])
        controlla(mdl, riga["mdl_sha"], riga["mdl"])
        if len(tex) != riga["tex_dim"] or len(mdl) > riga["mdl_dim"]:
            raise SystemExit(
                f"{riga['nome']}: dimensioni fuori dalle voci: .tex {len(tex)}, .mdl {len(mdl)}"
            )
        riga["_tex"] = tex
        riga["_mdl"] = mdl


def voce_dat(dat: bytes, voci: list, indice: int) -> tuple[object, bytes]:
    voce = next((v for v in voci if v.indice == indice), None)
    if voce is None:
        raise SystemExit(f"voce {indice} assente dalla tabella del DAT")
    return voce, bytes(dat[voce.offset : voce.offset + voce.dimensione])


def controlla_png(cartella: Path) -> dict[str, Path]:
    percorsi = {}
    for nome, atteso in PNG_SHA.items():
        percorso = cartella / nome
        dati = percorso.read_bytes()
        controlla(dati, atteso, nome)
        chiave = nome[: -len(".png")]
        percorsi[chiave] = percorso
    return percorsi


def prepara_podio(png: Path) -> dict[str, bytes]:
    if OFFSET_TEX130 + DELTA_731 != OFFSET_731:
        raise SystemExit(
            f"delta 731 incoerente: 0x{OFFSET_TEX130:08x} + 0x{DELTA_731:x} = "
            f"0x{OFFSET_TEX130 + DELTA_731:08x}, atteso 0x{OFFSET_731:08x}"
        )
    if not DISCO.is_file():
        raise SystemExit(f"disco originale assente: {DISCO}")
    dat, voci = build._dat_originale(DISCO)
    v130, d130 = voce_dat(dat, voci, 130)
    v131, d131 = voce_dat(dat, voci, 131)
    v731, d731 = voce_dat(dat, voci, 731)
    if v130.offset != OFFSET_TEX130:
        raise SystemExit(f"voce 130 a 0x{v130.offset:08x}, atteso 0x{OFFSET_TEX130:08x}")
    if v731.offset != OFFSET_731:
        raise SystemExit(f"voce 731 a 0x{v731.offset:08x}, atteso 0x{OFFSET_731:08x}")
    coppie = {
        riga["id"]: podio_selezione.CoppiaNuova(riga["_tex"], riga["_mdl"], riga["clip"])
        for riga in COPPIE
    }
    uscita_130, uscita_131 = podio_selezione.sostituisci_quattro(d130, d131, coppie)
    percorsi = controlla_png(png)
    uscita_130, uscita_731 = ritratti_p4.scrivi_2d(uscita_130, d731, percorsi)
    prodotti = {130: uscita_130, 131: uscita_131, 731: uscita_731}
    dimensioni = {130: v130.dimensione, 131: v131.dimensione, 731: v731.dimensione}
    file = {}
    for indice, dati in prodotti.items():
        tetto = TETTI[indice]
        if settori(len(dati)) > tetto:
            raise SystemExit(
                f"voce {indice}: {settori(len(dati))} settori, tetto {tetto} ({len(dati)} byte)"
            )
        nome = f"{'mdl' if indice == 131 else 'tex'}{indice}.bin"
        scritto = completa(dati, dimensioni[indice], nome)
        if settori(len(scritto)) > tetto:
            raise SystemExit(
                f"voce {indice}: il file completato ha {settori(len(scritto))} settori, tetto {tetto}"
            )
        file[nome] = scritto
        print(
            f"voce {indice}: contenuto {len(dati)} byte, "
            f"scritti {len(scritto)} byte, {settori(len(scritto))} settori (tetto {tetto})"
        )
    return file


def stampa(mod: Path, file: dict[str, bytes]) -> None:
    for nome in file:
        dati = (mod / "p4" / nome).read_bytes()
        print(f"{hashlib.sha256(dati).hexdigest()}  {mod.name}/p4/{nome} ({len(dati)} byte)")


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(prog="genera_p4.py", add_help=True)
    parser.add_argument("lavoro", nargs="?", type=Path, default=LAVORO)
    parser.add_argument("--png", type=Path, default=PNG)
    parser.add_argument("--mutazione", action="store_true")
    try:
        opzioni = parser.parse_args(argv)
    except SystemExit as exc:
        return int(exc.code) if isinstance(exc.code, int) else 2
    try:
        carica_grezzi(opzioni.lavoro)
        file = binari_crate()
        mod = CARTELLA.parent / "mutazione-p4" if opzioni.mutazione else CARTELLA
        if not opzioni.mutazione:
            file.update(prepara_podio(opzioni.png))
        pubblica(mod / "p4", file)
        stampa(mod, file)
    except FileNotFoundError as exc:
        print(f"file assente: {exc.filename}", file=sys.stderr)
        return 1
    except (podio_selezione.ErrorePodio, ritratti_p4.ErroreRitratti, build.ErroreBuild) as exc:
        print(str(exc), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

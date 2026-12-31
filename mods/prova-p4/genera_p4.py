#!/usr/bin/env python3
"""M8-P4-2, M8-P4-3, M8-P4-4 e M8-P4-5: genera i .bin della mod prova-p4.

Uso:
    python -I genera_p4.py [<cartella lavoro>] [--png <cartella png>] [--mutazione]
    python -I genera_p4.py [<cartella lavoro>] [--png <cartella png>] --mutazione-p4-3 crate2|tank|ball|warp
    python -I genera_p4.py [<cartella lavoro>] [--png <cartella png>] --mutazione-p4-4 race|splash|dino|polar|polar2
    python -I genera_p4.py [<cartella lavoro>] [--png <cartella png>] --mutazione-p4-5 pogo|kegs|mallet
    python -I genera_p4.py [<cartella lavoro>] [--png <cartella png>] --mutazione-insieme FAMIGLIA [FAMIGLIA ...]
    python -I genera_p4.py [<cartella lavoro>] --set ctr --solo-crate <cartella della mod>
    python -I genera_p4.py [<cartella lavoro>] [--png <cartella png>] --set ctr --uscita <cartella della mod> [--senza-2d]
    python -I genera_p4.py [<cartella lavoro>] --set build3 --uscita <cartella della mod> --senza-2d

Senza argomenti la cartella di lavoro è CRASHBASH_LAVORO, se è impostata, altrimenti
C:\\dev\\crashbash-online-tools\\lavoro. I PNG stanno in 2026-12-09-m8-ritratti-stretti\\uscita
sotto quella cartella, se non si passa --png. Lo script controlla gli SHA-256 delle quattro
coppie crate e degli otto PNG, legge dal disco originale le voci 130, 131, 731, le 16 coppie
di P4-3, le 20 di P4-4 e le 12 di P4-5, chiama podio_selezione, ritratti_p4, adatta_corpo_p4,
adatta_busto_p4 e monta_pilota_p4.monta_coppia, e scrive i binari in p4/. Ogni file più corto
della voce riceve zeri in coda fino alla dimensione originale; i .mdl della famiglia warp
(podio 43, letti per clip) solo fino alla fine del loro ultimo settore, così i settori che il
gioco non legge restano quelli del disco. Le famiglie di P4-4 e di P4-5 usano completa, non
completa_a_settore: in partita leggono il .mdl intero. I settori non superano quelli della
voce. Nessun file viene scritto se un controllo fallisce.

I dati di ogni posto stanno in una sola riga di PERSONAGGI (dataclass congelata). Per
cambiare il personaggio di un posto si sostituisce quella riga: nome, sottocartella, file
sorgente, SHA-256, dimensioni, voci del DAT della coppia crate e PNG di miniatura e ritratto.
La clip di riposo del podio sta nel profilo (tools/set_p4.py, campo clip_riposo). I binari crate si chiamano tex{voce_tex}.bin e mdl{voce_mdl}.bin.
I posti che gli strumenti sanno trattare sono POSTI_SUPPORTATI (2, 4, 6, 8). Un posto nuovo
va rifiutato da controlla_tabella finché non si estendono le tabelle nominate nel messaggio.

--mutazione scrive solo le quattro coppie crate in mutazione-p4/p4/. --mutazione-p4-3 scrive
in mutazione-p4-3/ tutto prova-p4 tranne le 8 voci della famiglia scelta, che restano
originali, e il buildList.txt di quella mod. --mutazione-p4-4 fa lo stesso in mutazione-p4-4/
per race, splash, dino, polar o polar2. --mutazione-p4-5 fa lo stesso in mutazione-p4-5/
per pogo, kegs o mallet.

--mutazione-insieme è l'opposto: la mod di mutazione contiene solo le 8 voci di ciascuna
famiglia scelta; coppie crate, voci 130/131/731 e le altre famiglie restano originali.
Tutte le famiglie devono stare nello stesso lotto (P4-3, P4-4 o P4-5) e non possono ripetersi.
La destinazione è mutazione-p4-3/, mutazione-p4-4/ oppure mutazione-p4-5/. Serve alle voci di
banco che caricano più famiglie: due insiemi complementari, per esempio «kegs mallet» e
«pogo». È esclusiva con le altre opzioni di mutazione.

--set boss|ctr (predefinito boss) sceglie l'insieme di personaggi nuovi: i profili di tools/set_p4.py
dicono quali coppie crate leggere e come trattarle. Gli SHA-256 e le dimensioni delle coppie di ctr
stanno in SHA_CTR, copiati dalle quattro mod singole; nomi e SHA dei PNG in PNG_CTR. Con ctr si scrivono:
- --solo-crate CARTELLA: le quattro coppie crate in CARTELLA/p4/;
- --uscita CARTELLA: le quattro coppie crate più le voci 130, 131 e 731 (podio 3D, miniature e ritratti,
  M8-S2-2), le coppie di crate2, warp, tank e ball (M8-S2-3), le coppie dei mezzi di CELLE_P44_CTR
  (M8-S2-4) e quelle degli attrezzi di CELLE_P45_CTR e CELLE_D5_P45_CTR (M8-S2-5) in CARTELLA/p4/ (la mod prova-s2 lo usa).
  --senza-2d scrive solo il podio 3D (nessuna 731, nessuna miniatura). I PNG di ctr si cercano in
  2026-12-09-m8-ritratti-stretti/uscita sotto la cartella di lavoro, se non si passa --png.
- --mutazione-insieme FAMIGLIE: le coppie di crate2, warp, tank e ball in mutazione-s2-3/, quelle dei
  mezzi race, splash, dino, polar e polar2 (posti di CELLE_P44_CTR e CELLE_D5_CTR) in mutazione-s2-4/, oppure quelle
  degli attrezzi pogo, kegs e mallet (posti di CELLE_P45_CTR e CELLE_D5_P45_CTR) in mutazione-s2-5/, con le righe di
  prova-s2/buildList.txt.
--set build3 (M8-B3-5, M8-B3-6) scrive le coppie crate (--solo-crate, --mutazione) e, con --uscita, anche le voci 130,
131 e 731 e le coppie di crate2, warp, tank e ball: niente mezzi, attrezzi e mutazioni di famiglia. Il posto 2 (Aku Aku)
delle famiglie viene da tools/aku_d5.py (SHA in SHA_D5_BUILD3). Sul podio e nelle famiglie Tropy usa la coppia a mani vuote (percorsi_crate con famiglie=True), nella coppia crate resta
quella col diapason; SHA in SHA_BUILD3 e SHA_FAMIGLIE_BUILD3. Con --uscita scrive anche la 731: i PNG approvati
(PNG_BUILD3) si cercano in 2026-12-30-m8-b3-5-disegni/uscita sotto la cartella di lavoro, se non si passa --png.

In ctr il posto 2 (Fake Crash) di P4-3 viene da tools/fake_crash_d5.py (SHA in SHA_D5_CTR); quello dei mezzi
di CELLE_D5_CTR pure (S2-4 parte (c), SHA in SHA_D5_MEZZI_CTR), polar e polar2 compresi: lì tre file superano in
byte la voce del disco, ma non i suoi settori (CRESCITE_CTR), e la mod ne scrive la dimensione nell'indice. Gli
attrezzi hanno i posti 4, 6 e 8 dal montatore (CELLE_P45_CTR) e il posto 2 da tools/fake_crash_d5.py
(CELLE_D5_P45_CTR, SHA in SHA_D5_ATTREZZI_CTR).
"""

import argparse
import dataclasses
import hashlib
import os
import shutil
import sys
from dataclasses import dataclass
from pathlib import Path

CARTELLA = Path(__file__).resolve().parent
RADICE = CARTELLA.parents[2]
STRUMENTI = RADICE / "tools"
if str(STRUMENTI) not in sys.path:
    sys.path.insert(0, str(STRUMENTI))

import adatta_busto_p4  # noqa: E402
import adatta_corpo_p4  # noqa: E402
import build  # noqa: E402
import monta_pilota_p4  # noqa: E402
import podio_selezione  # noqa: E402
import ritratti_p4  # noqa: E402
import set_p4  # noqa: E402

LAVORO = Path(r"C:\dev\crashbash-online-tools\lavoro")
SOTTOCARTELLA_PNG = Path("2026-12-09-m8-ritratti-stretti") / "uscita"
SOTTOCARTELLA_PNG_CTR = SOTTOCARTELLA_PNG
SOTTOCARTELLA_PNG_BUILD3 = Path("2026-12-30-m8-b3-5-disegni") / "uscita"
# Delta da tex130 delle tabelle «Misure» delle schede P4-3, P4-4 e P4-5. Si controllano sul disco.
DELTA_TEX130 = {
    939: 0x354E800,
    940: 0x354F800,
    931: 0x34ED000,
    932: 0x34EE000,
    929: 0x34D9800,
    930: 0x34DA800,
    927: 0x34C1000,
    928: 0x34C2000,
    891: 0x32E4000,
    892: 0x32E5000,
    885: 0x32AE800,
    886: 0x32AF000,
    881: 0x328E800,
    882: 0x328F800,
    879: 0x327E000,
    880: 0x327E800,
    907: 0x3375800,
    908: 0x3376800,
    903: 0x334D000,
    904: 0x334D800,
    895: 0x3307800,
    896: 0x3308800,
    899: 0x3329800,
    900: 0x332A800,
    755: 0x2B82800,
    756: 0x2B83800,
    751: 0x2B66800,
    752: 0x2B67000,
    747: 0x2B43800,
    748: 0x2B44800,
    743: 0x2B24800,
    744: 0x2B25800,
    817: 0x2E8E800,
    818: 0x2E90000,
    821: 0x2EB5000,
    822: 0x2EB6000,
    819: 0x2EA2000,
    820: 0x2EA3800,
    815: 0x2E7C000,
    816: 0x2E7D000,
    803: 0x2D86000,
    804: 0x2D87000,
    799: 0x2D3D000,
    800: 0x2D3E000,
    805: 0x2DB5000,
    806: 0x2DB6800,
    801: 0x2D60000,
    802: 0x2D61800,
    837: 0x2F86000,
    838: 0x2F87800,
    835: 0x2F63000,
    836: 0x2F64000,
    831: 0x2F1F000,
    832: 0x2F20800,
    833: 0x2F40800,
    834: 0x2F42000,
    923: 0x3486000,
    924: 0x3487800,
    915: 0x33EF000,
    916: 0x33F1000,
    911: 0x33A8000,
    912: 0x33AA000,
    913: 0x33C8000,
    914: 0x33C9800,
    955: 0x3653800,
    956: 0x3654800,
    947: 0x35BE800,
    948: 0x35BF800,
    945: 0x359F800,
    946: 0x35A0800,
    943: 0x3579000,
    944: 0x357A000,
    971: 0x3725800,
    972: 0x3726800,
    967: 0x36F8000,
    968: 0x36F9000,
    963: 0x36BB800,
    964: 0x36BC800,
    959: 0x368D800,
    960: 0x368E800,
    875: 0x3240000,
    876: 0x3244000,
    869: 0x31E2000,
    870: 0x31E5800,
    865: 0x31A0000,
    866: 0x31A3800,
    863: 0x3182000,
    864: 0x3185800,
    859: 0x3146800,
    860: 0x3148800,
    855: 0x30E2800,
    856: 0x30E5000,
    847: 0x3039800,
    848: 0x303C800,
    851: 0x3092000,
    852: 0x3093800,
}
FAMIGLIE_P43 = ("crate2", "tank", "ball", "warp")
FAMIGLIE_P44 = ("race", "splash", "dino", "polar", "polar2")
FAMIGLIE_P45 = ("pogo", "kegs", "mallet")
DISCO = RADICE / "dump" / "Crash Bash (USA)" / "Crash Bash (USA).bin"
SETTORE = 2048
TETTI = {130: 62, 131: 136, 731: 23}
OFFSET_TEX130 = 0x00C52800
DELTA_731 = 0x2ABE800
OFFSET_731 = 0x03711000

# Posti che gli strumenti sanno trattare. Un posto nuovo richiede le tabelle nominate da controlla_tabella.
POSTI_SUPPORTATI = (2, 4, 6, 8)
_TABELLE_POSTO = (
    "SORGENTI_CRATE e SLOT_MEZZO in tools/monta_pilota_p4.py, "
    "percorsi_crate in tools/adatta_corpo_p4.py, "
    "POSTI_PODIO in tools/podio_selezione.py, "
    "_PERSONAGGI in tools/redux/sonda_p4_3.py e tools/redux/sonda_p4_4.py"
)


@dataclass(frozen=True)
class Personaggio:
    """Una riga di PERSONAGGI: il personaggio che occupa un posto, e i suoi PNG."""

    posto: int
    nome: str
    sottocartella: Path
    tex: str
    mdl: str
    tex_sha: str
    mdl_sha: str
    tex_dim: int
    mdl_dim: int
    voce_tex: int
    voce_mdl: int
    # None = PNG del set ancora non approvati (ctr prima del sì del proprietario).
    png_miniatura: str | None
    png_miniatura_sha: str | None
    png_hud: str | None
    png_hud_sha: str | None


# SHA-256 e dimensioni copiati dai quattro genera_*.py.
PERSONAGGI = (
    Personaggio(
        posto=2,
        nome="komodo",
        sottocartella=Path("2026-12-08-m8-komodo-e2") / "uscita",
        tex="987-komodo-e2.tex",
        mdl="988-komodo-e2.mdl",
        tex_sha="084575f59dbbbd2ae08fd35da53e043d8a7f760e295a821ca2a8b831dce9162e",
        mdl_sha="3a67ec1c8040f0a981f4bf2f75c0a818f939ecb48af475b4492f87e21735eda6",
        tex_dim=4112,
        mdl_dim=215678,
        voce_tex=987,
        voce_mdl=988,
        png_miniatura="komodo-joe.png",
        png_miniatura_sha="28cd8c94cee5b3826513b89cf0adf4286145ba13197efb14d1d9a2553f78f600",
        png_hud="komodo-joe-hud.png",
        png_hud_sha="9084f40c192587c9ba5086d995ba0f1a8aeabfbd9f192ff400e5ccf81ae0dd96",
    ),
    Personaggio(
        posto=4,
        nome="pinstripe",
        sottocartella=Path("2026-12-08-m8-pinstripe-e2") / "uscita" / "finale",
        tex="983-pinstripe-e2.tex",
        mdl="984-pinstripe-e2.mdl",
        tex_sha="9ee52048810f8ca29ce9a865ec84b0a5c32839741aa77a4ce68ad4b081195258",
        mdl_sha="98d7762a68787a135b8e7ce32c4f30ad0f396ac4b74fda5146ef85aab62771d7",
        tex_dim=2080,
        mdl_dim=206126,
        voce_tex=983,
        voce_mdl=984,
        png_miniatura="pinstripe.png",
        png_miniatura_sha="2884978c1175e847d1ce82d9a43541b2bf36da54852f24495837f7fc2b56d8ec",
        png_hud="pinstripe-hud.png",
        png_hud_sha="b86a4cae7e403aa564e28ae1e4c7dfc68f03914107407b5838ede9d18dc6e02d",
    ),
    Personaggio(
        posto=6,
        nome="papu",
        sottocartella=Path("2026-11-28-m8-papu") / "uscita",
        tex="975-papu-senza-bastone.tex",
        mdl="976-papu-senza-bastone.mdl",
        tex_sha="36d69ebe95db74f9a90a0d1e85fff10e0ba571245870e5a9617135982d1bd249",
        mdl_sha="c09b8e0dd767a9faf38d40947accfae16170f8e410b079fae1b161e0e0946b99",
        tex_dim=3432,
        mdl_dim=211402,
        voce_tex=975,
        voce_mdl=976,
        png_miniatura="papu-papu.png",
        png_miniatura_sha="eeb719d585f7c2e438cbd4aac6f714f59f6b3bb5c430b6e9b1c775272953ffad",
        png_hud="papu-papu-hud.png",
        png_hud_sha="7fa90fcbd83c3b30e8fd218283d60a0503a3ecdd8397143f075ab9e82d2f505b",
    ),
    Personaggio(
        posto=8,
        nome="ripper",
        sottocartella=Path("2026-12-08-m8-ripper-e7") / "uscita",
        tex="977-ripper-texture.tex",
        mdl="978-ripper-texture.mdl",
        tex_sha="d0c51a2e780549b43dad4b311fa324ae133e2ef6e3ddc215e9fde484dfea2d5c",
        mdl_sha="53034673b3fc8254fb437c842444b47f4ef034a3839b93508bcfeaac1f2ac245",
        tex_dim=2440,
        mdl_dim=227114,
        voce_tex=977,
        voce_mdl=978,
        png_miniatura="ripper-roo.png",
        png_miniatura_sha="57af64c6b116aa390f8350f276c3e213333a2fdd8c2104fd8a8144127a691cea",
        png_hud="ripper-roo-hud.png",
        png_hud_sha="b0e0120e63ac55d5d841a213a59180f9b1ad04540e86466003171958849db3d6",
    ),
)


# SHA-256 e dimensioni delle voci delle coppie crate di ctr, copiati dai generatori delle mod singole
# (prova-fake-crash, prova-p9-oxide-A7, prova-velo-5, prova-penta-pinne): (tex_sha, mdl_sha, tex_dim, mdl_dim).
SHA_CTR = {
    2: ("beb5ad98a0445a0cbc87344a340ceb6e61cf530c439a842fd885cc238aece23b", "a01806a03981fb9b641f883364c2875a027aa60ea28e7883beeea85483a52f2b", 4112, 215678),
    4: ("8cb023f18c6d51e1a6e02f957fe38ab2d68b00610bed1e25f19ffeaf0298340b", "5cf627d800869265c198820fe702003451024e50c41e6c301eceb609b06cc5fd", 2080, 206126),
    6: ("82c0b43c919122d05e463ef723de4592c58a0c17ffa16e3109733eca5234b0c2", "31b38c6cd726a47d136b88082f83a7968fc0daf981a0ff33c7bb24a7ae82dc72", 3432, 211402),
    8: ("a891753ee2f2700e4079decea993cc70188f9167a17500f61aa4f4e95152bb5b", "fb57eb41c47d7a530557f02ee4db19bb4c097ad32d700ac89f7102f7c83d26c6", 2440, 227114),
}

# M8-B3-5: coppie crate di build3, (tex_sha, mdl_sha, tex_dim, mdl_dim), e coppie per podio e famiglie quando sono
# diverse (Tropy a mani vuote). Le coppie sono quelle approvate dal proprietario in B3-1, B3-2, B3-3 e Aku Aku.
SHA_BUILD3 = {
    2: ("eaccb46e5cf31afbb217f10b3cc1508d124a2897ca95d837582faa499aeb2ad0", "c0ddb33590a2eee6ec7871c4c067cbbb855a6a12d51e6de3ead170a96a608401", 4112, 204102),
    4: ("250d4bce6036a9983e8ea60858e0e83cc09950a83f400ab16f732ded67c57edc", "f3d0fc170928a3c1abfeb625366b9ee0d225b043b716e3db558334b3583cd061", 2080, 201984),
    6: ("b0bd888ee0cf014fea07f03b531d3eb1b61936505fd05f3ca210d14c11395754", "7c1655227aa078c21b1660faefcfd607d598bf6d4fdad20851ed616dd35ce524", 3432, 201604),
    8: ("d738b5d77d5064034ee15750481ed88abd17242a2dfaad63390e4bf972cc89c0", "c46470a71692c4875d55f86945bd0c8749a823e3f2b1ac5efa72ee05668783ee", 2440, 216456),
}
SHA_FAMIGLIE_BUILD3 = {
    4: ("250d4bce6036a9983e8ea60858e0e83cc09950a83f400ab16f732ded67c57edc", "608eb4a8e9f8f612909f484f451c92deb3bd2b9199e51a8893675137ee315080", 2080, 186224),
}

# M8-B3-6: Aku Aku (posto 2 di build3) nelle famiglie di P4-3 col metodo D5 (tools/aku_d5.py). SHA-256 dei
# contenuti prima del completamento: (tex, mdl).
SHA_D5_BUILD3 = {
    "crate2": ("b11e3e9f7e0fb98628dcf59b2d24b509cb29ff0fe471792287471be4dee7e60f", "de8dd8624b1ab4d0ed1a7705f76137bd1e4cd1267ef4cd7f7eff82b45a2f1f5d"),
    "warp": ("28cba05b780ae7760cedbcce421fe2af516596362db17c1cc92ea0ee08bb3d61", "a2bed54d6444ff4fcb130dd346e2257df496d74733c5142512a98f78a97b9e21"),
    "tank": ("0d3c0d956eba4375cf633314bb6c50fc5156ae48371c9b82ca187d52c96a327b", "cc505b1427dad6811edd1849ae2ad192283800aa50b4688d66eda276f48b90d0"),
    "ball": ("8d0f4319f81efab43cd6f35f1ae78b865e924cb1de99eb6380f10616c2f7afc9", "3ab4be77990426e8888349965bbc2d22245de417c5c14841b9bd43a50992693f"),
}

# M8-S2-3: Fake Crash (posto 2 di ctr) nelle famiglie di P4-3 col metodo D5 (tools/fake_crash_d5.py), scelto
# dal proprietario il 2026-12-11. SHA-256 dei contenuti prima del completamento: (tex, mdl).
SHA_D5_CTR = {
    "crate2": ("c7d14be810f7b4dff6c2bd8cca187854100bba874e2175cd14b06c8925c0be1b", "d4f55d15f35339af1e2f588e1df71453980bde788f17df8cb30d68e9b7412887"),
    "warp": ("02d7d50f272acd15560526cc45d59413ad2e8117e38ecc3f732010ceaae05145", "64172ffc89d88732faa7d415d8eb803bf00198980f7894d8a56edebb5b2c08d8"),
    "tank": ("2236583969d878f8fae5ded4e92250a5302d7289ac08951221f40bb2890faeea", "149912332123f75342e8c4842cf955a9b27a4a4bc1ef1860cd1aea46f08e3fdf"),
    "ball": ("62d07c19e81d176719cf87d3c1c6d6573eeaccd99d6192495daf41d999a19997", "9789c0ae014223aade8afcad67b8e16a1aa2a8a2ed3f206069fccc843cd547d5"),
}
# M8-S2-4 parte (c): Fake Crash al posto 2 dei mezzi di ctr col metodo D5 (`fake_crash_d5.coppia_mezzo`), scelte
# del cancello del compito 9 (2026-12-22), e di polar e polar2 (`coppia_orso`, 2026-12-27). SHA-256 dei contenuti
# prima del completamento: (tex, mdl).
SHA_D5_MEZZI_CTR = {
    "race": ("b662e76ffd066810a46eadeb239ff839551cd8a71457ef4aeca140a0fd249a43", "81861eaa9fe92552a81f0e44bc1ab5ccafc0a73922085265e97ab389f7b36522"),
    "splash": ("c3c7123dc01054b8ffbb2bf8fa9f75e8948f27fcaa272664c95afa223de270c5", "b20709ea726a055491b96494c85d7f2d02e207a7cfcec5e1e99b57abb5450a50"),
    "dino": ("52b981e2b9be2bbd661bf2773a05171b015dfea6143b1b44089e88d862c43e29", "20f5358152faccd20196446556d419cc1dd9dda6e6065c1f6501ef2460d46c48"),
    "polar": ("7003e4ebe85a0157b9a59939e5d07f2993b6ef55f06a19f8d9f121799d40a120", "5f9a0d02ae8a671951800b93347982fa74a74056f325b1196f3e20b36f2906ed"),
    "polar2": ("2cae08b8b5c14db038890139341e6538d1e9b58281a2fad541de247f228397c9", "434e4193cd5384a413e186b5ee417ae7bbd85de3d4ca782a533f34d1678c1955"),
}
# M8-S2-5: Fake Crash al posto 2 degli attrezzi di ctr col metodo D5 (`fake_crash_d5.coppia_attrezzo`), chiesto dal
# proprietario il 2026-12-23. SHA-256 dei contenuti prima del completamento: (tex, mdl).
SHA_D5_ATTREZZI_CTR = {
    "pogo": ("14f0760dbb0620aa069da2f3ee947d5c77699af2e5678990581c6e96723f5ed7", "202545ea963ed6e9f2220cdf75c256021db799a4ac151f76fc0f4d7a166fa531"),
    "kegs": ("f1a86aed2efb5363bb08ce3832906b073d9431398a7229ee68265116d11d79e2", "53faafe5aeaf9b08eb8ce986d4c3ee0053d1630fd8d4d56d3eef84cdb2b78633"),
    "mallet": ("72e238f792c8b095d7c5c99062868b18da041b7471e5be15df26ff17a18672ba", "45b6867ee6058af475832dacded2bbca0776a35cc3ca2d4ac8c594fc9cd3d416"),
}
# Mutazioni a insieme di ctr (--set ctr --mutazione-insieme): righe da prova-s2/buildList.txt.
CARTELLA_MUTAZIONE_CTR = "mutazione-s2-3"
CARTELLA_MUTAZIONE_CTR_P44 = "mutazione-s2-4"
CARTELLA_MUTAZIONE_CTR_P45 = "mutazione-s2-5"

# M8-S2-4: le celle dei mezzi di ctr che il montatore monta con i parametri di set_p4
# (docs/superpowers/plans/2026-12-13-m8-s2-4-scheda.md): parte (a) race 8, splash e dino 6/8; parte (b) polar e
# polar2 ai posti 4, 6 e 8 (sella); parte (b2) splash e dino 4 (ancora_anche) e race 4/6 (busto_fascia_bassa).
# Il posto 2 è in CELLE_D5_CTR (parte (c), fake_crash_d5). Una cella di questa tabella che non si monta è un
# errore, non un salto.
CELLE_P44_CTR = (
    ("dino", 6),
    ("dino", 8),
    ("splash", 6),
    ("splash", 8),
    ("race", 8),
    ("polar", 4),
    ("polar", 6),
    ("polar", 8),
    ("polar2", 4),
    ("polar2", 6),
    ("polar2", 8),
    ("splash", 4),
    ("dino", 4),
    ("race", 4),
    ("race", 6),
)
# M8-S2-4 parte (c): le celle del posto 2 (Fake Crash) che ctr scrive con fake_crash_d5, non col montatore.
CELLE_D5_CTR = (("race", 2), ("splash", 2), ("dino", 2), ("polar", 2), ("polar2", 2))
# M8-S2-4, coda: voci del DAT che in ctr crescono in byte dentro i loro settori -> lunghezza nuova. La mod deve scriverla
# nell'indice del DAT con indice/indice<voce>.s (tools/build.py rifiuta la build se manca o se è diversa).
CRESCITE_CTR = {923: 5112, 924: 113860, 956: 113728}
MARGINE_HEAP = 0x18  # intestazione del blocco dell'heap: l'ultimo settore non si riempie del tutto
# M8-S2-5: gli attrezzi di ctr che il montatore monta (posti 4, 6 e 8) e quelli del posto 2 (Fake Crash), che ctr
# scrive con fake_crash_d5.
CELLE_P45_CTR = tuple((famiglia, posto) for famiglia in FAMIGLIE_P45 for posto in (4, 6, 8))
CELLE_D5_P45_CTR = tuple((famiglia, 2) for famiglia in FAMIGLIE_P45)
FAMIGLIE_P44_CTR = tuple(f for f in FAMIGLIE_P44 if any(c[0] == f for c in CELLE_P44_CTR))


# PNG di miniatura e ritratto HUD del set ctr, per posto: (miniatura, SHA, ritratto, SHA). Approvati dal
# proprietario sull'anteprima del 2026-12-09 (lavoro/2026-12-09-m8-miniature-ctr/anteprima.png). Ritratti
# rifatti a testa intera (variante C) il 2026-12-09, scelti dal proprietario (lavoro/2026-12-09-m8-ritratti-stretti).
PNG_CTR: dict[int, tuple[str, str, str, str]] = {
    2: (
        "fake-crash.png",
        "20ed5102bdcabaa63b9d0c87d0d4fab0d4cba0a6a095d9e11e402d4d83209540",
        "fake-crash-hud.png",
        "30ca638c9b2a1cc7f4de755327079d9019cf582378b2c4c45804e423e2354889",
    ),
    4: (
        "n-oxide.png",
        "630529fdd499a33291281905727225d4f59678ba81debe6ba5f6a8cb568e025b",
        "n-oxide-hud.png",
        "b577733cee23fbad3eba17561d8f53da84b8e41da872e84ec04c36ad58e776c1",
    ),
    6: (
        "emperor-velo-xxvii.png",
        "5411de03f351627d4e7c5be83362ab784cab0e5fca8a575f1622dfa08dac893a",
        "emperor-velo-xxvii-hud.png",
        "6285785e4bcfa2394e7e21d2f4e416284b2484b1997a3a20f974f0b55f62dece",
    ),
    8: (
        "penta-penguin.png",
        "d2b3165913db877d77face03ed75d1a4c97e1be20649b4d5defd3ac5e39f7e16",
        "penta-penguin-hud.png",
        "427107d2d14852fc57a59e73fd598e03d10881a2cf0f13f588ddf0b6aeb7811f",
    ),
}


# PNG di miniatura e ritratto HUD di build3, per posto: (miniatura, SHA, ritratto, SHA). Disegni e anteprima
# approvati dal proprietario il 2026-12-30 (lavoro/2026-12-30-m8-b3-5-disegni/sha.txt).
PNG_BUILD3: dict[int, tuple[str, str, str, str]] = {
    2: (
        "aku-aku.png",
        "3dc0a0b033ecfe23809be78867478b072c144b1959b99896c347de77caa3054b",
        "aku-aku-hud.png",
        "efef7dc625cea11196b748ef174279e23992e3334a94a65508e078b9bc465e95",
    ),
    4: (
        "n-tropy.png",
        "c6f40bcbd1bbdbb7008fc59cbfdfee010773b29c1b866ebdf86deb6d925fe987",
        "n-tropy-hud.png",
        "1f7874f3f15d678cade710bd05d77e4ea1df766fe21920bced722de0e2bf9ab9",
    ),
    6: (
        "uka-uka.png",
        "fa5b781e7c35769e9c03602f9e646b76d29fdcd89a4b3f429443e98918dcf10a",
        "uka-uka-hud.png",
        "76a0ce70460df377e1893f8563d8128ce22f80e9312e50eff631fb79dde1a70e",
    ),
    8: (
        "komodo-moe.png",
        "0c06c451c176fd651ce0e941ad49fafabb98329a8f598549ef2b43c33fc12921",
        "komodo-moe-hud.png",
        "060b003980f507fee029216a2b600a75f5fcf4ad93f27542a46c75a0ba1f90b5",
    ),
}


def personaggi_set(insieme: str, famiglie: bool = False) -> tuple[Personaggio, ...]:
    """Le righe di PERSONAGGI per l'`insieme`: coppie crate e PNG del set (None se non approvati).

    Con `famiglie` (solo build3) i posti con una coppia propria per podio e famiglie usano quella."""
    if insieme == "boss":
        return PERSONAGGI
    if insieme not in set_p4.SET:
        raise SystemExit(f"insieme sconosciuto: {insieme!r} (ammessi: {sorted(set_p4.SET)})")
    if insieme == "build3":
        sha, png = SHA_BUILD3, PNG_BUILD3
    elif insieme == "ctr":
        sha, png = SHA_CTR, PNG_CTR
    else:
        raise SystemExit(f"insieme {insieme}: SHA-256 delle coppie crate non registrati in SHA_CTR")
    righe = []
    for riga in PERSONAGGI:
        profilo = set_p4.profilo(riga.posto, insieme)
        sorgente = profilo.sorgente
        tex_sha, mdl_sha, tex_dim, mdl_dim = sha[riga.posto]
        if famiglie and insieme == "build3" and profilo.sorgente_famiglie is not None:
            sorgente = profilo.sorgente_famiglie
            tex_sha, mdl_sha, tex_dim, mdl_dim = SHA_FAMIGLIE_BUILD3[riga.posto]
        mini, mini_sha, hud, hud_sha = png.get(riga.posto, (None, None, None, None))
        righe.append(
            dataclasses.replace(
                riga,
                nome=sorgente.nome,
                sottocartella=sorgente.sottocartella,
                tex=sorgente.tex,
                mdl=sorgente.mdl,
                tex_sha=tex_sha,
                mdl_sha=mdl_sha,
                tex_dim=tex_dim,
                mdl_dim=mdl_dim,
                png_miniatura=mini,
                png_miniatura_sha=mini_sha,
                png_hud=hud,
                png_hud_sha=hud_sha,
            )
        )
    return tuple(righe)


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


def cresci(dati: bytes, voce: int, tetto: int, nome: str) -> bytes:
    """I dati di una voce di CRESCITE_CTR: scritti interi, senza riempimento, entro i `tetto` settori della voce."""
    if len(dati) != CRESCITE_CTR[voce]:
        raise SystemExit(f"{nome}: {len(dati)} byte, attesi {CRESCITE_CTR[voce]} da CRESCITE_CTR")
    if len(dati) > tetto * SETTORE - MARGINE_HEAP:
        raise SystemExit(f"{nome}: {len(dati)} byte, tetto {tetto * SETTORE - MARGINE_HEAP}")
    return dati


def completa_a_settore(dati: bytes, dimensione: int, nome: str) -> bytes:
    """Zeri fino alla fine del settore dei dati, senza superare la voce.

    I settori interi oltre i dati restano quelli del disco. Sul podio FUN_80027790 legge i .mdl
    per clip e non li tocca, quindi riscriverli a zero creerebbe un intervallo modificato che
    nessuno legge (voce 752, compito E di M8-P4-3). In partita il .mdl si legge intero: lì serve
    completa.
    """
    return completa(dati, min(dimensione, settori(len(dati)) * SETTORE), nome)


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


def controlla_tabella(personaggi) -> None:
    """Rifiuta posti duplicati, posti non supportati, voci DAT o PNG condivisi."""
    visti = set()
    voci: dict[int, int] = {}
    png: dict[str, int] = {}
    for riga in personaggi:
        if riga.posto in visti:
            raise SystemExit(f"posto {riga.posto} ripetuto nella tabella PERSONAGGI")
        visti.add(riga.posto)
        if riga.posto not in POSTI_SUPPORTATI:
            raise SystemExit(
                f"posto {riga.posto} non supportato: gli strumenti trattano solo i posti "
                f"{list(POSTI_SUPPORTATI)}. Estendi {_TABELLE_POSTO}."
            )
        for voce in (riga.voce_tex, riga.voce_mdl):
            if voce in voci:
                raise SystemExit(
                    f"voce DAT {voce} condivisa da posto {voci[voce]} e posto {riga.posto}"
                )
            voci[voce] = riga.posto
        for nome in (riga.png_miniatura, riga.png_hud):
            if nome is None:
                continue
            if nome in png:
                raise SystemExit(f"PNG {nome} condiviso da posto {png[nome]} e posto {riga.posto}")
            png[nome] = riga.posto


def binari_crate(grezzi: dict[int, tuple[bytes, bytes]], personaggi=None) -> dict[str, bytes]:
    file = {}
    for riga in (PERSONAGGI if personaggi is None else personaggi):
        tex, mdl = grezzi[riga.posto]
        file[f"tex{riga.voce_tex}.bin"] = tex
        file[f"mdl{riga.voce_mdl}.bin"] = mdl + bytes(riga.mdl_dim - len(mdl))
    return file


def carica_grezzi(lavoro: Path, personaggi=None) -> dict[int, tuple[bytes, bytes]]:
    """Legge e controlla le coppie crate. Non muta PERSONAGGI."""
    grezzi = {}
    for riga in (PERSONAGGI if personaggi is None else personaggi):
        cartella = lavoro / riga.sottocartella
        tex = (cartella / riga.tex).read_bytes()
        mdl = (cartella / riga.mdl).read_bytes()
        controlla(tex, riga.tex_sha, riga.tex)
        controlla(mdl, riga.mdl_sha, riga.mdl)
        if len(tex) != riga.tex_dim or len(mdl) > riga.mdl_dim:
            raise SystemExit(
                f"{riga.nome}: dimensioni fuori dalle voci: .tex {len(tex)}, .mdl {len(mdl)}"
            )
        grezzi[riga.posto] = (tex, mdl)
    return grezzi


def _byte_crate(grezzi: dict[int, tuple[bytes, bytes]], posto: int) -> tuple[bytes, bytes]:
    try:
        return grezzi[posto]
    except KeyError as exc:
        raise SystemExit(f"personaggio {posto} senza coppia crate") from exc


def voce_dat(dat: bytes, voci: list, indice: int) -> tuple[object, bytes]:
    voce = next((v for v in voci if v.indice == indice), None)
    if voce is None:
        raise SystemExit(f"voce {indice} assente dalla tabella del DAT")
    return voce, bytes(dat[voce.offset : voce.offset + voce.dimensione])


def _png_attesi(personaggi=None) -> tuple[tuple[str, str], ...]:
    """Nomi e SHA dei PNG, prima le miniature poi i ritratti, come le chiavi di scrivi_2d."""
    righe = PERSONAGGI if personaggi is None else personaggi
    miniature = tuple((riga.png_miniatura, riga.png_miniatura_sha) for riga in righe)
    ritratti = tuple((riga.png_hud, riga.png_hud_sha) for riga in righe)
    return miniature + ritratti


def controlla_png(cartella: Path, personaggi=None) -> dict[str, Path]:
    percorsi = {}
    for nome, atteso in _png_attesi(personaggi):
        if nome is None or atteso is None:
            raise SystemExit(
                "PNG del set non approvati: nomi e SHA-256 non registrati. Il proprietario deve prima "
                "approvare l'anteprima; non si inventano nomi né SHA"
            )
        percorso = cartella / nome
        dati = percorso.read_bytes()
        controlla(dati, atteso, nome)
        if not nome.endswith(".png"):
            raise SystemExit(f"{nome}: il nome del PNG deve finire con .png")
        chiave = nome[: -len(".png")]
        percorsi[chiave] = percorso
    return percorsi


def prepara_podio(
    png: Path,
    grezzi: dict[int, tuple[bytes, bytes]],
    insieme: str = "boss",
    personaggi=None,
    con_2d: bool = True,
) -> dict[str, bytes]:
    """Le voci 130, 131 e 731 (podio 3D e 2D). Senza `con_2d` solo il podio: 130 senza miniature, niente 731."""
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
    coppie = {}
    profili = {posto: set_p4.profilo(posto, insieme) for posto in POSTI_SUPPORTATI}
    for riga in (PERSONAGGI if personaggi is None else personaggi):
        tex, mdl = _byte_crate(grezzi, riga.posto)
        try:
            clip = set_p4.campo(profili[riga.posto], "clip_riposo")
        except set_p4.ErroreProfilo as exc:
            raise SystemExit(str(exc)) from exc
        coppie[riga.posto] = podio_selezione.CoppiaNuova(tex, mdl, clip)
    uscita_130, uscita_131 = podio_selezione.sostituisci_quattro(d130, d131, coppie, profili=profili)
    prodotti = {130: uscita_130, 131: uscita_131}
    dimensioni = {130: v130.dimensione, 131: v131.dimensione, 731: v731.dimensione}
    if con_2d:
        percorsi = controlla_png(png, personaggi)
        uscita_130, uscita_731 = ritratti_p4.scrivi_2d(uscita_130, d731, percorsi, profili=profili)
        prodotti = {130: uscita_130, 131: uscita_131, 731: uscita_731}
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


def cartella_lavoro(esplicita: Path | None) -> Path:
    if esplicita is not None:
        return esplicita
    da_ambiente = os.environ.get("CRASHBASH_LAVORO", "").strip()
    if da_ambiente:
        return Path(da_ambiente)
    return LAVORO


def _slot_p43():
    return tuple(adatta_corpo_p4.SLOT_CORPO.values()) + tuple(adatta_busto_p4.SLOT_BUSTO.values())


def _controlla_voce(voce, slot_settori: int, delta: int, nome: str) -> None:
    trovati = settori(voce.dimensione)
    if trovati != slot_settori:
        raise SystemExit(f"{nome}: {trovati} settori sul disco, tabella {slot_settori}")
    atteso = voce.offset - OFFSET_TEX130
    if atteso != delta:
        raise SystemExit(f"{nome}: delta 0x{atteso:x}, tabella 0x{delta:x}")


def binari_p43(
    dat: bytes, voci: list, grezzi: dict[int, tuple[bytes, bytes]], insieme: str = "boss"
) -> dict[str, bytes]:
    """Le 16 coppie di P4-3, già controllate e completate di zeri. Non scrive file.

    Il posto 2 di ctr (Fake Crash) viene da fake_crash_d5 e quello di build3 (Aku Aku) da aku_d5, non dagli
    adattatori. Con build3 `grezzi` deve avere le coppie per le famiglie (Tropy a mani vuote)."""
    file = {}
    crate_d5 = None
    aku = None
    for slot in _slot_p43():
        if slot.voce_tex not in DELTA_TEX130 or slot.voce_mdl not in DELTA_TEX130:
            raise SystemExit(f"{slot.famiglia} personaggio {slot.personaggio}: delta assente")
        voce_tex, tex_dest = voce_dat(dat, voci, slot.voce_tex)
        voce_mdl, mdl_dest = voce_dat(dat, voci, slot.voce_mdl)
        _controlla_voce(voce_tex, slot.settori_tex, DELTA_TEX130[slot.voce_tex], f"tex{slot.voce_tex}")
        _controlla_voce(voce_mdl, slot.settori_mdl, DELTA_TEX130[slot.voce_mdl], f"mdl{slot.voce_mdl}")
        tex_crate, mdl_crate = _byte_crate(grezzi, slot.personaggio)
        if insieme == "ctr" and slot.personaggio == 2:
            import fake_crash_d5  # solo ctr: legge gli asset del viso di Astra fuori dal repository

            def voce(indice: int) -> bytes:
                return voce_dat(dat, voci, indice)[1]

            if crate_d5 is None:
                crate_d5 = fake_crash_d5.Crate(voce)
            try:
                uscita_tex, uscita_mdl = fake_crash_d5.coppia(slot.famiglia, voce, crate=crate_d5)
            except fake_crash_d5.ErroreD5 as exc:
                raise SystemExit(f"{slot.famiglia} posto 2 (D5): {exc}") from exc
            if slot.famiglia not in SHA_D5_CTR:
                raise SystemExit(f"{slot.famiglia} posto 2: SHA-256 della coppia D5 non registrati in SHA_D5_CTR")
            controlla(uscita_tex, SHA_D5_CTR[slot.famiglia][0], f"tex{slot.voce_tex} D5")
            controlla(uscita_mdl, SHA_D5_CTR[slot.famiglia][1], f"mdl{slot.voce_mdl} D5")
        elif insieme == "build3" and slot.personaggio == 2:
            import aku_d5  # solo build3

            def voce(indice: int) -> bytes:
                return voce_dat(dat, voci, indice)[1]

            aku = aku or aku_d5.Aku(voce)
            try:
                uscita_tex, uscita_mdl = aku_d5.coppia(slot.famiglia, voce, aku)
            except aku_d5.D.ErroreD5 as exc:
                raise SystemExit(f"{slot.famiglia} posto 2 (Aku Aku): {exc}") from exc
            controlla(uscita_tex, SHA_D5_BUILD3[slot.famiglia][0], f"tex{slot.voce_tex} Aku Aku")
            controlla(uscita_mdl, SHA_D5_BUILD3[slot.famiglia][1], f"mdl{slot.voce_mdl} Aku Aku")
        elif slot.famiglia in ("crate2", "warp"):
            uscita_tex, uscita_mdl = adatta_corpo_p4.adatta_coppia_corpo(
                slot.famiglia, slot.personaggio, tex_crate, mdl_crate, tex_dest, mdl_dest,
                profilo=set_p4.profilo(slot.personaggio, insieme),
            )
        elif slot.famiglia in ("tank", "ball"):
            uscita_tex, uscita_mdl = adatta_busto_p4.adatta_coppia_busto(
                slot.famiglia, slot.personaggio, tex_crate, mdl_crate, tex_dest, mdl_dest,
                profilo=set_p4.profilo(slot.personaggio, insieme),
            )
        else:
            raise SystemExit(f"famiglia non gestita: {slot.famiglia}")
        for nome, dati, tetto, dimensione in (
            (f"tex{slot.voce_tex}.bin", uscita_tex, slot.settori_tex, voce_tex.dimensione),
            (f"mdl{slot.voce_mdl}.bin", uscita_mdl, slot.settori_mdl, voce_mdl.dimensione),
        ):
            if settori(len(dati)) > tetto:
                raise SystemExit(f"{nome}: {settori(len(dati))} settori, tetto {tetto} ({len(dati)} byte)")
            # In partita il .mdl si legge intero in un pezzo (coda compresa); sul podio per clip.
            if slot.famiglia == "warp" and nome.startswith("mdl"):
                scritto = completa_a_settore(dati, dimensione, nome)
            else:
                scritto = completa(dati, dimensione, nome)
            if settori(len(scritto)) > tetto:
                raise SystemExit(f"{nome}: il file completato ha {settori(len(scritto))} settori, tetto {tetto}")
            file[nome] = scritto
            print(f"{nome}: contenuto {len(dati)} byte, scritti {len(scritto)} byte, {settori(len(scritto))} settori (tetto {tetto})")
    return file


def celle_p44(insieme: str = "boss") -> tuple[tuple[str, int], ...]:
    """Le celle (famiglia, posto) dei mezzi che l'`insieme` scrive, nell'ordine di SLOT_MEZZO."""
    celle = tuple(chiave for chiave in monta_pilota_p4.SLOT_MEZZO if chiave[0] in FAMIGLIE_P44)
    if insieme == "boss":
        return celle
    return tuple(chiave for chiave in celle if chiave in CELLE_P44_CTR or chiave in CELLE_D5_CTR)


def celle_p45(insieme: str = "boss") -> tuple[tuple[str, int], ...]:
    """Le celle (famiglia, posto) con attrezzo che l'`insieme` scrive, nell'ordine di SLOT_MEZZO."""
    celle = tuple(chiave for chiave in monta_pilota_p4.SLOT_MEZZO if chiave[0] in FAMIGLIE_P45)
    if insieme == "boss":
        return celle
    return tuple(chiave for chiave in celle if chiave in CELLE_P45_CTR or chiave in CELLE_D5_P45_CTR)


def _coppia_d5(famiglia: str, slot, voce, crate_d5, registro: dict, nome_registro: str) -> tuple[bytes, bytes]:
    """La coppia di Fake Crash (posto 2 di ctr) da `fake_crash_d5`, controllata con gli SHA-256 del `registro`."""
    import fake_crash_d5  # solo ctr: legge gli asset del viso di Astra fuori dal repository

    try:
        uscita_tex, uscita_mdl = fake_crash_d5.coppia(famiglia, voce, crate=crate_d5)
    except Exception as exc:
        raise SystemExit(f"{famiglia} posto 2 (D5): {type(exc).__name__}: {exc}") from exc
    if famiglia not in registro:
        raise SystemExit(f"{famiglia} posto 2: SHA-256 della coppia D5 non registrati in {nome_registro}")
    controlla(uscita_tex, registro[famiglia][0], f"tex{slot.voce_tex} D5")
    controlla(uscita_mdl, registro[famiglia][1], f"mdl{slot.voce_mdl} D5")
    return uscita_tex, uscita_mdl


def binari_p44(
    dat: bytes, voci: list, grezzi: dict[int, tuple[bytes, bytes]], insieme: str = "boss"
) -> dict[str, bytes]:
    """Le coppie di P4-4 dell'`insieme` (20 in boss, CELLE_P44_CTR e CELLE_D5_CTR in ctr), dai byte crate già
    controllati; in ctr il posto 2 viene da `fake_crash_d5` con gli SHA di SHA_D5_MEZZI_CTR.

    Non scrive file e non rilegge il disco."""
    file = {}
    celle = celle_p44(insieme)
    crate_d5 = None
    for (famiglia, personaggio), slot in monta_pilota_p4.SLOT_MEZZO.items():
        if (famiglia, personaggio) not in celle:
            continue
        if slot.voce_tex not in DELTA_TEX130 or slot.voce_mdl not in DELTA_TEX130:
            raise SystemExit(f"{famiglia} personaggio {personaggio}: delta assente")
        voce_tex, tex_dest = voce_dat(dat, voci, slot.voce_tex)
        voce_mdl, mdl_dest = voce_dat(dat, voci, slot.voce_mdl)
        _controlla_voce(voce_tex, slot.settori_tex, DELTA_TEX130[slot.voce_tex], f"tex{slot.voce_tex}")
        _controlla_voce(voce_mdl, slot.settori_mdl, DELTA_TEX130[slot.voce_mdl], f"mdl{slot.voce_mdl}")
        if insieme == "ctr" and (famiglia, personaggio) in CELLE_D5_CTR:
            import fake_crash_d5  # solo ctr: legge gli asset del viso di Astra fuori dal repository

            def voce(indice: int) -> bytes:
                return voce_dat(dat, voci, indice)[1]

            if crate_d5 is None:
                crate_d5 = fake_crash_d5.Crate(voce)
            uscita_tex, uscita_mdl = _coppia_d5(famiglia, slot, voce, crate_d5, SHA_D5_MEZZI_CTR, "SHA_D5_MEZZI_CTR")
        else:
            dati_tex, dati_mdl = _byte_crate(grezzi, personaggio)
            try:
                uscita_tex, uscita_mdl = monta_pilota_p4.monta_coppia(
                    famiglia, personaggio, dati_tex, dati_mdl, tex_dest, mdl_dest,
                    profilo=set_p4.profilo(personaggio, insieme),
                )
            except Exception as exc:
                raise SystemExit(f"{famiglia} personaggio {personaggio}: {type(exc).__name__}: {exc}") from exc
        for nome, dati, tetto, dimensione, indice in (
            (f"tex{slot.voce_tex}.bin", uscita_tex, slot.settori_tex, voce_tex.dimensione, slot.voce_tex),
            (f"mdl{slot.voce_mdl}.bin", uscita_mdl, slot.settori_mdl, voce_mdl.dimensione, slot.voce_mdl),
        ):
            if settori(len(dati)) > tetto:
                raise SystemExit(f"{nome}: {settori(len(dati))} settori, tetto {tetto} ({len(dati)} byte)")
            # In partita queste famiglie leggono il .mdl intero, coda compresa.
            if insieme == "ctr" and indice in CRESCITE_CTR:
                scritto = cresci(dati, indice, tetto, nome)
            else:
                scritto = completa(dati, dimensione, nome)
            if settori(len(scritto)) > tetto:
                raise SystemExit(f"{nome}: il file completato ha {settori(len(scritto))} settori, tetto {tetto}")
            file[nome] = scritto
            print(
                f"{nome}: contenuto {len(dati)} byte, scritti {len(scritto)} byte, "
                f"{settori(len(scritto))} settori (tetto {tetto})"
            )
    if len(file) != 2 * len(celle):
        raise SystemExit(f"P4-4: {len(file)} file, attesi {2 * len(celle)}")
    return file


def binari_p45(
    dat: bytes, voci: list, grezzi: dict[int, tuple[bytes, bytes]], insieme: str = "boss"
) -> dict[str, bytes]:
    """Le coppie di P4-5 dell'`insieme` (12 in boss, CELLE_P45_CTR e CELLE_D5_P45_CTR in ctr), dai byte crate già
    controllati; in ctr il posto 2 viene da `fake_crash_d5` con gli SHA di SHA_D5_ATTREZZI_CTR.

    Non scrive file e non rilegge il disco."""
    file = {}
    celle = celle_p45(insieme)
    crate_d5 = None
    for (famiglia, personaggio), slot in monta_pilota_p4.SLOT_MEZZO.items():
        if (famiglia, personaggio) not in celle:
            continue
        if slot.voce_tex not in DELTA_TEX130 or slot.voce_mdl not in DELTA_TEX130:
            raise SystemExit(f"{famiglia} personaggio {personaggio}: delta assente")
        voce_tex, tex_dest = voce_dat(dat, voci, slot.voce_tex)
        voce_mdl, mdl_dest = voce_dat(dat, voci, slot.voce_mdl)
        _controlla_voce(voce_tex, slot.settori_tex, DELTA_TEX130[slot.voce_tex], f"tex{slot.voce_tex}")
        _controlla_voce(voce_mdl, slot.settori_mdl, DELTA_TEX130[slot.voce_mdl], f"mdl{slot.voce_mdl}")
        if insieme == "ctr" and (famiglia, personaggio) in CELLE_D5_P45_CTR:
            import fake_crash_d5  # solo ctr: legge gli asset del viso di Astra fuori dal repository

            def voce(indice: int) -> bytes:
                return voce_dat(dat, voci, indice)[1]

            if crate_d5 is None:
                crate_d5 = fake_crash_d5.Crate(voce)
            uscita_tex, uscita_mdl = _coppia_d5(
                famiglia, slot, voce, crate_d5, SHA_D5_ATTREZZI_CTR, "SHA_D5_ATTREZZI_CTR"
            )
        else:
            dati_tex, dati_mdl = _byte_crate(grezzi, personaggio)
            try:
                uscita_tex, uscita_mdl = monta_pilota_p4.monta_coppia(
                    famiglia, personaggio, dati_tex, dati_mdl, tex_dest, mdl_dest,
                    profilo=set_p4.profilo(personaggio, insieme),
                )
            except Exception as exc:
                raise SystemExit(f"{famiglia} personaggio {personaggio}: {type(exc).__name__}: {exc}") from exc
        for nome, dati, tetto, dimensione in (
            (f"tex{slot.voce_tex}.bin", uscita_tex, slot.settori_tex, voce_tex.dimensione),
            (f"mdl{slot.voce_mdl}.bin", uscita_mdl, slot.settori_mdl, voce_mdl.dimensione),
        ):
            if settori(len(dati)) > tetto:
                raise SystemExit(f"{nome}: {settori(len(dati))} settori, tetto {tetto} ({len(dati)} byte)")
            # In partita queste famiglie leggono il .mdl intero, coda compresa.
            scritto = completa(dati, dimensione, nome)
            if settori(len(scritto)) > tetto:
                raise SystemExit(f"{nome}: il file completato ha {settori(len(scritto))} settori, tetto {tetto}")
            file[nome] = scritto
            print(
                f"{nome}: contenuto {len(dati)} byte, scritti {len(scritto)} byte, "
                f"{settori(len(scritto))} settori (tetto {tetto})"
            )
    if len(file) != 2 * len(celle):
        raise SystemExit(f"P4-5: {len(file)} file, attesi {2 * len(celle)}")
    return file


def nomi_famiglia(famiglia: str, insieme: str = "boss") -> set[str]:
    """I file p4/ della famiglia: 8 (quattro posti), oppure in ctr solo i posti di CELLE_P44_CTR e CELLE_D5_CTR per
    i mezzi e di CELLE_P45_CTR e CELLE_D5_P45_CTR per gli attrezzi."""
    nomi = set()
    attesi = 8
    if famiglia in FAMIGLIE_P43:
        for slot in _slot_p43():
            if slot.famiglia != famiglia:
                continue
            nomi.add(f"p4/tex{slot.voce_tex}.bin")
            nomi.add(f"p4/mdl{slot.voce_mdl}.bin")
    elif famiglia in FAMIGLIE_P44 or famiglia in FAMIGLIE_P45:
        celle = celle_p44(insieme) if famiglia in FAMIGLIE_P44 else celle_p45(insieme)
        if insieme != "boss":
            attesi = 2 * sum(c[0] == famiglia for c in celle)
        for (fam, personaggio), slot in monta_pilota_p4.SLOT_MEZZO.items():
            if fam != famiglia or (fam, personaggio) not in celle:
                continue
            nomi.add(f"p4/tex{slot.voce_tex}.bin")
            nomi.add(f"p4/mdl{slot.voce_mdl}.bin")
    else:
        raise SystemExit(f"famiglia non gestita: {famiglia}")
    if len(nomi) != attesi:
        raise SystemExit(f"famiglia {famiglia}: {len(nomi)} file, attesi {attesi}")
    return nomi


def scrivi_build_mutazione(famiglia: str, destinazione: Path) -> None:
    if famiglia in FAMIGLIE_P43:
        lotto, opzione = "M8-P4-3", "--mutazione-p4-3"
    elif famiglia in FAMIGLIE_P44:
        lotto, opzione = "M8-P4-4", "--mutazione-p4-4"
    elif famiglia in FAMIGLIE_P45:
        lotto, opzione = "M8-P4-5", "--mutazione-p4-5"
    else:
        raise SystemExit(f"famiglia non gestita: {famiglia}")
    escluse = nomi_famiglia(famiglia)
    righe = []
    for riga in (CARTELLA / "buildList.txt").read_text(encoding="utf-8").splitlines():
        if riga.startswith("//"):
            continue
        if any(nome in riga for nome in escluse):
            continue
        if riga.strip():
            righe.append(riga)
    testo = (
        f"// Mutazione di controllo di {lotto}: tutto prova-p4 tranne la famiglia {famiglia}.\n"
        f"// Le 8 voci escluse restano originali. File generato da genera_p4.py {opzione}.\n"
        + "\n".join(righe)
        + "\n"
    )
    destinazione.write_text(testo, encoding="utf-8")


def righe_insieme(testo: str, famiglie: tuple[str, ...], insieme: str = "boss") -> list[str]:
    """Righe non di commento il cui file sta in una delle famiglie, nell'ordine originale."""
    tenute: set[str] = set()
    for famiglia in famiglie:
        tenute |= nomi_famiglia(famiglia, insieme)
    righe = []
    for riga in testo.splitlines():
        if not riga.strip() or riga.startswith("//"):
            continue
        if riga.rsplit(",", 1)[-1].strip() in tenute:
            righe.append(riga)
    return righe


def righe_indice(testo: str, famiglie: tuple[str, ...], insieme: str = "boss") -> list[str]:
    """Righe di prova-s2 che scrivono nell'indice del DAT le dimensioni delle voci cresciute delle famiglie, con il
    percorso visto dalla mod di mutazione."""
    if insieme == "boss":
        return []
    nomi = set().union(*(nomi_famiglia(famiglia, insieme) for famiglia in famiglie))
    attese = {f"indice/indice{v}.s" for v in CRESCITE_CTR if nomi & {f"p4/tex{v}.bin", f"p4/mdl{v}.bin"}}
    righe = {}
    for riga in testo.splitlines():
        if riga.startswith("//") or not riga.strip():
            continue
        testa, sorgente = (parte.strip() for parte in riga.rsplit(",", 1))
        if sorgente in attese:
            righe[sorgente] = f"{testa}, ../prova-s2/{sorgente}"
    if set(righe) != attese:
        raise SystemExit(f"mutazione a insieme: righe dell'indice assenti per {sorted(attese - set(righe))}")
    return list(righe.values())


def _lotto_insieme(famiglie: tuple[str, ...]) -> tuple[str, str]:
    if all(famiglia in FAMIGLIE_P45 for famiglia in famiglie):
        return "M8-P4-5", "mutazione-p4-5"
    if all(famiglia in FAMIGLIE_P44 for famiglia in famiglie):
        return "M8-P4-4", "mutazione-p4-4"
    if all(famiglia in FAMIGLIE_P43 for famiglia in famiglie):
        return "M8-P4-3", "mutazione-p4-3"
    raise SystemExit(
        "lotti misti: --mutazione-insieme non mescola famiglie di P4-3, di P4-4 e di P4-5"
    )


def cartella_mutazione_ctr(famiglie: tuple[str, ...]) -> str:
    """La mod di mutazione a insieme di ctr: mutazione-s2-3 per P4-3, mutazione-s2-4 per i mezzi, mutazione-s2-5 per
    gli attrezzi."""
    _lotto, cartella = _lotto_insieme(famiglie)
    return {
        "mutazione-p4-3": CARTELLA_MUTAZIONE_CTR,
        "mutazione-p4-4": CARTELLA_MUTAZIONE_CTR_P44,
        "mutazione-p4-5": CARTELLA_MUTAZIONE_CTR_P45,
    }[cartella]


def controlla_uscita_insieme(
    righe: list[str], file: dict[str, bytes], famiglie: tuple[str, ...], insieme: str = "boss"
) -> None:
    attese = sum(len(nomi_famiglia(famiglia, insieme)) for famiglia in famiglie)
    if len(righe) != attese:
        raise SystemExit(
            f"mutazione a insieme: {len(righe)} righe non di commento, attese {attese} (2 per posto)"
        )
    nomi = {riga.rsplit(",", 1)[-1].strip().removeprefix("p4/") for riga in righe}
    if nomi != set(file):
        mancanti = sorted(nomi - set(file))
        extra = sorted(set(file) - nomi)
        raise SystemExit(
            f"mutazione a insieme: righe senza file in p4/ {mancanti}; file senza riga {extra}"
        )


def scrivi_build_insieme(
    famiglie: tuple[str, ...], righe: list[str], destinazione: Path, insieme: str = "boss"
) -> None:
    lotto, _cartella = _lotto_insieme(famiglie)
    if insieme != "boss":
        lotto = f"M8-S2-{cartella_mutazione_ctr(famiglie)[-1]} (set {insieme})"
    elenco = " ".join(famiglie)
    opzione_set = "" if insieme == "boss" else f"--set {insieme} "
    testo = (
        f"// Mutazione a insieme di {lotto}: solo le famiglie {elenco}. Il resto resta originale.\n"
        f"// File generato da genera_p4.py {opzione_set}--mutazione-insieme {elenco}.\n"
        + "\n".join(righe)
        + "\n"
    )
    destinazione.write_text(testo, encoding="utf-8")


def stampa(mod: Path, file: dict[str, bytes]) -> None:
    for nome in file:
        dati = (mod / "p4" / nome).read_bytes()
        print(f"{hashlib.sha256(dati).hexdigest()}  {mod.name}/p4/{nome} ({len(dati)} byte)")


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(prog="genera_p4.py", add_help=True)
    parser.add_argument("lavoro", nargs="?", type=Path, default=None)
    parser.add_argument("--png", type=Path, default=None)
    parser.add_argument("--mutazione", action="store_true")
    parser.add_argument("--set", dest="insieme", choices=sorted(set_p4.SET), default=set_p4.INSIEME_PREDEFINITO)
    parser.add_argument("--solo-crate", type=Path, default=None, metavar="CARTELLA_MOD")
    parser.add_argument("--uscita", type=Path, default=None, metavar="CARTELLA_MOD")
    parser.add_argument("--senza-2d", action="store_true")
    parser.add_argument("--mutazione-p4-3", choices=FAMIGLIE_P43)
    parser.add_argument("--mutazione-p4-4", choices=FAMIGLIE_P44)
    parser.add_argument("--mutazione-p4-5", choices=FAMIGLIE_P45)
    parser.add_argument(
        "--mutazione-insieme",
        nargs="+",
        choices=(*FAMIGLIE_P43, *FAMIGLIE_P44, *FAMIGLIE_P45),
    )
    try:
        opzioni = parser.parse_args(argv)
    except SystemExit as exc:
        return int(exc.code) if isinstance(exc.code, int) else 2
    if sum(
        bool(scelta)
        for scelta in (
            opzioni.mutazione,
            opzioni.mutazione_p4_3,
            opzioni.mutazione_p4_4,
            opzioni.mutazione_p4_5,
            opzioni.mutazione_insieme,
        )
    ) > 1:
        print(
            "usa una sola fra --mutazione, --mutazione-p4-3, --mutazione-p4-4, "
            "--mutazione-p4-5 e --mutazione-insieme",
            file=sys.stderr,
        )
        return 2
    famiglie_insieme = tuple(opzioni.mutazione_insieme or ())
    if famiglie_insieme:
        if len(famiglie_insieme) != len(set(famiglie_insieme)):
            print("famiglia ripetuta in --mutazione-insieme", file=sys.stderr)
            return 2
        lotti_presenti = sum(
            any(famiglia in gruppo for famiglia in famiglie_insieme)
            for gruppo in (FAMIGLIE_P43, FAMIGLIE_P44, FAMIGLIE_P45)
        )
        if lotti_presenti > 1:
            print(
                "lotti misti: --mutazione-insieme non mescola famiglie di P4-3, di P4-4 e di P4-5",
                file=sys.stderr,
            )
            return 2
    if opzioni.insieme == "build3" and (
        famiglie_insieme or opzioni.mutazione_p4_3 or opzioni.mutazione_p4_4 or opzioni.mutazione_p4_5
    ):
        print("con --set build3 le mutazioni delle famiglie non sono supportate: crate2, warp, tank e ball si "
              "scrivono con --uscita, mezzi e attrezzi non ancora",
              file=sys.stderr)
        return 2
    if opzioni.insieme != "boss" and not (
        opzioni.solo_crate or opzioni.mutazione or opzioni.uscita or famiglie_insieme
    ):
        if opzioni.insieme == "build3":
            print("con --set build3 si scrivono le quattro coppie crate (--solo-crate o --mutazione) e con --uscita "
                  "anche il podio, il 2D (voci 130, 131, 731), crate2, warp, tank e ball", file=sys.stderr)
            return 2
        print(
            f"con --set {opzioni.insieme} si scrivono le quattro coppie crate (--solo-crate o --mutazione), "
            "con --uscita anche il podio, il 2D (voci 130, 131, 731), crate2, warp, tank e ball, i mezzi e gli "
            "attrezzi, con --mutazione-insieme le famiglie di P4-3, i mezzi pronti di S2-4 (race, splash, dino, polar, "
            "polar2) o gli attrezzi di S2-5 (pogo, kegs, mallet)",
            file=sys.stderr,
        )
        return 2
    if opzioni.uscita and opzioni.insieme == "boss":
        print("--uscita vale solo con --set ctr o build3 (boss scrive prova-p4/p4 senza opzioni)", file=sys.stderr)
        return 2
    if opzioni.senza_2d and not opzioni.uscita:
        print("--senza-2d vale solo con --uscita", file=sys.stderr)
        return 2
    if opzioni.uscita and (
        opzioni.solo_crate or opzioni.mutazione or opzioni.mutazione_p4_3 or opzioni.mutazione_p4_4
        or opzioni.mutazione_p4_5 or opzioni.mutazione_insieme
    ):
        print("--uscita è esclusiva con --solo-crate e con le opzioni di mutazione", file=sys.stderr)
        return 2
    if opzioni.solo_crate and (
        opzioni.mutazione or opzioni.mutazione_p4_3 or opzioni.mutazione_p4_4 or opzioni.mutazione_p4_5
        or opzioni.mutazione_insieme
    ):
        print("--solo-crate è esclusiva con le opzioni di mutazione", file=sys.stderr)
        return 2
    personaggi = personaggi_set(opzioni.insieme)
    controlla_tabella(personaggi)
    lavoro = cartella_lavoro(opzioni.lavoro)
    sottocartella_png = {"boss": SOTTOCARTELLA_PNG, "build3": SOTTOCARTELLA_PNG_BUILD3}.get(
        opzioni.insieme, SOTTOCARTELLA_PNG_CTR
    )
    png = opzioni.png if opzioni.png is not None else lavoro / sottocartella_png
    try:
        grezzi = carica_grezzi(lavoro, personaggi)
        file = binari_crate(grezzi, personaggi)
        if opzioni.solo_crate:
            pubblica(opzioni.solo_crate / "p4", file)
            stampa(opzioni.solo_crate, file)
            return 0
        if opzioni.mutazione:
            pubblica(CARTELLA.parent / "mutazione-p4" / "p4", file)
            stampa(CARTELLA.parent / "mutazione-p4", file)
            return 0
        if not DISCO.is_file():
            raise SystemExit(f"disco originale assente: {DISCO}")
        dat, voci = build._dat_originale(DISCO)
        if opzioni.uscita and opzioni.insieme == "build3":
            sul_podio = personaggi_set(opzioni.insieme, famiglie=True)
            grezzi_famiglie = carica_grezzi(lavoro, sul_podio)
            file.update(prepara_podio(png, grezzi_famiglie, opzioni.insieme, sul_podio, con_2d=not opzioni.senza_2d))
            file.update(binari_p43(dat, voci, grezzi_famiglie, opzioni.insieme))
            pubblica(opzioni.uscita / "p4", file)
            stampa(opzioni.uscita, file)
            return 0
        if opzioni.uscita:
            file.update(prepara_podio(png, grezzi, opzioni.insieme, personaggi, con_2d=not opzioni.senza_2d))
            file.update(binari_p43(dat, voci, grezzi, opzioni.insieme))
            file.update(binari_p44(dat, voci, grezzi, opzioni.insieme))
            file.update(binari_p45(dat, voci, grezzi, opzioni.insieme))
            pubblica(opzioni.uscita / "p4", file)
            stampa(opzioni.uscita, file)
            return 0
        file.update(prepara_podio(png, grezzi, opzioni.insieme, personaggi))
        file.update(binari_p43(dat, voci, grezzi, opzioni.insieme))
        if opzioni.insieme == "boss":
            file.update(binari_p44(dat, voci, grezzi, opzioni.insieme))
            file.update(binari_p45(dat, voci, grezzi, opzioni.insieme))
        elif any(famiglia in FAMIGLIE_P44 for famiglia in famiglie_insieme):
            file.update(binari_p44(dat, voci, grezzi, opzioni.insieme))
        elif any(famiglia in FAMIGLIE_P45 for famiglia in famiglie_insieme):
            file.update(binari_p45(dat, voci, grezzi, opzioni.insieme))
        if famiglie_insieme:
            if opzioni.insieme == "boss":
                _lotto, cartella_mod = _lotto_insieme(famiglie_insieme)
                lista = CARTELLA / "buildList.txt"
            else:
                cartella_mod = cartella_mutazione_ctr(famiglie_insieme)
                lista = CARTELLA.parent / "prova-s2" / "buildList.txt"
            tenuti = set()
            for famiglia in famiglie_insieme:
                tenuti |= {nome.removeprefix("p4/") for nome in nomi_famiglia(famiglia, opzioni.insieme)}
            file = {nome: dati for nome, dati in file.items() if nome in tenuti}
            testo_lista = lista.read_text(encoding="utf-8")
            righe = righe_insieme(testo_lista, famiglie_insieme, opzioni.insieme)
            controlla_uscita_insieme(righe, file, famiglie_insieme, opzioni.insieme)
            righe += righe_indice(testo_lista, famiglie_insieme, opzioni.insieme)
            mod = CARTELLA.parent / cartella_mod
            pubblica(mod / "p4", file)
            scrivi_build_insieme(famiglie_insieme, righe, mod / "buildList.txt", opzioni.insieme)
            stampa(mod, file)
            return 0
        if opzioni.mutazione_p4_3 or opzioni.mutazione_p4_4 or opzioni.mutazione_p4_5:
            if opzioni.mutazione_p4_3:
                famiglia, cartella_mod = opzioni.mutazione_p4_3, "mutazione-p4-3"
            elif opzioni.mutazione_p4_4:
                famiglia, cartella_mod = opzioni.mutazione_p4_4, "mutazione-p4-4"
            else:
                famiglia, cartella_mod = opzioni.mutazione_p4_5, "mutazione-p4-5"
            escluse = {nome.removeprefix("p4/") for nome in nomi_famiglia(famiglia)}
            file = {nome: dati for nome, dati in file.items() if nome not in escluse}
            mod = CARTELLA.parent / cartella_mod
            pubblica(mod / "p4", file)
            scrivi_build_mutazione(famiglia, mod / "buildList.txt")
            stampa(mod, file)
            return 0
        pubblica(CARTELLA / "p4", file)
        stampa(CARTELLA, file)
    except FileNotFoundError as exc:
        print(f"file assente: {exc.filename}", file=sys.stderr)
        return 1
    except (
        podio_selezione.ErrorePodio,
        ritratti_p4.ErroreRitratti,
        adatta_corpo_p4.ErroreAdattamento,
        adatta_busto_p4.ErroreBusto,
        monta_pilota_p4.ErroreMontaggio,
        build.ErroreBuild,
    ) as exc:
        print(str(exc), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

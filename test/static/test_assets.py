from hashlib import sha256
from pathlib import Path
from xml.etree import ElementTree

import pytest
from PySide6.QtCore import QFile
from PySide6.QtGui import QImage

import gi_loadouts.face.rsrc  # noqa: F401

ROOT = Path(__file__).resolve().parents[2]
ASSETS = ROOT / "assets"
IMGS = ASSETS / "imgs"


@pytest.mark.parametrize(
    "path, size",
    [
        pytest.param(
            IMGS / "char" / "face",
            (256, 256),
            id="static.assets: character face icons at 256x256",
        ),
        pytest.param(
            IMGS / "char" / "wish",
            (320, 1024),
            id="static.assets: character wish art at 320x1024",
        ),
        pytest.param(
            IMGS / "char" / "back",
            (840, 400),
            id="static.assets: character back art at 840x400",
        ),
        pytest.param(
            IMGS / "char" / "name",
            (1000, 137),
            id="static.assets: character name banners at 1000x137",
        ),
        pytest.param(
            IMGS / "weap",
            (256, 256),
            id="static.assets: weapon icons at 256x256",
        ),
        pytest.param(
            IMGS / "arti",
            (256, 256),
            id="static.assets: artifact piece icons at 256x256",
        ),
        pytest.param(
            IMGS / "weap" / "main",
            (64, 64),
            id="static.assets: weapon type placeholder at 64x64",
        ),
        pytest.param(
            IMGS / "arti" / "main",
            (64, 64),
            id="static.assets: artifact piece placeholders at 64x64",
        ),
        pytest.param(
            IMGS / "pmon",
            (512, 512),
            id="static.assets: paimon art at 512x512",
        ),
        pytest.param(
            IMGS / "vson",
            (64, 64),
            id="static.assets: vision icons at 64x64",
        ),
        pytest.param(
            IMGS / "rare",
            (256, 256),
            id="static.assets: rarity icons at 256x256",
        ),
    ],
)
def test_asset_dimensions(path: Path, size: tuple[int, int]) -> None:
    """
    Test the dimensions of the static assets against their slot conventions

    :return:
    """
    files = sorted(
        item for item in path.rglob("*.webp") if "main" not in item.relative_to(path).parts[:-1]
    )
    assert files, f"no static assets found under {path}"
    errs = []
    for item in files:
        imag = QImage(str(item))
        if imag.isNull() or (imag.width(), imag.height()) != size:
            errs.append(
                f"{item.relative_to(IMGS)} is {imag.width()}x{imag.height()}, not {size[0]}x{size[1]}"
            )
    assert not errs, "\n".join(errs)


@pytest.mark.parametrize(
    "qrcn",
    [
        pytest.param(name, id=f"static.assets: {name} resource freshness")
        for name in [
            "arti.qrc",
            "back.qrc",
            "data.qrc",
            "face.qrc",
            "icon.qrc",
            "name.qrc",
            "pmon.qrc",
            "rare.qrc",
            "text.qrc",
            "vson.qrc",
            "weap.qrc",
            "wish.qrc",
        ]
    ],
)
def test_resource_freshness(qrcn: str) -> None:
    """
    Test that the compiled resource modules embed the current static assets

    :return:
    """
    errs = []
    tree = ElementTree.parse(ASSETS / qrcn)  # noqa: S314
    for node in tree.getroot().iter("qresource"):
        head = node.attrib.get("prefix", "")
        for leaf in node.iter("file"):
            name = leaf.text
            disk = sha256((ASSETS / name).read_bytes()).hexdigest()
            resr = QFile(f":/{head}/{name}")
            if not resr.open(QFile.OpenModeFlag.ReadOnly):
                errs.append(f"{name} is missing from the compiled resources")
            elif sha256(bytes(resr.readAll())).hexdigest() != disk:
                errs.append(f"{name} does not match the compiled resource")
    assert not errs, "\n".join(errs)

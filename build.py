"""Publish the reviewed game distribution and its illustrated introduction."""

from hashlib import sha256
from pathlib import Path
from shutil import copyfile
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
BUNDLE = ROOT / "Leo-v7.zip"
DIGEST = "472296ba163d64ab075bfbf61b860a1ebf0edda22727786ebcf2a7a616b8b645"
FILES = {
    "Leo.html", "遊び方.html", "はじめに.txt", "docs/任務比較.csv",
    "docs/観測.png", "docs/通信.png", "docs/再操縦.png",
    "docs/再操縦の結果.png", "docs/試験台.png", "docs/模型.png",
}
ABOUT = ("index.html", "style.css", "orbit.svg", "orbit.jpg", "build.jpg", "launch.jpg")


def build():
    if sha256(BUNDLE.read_bytes()).hexdigest() != DIGEST:
        raise ValueError("Unexpected release archive")
    site = ROOT / "site"
    with ZipFile(BUNDLE) as archive:
        if sorted(archive.namelist()) != sorted(FILES):
            raise ValueError("Unexpected release contents")
        for name in FILES:
            target = site / ("index.html" if name == "Leo.html" else name)
            target.parent.mkdir(parents=True, exist_ok=True)
            data = archive.read(name)
            if name == "遊び方.html":
                data = data.replace(b'href="Leo.html"', b'href="./"')
            target.write_bytes(data)

    (site / "about").mkdir(exist_ok=True)
    for name in ABOUT:
        copyfile(ROOT / "about" / name, site / "about" / name)


if __name__ == "__main__":
    build()
